"""Marathi pi-3 inline notes, DRAFT proposal (2026-12-06; the Hindi pi-3 way, ../../plain-fix/fix2/notes.py),
out-pi1-fn/ -> out-pi1-final/:
 A. reading variants, the same split as Hindi: पाठभेद stays where the reading differs in sense (^3-66, ^3-182
    upādānapaccayā added; ^3-227 dvevīsati for visayo; ^3-397 anupādiṇṇehi for anārammaṇehi); ^3-112 (the note repeats the
    text's own reading «na hetū ahetukā») and ^3-343 (na hetūhi sahetukehi, as ^3-213, which is लेखनभेद already; Hindi
    वर्तनी-भेद for both) → लेखनभेद. ^3-192 tiṃsavidhanti is लेखनभेद already.
 B. nothing added in translation (the Marathi ^3-227 note has only «dvevīsati»).
 C. the references are in Marathi already: ^3-112 «“विश्लेषण” ग्रंथाच्या दुहेरी गटांच्या प्रश्न विभागातही» (pi-2's
    Marathi title «विश्लेषण»; the duka label made by the rework), ^3-343 «अनेक आवृत्त्यांमध्ये».
usage: notes.py [--write]"""
import re, sys, shutil, pathlib
FIX = pathlib.Path(__file__).resolve().parents[1]
IN, OUT = FIX / "out-pi1-fn", FIX / "out-pi1-final"
BID = re.compile(r"\^([\w-]+)[ \t]*$", re.M)
# (kind, block, find, replace)
SUBS = [
    ("A", "3-112", "[पाठभेद (Syā., Ka.): na hetū ahetukā;", "[लेखनभेद (Syā., Ka.): na hetū ahetukā;"),
    ("A", "3-343", "[पाठभेद (अनेक आवृत्त्यांमध्ये): na hetūhi sahetukehi]", "[लेखनभेद (अनेक आवृत्त्यांमध्ये): na hetūhi sahetukehi]"),
]
files = sorted(IN.glob("*.md")); text = {f.name: f.read_text(encoding="utf-8") for f in files}
bad = 0
for kind, bid, a, b in SUBS:
    n = 0
    for name, t in text.items():
        out = []; pos = 0
        for m in BID.finditer(t):
            seg = t[pos:m.end()]
            if m.group(1) == bid and a in seg:
                n += seg.count(a); seg = seg.replace(a, b)
            out.append(seg); pos = m.end()
        text[name] = "".join(out) + t[pos:]
    print("OK " if n == 1 else "BAD", kind, "^" + bid, n, a[:60]); bad += n != 1
allt = "".join(text.values())
print("पाठभेद", allt.count("[पाठभेद"), "लेखनभेद", allt.count("[लेखनभेद"))
if "--write" in sys.argv and not bad:
    OUT.mkdir(exist_ok=True)
    for f in files:
        (OUT / f.name).write_text(text[f.name], encoding="utf-8", newline="")
    print("written", OUT)
