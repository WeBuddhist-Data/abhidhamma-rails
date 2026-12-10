# usage: regress.sh <rev>   re-runs the skill's scripts on unmarked copies of files at <rev> and compares
REV=$1; D=0-INBOX/temp/pipeline/subtitle-markers-review/$REV; S=4-SYSTEM/Skills/subtitle-markers/scripts
mkdir -p $D
[ -f $S/lang/vi_bigrams.json ] || python -I $S/lang/vi_bigrams.py >/dev/null
get(){ git show $REV:$1 > $D/$2.marked; sed 's/ ↩️//g' $D/$2.marked > $D/$2.plain; }
for b in 3 4; do
  get 1-SOURCES/Text/pi-$b.md pi-$b
  python -I $S/split_root.py $D/pi-$b.plain $D/pi-$b.out >$D/pi-$b.log 2>&1 && cmp -s $D/pi-$b.out $D/pi-$b.marked && echo "pi-$b root: IDENTICAL" || { echo "pi-$b root: DIFFERS"; tail -2 $D/pi-$b.log; }
done
run(){ # path name script rootbook
  get $1 $2
  python -I $S/$3 $D/pi-$4.marked $D/$2.plain $D/$2.out >$D/$2.log 2>&1 && cmp -s $D/$2.out $D/$2.marked && r=IDENTICAL || r=DIFFERS
  v=$(python -I $S/verify.py $D/pi-$4.marked $D/$2.plain $D/$2.marked | python -c "import json,sys;d=json.load(sys.stdin);print({k:d[k] for k in ('roundtrip','wrong_count','bad_positions','stray_lines','marker_before_id','short')})")
  echo "$2 ($3): $r | verify committed: $v"; [ $r = DIFFERS ] && tail -c 400 $D/$2.log
}
run 1-SOURCES/Translations/Thai/th-3-thai_tipitaka.md th-3 lang/align_th.py 3
run 1-SOURCES/Translations/Vietnamese/vi-4-tinh_su.md vi-4 lang/align_vi.py 4
run 1-SOURCES/Translations/Khmer/km-4-buddhist_institute.md km-4 lang/align_km.py 4
run 1-SOURCES/Translations/Bengali/bn-3-tps.md bn-3 lang/align_bn.py 3
