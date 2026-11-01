---
Title: Procedure Page Prompt
Purpose: Short invocations for vault sessions (updated 2026-11-01)
Date Created: 2026-07-26
Date Modified: 2026-11-01
tags:
  - ClaudeProject
  - Instructions
---

# Procedure Page Prompt

## New or Updated Page
```
Read Vault/Medicine/Notes/90 System/Instructions/00 Vault Instructions.md,
02 Page Standard.md, and 04 Sourcing.md, and follow them.
Create or update the page for: <topic or de-identified case text>
```

## Note Intake
```
Read Vault/Medicine/Notes/90 System/Instructions/00 Vault Instructions.md and
03 Note Intake.md, and follow them. Integrate these notes:
<paste notes>
```

In Cowork, the path starts `$HOME/mnt/Vault/Medicine/Notes/…`.

## Optional Overrides
- `Cards: skip` / `Cards: draft for new facts`
- `Attending: Dr. <name>` when the notes don't make it clear
- `Create a new page even though <X> exists`
