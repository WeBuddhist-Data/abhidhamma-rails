#!/bin/bash
# Go on after a run that was cut off during the subtitle copy: finish the copy, compare both texts, send the Studio map. PROD_LEDGERS must be set as in the first run.
# usage: resume_sub.sh <main note without .md> <log folder>
set -o pipefail; export PYTHONUTF8=1; F=$1; W=$2; b=$(basename $F); C=0-INBOX/temp/pipeline/prod-check
python -u -X utf8 -B $C/finish_upload.py translation $F-subtitle.md --send 2>&1 | grep --line-buffered -vE "^ *<|^ *$" || { echo "$(date +%T) STOP: subtitle copy not finished"; exit 5; }
for n in $F.md $F-subtitle.md; do python -X utf8 -B $C/annotations.py prod translation $n; done
python -X utf8 -B $C/toc_same.py $F.md; python -X utf8 -B $C/finish_upload.py translation $F-subtitle.md
bash $C/send_map.sh $b $W; echo "end $(date +%T)"
