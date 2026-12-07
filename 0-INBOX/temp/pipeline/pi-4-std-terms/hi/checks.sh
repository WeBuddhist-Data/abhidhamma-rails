#!/bin/sh
# step 5: the check battery for the Hindi pi-4 (Puggalapaññatti; copied from ../../pi-3-std-terms/hi/checks.sh 2026-12-03, paths and counts
# changed; scans.py, titles_check.py and the 1-SOURCES / 4-SYSTEM status added) (run from the repo root); outputs in hi/check-*.txt
# iCloud: an evicted ("dataless") file can read back empty (sha256 e3b0c442…): read the inputs once first (that fetches
# them), then wait (bounded) until none of them is dataless
D=0-INBOX/temp/pipeline/pi-4-std-terms
IN="$D/pi-4-pali-hindi-termbase-std.md $D/pi-4-pali-marathi-termbase-std.md $D/footnotes-hi.tsv $D/footnotes-mr.tsv $D/brackets.tsv $D/term-list.md $D/backup-plain-SHA256SUMS $D/backup-hi-plain/*.md $D/backup-hi-text/SHA256SUMS $D/backup-hi-text/*.md $D/backup-hi-text/pi-4-hindi-plain-rails_split_chapters/*.md AI_translation/pali/pi-4_split_chapters/* AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/*.md AI_translation/pali/pi-4-keywords-by-reference-pali-plain.md"
for f in $IN; do cat "$f" > /dev/null; done
n=0; while ls -lO $IN | grep -q dataless && [ $n -lt 100 ]; do sleep 3; n=$((n+1)); for f in $(ls -lO $IN | grep dataless | awk '{print $NF}'); do cat "$f" > /dev/null; done; done
PY=0-INBOX/temp/pipeline/pi-4-std-terms/hi/py; H=0-INBOX/temp/pipeline/pi-4-std-terms/hi; S=${TMPDIR:-/tmp}
$PY $H/fnstrip.py; $PY $H/fnstrip.py --nobr
$PY 0-INBOX/temp/pipeline/merge_rails.py AI_translation/pali/pi-4_split_chapters AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters $H/fm.yaml AI_translation/hindi/pi-4-hindi-plain.md > $H/check-merge_rails.txt 2>&1
mkdir -p $H/merge-fn; $PY 0-INBOX/temp/pipeline/merge_rails.py AI_translation/pali/pi-4_split_chapters $H/chk-fn $H/fm.yaml $H/merge-fn/book.md > $H/check-merge_rails-fn.txt 2>&1
(for f in AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/*.md; do b=$(basename $f); $PY $H/verify_hi_fn.py AI_translation/pali/pi-4_split_chapters/$b $f; done) > $H/check-verify_hi_fn.txt 2>&1
(cd AI_translation/pali/pi-4_split_chapters; cat preamble.md $(ls [0-9]*.md | sort -n)) > $S/pi4-pali-all.md
awk 'BEGIN{n=0} /^---$/{n++; next} n>=2' AI_translation/hindi/pi-4-hindi-plain.md > $S/pi4-hi-body.md
$PY $H/verify_hi_fn.py $S/pi4-pali-all.md $S/pi4-hi-body.md > $H/check-verify_hi_fn-book.txt 2>&1
$PY 0-INBOX/temp/pipeline/check_chapter_ids.py AI_translation/pali/pi-4_split_chapters AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters > $H/check-chapter-ids.txt 2>&1
$PY 0-INBOX/temp/pipeline/check_chapter_ids.py AI_translation/pali/pi-4_split_chapters $H/chk-fn > $H/check-chapter-ids-fn.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/align_check.py AI_translation/pali/pi-4_split_chapters $H/chk-fn --all > $H/check-align.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/align_check.py AI_translation/pali/pi-4_split_chapters $H/chk-fn-nobr --all > $H/check-align-nobr.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/rails/align_hidden.py AI_translation/pali/pi-4_split_chapters $H/chk-fn-nobr > $H/check-align-hidden.txt 2>&1
$PY 0-INBOX/temp/pipeline/pi-4-mr/rails/adherence_loose.py AI_translation/pali/pi-4-keywords-by-reference-pali-plain.md 0-INBOX/temp/pipeline/pi-4-std-terms/pi-4-pali-hindi-termbase-std.md $H/chk-fn > $H/check-adherence.txt 2>&1
$PY $H/agrscan.py out > $H/check-agrscan.txt 2>&1
$PY $H/leftover.py --dir=out --n=2 > $H/check-leftover.txt 2>&1
echo "merge:  $(tail -1 $H/check-merge_rails.txt | sed 's#.*/##')"; echo "merge-fn: $(tail -1 $H/check-merge_rails-fn.txt | sed 's#.*/##')"
echo "verify chapters OK: $(grep -c ' OK' $H/check-verify_hi_fn.txt)/12; book: $(head -1 $H/check-verify_hi_fn-book.txt | sed 's#.*/##') $(sed -n 2p $H/check-verify_hi_fn-book.txt)"
echo "chapter ids: $(grep -vc 'OK\|trailing' $H/check-chapter-ids.txt) other than OK/trailing; fn copies OK $(grep -c OK $H/check-chapter-ids-fn.txt)/12"
echo "align: $(head -1 $H/check-align.txt)"; echo "align nobr: $(head -1 $H/check-align-nobr.txt)"; echo "align hidden: $(tail -1 $H/check-align-hidden.txt)"
echo "adherence: $(head -1 $H/check-adherence.txt)"; echo "agrscan: $(head -1 $H/check-agrscan.txt)"
$PY $H/dhscan2.py > $H/check-dhscan2.txt 2>&1; echo "dhscan2: $(head -1 $H/check-dhscan2.txt)"
# the approved files and the backups
(cd 0-INBOX/temp/pipeline/pi-4-std-terms && shasum -a 256 -c APPROVED-current.sha256 ) > $H/check-approved.txt 2>&1; echo "approved: $(grep -c ': OK$' $H/check-approved.txt)/6 OK"
(cd 0-INBOX/temp/pipeline/pi-4-std-terms/backup-hi-text && shasum -a 256 -c SHA256SUMS) > $H/check-backup.txt 2>&1; echo "backup-hi-text: $(grep -c ': OK$' $H/check-backup.txt)/13 OK"
(cd 0-INBOX/temp/pipeline/pi-4-std-terms && shasum -a 256 -c backup-plain-SHA256SUMS 2>&1 | grep backup-hi-plain) > $H/check-backup-plain.txt; echo "backup-hi-plain: $(cat $H/check-backup-plain.txt)"
mkdir -p 0-INBOX/temp/pipeline/pi-4-std-terms/fn-out/hi; $PY $H/fn_convert.py AI_translation/hindi/pi-4-hindi-plain.md 0-INBOX/temp/pipeline/pi-4-std-terms/fn-out/hi 25 > $H/check-fn_convert.txt 2>&1; echo "fn_convert: $(tail -1 $H/check-fn_convert.txt)"
$PY $H/scans.py > $H/check-scans.txt 2>&1; echo "scans: $(head -1 $H/check-scans.txt)"
$PY $H/titles_check.py > $H/check-titles.txt 2>&1; echo "titles: $(tail -1 $H/check-titles.txt)"
# 1-SOURCES / 4-SYSTEM: no file newer than the brief (git status hangs on the iCloud-evicted .git, so mtimes are used)
find 1-SOURCES 4-SYSTEM -type f -newer $D/hi-brief.md > $H/check-readonly.txt 2>&1; echo "1-SOURCES / 4-SYSTEM files changed since the brief: $(grep -c . $H/check-readonly.txt)"
cmp -s AI_translation/hindi/pi-4-pali-hindi-termbase-plain.md $D/pi-4-pali-hindi-termbase-std.md && echo "track termbase = approved std: yes" || echo "track termbase = approved std: NO"
