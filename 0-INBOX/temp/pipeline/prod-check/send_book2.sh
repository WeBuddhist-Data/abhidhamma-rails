#!/bin/bash
# Re-upload a translation's main text to prod and upload its new subtitle copy, then compare both. Only for uploads the user approved.
# usage: send_book.sh <main note without .md> <number of segments> <log folder>
set -o pipefail
export PYTHONUTF8=1; F=$1; NSEG=$2; W=$3; b=$(basename $F); P=4-SYSTEM/Skills/library-upload/scripts/library.py; [ -n "$PROD_LEDGERS" ] && P=0-INBOX/temp/pipeline/prod-check/library_own_ledger.py; C=0-INBOX/temp/pipeline/prod-check; R="translation replace --env prod --dev --full-replace --map --map-by-reference"
say(){ echo "$(date +%T) [$b] $*"; }
python -u -B $P $R $F.md > $W/dry-$b.txt 2>&1
if ! { grep -q "by-reference: $NSEG × 1:1;" $W/dry-$b.txt || { [ -n "$RESUME" ] && grep -q "resuming: the saved map is used" $W/dry-$b.txt && grep -q "($NSEG segments)" $W/dry-$b.txt; }; } || ! grep -q "1 note(s) planned (dry run: add --yes to send), 0 not possible, 0 blocked" $W/dry-$b.txt; then say "STOP: the plan is not the expected one"; cut -c1-300 $W/dry-$b.txt; exit 3; fi
say "plan as expected: $(grep -c . $W/dry-$b.txt) lines, $(grep -o '[0-9]* alignment(s) with other editions' $W/dry-$b.txt)"
python -u -B $P $R --yes --confirm prod $F.md > $W/send-$b${RESUME:+-resume}.txt 2>&1; r=$?; say "main text exit $r"; cut -c1-260 $W/send-$b${RESUME:+-resume}.txt
[ $r -ne 0 ] && { say "STOP: main text not finished"; exit 4; }
python -u -B $P translation push --env prod --yes --confirm prod $F-subtitle.md > $W/send-$b-subtitle.txt 2>&1; r=$?; say "subtitle copy exit $r"; cut -c1-260 $W/send-$b-subtitle.txt | grep -vE "^ *<|^$"
grep -q "^text_id:" $F-subtitle.md || { say "STOP: the subtitle copy was not sent (no text id)"; exit 5; }
if [ $r -ne 0 ]; then if grep -qE "504|502|503|timed out" $W/send-$b-subtitle.txt && grep -q "^text_id:" $F-subtitle.md; then python -u -X utf8 -B $C/finish_upload.py translation $F-subtitle.md --send | grep -vE "^ *<|^ *$" || exit 5; else say "STOP: not a timeout after the text was made"; exit 5; fi; fi
for n in $F.md $F-subtitle.md; do python -X utf8 -B $C/annotations.py prod translation $n; done; python -X utf8 -B $C/finish_upload.py translation $F-subtitle.md; say "finished"
