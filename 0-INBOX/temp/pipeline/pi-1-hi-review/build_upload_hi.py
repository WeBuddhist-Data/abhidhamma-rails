"""Build step for the uploaded Hindi pi-1 (user approved 2026-12-02), run on the track copy
3-TRANSFORMATIONS/.../pi-1-hindi-plain.md (AI_translation/hindi keeps every note inline):
  • the 8 reading variants (पाठभेद) become durchens [^dN]: «<Hindi lemma> ༼<editions in Hindi>༽ <the other reading in Hindi>»,
    the marker right after the lemma; definitions at the end, after the footnotes;
  • the spelling notes (वर्तनी-भेद) are dropped, with the space before them.
Re-runnable on a copy that still has the inline notes (refuses otherwise). usage: build_upload_hi.py [--write]"""
import re, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
P = REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain.md"
SL, TH, KA = "श्रीलंकाई संस्करण", "थाई संस्करण", "कंबोडियाई संस्करण"
# (inline text to find, text that replaces it with the marker «@», durchen)
D = [
    ("उपदेशों के दो-दो के वर्गीकरणों की मूल सूची [पाठभेद (Syā.): suttantamātikā]",
     "उपदेशों के दो-दो के वर्गीकरणों की मूल सूची@",
     f"उपदेशों के दो-दो के वर्गीकरणों की मूल सूची ༼{TH}༽ उपदेशों की मूल सूची"),
    ("कसकर पकड़ना [पाठभेद (Sī., Syā.): paṭiggāho]", "कसकर पकड़ना@",
     f"कसकर पकड़ना ༼{SL} | {TH}༽ अपना लेना"),
    ("भौतिक [पाठभेद (Sī.): rūpiyaṃ]", "भौतिक@", f"भौतिक ༼{SL}༽ भौतिक स्वभाव वाला"),
    ("हल्का खट्टा [पाठभेद (Sī.): lapilakaṃ]", "हल्का खट्टा@", f"हल्का खट्टा ༼{SL}༽ लपिलक"),
    ("सम्यक मार्ग पर पहुँचे हुए [पाठभेद (Ka.): samaggatā]", "सम्यक मार्ग पर पहुँचे हुए@",
     f"सम्यक मार्ग पर पहुँचे हुए ༼{KA}༽ एकजुट"),
    ("इसी जीवन में सुख से रहने वाले [पाठभेद (Ka.): diṭṭhadhammasukhavihārassa]", "इसी जीवन में सुख से रहने वाले@",
     f"इसी जीवन में सुख से रहने वाले ༼{KA}༽ इसी जीवन में सुख से रहने के"),
    ("की उत्पत्ति [पाठभेद (Sī., Ka.): upādāya] के", "की उत्पत्ति के@",
     f"की उत्पत्ति के ༼{SL} | {KA}༽ पर आधारित"),
    ("चित्त का [पाठभेद (Sī., Syā.): cittassa ca]", "चित्त का@", f"चित्त का ༼{SL} | {TH}༽ और चित्त का"),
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
