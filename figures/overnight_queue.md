# Overnight figure-rerun queue (set up 2026-10-13 by Kim)

Scheduled sessions: 2026-10-13 22:30 CT and 2026-10-14 03:00 CT. Each session runs ONE chapter at a time as a full `/anki-update figures <ch>` (full scope, no `core`), builds it, then starts the next, until usage runs out.

Rules for every run:
- Work top to bottom. Take the first line whose state is QUEUED, or a STARTED line whose chapter is not COMPLETE in FIGURE_MANIFEST.md (an interrupted chapter — resume it from its plan file).
- Before starting a chapter, change its line to `STARTED <UTC time>`; after a successful build, to `DONE <UTC time> — <manifest status>`; if it cannot be finished, `BLOCKED <UTC time> — <reason>` and move on.
- SKIP lines are never touched (being finished in Kim's own sessions).
- Collection copy at Documents/Anki/joshkikm was refreshed by Kim 2026-10-13 ~20:45 CT and is to be treated as current; do not ask.

## Skip (handled by Kim)
- 3 SKIP (done 2026-10-13)
- 10 SKIP (done 2026-10-13 by Kim)
- 80 SKIP (in progress elsewhere)
- 113 SKIP (in progress elsewhere)
- 35 SKIP (in progress elsewhere)

## Queue
- 87 STARTED 2026-10-14T03:32Z
- 86 QUEUED
- 92 QUEUED
- 2 QUEUED
- 72 QUEUED
- 11 QUEUED
- 19 QUEUED
- 62 QUEUED
- 75 QUEUED
- 88 QUEUED
- 78 QUEUED
- 22 QUEUED
- 110 QUEUED
- 26 QUEUED
- 21 QUEUED
- 105 QUEUED
- 5 QUEUED
- 108 QUEUED
- 7 QUEUED
- 1 QUEUED
- 71 QUEUED
- 63 QUEUED
- 67 QUEUED
- 66 QUEUED
- 68 QUEUED
- 8 QUEUED
- 70 QUEUED
- 6 QUEUED
