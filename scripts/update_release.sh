#!/usr/bin/env bash
set -euo pipefail

# update_release.sh
# Automates updating appcast.xml and Casks/cliptide.rb for a new version DMG.
# Usage:
#   ./scripts/update_release.sh 1.0.1 /path/to/Cliptide-1.0.1.dmg ["Release Notes"]

VERSION="${1:?Error: Version argument required (e.g. 1.0.1)}"
DMG_PATH="${2:?Error: DMG path required}"
NOTES="${3:-Performance improvements, stability fixes, and bug resolutions.}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

echo "==> Updating Cliptide Release to v${VERSION}..."
python3 "${SCRIPT_DIR}/generate_appcast.py" \
  --version "${VERSION}" \
  --dmg-path "${DMG_PATH}" \
  --notes "${NOTES}" \
  --repo "solobinaryorg/cliptide-releases"

echo "==> Checking git status in cliptide-releases..."
git -C "${REPO_ROOT}" status --short
