# usage: locate.py pi-N dK [dK ...]  -> line of marker, block id, context, definition line
import re, sys
book = sys.argv[1]; path = f'1-SOURCES/Text/{book}.md'
lines = open(path, encoding='utf-8').read().split('\n')
for d in sys.argv[2:]:
    k = d.lstrip('d'); mk = f'[^d{k}]'
    for i, l in enumerate(lines):
        if mk in l and not l.startswith(mk + ':'):
            bid = None
            for j in range(i, len(lines)):
                bid = re.search(r'\^([\w-]+)\s*$', lines[j])
                if bid: break
            p = l.index(mk)
            ctx = l[max(0, p-90):p+len(mk)+50]
            print(f'{book}\td{k}\tline {i+1}\t^{bid.group(1) if bid else "?"}\t…{ctx}…')
        if l.startswith(mk + ':'):
            print(f'{book}\td{k}\tdef line {i+1}\t{l}')
