#!/usr/bin/env bash
# Builds the DLSS5VKLayer Windows helper with the public DLSSNR create/evaluate contract.
#
# The release helper was reverse-engineered against the game-bundled DLSS 5 runtime. NVIDIA's
# public ovrtx wheel ships the same model but needs OutWidth/OutHeight, DLSS.Feature.Create.Flags
# and DLSSNR.Available/Enabled at create, plus the optional-surface subrects at evaluate. The
# patch in patches/ adds them; the result is installed back into out/dlss5-layer.
#
# Needs: the pinned DLSS5VKLayer source (downloaded), a C++ cross toolchain. Zig is downloaded
# into out/ when it is not on PATH, because it ships a complete mingw-w64 target.
set -euo pipefail
PORT="$(cd -- "$(dirname -- "$0")/../.." && pwd)"
VERSION="${DLSSNR_VERSION:-0.3.1-2}"
SRC_URL="https://github.com/bmitch87/DLSS5VKLayer/archive/refs/tags/$VERSION.tar.gz"
SRC_TGZ="$PORT/out/dlss5-src-$VERSION.tar.gz"
SRC_DIR="$PORT/out/dlss5-src"
DEST="$PORT/out/dlss5-layer/lib/dlssnr/helper"
PATCH="$PORT/tools/dlss5/patches/0001-ovrtx-model-contract.patch"

ZIG_VERSION=0.15.2
ZIG_DIR="$PORT/out/zig-$ZIG_VERSION"
ZIG_TGZ="$PORT/out/zig-$ZIG_VERSION.tar.xz"
ZIG_URL="https://ziglang.org/download/$ZIG_VERSION/zig-x86_64-linux-$ZIG_VERSION.tar.xz"
ZIG_SHA="02aa270f183da276e5b5920b1dac44a63f1a49e55050ebde3aecc9eb82f93239"

[[ -f "$PORT/third_party/Vulkan-Headers/include/vulkan/vulkan.h" ]] || {
    echo "error: third_party/Vulkan-Headers is missing (git submodule update --init)" >&2
    exit 1
}
[[ -x "$PORT/out/dlss5-layer/bin/dlssnr-helper" ]] || {
    echo "error: run tools/dlss5/install-layer.sh first" >&2
    exit 1
}

if [[ ! -d $SRC_DIR ]]; then
    [[ -f $SRC_TGZ ]] || curl -fL --retry 3 -o "$SRC_TGZ" "$SRC_URL"
    rm -rf "$SRC_DIR" "$SRC_DIR.unpack"
    mkdir -p "$SRC_DIR.unpack"
    tar -xzf "$SRC_TGZ" -C "$SRC_DIR.unpack"
    mv "$SRC_DIR.unpack"/* "$SRC_DIR"
    rmdir "$SRC_DIR.unpack"
    ( cd "$SRC_DIR" && patch -p1 --forward < "$PATCH" )
fi

if command -v zig >/dev/null 2>&1; then
    ZIG=$(command -v zig)
elif [[ -x $ZIG_DIR/zig ]]; then
    ZIG="$ZIG_DIR/zig"
else
    [[ -f $ZIG_TGZ ]] || curl -fL --retry 3 -o "$ZIG_TGZ" "$ZIG_URL"
    echo "$ZIG_SHA  $ZIG_TGZ" | sha256sum -c - >/dev/null || {
        echo "error: $ZIG_TGZ does not match the pinned SHA256" >&2
        exit 1
    }
    mkdir -p "$ZIG_DIR"
    tar -xJf "$ZIG_TGZ" -C "$PORT/out"
    mv "$PORT/out/zig-x86_64-linux-$ZIG_VERSION"/* "$ZIG_DIR"/
    rmdir "$PORT/out/zig-x86_64-linux-$ZIG_VERSION"
    ZIG="$ZIG_DIR/zig"
fi

echo "Building dlssnr_helper.exe with $("$ZIG" version)"
mkdir -p "$DEST"
(
    cd "$SRC_DIR"
    "$ZIG" c++ -target x86_64-windows-gnu -std=c++20 -O2 \
        -I. -Icore -Ihelper -I"$PORT/third_party/Vulkan-Headers/include" \
        helper/main.cpp core/ngx_snippet.cpp core/guard.cpp \
        -o "$DEST/dlssnr_helper.exe" \
        -lole32 -lws2_32 -lshell32 -luser32 -ladvapi32 -lcfgmgr32
)
ls -la "$DEST/dlssnr_helper.exe"
cat <<EOF
Installed: $DEST/dlssnr_helper.exe
Next: tools/dlss5/install-model.sh && BB_DLSS_NR=layer ./uncharted.sh u1
EOF
