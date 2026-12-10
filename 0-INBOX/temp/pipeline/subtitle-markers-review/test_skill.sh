# End-to-end test of the subtitle-markers scripts (2026-12-10). usage (repo root): bash test_skill.sh
S=4-SYSTEM/Skills/subtitle-markers/scripts; REV=69fea0d; D=0-INBOX/temp/pipeline/subtitle-markers-review/final/$REV; mkdir -p $D
get(){ git show $REV:$1 > $D/$2.marked; sed 's/ ↩️//g' $D/$2.marked > $D/$2.plain; }
echo "== regression at $REV (byte for byte, LF)"
for b in 3 4; do get 1-SOURCES/Text/pi-$b.md pi-$b
  python -I $S/split_root.py $D/pi-$b.plain $D/pi-$b.out >/dev/null && cmp -s $D/pi-$b.out $D/pi-$b.marked && echo "pi-$b root: IDENTICAL" || echo "pi-$b root: DIFFERS"
  python -I $S/verify.py $D/pi-$b.marked $D/pi-$b.plain $D/pi-$b.marked >/dev/null; echo "  verify root exit $?"; done
run(){ get $1 $2
  python -I $S/$3 $D/pi-$4.marked $D/$2.plain $D/$2.out > $D/$2.log && cmp -s $D/$2.out $D/$2.marked && r=IDENTICAL || r=DIFFERS
  python -I $S/verify.py $D/pi-$4.marked $D/$2.plain $D/$2.marked --short-log $D/$2.log > $D/$2.verify; e=$?
  echo "$2 ($3): $r | verify exit $e $(python -c "import json,sys;d=json.load(open(sys.argv[1],encoding='utf-8'));print({k:d[k] for k in ('wrong_count','unexpected_unsplit','unsplit','tiny_pieces')})" $D/$2.verify)"; }
run 1-SOURCES/Translations/Thai/th-3-thai_tipitaka.md th-3 lang/align_th.py 3
run 1-SOURCES/Translations/Vietnamese/vi-4-tinh_su.md vi-4 lang/align_vi.py 4
run 1-SOURCES/Translations/Khmer/km-4-buddhist_institute.md km-4 lang/align_km.py 4
run 1-SOURCES/Translations/Bengali/bn-3-tps.md bn-3 lang/align_bn.py 3
run 3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma/pi-3-russian-plain.md ru-3 align_translation.py 3
echo "== verify must fail: th-3 with the markers of 50 split units removed"
python -I - $D/th-3.marked $D/th-3.broken <<'PY'
import sys; L=open(sys.argv[1],encoding='utf-8').read().split('\n'); n=0
for i,l in enumerate(L):
    if ' ↩️' in l and n<50: L[i]=l.replace(' ↩️',''); n+=1
open(sys.argv[2],'w',encoding='utf-8',newline='\n').write('\n'.join(L))
PY
python -I $S/verify.py $D/pi-3.marked $D/th-3.plain $D/th-3.broken --short-log $D/th-3.log | python -c "import json,sys;d=json.load(sys.stdin);print({k:d[k] for k in ('ok','unexpected_unsplit','wrong_count')})"; echo "  exit ${PIPESTATUS[0]}"
echo "== without -X utf8 (Windows console)"; python -I $S/side_by_side.py 1-SOURCES/Text/pi-3.md 1-SOURCES/Translations/Thai/th-3-thai_tipitaka.md 3-2 | head -2 | cut -c1-80
echo "== nothing written into the skill folder:"; git status --short --untracked-files=all 4-SYSTEM/Skills/subtitle-markers | grep -v "^ M\|^M " || echo "  (only new scripts)"; ls $S/lang/*.json 2>/dev/null || echo "  no json"
