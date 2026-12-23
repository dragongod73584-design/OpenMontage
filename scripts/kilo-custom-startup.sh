# Custom Startup Script content for DSW instances.
# Apply via the DSW console: Create Instance -> More configurations ->
# Custom Startup Script (or the pai dsw instance create --startup-script
# option). The script runs after the image and resources are ready, but
# before JupyterLab/Code Server start. Timeout: 3 minutes; logs are
# written under /var/log/user-command/.
#
# Idempotent: it only installs @kilocode/cli into the persistent prefix
# /mnt/workspace/.npm-global when the CLI is not already visible.

PREFIX="/mnt/workspace/.npm-global"

# Source the canonical bootstrap if present.
if [ -f /mnt/workspace/kilo-persistence.sh ]; then
  . /mnt/workspace/kilo-persistence.sh
fi

if ! command -v kilo >/dev/null 2>&1; then
  if [ -x /etc/dsw/runtime/export_bin/npm ]; then
    NPM="/etc/dsw/runtime/export_bin/npm"
  elif command -v npm >/dev/null 2>&1; then
    NPM="$(command -v npm)"
  else
    NPM=""
  fi
  if [ -n "$NPM" ]; then
    "$NPM" install -g --prefix "$PREFIX" "@kilocode/cli" || true
  fi
  case ":$PATH:" in
    *":$PREFIX/bin:"*) ;;
    *) export PATH="$PREFIX/bin:$PATH" ;;
  esac
  if [ -f /mnt/workspace/kilo-persistence.sh ]; then
    . /mnt/workspace/kilo-persistence.sh
  fi
fi
