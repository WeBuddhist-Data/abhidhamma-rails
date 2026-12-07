# usage: python -I -X utf8 -B apply.py <spec.py> <file.md> [<file.md> ...]
# spec defines:
#   DURCHENS = {k: (new_definition_or_None, footnote_text)}
#       new_definition: the durchen keeps it, its marker becomes [^dK][^fN]
#       None: the durchen is removed, its marker becomes [^fN]
#   INLINE = [(old_text, new_text_with_{F})]   {F} = the footnote marker; old_text must occur once
#   FOOT_INLINE = {old_text: footnote_text}    (text of each INLINE footnote, keyed by old_text)
# Footnotes are numbered [^f1].. in order of their markers; their definitions go before [^d1]:.
import re, sys, runpy
spec = runpy.run_path(sys.argv[1])
D, INL, FI = spec.get('DURCHENS', {}), spec.get('INLINE', []), spec.get('FOOT_INLINE', {})
for path in sys.argv[2:]:
    t = open(path, encoding='utf-8', newline='').read().replace('\r\n', '\n')  # repo stores LF
    nl = '\n'
    first = t.index('[^d1]:')
    body, defs = t[:first], t[first:]
    assert '[^f' not in t, 'file already has footnotes'
    temp = {}
    for k, (new, foot) in D.items():
        mk = f'[^d{k}]'
        assert body.count(mk) == 1, (path, mk, body.count(mk))
        tag = f'\x00{len(temp)}\x00'; temp[tag] = foot
        body = body.replace(mk, (mk if new else '') + tag)
        line = re.search(r'^\[\^d%d\]: .*?$' % k, defs, re.M)
        assert line, (path, k)
        if new:
            defs = defs[:line.start()] + f'[^d{k}]: {new}' + defs[line.end():]
        else:
            end = line.end() + len(nl)
            defs = defs[:line.start()] + defs[end:]
    for old, new in INL:
        assert body.count(old) == 1, (path, old, body.count(old))
        tag = f'\x00{len(temp)}\x00'; temp[tag] = FI[old]
        body = body.replace(old, new.replace('{F}', tag))
    order = sorted(temp, key=body.index)
    foots = []
    for n, tag in enumerate(order, 1):
        body = body.replace(tag, f'[^f{n}]')
        foots.append(f'[^f{n}]: {temp[tag]}')
    assert '\x00' not in body
    out = body + nl.join(foots) + nl + nl + defs
    open(path, 'w', encoding='utf-8', newline='').write(out)
    print(path, 'footnotes', len(foots), 'durchens removed', sum(1 for v in D.values() if not v[0]))
