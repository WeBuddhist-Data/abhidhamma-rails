"""Hindi pi-2 ^2-953 (the eight grounds for laziness): re-place the 23 ↩️ markers so each Hindi piece ends where its
Pāli piece ends (user: "Yes, fix ^2-953", 2026-12-03). The colleague's copy ran ahead of the Pāli from item (च) on, and
two markers had sat inside one variant note. Each anchor is the Hindi text a Pāli piece ends with; anchors are found
in order. Where the Pāli piece ends inside «na vīriyaṃ ārabhati appattassa pattiyā,» the cut is after
«उसकी प्राप्ति के लिए,» (Hindi puts «वीर्य नहीं जगाता» last), as in the other items.
usage: fix_2-953.py [--write]"""
import sys, re
from pathlib import Path
REPO = Path(__file__).resolve().parents[4]
F = REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain.md"
M = " ↩️"
ANCHORS = [  # Pāli piece end → Hindi
    "“मुझे काम करना होगा।",                      # 0  kātabbaṃ bhavissati.
    "उसकी प्राप्ति के लिए,",                       # 1  appattassa pattiyā,
    "(ख) फिर, भिक्षु ने कोई काम कर लिया होता है।",   # 2  (Kha) … kammaṃ kataṃ hoti.
    "चलो, मैं लेट जाता हूँ।”",                     # 3  nipajjāmī"ti.
    "वीर्य नहीं जगाता।",                           # 4  sacchikiriyāya.
    "“मुझे रास्ते पर जाना होगा।",                  # 5  gantabbo bhavissati.
    "उसकी प्राप्ति के लिए,",                       # 6  pattiyā,
    "(घ) फिर, भिक्षु रास्ते पर जा चुका होता है।",    # 7  (Gha) … maggo gato hoti.
    "वह लेट जाता है;",                             # 8  So nipajjati;
    "यह आलसीपन का चौथा आधार है।",                  # 9  catutthaṃ kusītavatthu.
    "भोजन नहीं पाता।",                             # 10 (Ṅa) … pāripūriṃ.
    "भोजन नहीं पाया।",                             # 11 … nālatthaṃ … pāripūriṃ.
    "उसकी प्राप्ति के लिए,",                       # 12 pattiyā,
    "यह आलसीपन का पाँचवाँ आधार है।",               # 13 pañcamaṃ kusītavatthu.
    "भोजन पाता है।",                               # 14 (Ca) … pāripūriṃ.
    "भोजन पाया।",                                  # 15 … alatthaṃ … pāripūriṃ.
    "वह लेट जाता है;",                             # 16 So nipajjati;
    "वीर्य नहीं जगाता।",                           # 17 sacchikiriyāya.
    "उसे ऐसा होता है –",                           # 18 (Cha) … Tassa evaṃ hoti –
    "वह लेट जाता है;",                             # 19 So nipajjati;
    "यह आलसीपन का सातवाँ आधार है।",                # 20 sattamaṃ kusītavatthu.
    "रोग से उठे मुझे अधिक समय नहीं हुआ।",           # 21 (Ja) … aciravuṭṭhito gelaññā.
    "उसकी प्राप्ति के लिए,",                       # 22 pattiyā,
]
t = F.read_text(encoding="utf-8")
paras = t.split("\n\n")
k = next(i for i, p in enumerate(paras) if p.endswith(" ^2-953") and not p.startswith("![["))
seg = paras[k]
assert seg.count(M) == 23
clean = seg.replace(M, "")
out, at = clean, 0
ends = []
for a in ANCHORS:
    i = clean.index(a, at)
    at = i + len(a)
    assert clean[at] in " \n", (a, repr(clean[at:at + 5]))
    ends.append(at)
assert len(ends) == 23 and ends == sorted(set(ends))
for e in reversed(ends):
    out = out[:e] + M + out[e:]
assert out.replace(M, "") == clean and out.count(M) == 23
for n, x in enumerate(out.split(M)):
    print(n, x.strip().replace("\n", "/")[:90], "…", x.strip()[-40:].replace("\n", "/"))
if "--write" in sys.argv:
    paras[k] = out
    F.write_text("\n\n".join(paras), encoding="utf-8", newline="")
    print("written", F.relative_to(REPO))
