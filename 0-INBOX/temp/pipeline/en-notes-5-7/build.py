"""English pi-5, 6, 7: the notes follow the Pali root's footnotes, as en_footnotes.py did for pi-1..4.
 AI_translation: every note, with the Pali's numbers (pi-7: the translator's note is f1, so the Pali's fN is f(N+1)).
 track copy: the durchens it keeps now, the footnotes that go with them, the remarks and references standing alone, and the
 6 sutta readings that read differently; numbered 1, 2, 3 ...
usage: python -I -X utf8 -B build.py [--write]   (without --write: drafts in ./out)"""
import re, sys, csv, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[3]; WRITE = '--write' in sys.argv; (H/'out').mkdir(exist_ok=True)
AI = 'AI_translation/english/pi-%s-english-plain.md'; TR = '3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-%s-english-plain.md'
C = ' ↩️'
rd = lambda p: (R/p).read_bytes().decode('utf-8').replace('\r\n', '\n')
def parts(t):
    m = re.search(r'^\[\^[df]\d+\]: ', t, re.M); b = t[:m.start()] if m else t
    return b.rstrip('\n'), dict(re.findall(r'^\[\^([df]\d+)\]: (.*)$', t[m.start():] if m else '', re.M))
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
READ = {f'f{k}' for k in (11, 17, 21, 22, 26, 27, 35, 56, 67, 85, 113, 123, 141, 142, 143, 146, 158, 169, 173, 174, 186, 187, 210, 216, 230)}   # a reading of a sutta or the commentary
TXT = {'5': {   # wording that differs from the note as it stood
 'f11': 'What three? (A. Ni. 3.47)', 'f17': 'suffering (Saṃ. Ni. 2.15)', 'f21': 'are not found (Ma. Ni. 1.244)', 'f22': 'this standpoint for views (Ma. Ni. 1.244)',
 'f24': 'Pu. Pa. 131, in the Puggalapaññatti; the same in meaning', 'f26': 'Mahākaccāna (Ma. Ni. 1.202 and elsewhere)', 'f27': 'the ways (commentary)', 'f28': 'Su. Ni. 719, in the Suttanipāta', 'f32': 'Dha. Pa. 239, in the Dhammapada',
 'f34': 'Aṅguttara Nikāya', 'f35': 'there were six harmless teachers of renown (A. Ni. 6.54)', 'f53': 'Saṃyutta Nikāya', 'f55': 'Aṅguttara Nikāya',
 'f56': 'by anguish (Saṃ. Ni. 2.64), which is more fitting', 'f67': 'meditators (Udāna)', 'f78': 'A. Ni. 10.72; the question is asked on the basis of the Thorn Discourse', 'f85': 'whatever (Saṃ. Ni. 4.28)',
 'f110': 'Dī. Ni. 2.27; Ma. Ni. 3.205; the question is asked with reference to what is said there', 'f112': 'Ma. Ni. 2.282; the question is asked on the basis of the Ghaṭikāra Discourse',
 'f113': 'austerities for immortality (Saṃ. Ni. 1.137)', 'f121': 'Statement of our own school (the commentary should be consulted).', 'f122': 'Statement of our own school (the commentary should be consulted).', 'f123': 'contact factors (commentary)', 'f134': 'Khu. Pā. 8.9, in the Khuddakapāṭha, slightly different',
 'f141': 'Ānanda (Saṃ. Ni. 2.25)', 'f142': 'Ānanda (Saṃ. Ni. 2.25)', 'f143': 'Ānanda (Saṃ. Ni. 2.25)', 'f146': 'Potaliputta (Ma. Ni. 3.300)', 'f158': 'in the next rebirth (A. Ni. 10.17)',
 'f163': '"They go through the air" (editor\'s suggestion), for this is just the other school\'s own assertion, as in line nine of Kathā. 621-623.', 'f164': '"They go through the air" (editor\'s suggestion), for this is just the other school\'s own assertion, as in line nine of Kathā. 621-623.',
 'f169': 'arises (Saṃ. Ni. 1.235)', 'f172': 'Aṅguttara Nikāya', 'f173': 'is unwholesome (Ma. Ni. 2.194)', 'f174': 'is wholesome (Ma. Ni. 2.104)', 'f185': 'Dha. Pa. 277-279', 'f186': 'goes on by action (Ma. Ni. 2.460)', 'f187': 'go on by action (Ma. Ni. 2.460)',
 'f210': 'in this way, monks, a person (A. Ni. 7.15)', 'f216': 'make them undergo (Ma. Ni. 3.250; A. Ni. 3.36)', 'f230': 'austerity for immortality (Saṃ. Ni. 1.137)'},
 '6': {}, '7': {'f1': 'And so too below.', 'f4': 'From here up to the internal-object triad, the unwholesome and indeterminate items are not seen in any of the books; should they not be here too, as in the feeling triad and the visible-and-with-impact triad?',
 'f5': 'This count should be examined; there is no such thing as a state that is not mundane and not supramundane.', 'f6': 'Eight for root?', 'f7': 'Eight for root?', 'f8': 'Eight for root?'}}
