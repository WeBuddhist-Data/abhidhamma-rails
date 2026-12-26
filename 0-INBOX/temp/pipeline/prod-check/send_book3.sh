#!/bin/bash
# Re-upload a main text whose block breaks changed, set its links to the root from the note, upload its new subtitle copy, compare. Only for approved uploads.
# usage: PROD_LEDGERS=<copy> send_book3.sh <main note without .md> <number of segments> <log folder>
set -o pipefail
export PYTHONUTF8=1; F=$1; NSEG=$2; W=$3; b=$(basename $F); C=0-INBOX/temp/pipeline/prod-check; P=$C/library_own_ledger.py; R="translation replace --env prod --dev --full-replace --map"; [ -n "$PROD_LEDGERS" ] || exit 2
say(){ echo "$(date +%T) [$b] $*"; }
grep -q "plan   $b" $W/dry-$b.txt && grep -q "($NSEG segments)" $W/dry-$b.txt && ! grep -q "× delete" $W/dry-$b.txt && grep -q "1 note(s) planned (dry run: add --yes to send), 0 not possible, 0 blocked" $W/dry-$b.txt || { say "STOP: the plan is not the expected one"; exit 3; }
python -u -B $P $R --yes --confirm prod $F.md > $W/send-$b.txt 2>&1; r=$?; say "main text exit $r"; cut -c1-260 $W/send-$b.txt
[ $r -ne 0 ] && { say "STOP: main text not finished"; exit 4; }
python -u -B $P translation push --env prod --only alignment --yes --confirm prod $F.md > $W/links-$b.txt 2>&1; r=$?; say "links exit $r"; cut -c1-260 $W/links-$b.txt; [ $r -ne 0 ] && { say "STOP: links not finished"; exit 6; }
python -u -B $P translation push --env prod --yes --confirm prod $F-subtitle.md > $W/send-$b-subtitle.txt 2>&1; r=$?; say "subtitle copy exit $r"; cut -c1-260 $W/send-$b-subtitle.txt | grep -vE "^ *<|^$"
grep -q "^text_id:" $F-subtitle.md || { say "STOP: the subtitle copy was not sent (no text id)"; exit 5; }
if [ $r -ne 0 ]; then if grep -qE "504|502|503|timed out" $W/send-$b-subtitle.txt; then python -u -X utf8 -B $C/finish_upload.py translation $F-subtitle.md --send | grep -vE "^ *<|^ *$" || exit 5; else say "STOP: not a timeout after the text was made"; exit 5; fi; fi
for n in $F.md $F-subtitle.md; do python -X utf8 -B $C/annotations.py prod translation $n; done; python -X utf8 -B $C/finish_upload.py translation $F-subtitle.md; say "finished"
