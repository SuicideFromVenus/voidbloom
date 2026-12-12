#!/usr/bin/env bash
# voidbloom installer: installs dependencies (Fedora/Arch/Debian/openSUSE) and the script.
#
#   ./install.sh               install deps + voidbloom to ~/.local/bin
#   ./install.sh --no-deps     only copy the script (you handle dependencies)
#   ./install.sh --uninstall   remove ~/.local/bin/voidbloom
#
# Override the install location with PREFIX, e.g.  PREFIX=/usr/local sudo -E ./install.sh
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_DIR="${PREFIX:-$HOME/.local}/bin"
DEPS=1

for arg in "$@"; do
  case "$arg" in
    --no-deps)   DEPS=0 ;;
    --uninstall) rm -fv "$BIN_DIR/voidbloom"; exit 0 ;;
    -h|--help)   sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "unknown option: $arg" >&2; exit 2 ;;
  esac
done

say() { printf '\033[1;35m::\033[0m %s\n' "$*"; }
SUDO=""; [ "$(id -u)" -ne 0 ] && command -v sudo >/dev/null && SUDO="sudo"

have_deps() {
  python3 -c 'import numpy' 2>/dev/null && command -v parec >/dev/null
}

install_deps() {
  if have_deps; then say "dependencies already satisfied (python3, numpy, parec)"; return; fi
  if   command -v dnf     >/dev/null; then say "dnf: installing";     $SUDO dnf install -y python3 python3-numpy pulseaudio-utils
  elif command -v pacman  >/dev/null; then say "pacman: installing";  $SUDO pacman -S --needed --noconfirm python python-numpy libpulse
  elif command -v apt-get >/dev/null; then say "apt: installing";     $SUDO apt-get update && $SUDO apt-get install -y python3 python3-numpy pulseaudio-utils
  elif command -v zypper  >/dev/null; then say "zypper: installing";  $SUDO zypper --non-interactive install python3 python3-numpy pulseaudio-utils
  else
    cat >&2 <<MSG
Could not detect your package manager. You need:
  - python3
  - numpy        (pip install --user numpy)
  - parec        (the 'pulseaudio-utils' / 'libpulse' package; works with PipeWire)
Then re-run:  ./install.sh --no-deps
MSG
    exit 1
  fi
}

[ "$DEPS" -eq 1 ] && install_deps

say "installing voidbloom -> $BIN_DIR/voidbloom"
install -Dm755 "$HERE/voidbloom" "$BIN_DIR/voidbloom"

case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *) say "note: $BIN_DIR is not on your PATH. Add this to your shell rc:"
     echo "      export PATH=\"$BIN_DIR:\$PATH\"" ;;
esac

say "done. try it:  voidbloom --demo     (then:  voidbloom)"