ADD = {'f17': ('d16', '5-232'), 'f146': ('d127', '5-539')}     # differ in meaning, were dropped from the track: put back (proposal, 2026-12-24)
FRONT = {'f1': 'Is a person', 'f2': 'Is a person', 'f5': 'Did the Blessed One say: "There is a person who is practising for their own welfare,"', 'f162': 'Should it not be said', 'f93': 'Should a person practising for the realization of the fruit of stream-entry',
 'f94': 'When suffering', 'f95': 'When the aggregate of material form', 'f96': 'When the eye base', 'f97': 'When the eye element', 'f98': 'When the eye faculty', 'f99': 'Does one realize the fruit of stream-entry by four kinds of knowledge'}
isref = lambda r: re.match(r'[a-zāīūṃ]+\. (?:[a-zāīūṃ]+\. )?|(?:dīgha|saṃyutta|aṅguttara)nikāye$', r) and not r.startswith('aṭṭha')
def tidy(s, root):
    s = s.strip()
    if isref(root): return s
    s = s[0].upper() + s[1:]; return s if s[-1] in '.?!' else s + '.'
DDEF = {'5': {20: 'this standpoint for views ༼Thai edition༽ this standpoint for views', 113: 'contact factors ༼Pali Text Society edition༽ contact factors',
 146: 'arises ༼Sri Lankan edition | Thai edition༽ arises ༼Pali Text Society edition | Cambodian edition༽ arises',
 153: "goes on by action ༼Pali Text Society edition | Cambodian edition༽ goes on by action ༼editor's suggestion༽ goes on by action",
 154: "go on by action ༼Pali Text Society edition | Cambodian edition༽ go on by action ༼editor's suggestion༽ go on by action"}, '6': {}, '7': {}}
INL = r'\[(?!\^)[^\]\[]*\]'
def bare(t):      # the text without notes, markers and breaks
    b = parts(t)[0]; b = b[b.index('\n---\n', 4):]; b = re.sub(r'(?<!!)\[(?!\^|\[|1-S)[^\]\[]*\]', '', re.sub(r'\[\^[df]\d+\]', '', b)); return re.sub(r'\s|↩️', '', b)
