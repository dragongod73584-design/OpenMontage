# Kilo CLI persistence bootstrap (idempotent).
# Sourced by ~/.bashrc, ~/.profile and /etc/profile.d/kilo-persist.sh.
#
# Keeps the npm global prefix and the kilo/kilocode binaries on the persistent
# /mnt/workspace volume, and falls back to the DSW-bundled node when /root/.nvm
# is gone (e.g. after a container recreation).

export NPM_CONFIG_PREFIX="/mnt/workspace/.npm-global"

case ":$PATH:" in
  *":/mnt/workspace/.npm-global/bin:"*) ;;
  *) export PATH="/mnt/workspace/.npm-global/bin:$PATH" ;;
esac

# Node lives outside /root in DSW images; add it when nvm is unavailable.
if ! command -v node >/dev/null 2>&1 && [ -x /etc/dsw/runtime/export_bin/node ]; then
  export PATH="/etc/dsw/runtime/export_bin:$PATH"
fi