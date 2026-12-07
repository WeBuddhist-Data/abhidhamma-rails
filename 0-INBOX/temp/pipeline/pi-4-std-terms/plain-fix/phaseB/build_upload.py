"""Phase B (pi-4): the upload copy of the Hindi / Marathi track (as pi-3's phaseB/build_upload.py; AI_translation keeps
every note inline):
  • the 15 reading variants (पाठभेद) become durchens [^dN]: «<lemma> ༼<editions in the language>༽ <the other reading in the
    language>», " | " between editions, the marker right after the lemma (after a footnote marker there); the reference of
    the note kept after «;»; definitions at the end, after the footnote definitions and a blank line;
  • the 78 spelling notes (वर्तनी-भेद / लेखनभेद) are dropped, with the space before them.
The Pāli root has the same readings as durchens (1-SOURCES/Text/pi-4.md [^d13] [^d15] [^d27] [^d30] [^d35] [^d57] [^d68]
[^d69] [^d72] [^d73] [^d76] [^d80] [^d81] [^d87] [^d89]); edition names as pi-2 / pi-3 (Pī. new: पी.टी.एस.).
usage: build_upload.py hi|mr IN OUT"""
import re, sys, pathlib
lg, src, dst = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
F = r"((?:\[\^f\d+\])?)"
if lg == "hi":
    SL, TH, KA, PI, SP = "श्रीलंकाई संस्करण", "थाई संस्करण", "कंबोडियाई संस्करण", "पी.टी.एस. संस्करण", "वर्तनी-भेद"
    D = [  # (the reading the note starts with, the lemma (text right before the note), the durchen)
     ("phalesu", "बलों", f"बलों ༼{PI}༽ फलों"),
     ("sotāpannasakadāgāmī", "लौटने वाला", f"लौटने वाला ༼{TH} | {KA}༽ स्रोतापन्न और सकृदागामी"),
     ("samaggatā", "सम्यक मार्ग पर पहुँचे हुए", f"सम्यक मार्ग पर पहुँचे हुए ༼{KA}༽ एकजुट"),          # = pi-2 [^d7]
     ("tappetā ca", "संतुष्ट करने वाले भी", f"संतुष्ट करने वाले भी ༼{SL}༽ संतुष्ट करने वाले भी; ऐसे व्यक्ति को “संतुष्ट” कहा जाता है"),
     ("assavanoti", "रिसने लगता है", f"रिसने लगता है ༼{SL}༽ बहने लगता है"),
     ("neva kho", "क्रोध नहीं", f"क्रोध नहीं ༼{SL}༽ क्रोध बिल्कुल नहीं; अंगुत्तर निकाय 4.110"),
     ("santāgāraṃ", "सभा-भवन", f"सभा-भवन ༼{TH}༽ विश्राम-भवन ༼{SL}༽ यज्ञशाला"),
     ("khurājinaṃ", "खुरदरा मृगचर्म", f"खुरदरा मृगचर्म ༼{TH} | {KA}༽ खुरों सहित मृगचर्म"),
     ("parihiṃsatthāyāti", "कुश घास काटी जाए”", f"बिछाने के लिए इतनी कुश घास काटी जाए ༼{SL} | {TH} | {KA}༽ हिंसा के लिए इतनी कुश घास काटी जाए; मज्झिम निकाय 2.9"),
     ("anācārī", "दूर रहकर जीने वाला", f"उससे दूर रहकर जीने वाला ༼{KA}༽ उसका आचरण न करने वाला"),
     ("na dhammamaññāya", "धम्म के अनुरूप आचरण", f"धम्म समझकर धम्म के अनुरूप आचरण ༼{TH}༽ धम्म न समझकर, धम्म के अनुरूप आचरण न ༼{KA}༽ धम्म न समझकर धम्म के अनुरूप आचरण"),
     ("ussādanaṃyeva", "युद्ध का शोर सुनकर ही", f"युद्ध का शोर सुनकर ही ༼{SL} | {TH} | {KA}༽ युद्ध का कोलाहल सुनकर ही; अंगुत्तर निकाय 5.141"),
     ("santānetuṃ", "बनाए नहीं रख पाता", f"पवित्र जीवन को बनाए नहीं रख पाता ༼{SL} | {TH}༽ पवित्र जीवन को आगे नहीं चला पाता; अंगुत्तर निकाय 5.75"),
     ("mokkho", "प्रमुख", f"प्रमुख ༼{SL}༽ मुक्त"),
     ("dukkhassantaṃ karoti", "दुःख का अंत करता है", f"दुःख का अंत करता है ༼{SL}༽ दुःख का अंत करता है (क्रिया के रूप में; दूसरे संस्करणों में “दुःख का अंत करने वाला होता है”); आगे भी इसी प्रकार"),
    ]
