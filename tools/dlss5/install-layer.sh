#!/usr/bin/env bash
# Installs DLSS5VKLayer into out/dlss5-layer (not system-wide, nothing committed).
#
# DLSS5VKLayer (AGPL-3.0, https://github.com/bmitch87/DLSS5VKLayer) is the Linux Vulkan layer
# that applies DLSS 5 Neural Rendering to a presented frame: a Windows NGX helper under Wine runs
# NVIDIA's nvngx_dlssnr.dll and the layer composes its result. This port has no native Linux
# dlssnr model (NVIDIA does not ship one), so this is the route the Windows model can take.
#
# The layer itself is downloaded and built by its own project; this script only pins a release
# and checks it. It does not download or ship NVIDIA's model.
set -euo pipefail
PORT="$(cd -- "$(dirname -- "$0")/../.." && pwd)"
VERSION="${DLSSNR_VERSION:-0.3.1-2}"
SHA256="43fd001720a3e15704c1bb8ea03c768b406e058c8eb2859ab0ebc8b3cd48f955"
DEST="$PORT/out/dlss5-layer"
TARBALL="$PORT/out/dlss5-layer-$VERSION.tar.gz"
URL="https://github.com/bmitch87/DLSS5VKLayer/releases/download/$VERSION/dlssnr-$VERSION-linux-x86_64.tar.gz"

mkdir -p "$PORT/out"
if [[ ! -f $TARBALL ]]; then
    echo "Downloading DLSS5VKLayer $VERSION"
    curl -fL --retry 3 -o "$TARBALL" "$URL"
fi
echo "$SHA256  $TARBALL" | sha256sum -c - >/dev/null || {
    echo "error: $TARBALL does not match the pinned SHA256" >&2
    exit 1
}

rm -rf "$DEST" "$PORT/out/dlss5-layer-unpack"
mkdir -p "$PORT/out/dlss5-layer-unpack"
tar -xzf "$TARBALL" -C "$PORT/out/dlss5-layer-unpack"
SRC=$(find "$PORT/out/dlss5-layer-unpack" -maxdepth 2 -name install.sh -printf '%h\n' | head -1)
[[ -n $SRC ]] || { echo "error: the tarball has no install.sh" >&2; exit 1; }
"$SRC/install.sh" --prefix "$DEST" >/dev/null

echo "Installed the layer: $DEST"

# The release helper speaks the game-specific parameter ABI; the public NVIDIA model needs the
# patched one. Build it now so the layer works out of the box.
bash "$PORT/tools/dlss5/build-helper.sh"

cat <<EOF
Next:
  export PATH="$DEST/bin:\$PATH"
  dlssnr-helper init
  tools/dlss5/install-model.sh   # downloads NVIDIA's ovrtx wheel and imports nvngx_dlssnr.dll
  BB_DLSS_NR=layer ./uncharted.sh u1
EOF
