"""English pi-7: the copy in 3-TRANSFORMATIONS, from AI_translation/english/pi-7-english-plain.md.
Adds the library properties, the root-text links and the ↩️ markers. Run again after every merge.
usage (from the repo root): python -I -X utf8 -B make_track_copy.py <out.md>"""
import pathlib, re, subprocess, sys
H = pathlib.Path(__file__).resolve().parent; R = H.parents[4]
A = R / 'AI_translation/english/pi-7-english-plain.md'; ROOT = R / '1-SOURCES/Text/pi-7.md'
DESC = ("New AI translation from the Pāli (1-SOURCES/Text/pi-7.md), made in December 2026 to replace the earlier AI translation of this book "
        "(pi-7-english-plain-zeroshot.md, last version in commit c4c3cea1). Reason: the earlier text was translated in one pass, without a termbase or a review. "
        "It translates the same Pāli line in different ways (60 of the 486 repeated lines) and uses other terms than the new pi-1 and pi-2. "
        "The new text uses one termbase, always has the same English for the same Pāli, and was reviewed against the Pāli.")
PROPS = ("root_text: 1-SOURCES/Text/pi-7.md\ncategory_id: MZUUxphQ0yFwLBon3Vng8\nlicense: public\nsource: https://webuddhist.com\n"
         f'source_description: "{DESC}"\n')
IDS = "translation_of: XtTiyeogM96K1Chqpbccr\ntext_id: MENA0lLTzuwAXgfpOoE1M\nedition_id: OpF1XAPoBclE1M8HsXVvl\ntoc_id: fLlso6VyGOWrJBau7OQBc\n"
ID = re.compile(r'\s\^([0-9A-Za-z-]+)\s*$')
JOIN = chr(0x2060)                                            # keeps "[variant: …]" in one piece while the cuts are chosen
fm, body = re.match(r'---\n(.*?\n)---\n(.*)\Z', A.read_bytes().decode('utf-8').replace('\r\n', '\n'), re.S).groups()
src = 'source_file: 1-SOURCES/Text/pi-7.md\n'; assert fm.count(src) == 1 and JOIN not in body
fm = fm.replace(src, PROPS) + IDS
out, buf = [], []
for l in body.rstrip('\n').split('\n'):
    if not buf and (l.startswith('#') or not l.strip()): out.append(l); continue
    assert l.strip(), 'blank line inside a segment'
    buf.append(l); m = ID.search(l)
    if m: out += [f'![[1-SOURCES/Text/pi-7.md#^{m[1]}]]', ''] + buf; buf = []
assert not buf
plain = f'---\n{fm}---\n' + '\n'.join(out) + '\n'
hidden = re.sub(r'\[variant: [^\]]*\]', lambda m: m[0].replace(' ', JOIN), plain)
tmp = [H / f'work-{i}.md' for i in (1, 2, 3, 4)]
tmp[0].write_bytes(hidden.encode('utf-8')); tmp[3].write_bytes(plain.encode('utf-8'))
py = [sys.executable, '-I', '-X', 'utf8', '-B']
subprocess.run(py + [H / 'align_markers_en.py', ROOT, tmp[0], tmp[1]], check=True)
subprocess.run(py + [H / 'refine_markers_en.py', ROOT, tmp[1], tmp[2], H / 'refine-report.txt'], check=True)
res = tmp[2].read_text('utf-8').replace(JOIN, ' ')
assert res.replace(' ↩️', '') == plain
pathlib.Path(sys.argv[1]).write_bytes(res.encode('utf-8'))
print('written', sys.argv[1], res.count('↩️'), 'markers')