else:
    SL, TH, KA, PI, SP = "श्रीलंकन आवृत्ती", "थाई आवृत्ती", "कंबोडियन आवृत्ती", "पी.टी.एस. आवृत्ती", "लेखनभेद"
    D = [
     ("phalesu", "सामर्थ्यांवर", f"सामर्थ्यांवर ༼{PI}༽ फळांवर"),
     ("sotāpannasakadāgāmī", "परत येणारी", f"परत येणारी ༼{TH} | {KA}༽ स्रोतापन्न आणि एकदा परतणारी"),
     ("samaggatā", "सम्यक मार्गाने गेलेले", f"सम्यक मार्गाने गेलेले ༼{KA}༽ एकजूट असलेले"),          # = pi-2 [^d7]
     ("tappetā ca", "तृप्त करणारेही असतात", f"तृप्त करणारेही असतात ༼{SL}༽ तृप्त करणारेही असतात; या व्यक्तीला “तृप्त” म्हणतात"),
     ("assavanoti", "पू वाहतो", f"पू वाहतो ༼{SL}༽ पू स्रवतो"),
     ("neva kho", "रागावत नाही", f"रागावत नाही ༼{SL}༽ मुळीच रागावत नाही; अंगुत्तर निकाय 4.110"),
     ("santāgāraṃ", "सभागृह", f"सभागृह ༼{TH}༽ विश्रामगृह ༼{SL}༽ यज्ञशाळा"),
     ("khurājinaṃ", "हरणाचे कातडे", f"खरखरीत हरणाचे कातडे ༼{TH} | {KA}༽ खुरांसह हरणाचे कातडे"),
     ("parihiṃsatthāyāti", "दर्भ कापले जावेत”", f"अंथरण्यासाठी इतके दर्भ कापले जावेत ༼{SL} | {TH} | {KA}༽ हिंसेसाठी इतके दर्भ कापले जावेत; मज्झिम निकाय 2.9"),
     ("anācārī", "दूर राहून जगणारा", f"त्यापासून दूर राहून जगणारा ༼{KA}༽ त्याचे आचरण न करणारा"),
     ("na dhammamaññāya", "आचरण करणारी नसते", f"धम्म जाणून ती धम्माला अनुसरून आचरण करणारी नसते ༼{TH}༽ धम्म न जाणता, धम्माला अनुसरून आचरण न करणारी असते ༼{KA}༽ धम्म न जाणता धम्माला अनुसरून आचरण करणारी असते"),
     ("ussādanaṃyeva", "रणकल्लोळ", f"रणकल्लोळ ༼{SL} | {TH} | {KA}༽ युद्धाचा गोंगाट; अंगुत्तर निकाय 5.141"),
     ("santānetuṃ", "टिकवून ठेवू शकत नाही", f"पवित्र जीवन टिकवून ठेवू शकत नाही ༼{SL} | {TH}༽ पवित्र जीवन पुढे चालू ठेवू शकत नाही; अंगुत्तर निकाय 5.75"),
     ("mokkho", "प्रमुख", f"प्रमुख ༼{SL}༽ मुक्त"),
     ("dukkhassantaṃ karoti", "दुःखाचा अंत करते", f"दुःखाचा अंत करते ༼{SL}༽ दुःखाचा अंत करते (क्रियापदाच्या रूपात; इतर आवृत्त्यांत “दुःखाचा अंत करणारी असते”); पुढेही अशा प्रकारेच"),
    ]
t = src.read_text(encoding="utf-8")
assert "[^d" not in t, "already built"
for i, (key, lemma, _) in enumerate(D):
    rx = re.compile(re.escape(lemma) + F + r" \[पाठभेद \([^)]*\): " + re.escape(key) + r"[^\]]*\]")
    assert len(rx.findall(t)) == 1, (key, len(rx.findall(t)))
    # a lemma that ends a quotation: the marker before the closing ” (the linter wants the lemma to end at the marker)
    q = "”" if lemma.endswith("”") else ""
    t = rx.sub(lambda m: lemma[:len(lemma) - len(q)] + m.group(1) + f"[^N{i}]" + q, t)
assert "[पाठभेद" not in t, re.findall(r"\[पाठभेद[^\]]*\]", t)
n_sp = len(re.findall(r" ?\[" + SP + r"[^\]]*\]", t))
t = re.sub(r" ?\[" + SP + r"[^\]]*\]", "", t)
assert "[वर्तनी-भेद" not in t and "[लेखनभेद" not in t
order = []
def num(m):
    order.append(m.group(1)); return f"[^d{len(order)}]"
t = re.sub(r"\[\^N(\d+)\]", num, t)
defs = "\n".join(f"[^d{k + 1}]: {D[int(i)][2]}" for k, i in enumerate(order))
t = t.rstrip("\n") + "\n\n" + defs + "\n"   # a blank line between the footnote and durchen definitions (user, 2026-12-02)
dst.write_text(t, encoding="utf-8", newline="")
print(f"{lg}: durchens {len(order)}, spelling notes dropped {n_sp}, other inline notes left {len(re.findall(r'(?<!!)\[(?!\^)[^\]]*\]', t.split(chr(10)+'---'+chr(10),1)[1]))}")
