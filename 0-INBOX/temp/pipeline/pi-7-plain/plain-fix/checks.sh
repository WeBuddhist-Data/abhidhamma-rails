#!/bin/zsh
# pi-7 copy (2026-12-08; PI7_PA, the pi-7 Pāli split; default the git HEAD copy in the scratch pi7dev/pa) of the pi-6 checks.sh. Was: pi-6 copy (2026-12-07) of ../../pi-5-plain/plain-fix-mr/checks.sh (from pi-4): Phase A checks on a draft (default out-pi1-fn);
# chkcopy.py from ../plain-fix; check_chapter_ids, align_check --all, align_hidden as pi-4 (read only, unchanged).
# No itemcheck / barecheck / align_check_strict: no subtitle work for pi-6 (the user, 2026-12-07).
F=${0:A:h}; R=${F:h:h:h:h:h}; D=${1:-out-pi1-fn}; C=${2:-chk-pi1}
py(){ /opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8 "$@"; }
PA=${PI7_PA:-$R/AI_translation/pali/pi-7_split_chapters}; PL=$R/0-INBOX/temp/pipeline
py $F:h/plain-fix/chkcopy.py $F/$D $F/$C > $F/check-chkcopy.txt
py $PL/check_chapter_ids.py $PA $F/$D > $F/check-chapter-ids.txt 2>&1
py $PL/pi-4-mr/align_check.py $PA $F/$C --all > $F/check-align.txt 2>&1
py $PL/pi-4-mr/rails/align_hidden.py $PA $F/$C > $F/check-align-hidden.txt 2>&1
echo "chkcopy: $(cat $F/check-chkcopy.txt)"
echo "chapter ids: $(grep -c OK $F/check-chapter-ids.txt) OK, other: $(grep -vc 'OK\|trailing' $F/check-chapter-ids.txt)"
echo "align: $(head -1 $F/check-align.txt)"; echo "align hidden: $(tail -1 $F/check-align-hidden.txt)"