for n in '567':
    P, pd = parts(rd(f'1-SOURCES/Text/pi-{n}.md')); src, trk = rd(AI % n), rd(TR % n); body, dd = parts(src); tbody, td = parts(trk)
    inv = list(csv.DictReader(open(H/f'inv-{n}.tsv', encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
    off = 1 if n == '7' else 0; dn, fn, same = {}, {}, {}
    # the track's durchens under the Pali's numbers
    order = [f'd{x}' for x in re.findall(r'\[\^d(\d+)\]', body)]; tord = re.findall(r'\[\^(d\d+)\]', tbody); lab, it = {}, iter(order); COUNT = {}
    for tk in tord:
        if n == '7' and td[tk].endswith('eight for root'): COUNT[tk] = f'f{6+len(COUNT)}'; continue
        lab[tk] = next(k for k in it if dd[k] == td[tk] or (n, k) == ('5', 'd137'))
    for tk in tord: tbody = one(tbody, f'[^{tk}]', f'<{lab.get(tk) or COUNT[tk]}>')
    if off:
        assert td['f1'] == dd['f1']; fn['f0'] = dd['f1']; same['f0'] = 'kept'
        body = one(body, '[^f1]', '[^f0]'); tbody = one(one(one(tbody, '[^f1]', '<f0>'), '[^f2]', '<f4>'), '[^f3]', '<f5>')
    tbody = re.sub(r'<([df]\d+)>', r'[^\1]', tbody); kept = set(lab.values())
    def split_blocks(t):
        segs = re.split(r'(\n\n+)', t); return segs, {m[1]: i for i, s in enumerate(segs) for m in [re.search(r' \^(\S+)\s*$', s)] if m}
    def apply(t, track):
        segs, idx = split_blocks(t)
        for x in inv:
            ks = x['root_keys'].split(); en = x['en_note']
            if not ks: continue
            d = [k for k in ks if k[0] == 'd']; f = [k for k in ks if k[0] == 'f']; i = idx[x['block']]; s = segs[i]; old = re.findall(r'd\d+', en); mark = ''.join(f'[^{k}]' for k in ks)
            if old:
                K = old[0]; de = dd[K]; tail = re.search(r'^(.*༽.*\S) \(([^()]*(?:\([^()]*\)[^()]*)*)\)$', de); assert not d or d[0] == K, x
                if d: dn[K] = DDEF[n].get(int(K[1:])) or (tail[1] if f else de)
                if f: fn[f[0]] = TXT[n].get(f[0]) or tidy(tail[2], pd[f[0]].strip())
                for k in ks: same[k] = 'kept' if K in kept or (n == '5' and k in ADD) else 'dropped'
                if track and n == '5' and f and f[0] in ADD:
                    w = {'f17': 'what ceases is only suffering', 'f146': 'by the wanderer Pāṭaliputta'}[f[0]]; at = s.index(w) + len(w); assert s.count(w) == 1 or x['before'].endswith(w[-12:]), s.count(w); s = s[:at] + mark + s[at:]
                elif not track or K in kept: s = one(s, f'[^{K}]', mark)
            else:
                k = f[0]; q = re.sub(r'^variant(?: note)?: ', '', en[1:-1].replace(C, '')); fn[k] = TXT[n].get(k) or tidy(q, pd[k]); same[k] = 'kept'
                if f'[^{k}]' in s: continue                      # the pi-7 track has these five as notes already
                cut = '↩️' in en; at = s.index(en); pre, post = s[:at], s[at+len(en):]
                if n == '5' and k in FRONT:
                    assert pre == '' or pre.endswith('\n'), k; post = post.lstrip(' '); w = FRONT[k]; j = post.replace(C, ' ' * len(C)).find(w)
                    if j < 0: j = post.find(w)
                    assert j >= 0 and '\n' not in post[:j], (k, post[:150]); s = pre + post[:j+len(w)] + mark + post[j+len(w):]
                else:
                    assert pre.endswith(' '), (k, pre[-20:]); pre = pre[:-1]; back = pre.endswith(C)
                    if back: pre = pre[:-len(C)]
                    if cut:
                        assert not back; m = re.match(r'(?: —|[?.,;!]+)?', post); assert not post[m.end():].startswith(C), (k, post[:20]); post = m[0] + C + post[m.end():]
                    s = pre + mark + (C if back else '') + post
            segs[i] = s
        return ''.join(segs)
    num = lambda k: int(k[1:])
    new, t = apply(body, False), apply(tbody, True)
    up = (lambda k: f'f{int(k[1:])+1}' if k[0] == 'f' else k) if off else (lambda k: k)
    new, t = (re.sub(r'\[\^([df]\d+)\]', lambda m: f'[^{up(m[1])}]', z) for z in (new, t))
    dn, fn, same = ({up(k): z[k] for k in sorted(z, key=num)} for z in (dn, fn, same))
    def tail_defs(D, F): return '\n\n' + ''.join(f'[^{k}]: {v}\n' for k, v in F.items()) + ('\n' if F else '') + ''.join(f'[^{k}]: {v}\n' for k, v in D.items())
    ai = new + tail_defs(dn, fn); seq = {'d': 0, 'f': 0}; D, F = {}, {}
    def ren(m):
        k = m[1]; assert same[k] == 'kept', k; seq[k[0]] += 1; z = f'{k[0]}{seq[k[0]]}'; (D if k[0] == 'd' else F)[z] = "where the words are ༼editor's suggestion༽ in accordance with the words" if (n, k) == ('5', 'd137') else (dn if k[0] == 'd' else fn)[k]; return f'[^{z}]'
    t = re.sub(r'\[\^([df]\d+)\]', ren, t); track = t + tail_defs(D, F)
    # checks
    pseg = re.split(r'\n\n', P); br = lambda t: {m[1]: s.count('↩️') for s in t.split('\n\n') for m in [re.search(r' \^(\S+)\s*$', s)] if m}
    pb = br(P)
    for name, a, b, defs in (('AI', src, ai, {**dn, **fn}), ('track', trk, track, {**D, **F})):
        bb = parts(b)[0]; ms = re.findall(r'\[\^([df]\d+)\]', bb); nb = br(bb)
        ok = {'text same': bare(a) == bare(b), 'markers=defs': sorted(ms) == sorted(defs), 'f in order': [m for m in ms if m[0] == 'f'] == sorted((m for m in ms if m[0] == 'f'), key=num), 'no bracket left': not re.findall(r'(?<!!)\[(?!\^|\[|1-S)[^\]\[]*\]', bb[bb.index('\n---\n', 4):]),
              'lines same': bb.count('\n') == parts(a)[0].count('\n'), 'no space before marker/double space': not re.search(r' \[\^|  |↩️ ↩️|↩️[.,;?]', bb[bb.index('\n---\n', 4):]), 'no dash in notes': not re.search('[—–]', ' '.join(defs.values())),
              'lemma stands before marker': [k for k, v in defs.items() if k[0] == 'd' and not re.sub(r'\[\^\w+\]', '', bb[:bb.index(f'[^{k}]')].replace(C, '').replace('\n', ' ')).endswith(v.split(' ༼')[0])] or True}
        print(f'pi-{n} {name}: durchens {sum(k[0]=="d" for k in defs)}, footnotes {sum(k[0]=="f" for k in defs)}, breaks {bb.count("↩️")} (Pali {P.count("↩️")}), segments with other breaks {[k for k in pb if pb[k] != nb.get(k)][:9] if bb.count("↩️") else "-"}', {k: v for k, v in ok.items() if v is not True} or 'all checks OK')
        out = b.replace('\n', '\r\n') if b'\r\n' in (R/((AI if name == 'AI' else TR) % n)).read_bytes() else b
        (R/((AI if name == 'AI' else TR) % n) if WRITE else H/'out'/f'{name}-pi-{n}-english-plain.md').write_bytes(out.encode('utf-8'))
    drop = [k for k in same if same[k] == 'dropped' and k[0] == 'f']; print('   footnotes only in AI:', len(drop), ' '.join(drop))
print('written' if WRITE else 'dry run')
