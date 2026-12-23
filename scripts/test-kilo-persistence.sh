#!/usr/bin/env bash
# Verify Kilo CLI persistence across new terminals and simulated recreation.
#
# Simulates:
#   1. a fresh container whose /root/.bashrc, /root/.profile, /etc/profile.d hook
#      and /etc/dsw/runtime/export_bin symlinks are gone (only /mnt/workspace
#      survives), then runs the DSW prestart hook the way entrypoint-main does;
#   2. a new interactive non-login terminal (sources ~/.bashrc automatically);
#   3. a new login terminal (sources /etc/profile + ~/.profile);
#   4. `npm config get prefix` in a new shell;
#   5. the manual one-step fallback with no rc hooks at all.
set -uo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WORKSPACE="${WORKSPACE:-/mnt/workspace}"
PREFIX="${WORKSPACE}/.npm-global"
HOOK="/etc/dsw/bin/prestart/99_kilo_cli_persist.sh"
EXPECTED_VERSION="${KILO_VERSION:-7.10.0}"

FAIL=0
ok() { printf 'PASS: %s\n' "$1"; }
bad() { printf 'FAIL: %s\n' "$1" >&2; FAIL=1; }
version_of() { "$1" --version 2>/dev/null | grep -m1 -Eo '[0-9]+\.[0-9]+\.[0-9]+' | head -1; }

# Back up the current good state so the simulation can restore it.
BK="$(mktemp -d)"
restore() {
  cp "$BK/bashrc" /root/.bashrc 2>/dev/null || true
  cp "$BK/profile" /root/.profile 2>/dev/null || true
  cp "$BK/profile-d" /etc/profile.d/kilo-persist.sh 2>/dev/null || true
  cp "$BK/export-kilo" /etc/dsw/runtime/export_bin/kilo 2>/dev/null || true
  cp "$BK/export-kilocode" /etc/dsw/runtime/export_bin/kilocode 2>/dev/null || true
  rm -rf "$BK"
}
trap restore EXIT

cp /root/.bashrc "$BK/bashrc"
cp /root/.profile "$BK/profile" 2>/dev/null || true
cp /etc/profile.d/kilo-persist.sh "$BK/profile-d" 2>/dev/null || true
cp /etc/dsw/runtime/export_bin/kilo "$BK/export-kilo" 2>/dev/null || true
cp /etc/dsw/runtime/export_bin/kilocode "$BK/export-kilocode" 2>/dev/null || true

# 1. Persistent install.
if [ -x "$PREFIX/bin/kilo" ] && [ "$(version_of "$PREFIX/bin/kilo")" = "$EXPECTED_VERSION" ]; then
  ok "CLI installed in persistent prefix $PREFIX"
else
  bad "CLI missing/faulty in $PREFIX"
fi

# Simulate a fresh container: rc files without the block, no profile.d hook,
# no export_bin symlinks. Only /mnt/workspace survives in this scenario.
cat > /root/.bashrc <<'EOF'
# simulated fresh image .bashrc (no persistence block)
[ -z "$PS1" ] && return
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
EOF
cat > /root/.profile <<'EOF'
# simulated fresh image .profile (no persistence block)
if [ "$BASH" ]; then . "$HOME/.bashrc"; fi
EOF
rm -f /etc/profile.d/kilo-persist.sh \
      /etc/dsw/runtime/export_bin/kilo \
      /etc/dsw/runtime/export_bin/kilocode

# Run the prestart hook the way entrypoint-main does.
if bash "$HOOK"; then
  ok "prestart hook applied"
else
  bad "prestart hook exited nonzero"
fi

# The hook must wire the source line from /mnt/workspace/.bash_profile_custom
# into the rc files and /etc/profile.d (idempotent block).
rc_source_ok=1
for f in /root/.bashrc /root/.profile /etc/profile.d/kilo-persist.sh; do
  if ! grep -q '^source /mnt/workspace/.bash_profile_custom$' "$f" 2>/dev/null; then
    rc_source_ok=0
  fi
done
if [ "$rc_source_ok" -eq 1 ] && [ -f /mnt/workspace/.bash_profile_custom ]; then
  ok "rc files and profile.d source /mnt/workspace/.bash_profile_custom"
else
  bad "rc files do not source /mnt/workspace/.bash_profile_custom"
fi

# .bash_profile_custom must contain the self-heal fallback: a fast
# `command -v kilo` check plus an automatic npm install into the
# persistent prefix.
prof_ok=1
if [ -f /mnt/workspace/.bash_profile_custom ]; then
  grep -q 'command -v kilo' /mnt/workspace/.bash_profile_custom || prof_ok=0
  grep -q 'install -g --prefix' /mnt/workspace/.bash_profile_custom || prof_ok=0
else
  prof_ok=0
fi
if [ "$prof_ok" -eq 1 ]; then
  ok ".bash_profile_custom contains kilo check + npm install self-heal"
else
  bad ".bash_profile_custom missing self-heal fallback"
fi

# The official Custom Startup Script content must exist and be valid sh.
if sh -n "$REPO_DIR/scripts/kilo-custom-startup.sh" 2>/dev/null; then
  ok "scripts/kilo-custom-startup.sh syntax OK"
else
  bad "scripts/kilo-custom-startup.sh syntax error"
fi

# 2. New interactive non-login terminal (sources ~/.bashrc automatically).
out="$(bash -ic 'command -v kilo >/dev/null && kilo --version' 2>/dev/null)"
if printf '%s' "$out" | grep -q "$EXPECTED_VERSION"; then
  ok "new interactive terminal (non-login) resolves kilo without manual source"
else
  bad "new interactive terminal (non-login) cannot resolve kilo"
fi

# 3. New login terminal (sources /etc/profile + ~/.profile).
out="$(bash -lc 'command -v kilo >/dev/null && kilo --version' 2>/dev/null)"
if printf '%s' "$out" | grep -q "$EXPECTED_VERSION"; then
  ok "new login terminal resolves kilo without manual source"
else
  bad "new login terminal cannot resolve kilo"
fi

# 4. npm prefix in a new shell (login shells print a banner first).
if bash -lc 'npm config get prefix' 2>/dev/null | grep -Fxq "$PREFIX"; then
  ok "npm prefix in new shell is $PREFIX"
else
  bad "npm prefix in new shell is not $PREFIX"
fi

# 5. Manual one-step fallback (isolated: no rc hooks, DSW node on PATH).
out="$(env -i HOME=/root PATH=/etc/dsw/runtime/export_bin:/usr/local/bin:/usr/bin:/bin \
  bash -c 'export PATH=/mnt/workspace/.npm-global/bin:$PATH; kilo --version' 2>/dev/null)"
if printf '%s' "$out" | grep -q "$EXPECTED_VERSION"; then
  ok "manual one-step fallback works after full recreation"
else
  bad "manual one-step fallback failed"
fi

restore
trap - EXIT

exit "$FAIL"