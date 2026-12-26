#!/bin/bash
# builds the whole book and runs the checks
D=0-INBOX/temp/pipeline/pi-7-ru; O=${RU7_OUT:-AI_translation/russian/pi-7-russian-plain-rails_split_chapters/}; O=${O%/}; P=AI_translation/pali/pi-7_split_chapters
for i in 0 1 2 3; do python -X utf8 -B $D/build.py $i 4 & done; wait
(python -I -X utf8 -B 4-SYSTEM/Skills/translation-pipeline/scripts/check_translation.py $P $O --mark "…pe…=…" --mark "….=…" > $D/work/chk1.txt 2>&1; tail -4 $D/work/chk1.txt | cut -c1-400) &
(for f in $O/*.md; do python -I -X utf8 -B 0-INBOX/temp/pipeline/dashcheck.py $P/$(basename $f) $f; done > $D/work/chk2.txt 2>&1; sort $D/work/chk2.txt | cut -c1-120| uniq -c | sort -rn | head -4) &
python -I -X utf8 -B 0-INBOX/temp/pipeline/check_chapter_ids.py $P $O > $D/work/chk3.txt 2>&1; tail -2 $D/work/chk3.txt | cut -c1-300
wait
python -X utf8 -B $D/textcheck.py
