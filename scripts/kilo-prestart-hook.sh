#!/bin/bash
# DSW prestart hook: re-apply Kilo CLI persistence after every container start.
#
# /etc/dsw/bin/entrypoints/entrypoint-main sources every /etc/dsw/bin/prestart/*_*
# script before starting supervisord, so this runs on each container start.
# It is intentionally best-effort: it must never abort startup.
#
# /etc/dsw is a pod volume. It survives a container restart inside the same pod,
# but is wiped when the pod/instance itself is recreated. /mnt/workspace (NFS)
# is the only location that survives that case; see
# docs/environment/modelscope-persistence.md.

WS=/mnt/workspace
BOOT="$WS/kilo-persistence.sh"
REPO_BOOT="/mnt/workspace/projects/OpenMontage/scripts/kilo-persistence-bootstrap.sh"
BLOCK='# >>> kilo-cli-persistence >>>
[ -f /mnt/workspace/kilo-persistence.sh ] && . /mnt/workspace/kilo-persistence.sh
# <<< kilo-cli-persistence <<<'

# Ensure the bootstrap exists. Prefer the repo copy (it is the source of truth);
# fall back to a minimal inline version if the repo is not available.
if [ ! -f "$BOOT" ]; then
  mkdir -p "$WS" 2>/dev/null || true
  if [ -f "$REPO_BOOT" ]; then
    cp "$REPO_BOOT" "$BOOT" 2>/dev/null || true
  fi
  if [ ! -f "$BOOT" ]; then
    cat > "$BOOT" <<'BOOTEOF'
export NPM_CONFIG_PREFIX="/mnt/workspace/.npm-global"
case ":$PATH:" in
  *":/mnt/workspace/.npm-global/bin:"*) ;;
  *) export PATH="/mnt/workspace/.npm-global/bin:$PATH" ;;
esac
if ! command -v node >/dev/null 2>&1 && [ -x /etc/dsw/runtime/export_bin/node ]; then
  export PATH="/etc/dsw/runtime/export_bin:$PATH"
fi
BOOTEOF
  fi
  chmod +x "$BOOT" 2>/dev/null || true
fi

# Wire the bootstrap into shell rc files (idempotent, marker-based).
for rc in /root/.bashrc /root/.profile; do
  [ -f "$rc" ] || continue
  if ! grep -q 'kilo-cli-persistence' "$rc" 2>/dev/null; then
    { printf '%s\n' "$BLOCK"; cat "$rc"; } > "$rc.kilo-tmp" 2>/dev/null && mv "$rc.kilo-tmp" "$rc" 2>/dev/null || true
  fi
done

# Login-shell hook (/etc/profile sources /etc/profile.d/*.sh).
mkdir -p /etc/profile.d 2>/dev/null || true
cat > /etc/profile.d/kilo-persist.sh <<'PROFILEEOF'
# Kilo CLI persistence (recreated by DSW prestart on container start).
[ -f /mnt/workspace/kilo-persistence.sh ] && . /mnt/workspace/kilo-persistence.sh
PROFILEEOF
chmod 0644 /etc/profile.d/kilo-persist.sh 2>/dev/null || true

# PATH-based lookup for shells that never read rc files. DSW puts
# /etc/dsw/runtime/export_bin on PATH via the captured runtime environment.
mkdir -p /etc/dsw/runtime/export_bin 2>/dev/null || true
ln -sf "$WS/.npm-global/bin/kilo" /etc/dsw/runtime/export_bin/kilo 2>/dev/null || true
ln -sf "$WS/.npm-global/bin/kilocode" /etc/dsw/runtime/export_bin/kilocode 2>/dev/null || true