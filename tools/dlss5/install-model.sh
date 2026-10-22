#!/usr/bin/env bash
# Installs NVIDIA's DLSS 5 Neural Rendering runtime for DLSS5VKLayer.
#
# The model (nvngx_dlssnr.dll) is not in the DLSS SDK, the driver or the NGX update service.
# NVIDIA publishes it, with a public, pinned URL, inside the ovrtx Windows wheel on
# pypi.nvidia.com/ovrtx. This script downloads that wheel, checks its SHA256, extracts only the
# DLSSNR runtime and imports it into the layer's binaries directory. Nothing is redistributed.
set -euo pipefail
PORT="$(cd -- "$(dirname -- "$0")/../.." && pwd)"
VERSION="${DLSSNR_MODEL_VERSION:-0.6.0.1791947691}"
WHEEL="ovrtx-$VERSION-py3-none-win_amd64.whl"
URL="https://pypi.nvidia.com/ovrtx/$WHEEL"
# SHA256 published by the pypi.nvidia.com index for this exact wheel.
SHA256="${DLSSNR_MODEL_SHA256:-90188e5a762b01f4d84d66b84858d28f21eaf3a7ef3ad4dfb9a7bf860ff3e67e}"
CACHE="$PORT/out/$WHEEL"
MODEL_DIR="$PORT/out/dlss5-model"

[[ -x "$PORT/out/dlss5-layer/bin/dlssnr-helper" ]] || {
    echo "error: run tools/dlss5/install-layer.sh (and build-helper.sh) first" >&2
    exit 1
}

if [[ ! -f $CACHE ]]; then
    echo "Downloading $WHEEL (1.4 GB) from pypi.nvidia.com"
    curl -fL --retry 3 -o "$CACHE" "$URL"
fi
echo "$SHA256  $CACHE" | sha256sum -c - >/dev/null || {
    echo "error: $CACHE does not match the pinned SHA256" >&2
    exit 1
}

mkdir -p "$MODEL_DIR"
unzip -j -o "$CACHE" "ovrtx/bin/plugins/rtx/nvngx_dlssnr.dll" -d "$MODEL_DIR" >/dev/null
ls -la "$MODEL_DIR/nvngx_dlssnr.dll"

export PATH="$PORT/out/dlss5-layer/bin:$PATH"
dlssnr-helper import-binaries "$MODEL_DIR"
dlssnr-helper doctor 2>&1 | grep -E "nvngx_dlssnr|binaries" || true

cat <<EOF
Installed the DLSS 5 model. The layer's helper needs GE-Proton (or Proton-CachyOS) and Wine:
  dlssnr-helper doctor
  BB_DLSS_NR=layer ./uncharted.sh u1
EOF
