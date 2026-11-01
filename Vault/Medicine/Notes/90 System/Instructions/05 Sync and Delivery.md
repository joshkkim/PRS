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
- Ask Claude for a zip of the changed `Notes/` folder; quit Obsidian, replace the folder, reopen

## One Writer at a Time
- Only one device runs git pull or replaces files; Obsidian Sync handles the rest
- Close Obsidian on the Mac before a large pull or folder replacement so Sync uploads one consistent state
