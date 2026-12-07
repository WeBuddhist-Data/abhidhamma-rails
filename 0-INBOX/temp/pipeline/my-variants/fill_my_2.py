"""Fill inv-pi-2.tsv: my_lemma, my_other, same_in_my, reason, my_footnote.
Spec per row index: (lemma, other, same, reason, footnote)
  lemma: int = that many space-separated words from the end of my_before, or a string
  other: "{L}" stands for the lemma; one per ༼…༽ group, joined by " ; "
usage: python -I -X utf8 -B fill_my_2.py
"""
import csv
import re
from pathlib import Path

H = Path(__file__).resolve().parent
S = "{L}"
SP = "Spelling only; reads the same in Burmese."
SANDHI = "Sandhi or compounding only; reads the same in Burmese."
CASE = "Case or gender ending only; Burmese does not mark it here."
NUM = "Number only; Burmese does not mark it here."
DS = "“သဘောတရားများကို စုစည်းရေတွက်ခြင်း”"
EU = "နောက်တွင်လည်း ဤနည်းတူ"
EU_R = "Footnote evamuparipi worded as in pi-6/pi-7 (the note had {})."
AN814 = "“အင်္ဂုတ္တရနိကာယ်” 8.14"

SPEC = {
    0: (1, S, "yes", SP + " (kabaḷīkāro / kabaḷiṃkāro).", ""),
    1: (4, S, "yes", "Sandhi only (no upādā / nupādā), both 'not derived'.", ""),
    2: (1, S, "yes", "Nasal ending only (cakkhu / cakkhuṃ).", DS + " 596-599"),
    3: (2, S, "yes", "Suffix -ka only (pītakaṃ lohitakaṃ / pītaṃ lohitaṃ), same colours.", ""),
    4: (1, S, "yes", SP, ""),
    5: (1, S, "yes", SP + " (sū / su).", ""),
    6: (1, S, "yes", SP + " (d / t, dd / ddh).", ""),
    7: (1, "လပိလက ; လမ္ပိက", "no",
        "Two other words for a taste (lapilaka, lampika) whose meaning is not known; written in Burmese script, as English keeps them as Pāli words. Flag for the user.", ""),
    8: (1, S, "yes", SP + " (th / ṭh).", EU),
    9: (1, S, "yes", SP, ""),
    10: (1, S, "yes", "Gender ending only; both 'bone marrow'.", ""),
    11: (1, S, "yes", "Spelling only; both 'silver'.", ""),
    12: (1, "{L} ; {L}", "yes", "Both other readings name the same red gem (ruby).", ""),
    13: (1, S, "yes", SP + " (ṭh / th).", ""),
    14: (4, S, "yes", SP + " (sineha / sneha).", ""),
    15: (2, "သစ်စ မီး", "no", "sakalikaggi 'fire of wood chips' replaces palālaggi 'fire of straw'.", ""),
    16: (3, S, "yes", SP + " (koṭṭhāsaya / koṭṭhasaya).", ""),
    17: (1, S, "yes", NUM, ""),
    18: (4, S, "yes", CASE, ""),
    19: (4, S, "yes", CASE, ""),
    20: (4, S, "yes", SP + " (pp / p).", ""),
    21: (2, S, "yes", SP + " (bh / bbh).", ""),
    22: (1, S, "yes", SP + " (final ī / i).", EU),
    23: (2, S, "yes", SP + " (vī / vi).", ""),
    24: (1, S, "yes", SP + " (vī / vi).", ""),
    25: (1, S, "yes", SANDHI, ""),
    26: (2, S, "yes", "The prefix saṃ- does not show in Burmese (as pi-1 d17).", ""),
    27: (2, S, "yes", SP + " (vipariyāsa / vipariyesa).", ""),
    28: (2, S, "yes", SP + " (r / l).", ""),
    29: (2, S, "yes", SP + " (dvidhā / dvedhā).", ""),
    30: (2, S, "yes", SP + " (ṇ / n).", ""),
    31: (2, S, "yes", SP + " (th / ṭh).", ""),
    32: ("“ပဋိစ္စသမုပ္ပါဒကို ခွဲခြမ်းစိတ်ဖြာခြင်း”", "“အကြောင်းတို့၏ အခြင်းအရာကို ခွဲခြမ်းစိတ်ဖြာခြင်း”", "no",
         "Another title: 'the analysis of the mode of conditions' (paccayākāra) instead of 'of dependent origination'.", ""),
    33: (1, S, "yes", SP, ""),
    34: (1, S, "yes", "Gender ending only; both 'bone marrow'.", ""),
    35: (4, S, "yes", CASE + " (masculine / neuter question).", ""),
    36: (1, S, "yes", SP + " (i / ī).", ""),
    37: (1, S, "yes", SP + " (vī / vi).", ""),
    38: (2, S, "yes", SP + " (i / ī).", ""),
    39: (3, S, "yes", SP + " (a / ā).", EU),
    40: (3, S, "yes", SANDHI, ""),
    41: (1, S, "yes", SP + " (saṅkhya / saṅkha), both 'is reckoned'.", ""),
    42: (3, S, "yes", SP + " (p / pp).", ""),
    43: (2, S, "yes", SP + " (p / pp).", ""),
    44: (1, S, "yes", SP + " (gy / gg).", DS + " 9"),
    45: (1, S, "yes", SP + " (m / mm).", ""),
    46: (4, S, "yes", SP + " (ss / s).", ""),
    47: (4, S, "yes", SP + " (sūpya / suppa).", ""),
    48: (2, S, "yes", "Locative or instrumental (pāde / pādena pādaṃ); both 'one foot on the other' in Burmese.", ""),
    49: (4, S, "yes", SP + " (bb / mb).", ""),
    50: (1, S, "yes", SP + " (bhī / bhiṃ).", ""),
    51: (3, S, "yes", SP + " (ss / s).", ""),
    52: (1, S, "yes", SP + " (i / ī).", ""),
    53: (4, S, "yes", SP + " (i / ī).", ""),
    54: (2, S, "yes", "Case ending only (gaṇanānupubbatā / gaṇanānupubbato); both 'in the order of counting'.", EU),
    55: (1, S, "yes", SP + " (a / ā).", ""),
    56: ("", "", "", "", "ဤပါဌ်သည် ခေါင်းစဉ်စာရင်း၌ မရှိ၊ အကျယ်ဖွင့်ပြချက်၌မူ စာမူ အားလုံး၌ တွေ့ရသည်"),
    57: (2, S, "yes", "Gender ending only (catutthaṃ / catutthiṃ), both 'the fourth'.", ""),
    58: (2, S, "yes", SP + " (jj / jjh).", ""),
    59: (1, S, "yes", SP + " (jj / jjh).", ""),
    60: (2, S, "yes", SP + " (n / ṇ).", EU),
    61: (5, S, "yes", NUM + " Lemma is the whole phrase because the Burmese note stands after it.",
         "“ဓာတ်များကို ခွဲခြမ်းစိတ်ဖြာခြင်း”၌ကား ပါဌ် ကွဲပြားမှု မရှိ"),
    62: (2, S, "yes", NUM, "“ဓာတ်များကို ခွဲခြမ်းစိတ်ဖြာခြင်း”၌ကား ပါဌ် ကွဲပြားမှု မရှိ"),
    63: (1, S, "yes", CASE + " (kañci / kiñci, 'any').", ""),
    64: (4, "ပိုင်းခြား၍ သိသော ဉာဏ်", "no",
         "paricce 'knowledge in delimiting' does not name the minds of others as pariye does; kept as in English.",
         "“ဒီဃနိကာယ်”ကို ကြည့်ပါ"),
    65: (3, S, "yes", SP + " (sammuti / sammati).", "“ဒီဃနိကာယ်”ကို ကြည့်ပါ"),
    66: (6, S, "yes", SANDHI + " (case endings of the compound members).", "“မဇ္ဈိမနိကာယ်” 1.148"),
    67: (2, "{L} ; {L}", "yes", CASE, ""),
    68: (2, S, "yes", "Two forms of the same aorist ('directly knew').", EU),
    69: (1, S, "yes", SP + " (final ī / i).", ""),
    70: (4, S, "yes", "nirayagāmī / nirayagāminī: gender ending only; lemma ends at the quotative where the Burmese note stands.", ""),
    71: (5, S, "yes", "tiracchānayonigāmī / tiracchānagāminī: both 'leading to the animal realm' in Burmese; lemma ends at the quotative where the note stands.",
         EU + "၊ အဋ္ဌကထာကို ကြည့်ရမည်"),
    72: (1, S, "yes", "The reading equals the lemma (sampattiyeva); nothing differs.", ""),
    73: (1, S, "yes", SP + " (vipattiṃyeva / vipattiyeva).", ""),
    74: (2, S, "yes", "Only ca 'and' differs; Burmese does not show it in this numbered list.", ""),
    75: (3, "{L} ; {L}", "yes", "Spelling of the same word ('seeking'); both readings read the same in Burmese.", ""),
    76: (1, S, "yes", SP + " (ḷ / l).", ""),
    77: (3, S, "yes", SP + " (vipariyāsa / vipariyesa).", ""),
    78: ("စိတ်ကို ချည်နှောင်ထားသော အရာ ငါးပါး", S, "yes", "vinibandha / vinibaddha: 'bond' and 'bound' read the same here ('what binds the mind').", ""),
    79: (3, S, "yes", SP + " (n / ṇ).", DS + " 1121"),
    80: ("အထောက်အပံ့ကို ငြင်းပယ်ဟန် ပြုခြင်းဟူသော နည်းဖြင့်", "အထောက်အပံ့ကို ငြင်းပယ်ခြင်းဟူသော နည်းဖြင့်", "no",
         "paṭisedhana 'refusing' the requisites instead of paṭisevana 'using' them; the text already renders the commentary's sense (a show of refusing), so the difference is small. Kept as in English; flag for the user.", ""),
    81: (1, S, "yes", SP + " (a / ā).", ""),
    82: (1, S, "yes", SP + " (ā / a).", ""),
    83: (5, S, "yes", SP + " (makkhāyanā / makkhiyanā).", ""),
    84: (1, "တုပြိုင်ခြင်း၊ တုပြိုင်ထားသော အဖြစ်", "no",
         "Differs from English: the reading adds a second word, palāsāyitattaṃ 'the state of rivalry', that the text does not have here (paḷāsāhāro follows). Flag for the user.", ""),
    85: (3, "မြှောက်၍ ကိုင်ထားသော အဖြစ်", "no", "paggahitatta 'held up' instead of aggahitatta 'held back'; kept as in English.", DS + " 1127"),
    86: (3, "ကြမ်းတမ်းခြင်း၊ ကြမ်းတမ်းမှု", "no", "kakkhaḷatā kakkhaḷiyaṃ 'hardness, harshness' (termbase words) instead of 'crookedness'.", ""),
    87: (1, S, "yes", SP + " (ṭh / th).", ""),
    88: (3, S, "yes", SP + " (th / dh).", ""),
    89: (1, S, "yes", SP + " (ṭ / d), as in English.", DS + " 1141"),
    90: (1, S, "yes", SP + " (ūhanī / ūhinī).", ""),
    91: (1, S, "yes", SP + " (th / dh).", ""),
    92: (3, S, "yes", SP + " (ī / iṃ).", ""),
    93: ("", "", "", "", "(ထိုတို့အနက် ဘဝတဏှာ ဟူသည် အဘယ်နည်း)"),
    94: ("( )", "(ထိုတို့အနက် ဝိဘဝတဏှာ ဟူသည် အဘယ်နည်း)", "no", "The editor supplies a missing question; it adds a sentence.", ""),
    95: (2, S, "yes", CASE + " (masculine / neuter plural).", "“ဒီဃနိကာယ်” 3.305"),
    96: (7, S, "yes",
         "Spelling only (dd / d); lemma widened to the three words, as in English, because the reading covers anaddā too (the Pāli lemma is cut one word short).", ""),
    97: (2, S, "yes",
         "Both readings spell the same word 'crocodile'; lemma narrowed to 'fear of crocodiles' as in English (the Pāli lemma's width is an open point in decisions.md). Footnote keeps the grammar formula in Roman as the note and English do; flag for the user.",
         "kumbha + īra + a = bhaya"),
    98: (3, S, "yes", "The reading equals the lemma (evaṃdiṭṭhi); nothing differs.", ""),
    99: (3, S, "yes", SP + " (m / mm).", ""),
    100: ("", "", "", "The Saddanīti reading (one compound) reads the same in Burmese as the text.",
          "ဖျားနာခြင်းမှ ထပြီး (“သဒ္ဒနီတိ”)၊ “အင်္ဂုတ္တရနိကာယ်” 6.16 ပါဠိ၏ ဋီကာကို ကြည့်ပါ"),
    101: (1, S, "yes", "The reading equals the lemma (codiyamāno); nothing differs (open point in decisions.md).", AN814),
    102: (1, S, "yes", "Accusative or genitive (codakaṃyeva / codakasseva) with the same verb; reads the same in Burmese, as in English.", AN814),
    103: (2, S, "yes", "sāpattika / āpattika: both 'with an offence'.", AN814),
    104: (2, "ညီညွတ်သော", "no", "samaggatā 'united' instead of sammaggatā 'gone rightly'.", ""),
    105: (1, S, "yes", SP + " (final iṃ / ī).", ""),
    106: (2, S, "yes", SANDHI, ""),
    107: (1, S, "yes", SP + " (final iṃ / ī).", ""),
    108: (2, S, "yes", SANDHI + " (kabaḷīkārāhāro / kabaḷiṃkāro āhāro).", ""),
    109: (1, S, "yes", "kassaci / keci: dative singular or nominative plural of 'some'; reads the same in this frame.", ""),
    110: (2, S, "yes", "Case only (dative / nominative), as in English; reads the same in this frame.", ""),
    111: (2, S, "yes", SP + " (sammuti / sammati).", ""),
    112: (1, S, "yes", SP + " (m / mm).", ""),
    113: (3, S, "yes", "Only the second vā differs; Burmese already says 'or'.", "“ဒီဃနိကာယ်” 2.7"),
    114: (2, S, "yes", SANDHI + " (rattindiva / rattidiva).", "“အင်္ဂုတ္တရနိကာယ်” 3.71"),
    115: (2, S, "yes", "Cha ete / chapi te: the pronoun and the particle pi do not change the sense here, as in English.", ""),
    116: (1, S, "yes", "eko 'one' only spells out what the Burmese already says (တစ်ကမ္ဘာ).", ""),
    117: (2, S, "yes", "Bhavaggatampi / bhavaggaṃ vāpi: both 'even to the peak of becoming', as in English.", ""),
    118: (2, S, "yes", "punāgacchanti read as puna gacchanti: both 'come back again', as in English.", ""),
}
# footnote notes where the wording was unified or made consistent
NOTE_R = {8: "အောက်တွင်လည်း ဤနည်းအတိုင်း", 22: "အောက်တွင်လည်း ဤနည်းအတိုင်း", 39: "နောက်ပိုင်း၌လည်း ဤနည်းတူ",
          54: "အောက်တွင်လည်း ဤနည်းအတိုင်း"}
