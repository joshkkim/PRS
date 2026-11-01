---
type: system
status: complete
created: 2026-11-01
updated: 2026-11-01
tags:
- system/instructions
---
# Sync and Delivery

The vault lives in the git repo `joshkkim/prs` at `Vault/Medicine/`. The Mac copy syncs to the phone with Obsidian Sync.

## Claude Code (cloud) sessions
- Work on a branch, commit, push; the user merges and pulls on the Mac
- Never push straight to `main` without the user asking
- Keep changes inside `Vault/Medicine/Notes/` and `.obsidian/` settings; never touch `.smart-env/` or `.trash/`

## Cowork or local Claude
- Edit the mounted vault folder directly; Obsidian Sync carries changes to the phone
- If the vault is also a git checkout, commit afterwards so the repo stays current

## No Claude tools available
- Ask Claude for an export zip (built by `tools/build_vault_export.sh`); quit Obsidian, replace `Notes/` and `.obsidian/` with the zip's, reopen
- Notes created on the phone or Mac after the export was built: put them in `00 Inbox/` and run intake

## Export Package
- `tools/build_vault_export.sh` writes `Vault-Medicine-export-YYYY-MM-DD.zip` with `Notes/`, `.obsidian/` (minus workspace and cache files), `IMPORT.md`, and the two Claude skills
- Works with or without Cowork: unzip over the vault folder, or point Cowork at the unzipped folder

## One Writer at a Time
- Only one device runs git pull or replaces files; Obsidian Sync handles the rest
- Close Obsidian on the Mac before a large pull or folder replacement so Sync uploads one consistent state
