import json,sys
rows=json.load(open('review/pairs.json',encoding='utf8'))
keys=set(sys.argv[1:])
for r in rows:
    if r['key'] in keys:
        print(r['hl'],r['key'],'| HI:',' ; '.join(f"{g[:45]}: {x}" for g,x in r['hs']),'| MR:',' ; '.join(x for g,x in r['ms']), '| plainHI:',' ; '.join(r['hp']))
