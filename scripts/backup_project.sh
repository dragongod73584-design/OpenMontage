#!/usr/bin/env bash
#
# Back up the OpenMontage repository to /mnt/workspace/backups/.
#
# Produces a timestamped tar.gz archive excluding .git, node_modules,
# *.mp4 and *.mov. Keeps only the latest 5 archives, removing older ones.
#
# Usage:
#   ./scripts/backup_project.sh          # create one backup
#

set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BACKUP_DIR="/mnt/workspace/backups"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
ARCHIVE_NAME="openmontage-backup-${TIMESTAMP}.tar.gz"
ARCHIVE_PATH="${BACKUP_DIR}/${ARCHIVE_NAME}"

mkdir -p "${BACKUP_DIR}"

tar -czf "${ARCHIVE_PATH}" \
  --exclude='.git' \
  --exclude='node_modules' \
  --exclude='*.mp4' \
  --exclude='*.mov' \
  -C "${REPO_DIR}" .

# Keep only the latest 5 archives; delete the rest.
mapfile -t ARCHIVES < <(ls -1t "${BACKUP_DIR}"/openmontage-backup-*.tar.gz 2>/dev/null || true)
if [ "${#ARCHIVES[@]}" -gt 5 ]; then
  for old in "${ARCHIVES[@]:5}"; do
    rm -f -- "$old"
    echo "removed old backup: $old"
  done
fi

echo "Backup created: ${ARCHIVE_PATH}"
