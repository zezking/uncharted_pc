#!/usr/bin/env bash
# Adaptação Linux do run.py do uncharted_pc (Windows)

PORT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GAME="${BB_GAME_DIR:?Defina BB_GAME_DIR com a pasta do jogo (com eboot.bin)}"
EXE_NAME="${BB_EXE:-u1}"

case "$EXE_NAME" in
    u1) EXE="eboot.bin" ;;
    u2) EXE="big2-ps4_Shipping.elf" ;;
    u3) EXE="big3-ps4_Shipping.elf" ;;
    *)  EXE="$EXE_NAME" ;;
esac

USER_DIR="${BB_USER_DIR:-$PORT/user}"
OUT_ROOT="$PORT/out"
OUT="$OUT_ROOT/${EXE%.*}"
PROBE="$PORT/out/bb-probe"

if [ ! -f "$GAME/eboot.bin" ]; then
    echo "ERRO: não achei eboot.bin em $GAME" >&2
    exit 1
fi
if [ ! -x "$PROBE" ]; then
    echo "ERRO: bb-probe não encontrado em $PROBE" >&2
    exit 1
fi

mkdir -p "$OUT" "$USER_DIR"

export PYTHONUTF8=1
export PYTHONIOENCODING=utf-8
export BB_CONFIG="${BB_CONFIG:-$PORT/bbport.ini}"
export BB_INPUT_CONFIG="${BB_INPUT_CONFIG:-$PORT/input.ini}"
export BB_GPU_USER_DIR="$USER_DIR"
export BB_VBLANK_HZ="${BB_VBLANK_HZ:-60}"
export BB_VELOCITY_PS="${BB_VELOCITY_PS:-f4b18264}"
export BB_UPSCALE_BEFORE_CS="${BB_UPSCALE_BEFORE_CS:-aec539f0}"
export BB_HUDLESS_PS="${BB_HUDLESS_PS:-484cdbf5}"
export BB_LOADEXEC_FILE="$OUT_ROOT/loadexec.txt"
# A persistent choice saved by the launcher (bbport.ini) applies to the desktop game shortcuts too.
if [ -z "${BB_DLSS_NR:-}" ] && [ -f "${BB_CONFIG:-}" ]; then
    nr_ini=$(sed -n 's/^dlss_nr=//p' "$BB_CONFIG" | tail -n 1)
    [ -n "$nr_ini" ] && export BB_DLSS_NR="$nr_ini"
