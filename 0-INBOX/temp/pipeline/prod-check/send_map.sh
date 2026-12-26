#!/bin/bash
# Send one book's segment id map to Studio in parts of at most 500 ids; first part alone, then the rest; map files deleted when all went through.
# usage: send_map.sh <map name, e.g. pi-6-hindi-plain> <log folder>
export PYTHONUTF8=1; b=$1; W=$2; D=4-SYSTEM/reports/prod/segment-id-maps; Q=4-SYSTEM/Skills/segment-id-remap/scripts/id_remap.py; mkdir -p $W/map1-$b $W/maps-$b
python -X utf8 -B - $D/$b.json $W $b <<'P' || exit 1
import json,sys
f,W,b=sys.argv[1:]; d=json.load(open(f,encoding='utf-8')); s=d['segment']; assert len(s)==len({x['old_segment_id'] for x in s}) and all(x['new_segment_id'] for x in s); print('different new ids',len({x['new_segment_id'] for x in s}),'deleted',sum(x['new_segment_id']=='deleted' for x in s)); print(b,'ids',len(s),'parts',-(-len(s)//500))
for i in range(0,len(s),500): json.dump({**d,'segment':s[i:i+500]},open(f"{W}/{'map1' if i==0 else 'maps'}-{b}/{b}-{i//500+1:02d}.json",'w',encoding='utf-8'),indent=1)
P
python -B $Q $W/map1-$b --yes --log $W/studio-$b-1.log 2>&1 | tail -3 | cut -c1-300; grep -q '"status": 200' $W/studio-$b-1.log || { echo "STOP: first part not accepted"; exit 1; }
python -B $Q $W/maps-$b --yes --log $W/studio-$b-2.log 2>&1 | tail -20 | cut -c1-200
n=$(ls $W/maps-$b | wc -l); k=$(grep -c '"status": 200' $W/studio-$b-2.log); echo "$b: rest accepted $k of $n"
[ "$n" = "$k" ] && rm -r $W/map1-$b $W/maps-$b $D/$b.json $D/$b.detail.json && echo "map files deleted"
