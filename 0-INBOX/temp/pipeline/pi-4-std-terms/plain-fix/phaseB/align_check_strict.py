"""Do the ↩️ pieces of a pi-2 translation line up in CONTENT with the Pāli's pieces (not only in number)?
(user, 2026-12-03: "just as you did here in hindi, check in marathi and thai too")

Anchors that both texts carry, in order: item labels «(Ka) (Kha) …» / «(क) (ख) …» / Thai «๑. ๒. …» at a line start,
item numbers «(1) (2) …», and the elision mark «…pe…» / «…पे०…» / «ฯลฯ». For each unit (a translation paragraph
and the Pāli segments its ![[…]] lines cover, the Pāli pieces taken together), every anchor kind whose count is the
same on both sides is compared anchor by anchor: the piece it falls in on the Pāli side against the piece on the
translation side. A unit is flagged when an anchor sits in a different piece (off = how many pieces apart, at most).

STRICT COPY (pi-4 Phase B, 2026-12-07): the original excuses an anchor that is one piece off when it touches a cut on either
side ("near"). That is right for «?» (a sentence end may sit on either side of a cut), but an item number or label STARTS
its item, so it belongs unambiguously to the piece it opens: with every cut of a list one item off, every differing item
number touched a cut and was excused (^4-M-7 passed in both languages). Here the excuse is off for "num" and "label".
usage: align_check_strict.py <translation.md> --pali <pali.md> [--list N]"""
import sys, re
from pathlib import Path
REPO = Path(__file__).resolve().parents[6]
PALI = REPO / (sys.argv[sys.argv.index("--pali") + 1] if "--pali" in sys.argv else "1-SOURCES/Text/pi-2.md")
M = " ↩️"
ID = re.compile(r" (\^[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)$")
EMB = re.compile(r"!\[\[[^\]#]*#(\^[A-Za-z0-9-]+)\]\]")
PALI_LABEL = r"\((?:Ka|Kha|Ga|Gha|Ṅa|Ca|Cha|Ja|Jha|Ña|Ṭa|Ṭha|Ḍa|Ḍha|Ṇa|Ta|Tha|Da|Dha|Na|Pa|Pha|Ba|Bha|Ma)\)"
DEVA_LABEL = r"\([क-ह]\)"
THAI_ITEM = r"(?:^|\n)\[?[๐-๙]+\.\s"
NUM = r"\(\d+\)"
PE = {"pi": r"…pe…", "hi": r"…पे०…", "mr": r"…पे०…", "th": r"ฯลฯ",
      "en": r"(?:…|\.\.\.)(?:\s?(?:pe|etc)\.?(?:…|\.\.\.)?)?"}
EN_LABEL = r"\([a-z]\)"


def patterns(lang):
    """The anchors both texts carry: item labels and numbers, «…pe…», line breaks, question marks."""
    pats = {"num": NUM, "pe": PE[lang], "nl": r"\n", "q": r"\?",
            "label": {"pi": PALI_LABEL, "th": THAI_ITEM, "en": EN_LABEL}.get(lang, DEVA_LABEL)}
    if lang == "th":
        pats["num"] = r"(?!x)x"          # Thai numbers its list items, not «(1)»: covered by "label"
        pats["nl"] = r"(?!x)x"           # and breaks its lines on its own
    return pats


def anchors(text, lang):
    out = {}
    for kind, p in patterns(lang).items():
        pos = []
        for m in re.finditer(p, text):
            k = text[:m.start()].count(M)              # piece index = markers before it
            near = text[max(0, m.start() - 4):m.start()].endswith((M, M + " ", M + "\n")) or \
                text[m.end():m.end() + 4].startswith((M, " " + M))
            pos.append((k, near))                      # near: the anchor touches a cut (either side is right)
        out[kind] = pos
    return out


def anchors_at(text, lang):
    """Anchor start positions per kind in a text without markers."""
    return {k: [m.start() for m in re.finditer(p, text)] for k, p in patterns(lang).items()}


def units(path):
    """[(covered Pāli ids, text paragraph)] in file order."""
    body = path.read_text(encoding="utf-8").split("\n---\n", 1)[1]
    res, pending = [], []
    for p in body.split("\n\n"):
        embs = EMB.findall(p)
        if embs and all(l.startswith("![[") for l in p.split("\n") if l.strip()):
            pending += embs; continue
        m = ID.search(p)
        if m and not p.startswith("#"):
            res.append((pending or [m.group(1)], p)); pending = []
    return res


def check(tr):
    tr = Path(tr).resolve()
    lang = re.search(r"/(hi|mr|th|en)-|Thai", tr.as_posix())
    lang = {"Thai": "th"}.get(lang.group(0), lang.group(1)) if lang else "hi"
    pali = {}
    for ids, p in units(PALI):
        pali[ids[-1]] = p
    flagged, checked, n_units = [], 0, 0              # checked = segments with at least one comparable anchor kind
    for ids, p in units(tr):
        if M not in p:
            continue
        ptext = M.join(pali[i] for i in ids if i in pali)     # the covered Pāli segments' pieces, joined
        if ptext.count(M) != p.count(M):
            continue                                         # count differs (merged/unsplit): not comparable
        n_units += 1
        a, b = anchors(ptext, "pi"), anchors(p, lang)
        off = 0; kinds = []
        checked += any(a[k] and len(a[k]) == len(b[k]) for k in a)
        for kind in a:
            if a[kind] and len(a[kind]) == len(b[kind]):
                strict = kind in ("num", "label")
                d = max((abs(x - y) if strict or not (abs(x - y) == 1 and (nx or ny)) else 0)
                        for (x, nx), (y, ny) in zip(a[kind], b[kind]))
                if d:
                    off = max(off, d); kinds.append(f"{kind}:{len(a[kind])}")
        if off:
            flagged.append((off, ids[-1], kinds, p.count(M) + 1))
    flagged.sort(reverse=True)
    return flagged, tr, n_units, checked


def main():
    flagged, tr, n_units, checked = check(sys.argv[1])
    print(f"{tr.name}: units with the Pāli's piece count {n_units}; of them with comparable anchors {checked}; "
          f"flagged {len(flagged)}; off by 1: {sum(f[0] == 1 for f in flagged)}, by 2+: {sum(f[0] >= 2 for f in flagged)}")
    n = int(sys.argv[sys.argv.index("--list") + 1]) if "--list" in sys.argv else 15
    for off, i, kinds, pieces in flagged[:n]:
        print(f"   {i:10} off by {off} (of {pieces} pieces)  {', '.join(kinds)}")


if __name__ == "__main__":
    main()
