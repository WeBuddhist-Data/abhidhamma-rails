#!/bin/sh
# step 5: the check battery for the Hindi pi-2 (run from the repo root); outputs in hi/check-*.txt
PY=0-INBOX/temp/pipeline/pi-2-std-terms/hi/py; H=0-INBOX/temp/pipeline/pi-2-std-terms/hi; S=${TMPDIR:-/tmp}
$PY $H/fnstrip.py; $PY $H/fnstrip.py --nobr
$PY 0-INBOX/temp/pipeline/merge_rails.py AI_translation/pali/pi-2_split_chapters AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters $H/fm.yaml AI_translation/hindi/pi-2-hindi-plain.md > $H/check-merge_rails.txt 2>&1
mkdir -p $H/merge-fn; $PY 0-INBOX/temp/pipeline/merge_rails.py AI_translation/pali/pi-2_split_chapters $H/chk-fn $H/fm.yaml $H/merge-fn/book.md > $H/check-merge_rails-fn.txt 2>&1
(for f in AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters/*.md; do b=$(basename $f); $PY $H/verify_hi_fn.py AI_translation/pali/pi-2_split_chapters/$b $f; done) > $H/check-verify_hi_fn.txt 2>&1
(cd AI_translation/pali/pi-2_split_chapters; cat preamble.md $(ls [0-9]*.md | sort -n)) > $S/pi2-pali-all.md
awk 'BEGIN{n=0} /^---$/{n++; next} n>=2' AI_translation/hindi/pi-2-hindi-plain.md > $S/pi2-hi-body.md
$PY $H/verify_hi_fn.py $S/pi2-pali-all.md $S/pi2-hi-body.md > $H/check-verify_hi_fn-book.txt 2>&1
$PY 0-INBOX/temp/pipeline/check_chapter_ids.py AI_translation/pali/pi-2_split_chapters AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters > $H/check-chapter-ids.txt 2>&1
$PY 0-INBOX/temp/pipeline/check_chapter_ids.py AI_translation/pali/pi-2_split_chapters $H/chk-fn > $H/check-chapter-ids-fn.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/align_check.py AI_translation/pali/pi-2_split_chapters $H/chk-fn --all > $H/check-align.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/align_check.py AI_translation/pali/pi-2_split_chapters $H/chk-fn-nobr --all > $H/check-align-nobr.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/rails/align_hidden.py AI_translation/pali/pi-2_split_chapters $H/chk-fn-nobr > $H/check-align-hidden.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/rails/adherence_loose.py AI_translation/pali/pi-2-keywords-by-reference-pali-plain.md 0-INBOX/temp/pipeline/pi-2-std-terms/pi-2-pali-hindi-termbase-std.md $H/chk-fn > $H/check-adherence.txt 2>&1
$PY $H/agrscan.py out > $H/check-agrscan.txt 2>&1
$PY $H/leftover.py --dir=out --n=2 > $H/check-leftover.txt 2>&1
echo "merge:  $(tail -1 $H/check-merge_rails.txt | sed 's#.*/##')"; echo "merge-fn: $(tail -1 $H/check-merge_rails-fn.txt | sed 's#.*/##')"
echo "verify chapters OK: $(grep -c ' OK' $H/check-verify_hi_fn.txt)/19; book: $(head -1 $H/check-verify_hi_fn-book.txt | sed 's#.*/##') $(sed -n 2p $H/check-verify_hi_fn-book.txt)"
echo "chapter ids: $(grep -vc 'OK\|trailing' $H/check-chapter-ids.txt) other than OK/trailing; fn copies OK $(grep -c OK $H/check-chapter-ids-fn.txt)/19"
echo "align: $(head -1 $H/check-align.txt)"; echo "align nobr: $(head -1 $H/check-align-nobr.txt)"; echo "align hidden: $(tail -1 $H/check-align-hidden.txt)"
echo "adherence: $(head -1 $H/check-adherence.txt)"; echo "agrscan: $(head -1 $H/check-agrscan.txt)"
