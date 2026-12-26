#!/bin/bash
# User 2026-12-26 «Yes, send it again»: table of contents of the Thai pi-2 subtitle copy to prod ONCE more, only if prod still has none after the first try's looking has ended; then the new links; then compare.
export PYTHONUTF8=1 PROD_LEDGERS=4-SYSTEM/ledgers; W=0-INBOX/temp/pipeline/th-6-7-subtitle; C=0-INBOX/temp/pipeline/prod-check; P=$C/library_own_ledger.py; f=1-SOURCES/Translations/Thai/th-2-thai_tipitaka-subtitle.md; say(){ echo "$(date +%T) $*"; }
while tasklist //FI "PID eq 34632" 2>/dev/null | grep -q python; do sleep 10; done; say "first try ended"; tail -2 $W/send-th-2-thai_tipitaka-subtitle.txt | cut -c1-200
n=$(python -X utf8 - <<'P'
import sys; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs; from webuddhist.api import Client,items
print(len(items(Client(envs.get('prod')).get('/v2/editions/EFwkPWvN0f58z46Mhcx3d/table-of-contents'))))
P
); say "tables of contents on prod: $n"
case "$n" in
 0) python -u -B $P translation push --env prod --only toc --yes --confirm prod $f > $W/toc2.txt 2>&1; r=$?; say "toc exit $r"; cut -c1-260 $W/toc2.txt; [ $r -eq 0 ] || exit 5;;
 1) say "it is there after all: not sent";;
 *) say "STOP: cannot tell"; exit 3;;
esac
python -u -B $P translation push --env prod --only alignment --yes --confirm prod $f > $W/links-th-2-sub.txt 2>&1; r=$?; say "links exit $r"; cut -c1-260 $W/links-th-2-sub.txt; [ $r -eq 0 ] || exit 6
python -X utf8 -B $C/annotations.py prod translation $f & python -X utf8 -B $C/toc_same.py $f & wait; python -X utf8 -B $C/finish_upload.py translation $f; say finished
