#!/bin/bash
# remediate_chapter.sh chNNN "<tag fragment>" <status key>   — build, dry-run, apply if clean, verify, record
set -e
cd "$(dirname "$0")/../.."
CH=$1; TAG=$2; KEY=$3; S=_ClaudeProject/scripts/anki_tools.py; A=_ClaudeProject/audit
python3 _ClaudeProject/scripts/build_remediation.py "$CH" "$TAG" | tee $A/${CH}_build.txt
if grep -q "⚠" $A/${CH}_build.txt; then echo "BUILD WARNINGS — not applying"; exit 2; fi
python3 $S import --tsv $A/${CH}_remediation.tsv | tee $A/${CH}_dryrun.txt
if grep -q "new notes : [1-9]\|duplicate" $A/${CH}_dryrun.txt; then echo "DRY RUN NOT CLEAN — not applying"; exit 3; fi
python3 $S import --tsv $A/${CH}_remediation.tsv --apply
if [ -s $A/${CH}_suspend.txt ]; then python3 $S suspend --guids $A/${CH}_suspend.txt --tag "!!PSU::Proposed.Delete" --apply; fi
python3 _ClaudeProject/scripts/status_remediation.py "$KEY" "$CH"
echo "DONE $CH"
