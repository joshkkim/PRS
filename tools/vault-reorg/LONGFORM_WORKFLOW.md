# Long-Form Workflow

Rules: `Vault/Medicine/Notes/90 System/Instructions/01 Structure and Naming.md` (Short and Long Forms) and `02 Page Standard.md` (Long Form).

Per page:
1. `python3 tools/vault-reorg/longform.py scaffold "<short page>"` → `Long Form/<Title> (<Type>, Long Form).md` with every short-form fact mapped into the long-form sections (status: draft)
2. Read the technique chapter (Op Tech is the backbone for procedures; Green's for hand; Grabb, Neligan, Janis, Flaps, Ellis, Dallas, Michigan): `texts.py chapter <book> <key> --body`
3. Write additions to `tools/vault-reorg/longform-additions/<Title>.md` as `## Section` blocks (append) or `## Section !replace`; footnote keys per `04 Sourcing.md` (definitions, Sources lines, and `source:` entries are generated; existing keys for the same chapter are reused)
4. `python3 tools/vault-reorg/longform.py merge "<long page>" "<additions>"`
5. `python3 tools/vault-reorg/longform.py link "<short page>"` (sets `long:` and the Related link)
6. Set `status: complete`; run `verify_page.py` on both pages

Progress: `80 Dashboards/Long Forms` (views: Long Forms, Needs Long Form) or `verify_page.py --all | grep "no long form yet"`.
