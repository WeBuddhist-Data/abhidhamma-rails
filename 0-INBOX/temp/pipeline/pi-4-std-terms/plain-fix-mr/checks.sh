#!/bin/zsh
# copied from ../plain-fix/checks.sh (Hindi), Marathi folder; chkcopy.py from ../plain-fix
# Phase A checks on a draft (default out-pi1-final), run from anywhere; outputs in plain-fix-mr/check-*.txt
F=${0:A:h}; R=${F:h:h:h:h:h}; D=${1:-out-pi1-final}; L=${2:-mr}
py(){ /opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8 "$@"; }
PA=$R/AI_translation/pali/pi-4_split_chapters; PL=$R/0-INBOX/temp/pipeline
py $F:h/plain-fix/chkcopy.py $F/$D $F/chk-final > $F/check-chkcopy.txt
py $PL/check_chapter_ids.py $PA $F/$D > $F/check-chapter-ids.txt 2>&1
py $PL/pi-4-mr/align_check.py $PA $F/chk-final --all > $F/check-align.txt 2>&1
py $PL/pi-4-mr/rails/align_hidden.py $PA $F/chk-final > $F/check-align-hidden.txt 2>&1
echo "chkcopy: $(cat $F/check-chkcopy.txt)"
echo "chapter ids: $(grep -c OK $F/check-chapter-ids.txt) OK, other: $(grep -vc 'OK\|trailing' $F/check-chapter-ids.txt)"
echo "align: $(head -1 $F/check-align.txt)"; echo "align hidden: $(tail -1 $F/check-align-hidden.txt)"
