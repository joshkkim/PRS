#!/usr/bin/env bash
# Build an importable export of the Medicine vault.
# Usage: tools/build_vault_export.sh [OUTDIR]   (run from the repo root)
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${1:-$REPO}"
DATE="$(date +%Y-%m-%d)"
NAME="Vault-Medicine-export-$DATE"
STAGE="$(mktemp -d)"
DEST="$STAGE/$NAME"
mkdir -p "$DEST/Claude/skills" "$DEST/Claude/checkers"
V="$REPO/Vault/Medicine"
cp -R "$V/Notes" "$DEST/Notes"
cp -R "$V/.obsidian" "$DEST/.obsidian"
find "$DEST" -name '.DS_Store' -delete
rm -f "$DEST/.obsidian/workspace.json" "$DEST/.obsidian/workspace-mobile.json"
cp -r "$REPO/tools/skills/vault-intake" "$REPO/tools/skills/vault-page" "$DEST/Claude/skills/"
cp "$REPO/Anki/_ClaudeProject/scripts/verify_page.py" "$REPO/Anki/_ClaudeProject/scripts/audit_sources.py" "$DEST/Claude/checkers/"
cp "$REPO/tools/export/IMPORT.md" "$DEST/IMPORT.md"
cp "$REPO/CHANGELOG.md" "$DEST/CHANGELOG.md"
python3 "$REPO/Anki/_ClaudeProject/scripts/verify_page.py" --all --quiet --vault "$DEST" | tail -1
python3 "$REPO/Anki/_ClaudeProject/scripts/audit_sources.py" --vault "$DEST" | tail -1
(cd "$STAGE" && zip -qr -X "$OUT/$NAME.zip" "$NAME")
rm -rf "$STAGE"
echo "$OUT/$NAME.zip"
