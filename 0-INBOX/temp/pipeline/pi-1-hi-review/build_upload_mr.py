"""Build step for the uploaded Marathi pi-1 (user approved 2026-12-02), run on the track copy
3-TRANSFORMATIONS/.../pi-1-marathi-plain.md (AI_translation/marathi keeps every note inline):
  • the 8 reading variants (पाठभेद) become durchens [^dN]: «<Marathi lemma> ༼<editions in Marathi>༽ <the other reading in Marathi>»,
    the marker right after the lemma; definitions at the end, after the footnotes;
  • the spelling notes (लेखनभेद) are dropped, with the space before them.
Re-runnable on a copy that still has the inline notes (refuses otherwise). usage: build_upload_mr.py [--write]"""
import re, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
P = REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain.md"
SL, TH, KA = "श्रीलंकन आवृत्ती", "थाई आवृत्ती", "कंबोडियन आवृत्ती"
# (inline text to find, text that replaces it with the marker «@», durchen)
D = [
    ("सूत्रांतील दुहेरी गटांची मूळ यादी [पाठभेद (Syā.): suttantamātikā]", "सूत्रांतील दुहेरी गटांची मूळ यादी@",
     f"सूत्रांतील दुहेरी गटांची मूळ यादी ༼{TH}༽ सूत्रांतील मूळ यादी"),
    ("ठाम आग्रह [पाठभेद (Sī., Syā.): paṭiggāho]", "ठाम आग्रह@", f"ठाम आग्रह ༼{SL} | {TH}༽ अंगीकारणे"),
    ("भौतिक [पाठभेद (Sī.): rūpiyaṃ]", "भौतिक@", f"भौतिक ༼{SL}༽ भौतिक स्वरूपाचे"),
    ("आंबूस [पाठभेद (Sī.): lapilakaṃ]", "आंबूस@", f"आंबूस ༼{SL}༽ लपिलक"),
    ("सम्यक मार्गाने गेलेले [पाठभेद (Ka.): samaggatā]", "सम्यक मार्गाने गेलेले@",
     f"सम्यक मार्गाने गेलेले ༼{KA}༽ एकजूट असलेले"),
    ("याच जीवनात सुखाने राहणाऱ्याचे [पाठभेद (Ka.): diṭṭhadhammasukhavihārassa]", "याच जीवनात सुखाने राहणाऱ्याचे@",
     f"याच जीवनात सुखाने राहणाऱ्याचे ༼{KA}༽ याच जीवनात सुखाने राहण्याचे"),
    ("धम्मांच्या उत्पत्तीसाठी हेतू आणि प्रत्यय असतात [पाठभेद (Sī., Ka.): upādāya]",
     "धम्मांच्या उत्पत्तीसाठी@ हेतू आणि प्रत्यय असतात",
     f"धम्मांच्या उत्पत्तीसाठी ༼{SL} | {KA}༽ धम्मांवर आधारलेले"),
    ("चित्ताची [पाठभेद (Sī., Syā.): cittassa ca]", "चित्ताची@", f"चित्ताची ༼{SL} | {TH}༽ आणि चित्ताची"),
]
t = P.read_text(encoding="utf-8")
assert "[^d" not in t, "already built"
for i, (find, repl, _) in enumerate(D):
    assert t.count(find) == 1, find
    t = t.replace(find, repl.replace("@", f"[^N{i}]"))
n_sp = len(re.findall(r" ?\[लेखनभेद[^\]]*\]", t))
t = re.sub(r" ?\[लेखनभेद[^\]]*\]", "", t)
assert "[पाठभेद" not in t and "[लेखनभेद" not in t
# number the durchens in reading order
order = []
def num(m):
    order.append(m.group(1)); return f"[^d{len(order)}]"
t = re.sub(r"\[\^N(\d+)\]", num, t)
defs = "\n".join(f"[^d{k + 1}]: {D[int(i)][2]}" for k, i in enumerate(order))
t = t.rstrip("\n") + "\n\n" + defs + "\n"   # a blank line between the footnote and durchen definitions (user, 2026-12-02)
print(f"durchens {len(order)}, spelling notes dropped {n_sp}")
for line in defs.split("\n"):
    print("  ", line)
if "--write" in sys.argv:
    P.write_text(t, encoding="utf-8", newline="")
    print("written", P.relative_to(REPO))
