#!/usr/bin/env bash
# Adds the launcher to the application menu (~/.local/share/applications) for this checkout.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
dest=${XDG_DATA_HOME:-$HOME/.local/share}/applications
mkdir -p "$dest"
sed "s|@LAUNCHER@|$here/bb-launcher.sh|" "$here/io.github.bbport.Launcher.desktop.in" \
    > "$dest/io.github.bbport.Launcher.desktop"
# The game window's class is "bb-probe"; without a matching entry Plasma logs
# "Failed to find service for Unity Launcher bb-probe.desktop" and the running game has no
# taskbar button. This gives it one (u1; the launcher picks the actual game).
cat > "$dest/bb-probe.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Uncharted: The Nathan Drake Collection
Comment=Native Linux port of the PS4 collection
Exec=$here/../uncharted.sh u1
Icon=applications-games
Terminal=false
Categories=Game;
StartupWMClass=bb-probe
EOF
echo "Installed $dest/io.github.bbport.Launcher.desktop"
echo "Installed $dest/bb-probe.desktop"
