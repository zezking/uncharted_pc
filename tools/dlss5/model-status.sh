#!/usr/bin/env bash
# Reports whether NVIDIA's DLSS 5 Neural Rendering model is present on this machine, in either
# form the port can drive:
#   native  libnvidia-ngx-dlssnr.so.<version>  (the port's own NGX feature 18 path)
#   layer   nvngx_dlssnr.dll                    (DLSS5VKLayer's Wine helper, BB_DLSS_NR=layer)
# It also looks through installed Steam games, where a DLSS 5 title ships the runtime.
set -uo pipefail
PORT="$(cd -- "$(dirname -- "$0")/../.." && pwd)"
found=0

report() {
    printf '  %-7s %s\n' "$1" "$2"
    found=1
}

echo "DLSS 5 Neural Rendering model"
for dir in "${BB_GPU_USER_DIR:-$PORT/user}/dlss" "$PORT/out"; do
    for file in "$dir"/libnvidia-ngx-dlssnr.so*; do
        [ -e "$file" ] && report native "$file"
    done
done
layer_file="${XDG_DATA_HOME:-$HOME/.local/share}/dlssnr/binaries/nvngx_dlssnr.dll"
[ -e "$layer_file" ] && report layer "$layer_file"
for file in "$PORT"/user/dlss*/nvngx_dlssnr.dll "$PORT"/mods/*/nvngx_dlssnr.dll; do
    [ -e "$file" ] && report file "$file"
done

# DLSS 5 titles ship the runtime next to the game executable.
if command -v find >/dev/null; then
    while IFS= read -r file; do
        report game "$file"
    done < <(find /run/media/*/*/steamapps/common "$HOME/Games" "$HOME/.steam/steam/steamapps/common" \
                  -maxdepth 6 -iname nvngx_dlssnr.dll 2>/dev/null | head -5)
fi

if [ "$found" -eq 0 ]; then
    cat <<'EOF'
  not found

NVIDIA does not distribute the model publicly:
  - the public DLSS SDK (310.9.16) ships libnvidia-ngx-dlss/dlssd/dlssg for Linux, no dlssnr;
  - the NGX OTA bucket has no dlssnr package (the server config lists no such feature);
  - the driver (615.78.08) knows feature 18 but ships no model for it.

It comes with a DLSS 5 game. Where Winds Meet (installed here) gets DLSS 5 early access at the
end of November 2026; NBA 2K27 ships it now.

Once a copy exists:
  native: cp libnvidia-ngx-dlssnr.so.<version> user/dlss/ && BB_DLSS_NR=1 ./uncharted.sh u1
  layer:  tools/dlss5/install-layer.sh
          dlssnr-helper import-binaries /path/with/nvngx_dlssnr.dll
          BB_DLSS_NR=layer ./uncharted.sh u1
EOF
    exit 1
fi
