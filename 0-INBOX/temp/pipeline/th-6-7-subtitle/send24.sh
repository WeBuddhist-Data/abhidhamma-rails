#!/bin/bash
# User 2026-12-26 «Yes, to prod»: re-upload Thai pi-4 and pi-2 and their subtitle copies to prod. One after the other; stops at the first problem.
export PYTHONUTF8=1 PROD_LEDGERS=4-SYSTEM/ledgers; W=0-INBOX/temp/pipeline/th-6-7-subtitle; C=0-INBOX/temp/pipeline/prod-check; P=$C/library_own_ledger.py; T=1-SOURCES/Translations/Thai; say(){ echo "$(date +%T) $*"; }
one(){ b=$1; n=$2; f=$T/$b.md
grep -q "plan   $b\$" $W/dry-$b.txt && grep -q "($n segments)" $W/dry-$b.txt && ! grep -q "× delete" $W/dry-$b.txt && grep -q "1 note(s) planned (dry run: add --yes to send), 0 not possible, 0 blocked" $W/dry-$b.txt || { say "STOP: the plan of $b is not the expected one"; exit 3; }
python -u -B $P translation replace --env prod --dev --full-replace --map --yes --confirm prod $f > $W/send-$b.txt 2>&1; r=$?; say "$b replace exit $r"; cut -c1-260 $W/send-$b.txt; [ $r -eq 0 ] || { say "STOP: $b not finished"; exit 4; }
python -u -B $P translation push --env prod --only alignment --yes --confirm prod $f > $W/links-$b.txt 2>&1; r=$?; say "$b links exit $r"; cut -c1-260 $W/links-$b.txt; [ $r -eq 0 ] || { say "STOP: links of $b not finished"; exit 6; }; }
one th-4-thai_tipitaka 225; one th-4-thai_tipitaka-subtitle 1242; one th-2-thai_tipitaka 1103; one th-2-thai_tipitaka-subtitle 6938
for b in th-4-thai_tipitaka th-4-thai_tipitaka-subtitle th-2-thai_tipitaka th-2-thai_tipitaka-subtitle; do python -X utf8 -B $C/annotations.py prod translation $T/$b.md; python -X utf8 -B $C/toc_same.py $T/$b.md; python -X utf8 -B $C/finish_upload.py translation $T/$b.md; done; say finished
