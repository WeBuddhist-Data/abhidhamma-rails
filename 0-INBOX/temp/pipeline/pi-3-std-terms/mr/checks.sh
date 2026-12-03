#!/bin/sh
# step 5: the check battery for the Marathi pi-3 (run from the repo root); outputs in mr/check-*.txt. Adapted from
# ../hi/checks.sh and ../../pi-2-std-terms/mr/checks.sh.
# iCloud: an evicted ("dataless") file can read back empty: read the inputs once first (that fetches them), then wait
# (bounded) until none of them is dataless
D=0-INBOX/temp/pipeline/pi-3-std-terms
PALI=AI_translation/pali/pi-3_split_chapters; CH=AI_translation/marathi/pi-3-marathi-plain-rails_split_chapters
IN="$D/pi-3-pali-marathi-termbase-std.md $D/pi-3-pali-hindi-termbase-std.md $D/footnotes-hi.tsv $D/footnotes-mr.tsv $D/brackets.tsv $D/term-list.md $D/APPROVED.md $D/APPROVED-current.sha256 $D/backup-plain-SHA256SUMS $D/backup-mr-plain/*.md $D/backup-mr-text/SHA256SUMS $D/backup-mr-text/*.md $D/backup-mr-text/pi-3-marathi-plain-rails_split_chapters/*.md $PALI/* $CH/*.md AI_translation/pali/pi-3-keywords-by-reference-pali-plain.md AI_translation/marathi/pi-3-pali-marathi-termbase-plain.md AI_translation/pali/pi-1_split_chapters/1-matika.md AI_translation/marathi/pi-1-marathi-plain-rails_split_chapters/*.md"
for f in $IN; do cat "$f" > /dev/null; done
n=0; while ls -lO $IN | grep -q dataless && [ $n -lt 100 ]; do sleep 3; n=$((n+1)); for f in $(ls -lO $IN | grep dataless | awk '{print $NF}'); do cat "$f" > /dev/null; done; done
PY=$D/mr/py; M=$D/mr; S=${TMPDIR:-/tmp}
$PY $M/fnstrip.py; $PY $M/fnstrip.py --nobr
$PY 0-INBOX/temp/pipeline/merge_rails.py $PALI $CH $M/fm.yaml AI_translation/marathi/pi-3-marathi-plain.md > $M/check-merge_rails.txt 2>&1
mkdir -p $M/merge-fn; $PY 0-INBOX/temp/pipeline/merge_rails.py $PALI $M/chk-fn $M/fm.yaml $M/merge-fn/book.md > $M/check-merge_rails-fn.txt 2>&1
(for f in $CH/*.md; do b=$(basename $f); $PY $M/verify_fn.py $PALI/$b $f; done) > $M/check-verify_fn.txt 2>&1
(cd $PALI; cat preamble.md $(ls [0-9]*.md | sort -n)) > $S/pi3-pali-all.md
awk 'BEGIN{n=0} /^---$/{n++; next} n>=2' AI_translation/marathi/pi-3-marathi-plain.md > $S/pi3-mr-body.md
$PY $M/verify_fn.py $S/pi3-pali-all.md $S/pi3-mr-body.md > $M/check-verify_fn-book.txt 2>&1
$PY 0-INBOX/temp/pipeline/check_chapter_ids.py $PALI $CH > $M/check-chapter-ids.txt 2>&1
$PY 0-INBOX/temp/pipeline/check_chapter_ids.py $PALI $M/chk-fn > $M/check-chapter-ids-fn.txt 2>&1
(for f in $M/chk-fn/*.md; do b=$(basename $f); echo "== $b"; $PY 0-INBOX/temp/pipeline/pi-6-mr/check_text_pe.py $PALI/$b $f; done) > $M/check-text-pe-chk-fn.txt 2>&1
rm -rf 0-INBOX/temp/pipeline/pi-6-mr/chk-pe
(for f in $M/chk-fn/*.md; do b=$(basename $f); echo "== $b"; $PY 0-INBOX/temp/pipeline/pi-4-mr/check_marks.py $PALI/$b $f; done) > $M/check-marks-chk-fn.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/align_check.py $PALI $M/chk-fn --all > $M/check-align.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/align_check.py $PALI $M/chk-fn-nobr --all > $M/check-align-nobr.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/rails/align_hidden.py $PALI $M/chk-fn-nobr > $M/check-align-hidden.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/rails/adherence_loose.py AI_translation/pali/pi-3-keywords-by-reference-pali-plain.md $D/pi-3-pali-marathi-termbase-std.md $M/chk-fn > $M/check-adherence.txt 2>&1
$PY $M/titles_check.py > $M/check-titles.txt 2>&1
$PY $M/scans.py > $M/check-scans.txt 2>&1
echo "merge:  $(tail -1 $M/check-merge_rails.txt | sed 's#.*/##')"; echo "merge-fn: $(tail -1 $M/check-merge_rails-fn.txt | sed 's#.*/##')"
echo "verify chapters OK: $(grep -c ' OK' $M/check-verify_fn.txt)/16; book: $(head -1 $M/check-verify_fn-book.txt | sed 's#.*/##') $(sed -n 2p $M/check-verify_fn-book.txt)"
echo "chapter ids: $(grep -vc 'OK\|trailing' $M/check-chapter-ids.txt) other than OK/trailing; fn copies OK $(grep -c OK $M/check-chapter-ids-fn.txt)/16"
echo "text_pe: $(grep -c 'OK' $M/check-text-pe-chk-fn.txt) OK of 16 ($(grep -vc '^==\|OK' $M/check-text-pe-chk-fn.txt) other lines); marks: $(grep -c '^OK' $M/check-marks-chk-fn.txt)/16 OK"
echo "align: $(head -1 $M/check-align.txt)"; echo "align nobr: $(head -1 $M/check-align-nobr.txt)"; echo "align hidden: $(tail -1 $M/check-align-hidden.txt)"
echo "adherence: $(head -1 $M/check-adherence.txt)"
echo "titles: $(tail -1 $M/check-titles.txt)"; echo "scans: $(grep -c '^OK' $M/check-scans.txt) OK, $(grep -c '^BAD' $M/check-scans.txt) BAD; $(tail -1 $M/check-scans.txt)"
# the approved files, the std termbase in place, the backups
(cd $D && shasum -a 256 -c APPROVED-current.sha256 ) > $M/check-approved.txt 2>&1; echo "approved: $(grep -c ': OK$' $M/check-approved.txt)/6 OK"
echo "termbase in place: $(cmp -s $D/pi-3-pali-marathi-termbase-std.md AI_translation/marathi/pi-3-pali-marathi-termbase-plain.md && echo identical to the approved std termbase || echo DIFFERS)"
(cd $D/backup-mr-text && shasum -a 256 -c SHA256SUMS) > $M/check-backup.txt 2>&1; echo "backup-mr-text: $(grep -c ': OK$' $M/check-backup.txt)/17 OK"
(cd $D && shasum -a 256 -c backup-plain-SHA256SUMS 2>&1 | grep backup-mr-plain) > $M/check-backup-plain.txt; echo "backup-mr-plain: $(cat $M/check-backup-plain.txt)"
mkdir -p $D/fn-out/mr; $PY $M/fn_convert.py AI_translation/marathi/pi-3-marathi-plain.md $D/fn-out/mr 76 > $M/check-fn_convert.txt 2>&1; echo "fn_convert: $(tail -1 $M/check-fn_convert.txt)"
