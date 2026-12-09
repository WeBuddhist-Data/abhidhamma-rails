"""(pi-7 copy, 2026-12-08: the pi-7 termbase in use, and the heading / title rework items of rework_<lg>.py.) (pi-6 copy, 2026-12-07: the pi-6 termbase in use.) Termbase draft in line with the out-pi1 text (brief step 4), written for pi-5 (2026-12-07; the pi-4 termfix.py mapped a std
termbase that pi-5 lacks). Same file in ../plain-fix-mr/ (the language from common.LG). From the plain termbase in use
(3-TRANSFORMATIONS/…/pi-5-pali-<lang>-termbase-plain.md = AI_translation/<lang>/, read only): every rendering of a key
that a family's Pāli anchor matches gets that family's substitutions (in family order, as the text), then the spelling
rework इंद्रिय -> इन्द्रिय. Agreement is not touched (renderings are citation forms). The book title stays as in use (no
bracket gloss). -> tb-draft-<lg>.md, termdiff-<lg>.txt (changed entries) and a count of the new renderings found in
out-pi1/. usage: tbdraft.py"""
import sys, re, pathlib, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import LG, REPO   # noqa
rules = __import__("rules_" + LG)
NAME = {"hi": ("hi-Contemporary-Hindi-Abhidhamma", "hindi"), "mr": ("mr-Contemporary-Marathi-Abhidhamma", "marathi")}[LG]
TBP = REPO / f"3-TRANSFORMATIONS/Translations/{NAME[0]}/pi-7-pali-{NAME[1]}-termbase-plain.md"
E = re.compile(r"^(.+?): \{(.*)\}\s*$")
nfc = lambda s: unicodedata.normalize("NFC", s)
nfd = lambda s: unicodedata.normalize("NFD", s)
TEXT = nfc(re.sub(r"\s+", " ", "".join(p.read_text(encoding="utf-8") for p in sorted((HERE / "out-pi1").glob("*.md")))))
FAMS = [f for f in rules.FAMILIES if f.subs]
PNAME = next(f for f in FAMS if f.key.startswith("paccaya (pi-1)")).subs[:2] + next(f for f in FAMS if f.key.startswith("kamma (the profile")).subs
RW = [x for x in __import__("rework_" + LG).FIXES if x[1].startswith(("paccaya (headings)", "vicāra (title)", "agreement (parāmāsa m)", "title wording"))]


def fix(key, r, every=False):
    """every=True: all families, for a rendering the key-matched ones leave out of line with the text (a heading that
    names a term its key does not spell, e.g. Cetasikakathā «… परिघटना …»); kept only if the result is in the text"""
    was_nfc = r == nfc(r)
    s = nfd(r) if LG == "hi" else r
    used = []
    for f in FAMS:
        if every or f.pali.count(key.lower()) or f.pali.count(key):
            if f.func:                       # a gender family: its agreement swap, as in the text
                s2 = f.func(s)[0]
            else:
                s2 = s
                for rx, rep in f.subs:
                    s2 = rx.sub(rep, s2)
            if s2 != s:
                used.append(f.key); s = s2
    s = s.replace(nfd("इंद्रिय") if LG == "hi" else "इंद्रिय", nfd("इन्द्रिय") if LG == "hi" else "इन्द्रिय")
    for rx, rep in PNAME:                              # pi-7: the paccaya names inside any rendering (Hetādhipati …)
        s2 = rx.sub(rep, nfc(s))
        if s2 != nfc(s):
            used.append("paccaya names"); s = nfd(s2) if LG == "hi" else s2
    for sc, kind, desc, rx, rep, exp in RW:          # pi-7: the headings / titles the families do not reach
        s2 = re.sub(rx, rep, nfc(s))
        if s2 != nfc(s):
            used.append(kind); s = nfd(s2) if LG == "hi" else s2
    return (nfc(s) if was_nfc else s), used


lines = TBP.read_text(encoding="utf-8").split("\n")
out, diff, n_ent, found, missing = [], [], 0, 0, []
for l in lines:
    m = E.match(l)
    if not m:
        out.append(l); continue
    n_ent += 1
    key, body = m.group(1), m.group(2)
    senses = body.split("; ")
    new = []
    for sn in senses:
        g, sep, r = sn.rpartition(": ")
        r2, used = fix(key, r)
        if nfc(r2) not in TEXT:
            r3, _ = fix(key, r, every=True)
            if r3 != r2 and nfc(r3) in TEXT:
                r2 = r3
        if r2 != r:
            if nfc(r2) in TEXT:
                found += 1
            else:
                missing.append(f"{key}: {r2}")
        new.append(g + sep + r2)
    l2 = f"{key}: {{{'; '.join(new)}}}"
    if l2 != l.rstrip():
        diff.append(f"{key}: {' | '.join(x.rpartition(': ')[2] for x in senses)}  ->  {' | '.join(x.rpartition(': ')[2] for x in new)}")
    out.append(l2 if l2 != l.rstrip() else l)
(HERE / f"tb-draft-{LG}.md").write_text("\n".join(out), encoding="utf-8")
(HERE / f"termdiff-{LG}.txt").write_text(
    f"# {len(diff)} of {n_ent} entries changed; {found} changed renderings found in out-pi1/, {len(missing)} not found "
    "(compound or inflected forms the text words differently)\n" + "\n".join(diff) + "\n\n## changed renderings not found "
    "verbatim in out-pi1/\n" + "\n".join(missing) + "\n", encoding="utf-8")
print(f"{TBP.name}: {n_ent} entries; {len(diff)} changed; renderings changed {found + len(missing)}: {found} in the text, "
      f"{len(missing)} not verbatim")
