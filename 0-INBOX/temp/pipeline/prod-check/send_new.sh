#!/bin/bash
# Upload a translation that is not on prod yet, then its subtitle copy, then compare both. Only for uploads the user approved.
# usage: send_new.sh <main note without .md> <log folder>
export PYTHONUTF8=1; F=$1; W=$2; b=$(basename $F); C=0-INBOX/temp/pipeline/prod-check; P=4-SYSTEM/Skills/library-upload/scripts/library.py
say(){ echo "$(date +%T) [$b] $*"; }
for n in $F $F-subtitle; do l=$W/send-$(basename $n).txt
  if grep -q "^text_id:" $n.md; then   # with RESUME=1: finish what a stopped run began
    [ -n "$RESUME" ] || { say "STOP: $(basename $n) already has a text id"; exit 3; }
    python -u -X utf8 -B $C/finish_upload.py translation $n.md --send 2>&1 | grep --line-buffered -vE "^ *<|^ *$"; [ ${PIPESTATUS[0]} -eq 0 ] || { say "STOP: $(basename $n) not finished"; exit 5; }; continue; fi
  python -u -B $P translation push --env prod --yes --confirm prod $n.md > $l 2>&1; r=$?; say "$(basename $n) exit $r"; cut -c1-260 $l | grep -vE "^ *<|^ *$"
  grep -q "^text_id:" $n.md || { say "STOP: $(basename $n) was not sent (no text id)"; exit 5; }
  if [ $r -ne 0 ]; then
    if grep -qE "504|502|503|timed out" $l && grep -q "^text_id:" $n.md; then python -u -X utf8 -B $C/finish_upload.py translation $n.md --send 2>&1 | grep --line-buffered -vE "^ *<|^ *$"; [ ${PIPESTATUS[0]} -eq 0 ] || { say "STOP: $(basename $n) not finished"; exit 5; }
    else say "STOP: not a timeout after the text was made"; exit 5; fi
  fi
done
for n in $F $F-subtitle; do python -X utf8 -B $C/annotations.py prod translation $n.md; python -X utf8 -B $C/finish_upload.py translation $n.md; done
python -X utf8 -B $C/toc_same.py $F.md; say "finished"
