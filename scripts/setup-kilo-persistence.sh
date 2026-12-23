#!/usr/bin/env bash
# Install/repair Kilo CLI persistence on ModelScope DSW.
#
# * installs @kilocode/cli into the persistent /mnt/workspace/.npm-global
# * installs the idempotent bootstrap and the DSW prestart hook
# * wires ~/.bashrc, ~/.profile, /etc/profile.d and /etc/dsw/runtime/export_bin
#
# Safe to re-run. Writes no secrets.
set -euo pipefail

WORKSPACE="${WORKSPACE:-/mnt/workspace}"
PREFIX="${WORKSPACE}/.npm-global"
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BOOTSTRAP_SRC="${REPO_DIR}/scripts/kilo-persistence-bootstrap.sh"
HOOK_SRC="${REPO_DIR}/scripts/kilo-prestart-hook.sh"
PROFILE_SRC="${REPO_DIR}/scripts/bash_profile_custom"
BOOTSTRAP_DST="${WORKSPACE}/kilo-persistence.sh"
HOOK_DST="/etc/dsw/bin/prestart/99_kilo_cli_persist.sh"
PROFILE_DST="${WORKSPACE}/.bash_profile_custom"
PKG="${KILO_PACKAGE:-@kilocode/cli}"
VERSION="${KILO_VERSION:-7.10.0}"

log() { printf '[kilo-persistence] %s\n' "$*" >&2; }
die() { printf '[kilo-persistence] ERROR: %s\n' "$*" >&2; exit 1; }

[ -d "$WORKSPACE" ] || die "$WORKSPACE is not mounted"
[ -f "$BOOTSTRAP_SRC" ] || die "missing $BOOTSTRAP_SRC"
[ -f "$HOOK_SRC" ] || die "missing $HOOK_SRC"
[ -f "$PROFILE_SRC" ] || die "missing $PROFILE_SRC"

# Prefer the DSW-bundled node/npm: /root/.nvm is ephemeral across recreation.
if [ -x /etc/dsw/runtime/export_bin/npm ]; then
  NPM=/etc/dsw/runtime/export_bin/npm
elif command -v npm >/dev/null 2>&1; then
  NPM="$(command -v npm)"
else
  die "npm not found"
fi

log "installing ${PKG}@${VERSION} into ${PREFIX}"
"$NPM" install -g --prefix "$PREFIX" "${PKG}@${VERSION}"

install -m 0755 "$BOOTSTRAP_SRC" "$BOOTSTRAP_DST"
mkdir -p /etc/dsw/bin/prestart
install -m 0755 "$HOOK_SRC" "$HOOK_DST"

# Install the .bash_profile_custom entry point (idempotent; in-place
# write preserves hardlinks to the other workspace mirrors).
cat "$PROFILE_SRC" > "$PROFILE_DST" 2>/dev/null || install -m 0644 "$PROFILE_SRC" "$PROFILE_DST"

# Wire the bootstrap into rc files (idempotent, marker-based).
BLOCK='# >>> kilo-cli-persistence >>>
source /mnt/workspace/.bash_profile_custom
# <<< kilo-cli-persistence <<<'
for rc in /root/.bashrc /root/.profile; do
  [ -f "$rc" ] || continue
  if ! grep -q 'kilo-cli-persistence' "$rc"; then
    { printf '%s\n' "$BLOCK"; cat "$rc"; } > "$rc.kilo-tmp"
    mv "$rc.kilo-tmp" "$rc"
  fi
done

# Login-shell hook (/etc/profile sources /etc/profile.d/*.sh).
cat > /etc/profile.d/kilo-persist.sh <<'PROFILEEOF'
# Kilo CLI persistence (recreated by DSW prestart on container start).
source /mnt/workspace/.bash_profile_custom
PROFILEEOF
chmod 0644 /etc/profile.d/kilo-persist.sh

# PATH-based lookup for shells that never read rc files.
mkdir -p /etc/dsw/runtime/export_bin
ln -sf "$PREFIX/bin/kilo" /etc/dsw/runtime/export_bin/kilo
ln -sf "$PREFIX/bin/kilocode" /etc/dsw/runtime/export_bin/kilocode

log "installed ${PKG}@${VERSION}; hooks in place"
log "verify with: bash ${REPO_DIR}/scripts/test-kilo-persistence.sh"