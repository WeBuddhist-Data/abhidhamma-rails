"""Put the entries of some notes from an own ledger copy into the real prod ledger. usage: merge_ledger.py <copy folder> <text in the note path> [--write]"""
import sys,json,shutil; from pathlib import Path
own,key=Path(sys.argv[1]),sys.argv[2]; R=Path('4-SYSTEM/ledgers'); f=R/'prod/texts.json'; raw=open(f,encoding='utf-8',newline='').read(); d=json.loads(raw); o=json.load(open(own/'prod/texts.json',encoding='utf-8'))
k=[x for x in o if key in x and o[x]!=d.get(x)]; other=[x for x in o if key not in x and x not in d]; print('entries to merge',k,'| other new entries in the copy (should be none)',other)
for x in k: print(' ',x.split('/')[-1],'before',d.get(x),'\n    after',o[x]); d[x]=o[x]
m=[p for p in (own/'prod/segment-maps').glob('*.json') if not (R/'prod/segment-maps'/p.name).exists() or (R/'prod/segment-maps'/p.name).read_bytes()!=p.read_bytes()]; print('segment maps',[p.name for p in m])
if '--write' in sys.argv:
    assert not other; t=json.dumps(d,ensure_ascii=False,indent=2,sort_keys=True); open(f,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if '\r\n' in raw else t); [shutil.copy2(p,R/'prod/segment-maps'/p.name) for p in m]; print('written')
