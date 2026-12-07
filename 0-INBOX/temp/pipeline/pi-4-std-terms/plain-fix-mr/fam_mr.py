"""famcmp-mr.tsv: every Marathi family (rules_mr.py) and rework item (rework_mr.py) with its plain form -> new form, source,
frozen count, and `choice` where the verdict is a choice (listed in CHOICES with the alternative)."""
import sys, re, csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "mr")); sys.path.insert(0, str(HERE))
import rules_mr, rework_mr
CHOICES = {
    "kāyasakkhī": "no bracket gloss; a NEW footnote explains (as Hindi)",
    "uddhaṃsota": "«ऊर्ध्वस्रोत, अकनिष्ठ लोकापर्यंत पोहोचणारा» keeps the explanation in the text (as Hindi)",
    "sotāpanna": "pi-2 स्रोतापत्ती family; alternative: keep «प्रवाहात प्रवेश केलेला»",
    "sampajañña": "adjective «स्पष्ट जाणीव असलेला» as pi-1; the noun सम्प्रजन्य",
    "sati": "the adjective सजग stays (pi-1)", "byāpāda": "दुर्भावनायुक्त / -रहित stay (as Hindi)",
    "kukkucca": "the verb पस्तावणे stays (as Hindi)", "abhijjhā": "meaning #7: अभिध्या (pi-1); alternative लोभ",
    "macchariya": "the verb «कंजूसी करणे» and the adjective कंजूस stay (pi-1 कंजुषी करणे / कंजूस)",
    "sallekha": "meaning #20: संलेख; alternative त्यागवृत्ती", "the Teaching": "dhammavinaya «धम्म आणि शिस्त» (pi-2 «धम्म व शिस्त»); 4-148 «शिकवण उच्चारली» stays (Hindi «बात कहे जाते ही»)",
    "states": "«अद्भुत घटनांचे वर्णन» (abbhutadhamma, a genre name) stays",
}
def src(key):
    m = re.search(r"\((pi-\d[^;)]*|meaning #\d+|review #\d+|the profile[^)]*)", key)
    return m.group(1) if m else "pi-1"
rows = []; used = set()
def pick(text):
    """the CHOICES note for the first row of each choice only"""
    k = next((k for k in CHOICES if k in text and k not in used), None)
    if k: used.add(k)
    return CHOICES[k] if k else ""
for f in rules_mr.FAMILIES:
    sub = "; ".join(f"{(a if isinstance(a, str) else a.pattern)} -> {b if isinstance(b, str) else '(function)'}" for a, b in f.subs[:3])
    ch = pick(f.key)
    rows.append(("family", f.key, sub, src(f.key), f.expected, "choice" if ch else "", ch))
for sc, kind, desc, rx, rep, exp in rework_mr.FIXES:
    ch = pick(desc) if kind != "agreement" else ""
    rows.append(("rework", desc, sc or "all", kind, exp, "choice" if ch else "", ch))
rows += [("kept", "samāpatti ध्यान-प्राप्ती", "", "pi-1 (= plain)", 0, "", ""),
         ("kept", "sakadāgāmī «एकदा परतणारा», anāgāmī «पुन्हा न परतणारा»", "", "pi-2 (= plain)", 0, "choice", "Hindi सकृदागामी / अनागामी; Marathi pi-2 renders them with the plain words"),
         ("kept", "paññatti वर्णन (title «व्यक्तींचे वर्णन»)", "", "title in use", 0, "choice", "a NEW footnote explains"),
         ("kept", "cuto: the plain wording in use", "", "plain", 0, "choice", "as Hindi")]
with open(HERE / "famcmp-mr.tsv", "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, delimiter="\t"); w.writerow(["kind", "key", "rule / scope", "source", "count", "choice", "note"]); w.writerows(rows)
import collections
print(len(rows), collections.Counter(r[0] for r in rows), "choice", sum(1 for r in rows if r[5]))
print(collections.Counter(r[3].split()[0] if r[0] != "rework" else r[3].split()[0] for r in rows))
