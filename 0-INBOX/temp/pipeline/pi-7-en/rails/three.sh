# three.sh <chapter> ...: verify and adherence for several chapters, in full but compact
cd /d/Work/OpenPecha/abhidhamma-rails; D=0-INBOX/temp/pipeline/pi-7-en/rails; E=AI_translation/english/pi-7-english-plain-rails_split_chapters; P=AI_translation/pali/pi-7_split_chapters
for c in "$@"; do f=$(basename $(ls $P/$c-*.md)); python -I -X utf8 -B $D/verify_en.py $P/$f $E/$f | sed 's#.*/##' | grep .; python -I -X utf8 -B $D/adherence_en.py $E/$f; done
