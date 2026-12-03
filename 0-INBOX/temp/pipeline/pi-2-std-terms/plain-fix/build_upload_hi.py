"""Build step for the uploaded Hindi pi-2 (durchens drafted 2026-12-02, for the user's approval), run on the track copy
3-TRANSFORMATIONS/.../pi-2-hindi-plain.md (AI_translation/hindi keeps every note inline):
  • the 7 reading variants (पाठभेद) become durchens [^dN]: «<Hindi lemma> ༼<editions in Hindi>༽ <the other reading in Hindi>»,
    the marker right after the lemma; definitions at the end, after the footnotes;
  • the spelling notes (वर्तनी-भेद) are dropped, with the space before them.
Re-runnable on a copy that still has the inline notes (refuses otherwise). usage: build_upload_hi.py [--write]"""
import re, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[5]
P = REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain.md"
SL, TH, KA, ALL = "श्रीलंकाई संस्करण", "थाई संस्करण", "कंबोडियाई संस्करण", "सभी संस्करण"
# (inline text to find, text that replaces it with the marker «@», durchen)
D = [
    ("नमकीन [पाठभेद (Sī.): lapilakaṃ, (Ka., Sī.): lampikaṃ]", "नमकीन@",
     f"नमकीन ༼{SL}༽ लपिलक ༼{KA} | {SL}༽ लम्पिक"),
    ("पुआल की आग [पाठभेद (सभी संस्करणों में): sakalikaggi]", "पुआल की आग@", f"पुआल की आग ༼{ALL}༽ छिपटियों की आग"),
    ("प्रतीत्यसमुत्पाद[^f67] का विश्लेषण [पाठभेद (Sī., Syā.): paccayākāravibhaṅgo]", "प्रतीत्यसमुत्पाद[^f67] का विश्लेषण@",
     f"प्रतीत्यसमुत्पाद का विश्लेषण ༼{SL} | {TH}༽ प्रत्ययों के ढंग का विश्लेषण"),
    ("दूसरों के मन को जानने का [पाठभेद (सभी संस्करणों में): paricce; दीघ निकाय देखें]", "दूसरों के मन को जानने का@",
     f"दूसरों के मन को जानने का ༼{ALL}༽ दूसरों के मन को घेरकर जानने का"),
    ("वस्तुओं के उपयोग से जुड़े दिखावे [पाठभेद (Sī.): paccayapaṭisedhanasaṅkhātena]", "वस्तुओं के उपयोग से जुड़े दिखावे@",
     f"वस्तुओं के उपयोग से जुड़े दिखावे ༼{SL}༽ वस्तुओं को ठुकराने से जुड़े दिखावे"),
    ("चित्त का संकुचित होना [पाठभेद (Sī., Ka.): paggahitattaṃ; धम्मों की गणना 1127]", "चित्त का संकुचित होना@",
     f"चित्त का संकुचित होना ༼{SL} | {KA}༽ चित्त को कसकर थामे रहना"),
    ("सम्यक मार्ग पर पहुँचे हुए [पाठभेद (Ka.): samaggatā]", "सम्यक मार्ग पर पहुँचे हुए@",
     f"सम्यक मार्ग पर पहुँचे हुए ༼{KA}༽ एकजुट"),
]
t = P.read_text(encoding="utf-8")
assert "[^d" not in t, "already built"
for i, (find, repl, _) in enumerate(D):
    assert t.count(find) == 1, find
    t = t.replace(find, repl.replace("@", f"[^N{i}]"))
n_sp = len(re.findall(r" ?\[वर्तनी-भेद[^\]]*\]", t))
t = re.sub(r" ?\[वर्तनी-भेद[^\]]*\]", "", t)
assert "[पाठभेद" not in t and "[वर्तनी-भेद" not in t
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
