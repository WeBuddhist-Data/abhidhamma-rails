#!/bin/sh
# step 5: the check battery for the Marathi pi-2 (run from the repo root); outputs in mr/check-*.txt
PY=0-INBOX/temp/pipeline/pi-2-std-terms/mr/py; M=0-INBOX/temp/pipeline/pi-2-std-terms/mr; S=${TMPDIR:-/tmp}
PALI=AI_translation/pali/pi-2_split_chapters; CH=AI_translation/marathi/pi-2-marathi-plain-rails_split_chapters
$PY -I -X utf8 $M/fnstrip.py; $PY -I -X utf8 $M/fnstrip.py --nobr
$PY -I -X utf8 0-INBOX/temp/pipeline/merge_rails.py $PALI $CH $M/fm.yaml AI_translation/marathi/pi-2-marathi-plain.md > $M/check-merge_rails.txt 2>&1
mkdir -p $M/merge-fn; $PY -I -X utf8 0-INBOX/temp/pipeline/merge_rails.py $PALI $M/chk-fn $M/fm.yaml $M/merge-fn/book.md > $M/check-merge_rails-fn.txt 2>&1
$PY -I -X utf8 0-INBOX/temp/pipeline/check_chapter_ids.py $PALI $CH > $M/check-chapter-ids.txt 2>&1
$PY -I -X utf8 0-INBOX/temp/pipeline/check_chapter_ids.py $PALI $M/chk-fn > $M/check-chapter-ids-fn.txt 2>&1
(for f in $M/chk-fn/*.md; do b=$(basename $f); $PY -I -X utf8 0-INBOX/temp/pipeline/pi-6-mr/check_text_pe.py $PALI/$b $f; done) > $M/check-text-pe-chk-fn.txt 2>&1
rm -rf 0-INBOX/temp/pipeline/pi-6-mr/chk-pe
(for f in $M/chk-fn/*.md; do b=$(basename $f); echo "== $b"; $PY -I -X utf8 0-INBOX/temp/pipeline/pi-4-mr/check_marks.py $PALI/$b $f; done) > $M/check-marks-chk-fn.txt 2>&1
$PY -I -X utf8 0-INBOX/temp/pipeline/pi-4-mr/align_check.py $PALI $M/chk-fn --all > $M/check-align.txt 2>&1
$PY -I -X utf8 0-INBOX/temp/pipeline/pi-4-mr/align_check.py $PALI $M/chk-fn-nobr --all > $M/check-align-nobr.txt 2>&1
$PY -I -X utf8 0-INBOX/temp/pipeline/pi-4-mr/rails/align_hidden.py $PALI $M/chk-fn-nobr > $M/check-align-hidden.txt 2>&1
$PY -I -X utf8 0-INBOX/temp/pipeline/pi-4-mr/rails/adherence_loose.py AI_translation/pali/pi-2-keywords-by-reference-pali-plain.md 0-INBOX/temp/pipeline/pi-2-std-terms/pi-2-pali-marathi-termbase-std.md $M/chk-fn > $M/check-adherence.txt 2>&1
echo "merge:  $(tail -1 $M/check-merge_rails.txt)"; echo "merge-fn: $(tail -1 $M/check-merge_rails-fn.txt)"
echo "chapter ids: $(grep -c OK $M/check-chapter-ids.txt) OK on the chapters; fn copies OK $(grep -c OK $M/check-chapter-ids-fn.txt)"
echo "text_pe: $(grep -c OK $M/check-text-pe-chk-fn.txt) OK lines; marks: $(grep -c OK $M/check-marks-chk-fn.txt) OK"
echo "align: $(head -1 $M/check-align.txt)"; echo "align nobr: $(head -1 $M/check-align-nobr.txt)"; echo "align hidden: $(tail -1 $M/check-align-hidden.txt)"
echo "adherence: $(head -1 $M/check-adherence.txt)"
