#!/bin/bash
# User 2026-12-27 «well upload to prod»: re-upload Thai pi-6 and its subtitle copy. Waits for any other upload to end; one after the other; stops at the first problem.
export PYTHONUTF8=1 PROD_LEDGERS=4-SYSTEM/ledgers; W=0-INBOX/temp/pipeline/th-6-cuts; C=0-INBOX/temp/pipeline/prod-check; P=$C/library_own_ledger.py; T=1-SOURCES/Translations/Thai; say(){ echo "$(date +%T) $*"; }
other(){ powershell -NoProfile -Command "@(Get-CimInstance Win32_Process -Filter \"Name like 'python%'\" | Where-Object { \$_.CommandLine -match 'library(_own_ledger)?\.py|finish_upload|id_remap' }).Count" | tr -d '\r'; }
free=0; for k in $(seq 180); do n=$(other); [ "$n" = 0 ] && free=$((free+1)) || free=0; [ $free -ge 3 ] && break; sleep 30; done; [ $free -ge 3 ] || { say "STOP: another upload is still running"; exit 2; }
say "no other upload running"; sha1sum -c $W/files.sha || { say "STOP: the Thai files changed"; exit 7; }
one(){ b=$1; n=$2; f=$T/$b.md
grep -q "plan   $b\$" $W/dry-$b.txt && grep -q "($n segments)" $W/dry-$b.txt && ! grep -q "× delete" $W/dry-$b.txt && grep -q "1 note(s) planned (dry run: add --yes to send), 0 not possible, 0 blocked" $W/dry-$b.txt || { say "STOP: the plan of $b is not the expected one"; exit 3; }
python -u -B $P translation replace --env prod --dev --full-replace --map --yes --confirm prod $f > $W/send-$b.txt 2>&1; r=$?; say "$b replace exit $r"; cut -c1-260 $W/send-$b.txt; [ $r -eq 0 ] || { say "STOP: $b not finished"; exit 4; }
python -u -B $P translation push --env prod --only alignment --yes --confirm prod $f > $W/links-$b.txt 2>&1; r=$?; say "$b links exit $r"; cut -c1-260 $W/links-$b.txt; [ $r -eq 0 ] || { say "STOP: links of $b not finished"; exit 6; }; }
one th-6-thai_tipitaka 2077; one th-6-thai_tipitaka-subtitle 15877
for b in th-6-thai_tipitaka th-6-thai_tipitaka-subtitle; do python -X utf8 -B $C/annotations.py prod translation $T/$b.md; python -X utf8 -B $C/toc_same.py $T/$b.md; python -X utf8 -B $C/finish_upload.py translation $T/$b.md; python -X utf8 -B $C/sub_state.py $T/$b.md; done; say finished
