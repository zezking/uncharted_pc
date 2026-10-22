#!/usr/bin/env bash
# Starts the Bloodborne launcher (GTK4). With Python, PyGObject, GTK 4 and libadwaita installed
# it runs directly; otherwise through nix-shell (launcher/shell.nix).
here=$(cd -- "$(dirname -- "$0")" && pwd)
# PATH may put another python first (venvs, tool shims); find one that really has GTK 4 + Adw.
for py in python3 /usr/bin/python3; do
    if "$py" -c 'import gi; gi.require_version("Gtk", "4.0"); gi.require_version("Adw", "1")' 2>/dev/null; then
        exec "$py" "$here/bbport_launcher.py" "$@"
    fi
done
exec nix-shell "$here/shell.nix" --run "python3 '$here/bbport_launcher.py'"
