# Importing the Reorganized Vault

This package holds the reorganized `Medicine` vault: `Notes/`, `.obsidian/` settings and plugins, the Claude skills, and the page checkers. Nothing in your current vault is deleted by these steps; you keep a backup zip.

## Option A: Replace the Vault Folder (with or without Cowork)
1. On the Mac, **quit Obsidian**. On the phone, let Obsidian Sync finish, then close Obsidian there too.
2. **Back up** your current vault: zip the whole `Medicine` folder and keep it somewhere outside the vault.
3. Any notes you wrote **after this export was built** (check dates in Finder): copy them out to a holding folder.
4. In the vault folder, **move** the old `Notes/` and `.obsidian/` out (to the backup location), then copy in `Notes/` and `.obsidian/` from this package.
   - Keep your existing `.smart-env/` folder; it is not in this package (Smart Connections rebuilds it).
5. Put the notes from step 3 into `Notes/00 Inbox/`.
6. Reopen Obsidian on the Mac. Let Sync upload before opening it on the phone.
7. Ask Claude (Cowork or Claude Code) to run intake on `00 Inbox` (prompt in `Notes/90 System/Instructions/00 Vault Instructions.md`).

## Option B: Git Checkout (Claude Code)
The same content is on branch `claude/vault-reorg` of `joshkkim/PRS`. Quit Obsidian, merge the branch into `main` (or open a PR), `git pull` on the Mac, reopen Obsidian.

## After Import
1. **Linter plugin:** settings are included (`.obsidian/plugins/obsidian-linter/data.json`) but the plugin code is not; install *Linter* from Community plugins and it picks up the settings. Check YAML Timestamp: created key `created`, modified key `updated`, format `YYYY-MM-DD`.
2. **Templater:** template folder `Notes/90 System/Templates`, "Trigger Templater on new file creation" on (already set).
3. **Claude skills:** upload `Claude/skills/vault-intake/SKILL.md` and `Claude/skills/vault-page/SKILL.md` at claude.ai → Settings → Skills (works in Cowork and Claude Projects).
4. **Instructions for any Claude session** live inside the vault: `Notes/90 System/Instructions/00 Vault Instructions.md` (entry point) → modules 01–05.
5. **Checkers** (optional, needs Python 3), run from the vault folder:
   - `python3 Claude/checkers/verify_page.py --all --vault .` (page standard)
   - `python3 Claude/checkers/audit_sources.py --vault .` (every cited book contributes content)
6. **Review:** open `80 Dashboards/Worklist` and search `[verify]` for flagged items.
7. **Created dates (optional):** see `CHANGELOG.md`, Manual Steps 2.

## What Changed
See `CHANGELOG.md` in this package.
