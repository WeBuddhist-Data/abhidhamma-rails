import re, sys, collections
from pathlib import Path
root = Path(sys.argv[1])
EDS = {'sī.','syā.','ka.','kaṃ.','pī.','bahūsu','sabbattha','?','sī','syā','ka'}
CIT = re.compile(r"(?:^|\s)((?:[a-zāīūṃṅñṭḍṇḷ]+\.\s?){1,3}(?:[a-zāīūṃṅñṭḍṇḷ]+\s)?\d[\d.\-–, ;]*(?:;\s*(?:[a-zāīūṃṅñṭḍṇḷ]+\.\s?){1,3}\d[\d.\-–,]*)*)")
for n in range(1,8):
    f = root/f'pi-{n}.md'
    t = f.read_text(encoding='utf-8')
    body, defs = [], []
    for line in t.splitlines():
        m = re.match(r'^\[\^d(\d+)\]:\s*(.*)$', line)
        if m: defs.append((int(m.group(1)), m.group(2)))
        else: body.append(line)
    print(f'\n######## pi-{n}: {len(defs)} durchens')
    # durchen sigla other than editions
    for k, d in defs:
        parts = re.split(r'༼([^༽]*)༽', d)
        lemma = parts[0].strip()
        flags = []
        for i in range(1, len(parts), 2):
            sig = parts[i].strip(); var = parts[i+1].strip()
            sigs = [s.strip() for s in sig.split('|')]
            odd = [s for s in sigs if s not in EDS]
            if odd: flags.append('WITNESS:'+','.join(odd))
            if re.search(r'\d', var): flags.append('DIGIT')
            lw = len(lemma.split()); vw = len(var.split())
            if vw > lw + 2: flags.append('LONG')
        if flags: print(f'd{k}\t{" ".join(sorted(set(flags)))}\t{d}')
    # inline
    b = '\n'.join(body)
    for m in re.finditer(r'\[(?!\[)([^\]]+)\]', b):
        s = m.group(1)
        if 'WZOr8' in s: continue
        print('INLINE[]\t'+s)
    for m in re.finditer(r'\{([^}]+)\}', b):
        print('INLINE{}\t'+m.group(1))
    for m in re.finditer(r'\(([^)]+)\)', b):
        s = m.group(1)
        if re.search(r'sī\.|syā\.|ka\.|pī\.|\?|\d|natthi|oloket|passitabb', s):
            print('INLINE()\t'+s)