CITE_R = {113: "Footnote: book name put in “…” as in the other citations (the note had it bare).",
          114: "Footnote: book name put in “…” as in the other citations (the note had it bare)."}

p = H / "inv-pi-2.tsv"
raw = p.read_bytes().decode("utf-8")
rows = list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
head = raw.split("\n", 1)[0].rstrip("\r").split("\t")
assert len(SPEC) == len(rows), (len(SPEC), len(rows))
bad = []
for i, r in enumerate(rows):
    lem, oth, same, reason, foot = SPEC[i]
    if i in NOTE_R:
        reason = (reason + " " + EU_R.format(NOTE_R[i])).strip()
    if i in CITE_R:
        reason = (reason + " " + CITE_R[i]).strip()
    keys = r["pali_keys"].split() if r["pali_keys"] != "heading" else []
    ds = [k for k in keys if k[0] == "d"]
    fs = [k for k in keys if k[0] == "f"]
    before = r["my_before"].replace("↩️", " ").rstrip()
    words = before.split()
    if ds:
        L = " ".join(words[-lem:]) if isinstance(lem, int) else lem
        if not re.sub(r"\s+", " ", before).endswith(L):
            bad.append((i, "lemma not a suffix", L))
        n_r = len(re.findall("༼", r["pali_defs"].split(" || ")[0]))
        others = [x.strip() for x in oth.replace(S, L).split(" ; ")]
        if len(others) != n_r:
            bad.append((i, "readings", n_r, others))
        if same == "yes" and any(o != L for o in others):
            bad.append((i, "same=yes but other differs"))
        if same == "no" and all(o == L for o in others):
            bad.append((i, "same=no but every other equals lemma"))
        if any(re.search(r"[A-Za-zāīūṃṅñṭḍṇḷ]", o) for o in others):
            bad.append((i, "Roman in other"))
        r["my_lemma"], r["my_other"], r["same_in_my"] = L, " ; ".join(others), same
    else:
        r["my_lemma"] = r["my_other"] = r["same_in_my"] = ""
        if lem or oth or same:
            bad.append((i, "values on a row without d"))
    r["reason"] = reason
    r["my_footnote"] = foot if fs else ""
    if fs and not foot:
        bad.append((i, "no footnote"))
    if foot and not fs:
        bad.append((i, "footnote on a row without f"))
    for k in ("my_lemma", "my_other", "reason", "my_footnote"):
        if re.search(r"[\t\n\r—–]", r[k]) or "seed" in r[k].lower():
            bad.append((i, "bad char", k))
for b in bad:
    print("BAD", b)
if bad:
    raise SystemExit(1)
nl = "\r\n" if "\r\n" in raw else "\n"
out = "\t".join(head) + nl + "".join("\t".join(r[h] for h in head) + nl for r in rows)
old = list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
fill = {"my_lemma", "my_other", "same_in_my", "reason", "my_footnote"}
assert all(o[h] == r[h] for o, r in zip(old, rows) for h in head if h not in fill)
p.write_bytes(out.encode("utf-8"))
print("2 rows", len(rows), "d", sum(1 for r in rows if r["same_in_my"]), "same", sum(r["same_in_my"] == "yes" for r in rows),
      "different", sum(r["same_in_my"] == "no" for r in rows), "footnotes", sum(1 for r in rows if r["my_footnote"]))