fi
# Fullscreen at a chosen resolution while the desktop keeps its own: re-exec under gamescope.
# The game and the DLSS 5 layer then see a 1920x1080 display instead of the desktop size.
if [ -n "${BB_GAMESCOPE_RES:-}" ] && [ -z "${BB_GAMESCOPE_ACTIVE:-}" ]; then
    if command -v gamescope >/dev/null 2>&1; then
        export BB_GAMESCOPE_ACTIVE=1
        gw=${BB_GAMESCOPE_RES%x*}
        gh=${BB_GAMESCOPE_RES#*x}
        exec gamescope -W "$gw" -H "$gh" -f -r "${BB_GAMESCOPE_HZ:-120}" -- "$0" "$@"
    else
        echo "DLSS 5: gamescope is not installed; running at the desktop resolution" >&2
    fi
fi
# DLSS 5 Neural Rendering (BB_DLSS_NR):
#   1     the port's own NGX feature 18 - needs libnvidia-ngx-dlssnr.so, which NVIDIA does not
#         publish; without it the in-game pass logs the reason and does nothing.
#   layer DLSS5VKLayer (tools/dlss5/install-layer.sh) applies the Windows nvngx_dlssnr.dll to
#         the presented frame through a Wine helper. Import the DLL first:
#         dlssnr-helper import-binaries <folder with nvngx_dlssnr.dll>
if [ "${BB_DLSS_NR:-0}" = "layer" ]; then
    layer="$PORT/out/dlss5-layer"
    nr_dll="${XDG_DATA_HOME:-$HOME/.local/share}/dlssnr/binaries/nvngx_dlssnr.dll"
    if [ -x "$layer/bin/dlssnr-helper" ] && [ -f "$nr_dll" ]; then
        export PATH="$layer/bin:$PATH"
        export XDG_DATA_DIRS="$layer/share:${XDG_DATA_DIRS:-/usr/share}"
        export VKLayer_DLSS5=1
        dlssnr-helper start >/dev/null 2>&1 || true
        trap 'dlssnr-helper stop >/dev/null 2>&1 || true' EXIT
        echo "DLSS 5: Neural Rendering layer enabled"
    else
        echo "DLSS 5: BB_DLSS_NR=layer needs out/dlss5-layer and nvngx_dlssnr.dll; continuing without it" >&2
    fi
fi
# UI texture replacements (BB_TEXREPLACE): <16-hex-guest-addr>.urpl files are written
# into guest memory when that texture is uploaded. Any mod can ship them in its own
# <mod>/texreplace/ dir; an optional <mod>/texreplace/<exe> subdir holds keys that must
# not leak into the other games (searched last, so it wins). BB_MODS_ENABLED=0 turns
# the whole mod system - overlay and texture replacements - off.
if [ "${BB_MODS_ENABLED:-1}" != "0" ]; then
    trdirs=""
    for d in "$PORT"/mods/*/texreplace; do
        [ -d "$d" ] || continue
        trdirs="${trdirs:+$trdirs:}$d"
        [ -d "$d/${EXE_NAME}" ] && trdirs="$trdirs:$d/${EXE_NAME}"
    done
    [ -d "$PORT/mods/texreplace" ] && trdirs="${trdirs:+$trdirs:}$PORT/mods/texreplace"
    [ -n "$trdirs" ] && export BB_TEXREPLACE="${BB_TEXREPLACE:-$trdirs}"
fi

# Loose-file mods (scripts/mods.py): $GAME becomes a private symlink overlay of
# the game plus every enabled mod in $PORT/mods (mods.json decides order).
original_game=$GAME
GAME=$(python3 "$PORT/scripts/mods.py" "$GAME" --out "$OUT_ROOT" \
    --mods-dir "${BB_MODS_DIR:-$PORT/mods}" --config "${BB_MODS_CONFIG:-$PORT/mods.json}" \
    --enabled "${BB_MODS_ENABLED:-1}") || exit 1
export BB_GAME_DIR="$GAME" BB_MODS_DIR="${BB_MODS_DIR:-$PORT/mods}"
if [ "$GAME" != "$(realpath "$original_game")" ]; then
    mod_game=$GAME
    trap 'python3 -c "import shutil,sys; shutil.rmtree(sys.argv[1], ignore_errors=True)" "$mod_game"' EXIT
fi

prepare_all() {
    echo "Preparando $EXE ..."
    python3 "$PORT/scripts/prepare.py" "$GAME" --out "$OUT" --exe "$EXE"
    python3 "$PORT/scripts/link_modules.py" "$GAME" --out "$OUT" --exe "$EXE"
    python3 "$PORT/scripts/content_profile.py" "$GAME" --out "$OUT" --sku "${BB_CONTENT_SKU:-full}"
}

prepare_all

while true; do
    rm -f "$BB_LOADEXEC_FILE"
    "$PROBE" "$OUT/boot-linked.bin" \
        --content-profile "$OUT/content.bin" \
        --app0 "$GAME" \
        --user "$USER_DIR" \
        --timeout "${BB_TIMEOUT:-0}" \
        "$@"
    code=$?

    if [ "$code" -ne 101 ] || [ ! -f "$BB_LOADEXEC_FILE" ]; then
        exit "$code"
    fi

    NEW_EXE=$(basename "$(head -n 1 "$BB_LOADEXEC_FILE" | tr -d '\r')")
    if [ -z "$NEW_EXE" ]; then
        echo "ERRO: loadexec.txt vazio" >&2
        exit 1
    fi
    echo ">>> Trocando para $NEW_EXE"
    EXE="$NEW_EXE"
    OUT="$OUT_ROOT/${EXE%.*}"
    mkdir -p "$OUT"
    prepare_all
done
