"""Fill inv-pi-N.tsv (N in 1, 3, 6, 7): my_lemma, my_other, same_in_my, reason, my_footnote.
Spec per row index: (lemma, other, same, reason, footnote)
  lemma: int = that many space-separated words from the end of my_before (↩️ and a leading "(" dropped), or a string
  other: "{L}" stands for the lemma; one per ༼…༽ group, joined by " ; "
usage: python -I -X utf8 -B fill_my_1367.py N
"""
import csv
import re
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
N = sys.argv[1]
S = "{L}"
SP_SAME = "Spelling only; reads the same in Burmese."
SANDHI = "Sandhi or compounding only; reads the same in Burmese."

SPEC = {}
SPEC["3"] = {
    0: (2, "ဥပါဒါန်ကြောင့် ဖြစ်သော {L}", "no",
        "The reading adds upādānapaccayā 'conditioned by clinging' to kammabhavo; lemma narrowed to kammabhavo as in English and as in d5 (the reading only adds the condition).", ""),
    1: (2, S, "yes", "Spelling only (ārammaṇa / āramaṇa); reads the same in Burmese.", ""),
    2: (5, S, "yes", "The reading equals the lemma (na hetū ahetukā); nothing differs (open point in decisions.md).",
        "“ခွဲခြမ်းစိတ်ဖြာခြင်း” နှစ်မျိုးတွဲ မေးခွန်းများဖြင့် ဖော်ပြချက်၌လည်း ဤနည်းတူ"),
    3: (1, S, "yes", "Sandhi only (punadeva / punareva), both 'again'.", ""),
    4: (2, "ဥပါဒါန်ကြောင့် ဖြစ်သော {L}", "no", "The reading adds upādānapaccayā 'conditioned by clinging'.", ""),
    5: (3, S, "yes", "Spelling only (cūḷa / culla).", ""),
    6: (2, S, "yes", "Sandhi with the quotative -ti only.", ""),
    7: (5, "{L} ; {L}", "yes", "Compounding and case agreement only; all three read 'not roots but with roots' in Burmese.", ""),
    8: (2, "နှစ်ဆယ့်နှစ်ပါး", "no", "dvevīsati 'twenty-two' replaces 'two, range'.", ""),
    9: (1, "ဟိတ် မဟုတ်သော တရားများအနက် ဟိတ် ရှိသော တရားများနှင့်", "no",
        "Another phrase: 'with the not-root states that have roots' instead of 'with those states'.", ""),
    10: (2, "ကံကြောင့် မဖြစ်သော", "no", "anupādiṇṇa 'not kamma-born' is another word than anārammaṇa 'without object'.", ""),
}

SPEC["7"] = {
    0: (2, S, "yes", "Only the quotative -ti differs; Burmese does not show it here.", ""),
    1: (2, S, "yes", "Locative or accusative of time; both 'at some time' in Burmese.", ""),
    2: (1, S, "yes", SP_SAME, ""),
    3: (2, S, "yes", "arūpa / āruppa are two forms of the same word, 'the formless'.", ""),
    4: (2, S, "yes", "Compounding only (pahīne kilese / pahīnakilese).", ""),
    5: (2, S, "yes", "Compounding only (vikkhambhite kilese / vikkhambhitakilese).", ""),
    6: (3, S, "yes", "Spelling only (kkh / kh).", ""),
    7: (4, S, "yes", "Case only (nahetumūlakaṃ / nahetumūlake); same sense in Burmese.", ""),
    8: (4, "ကြမ်းတမ်းသော စကားကို ပြောသည်၊ {L}", "no", "The reading adds pharusaṃ bhaṇati 'speaks harsh words'.", ""),
    9: (3, S, "yes", "Spelling only (kkh / kh).", ""),
    10: (1, "ယူရမည်", "no", "gahetabbaṃ 'should be taken' is another word than gaṇetabbaṃ 'should be counted'.", ""),
    11: (4, "ကုသိုလ်နှင့် အကုသိုလ်သည် ကံ၏ ဝိပါက်အား", "no",
         "kammavipākassa makes 'wholesome and unwholesome' the subject and 'result of kamma' the object; lemma widened to the subject so the reading makes sense.", ""),
    12: (1, S, "yes", "Gender only (kātabbā / kātabbaṃ); Burmese does not mark it.", ""),
    13: (5, S, "yes", "Accusative / locative only; both 'in the not-proximity condition too' in Burmese.", ""),
    14: (3, S, "yes", "Spelling only (kkh / kh).", ""),
    15: (2, S, "yes", "Spelling only (final ī / i).", "နောက်တွင်လည်း ဤနည်းတူ"),
    16: (4, "{L} ; {L}", "yes", "Spelling only (kkh / kh, ā).", ""),
    17: (1, "ပထမ ဈာန်အား", "no", "The editor suggests 'the first jhāna' for 'that same one'.", ""),
    18: (1, "သညာ ရှိသည်လည်း မဟုတ်၊ သညာ မရှိသည်လည်း မဟုတ်သော နယ်ပယ်အား", "no",
         "The editor suggests 'the base of neither perception nor non-perception' for 'that same one'.",
         "အခြား သုံးမျိုးတွဲတို့၌ ကြည့်ရှုရမည်"),
    19: (4, "အဆုံး မရှိသော ဟင်းလင်းပြင် နယ်ပယ် ကြိယာ ဖြစ်သော စိတ်သည်", "no",
         "The reading adds kiriya 'functional' (wording of the pi-7 text for ākāsānañcāyatanakiriya).", "နောက်တွင်လည်း နေရာ သုံးခု၌ ဤနည်းတူ"),
    20: (2, S, "yes", "Spelling only (thina / thīna).", ""),
    21: (1, S, "yes", "Spelling only (thina / thīna).", ""),
    22: ("", "", "", "",
         "ဤနေရာမှ စ၍ မိမိ၌ ရှိသည်ကို အာရုံပြုခြင်း သုံးမျိုးတွဲ တိုင်အောင် စာမူ အားလုံးတို့၌ အကုသိုလ် ပုဒ်နှင့် အဗျာကတ ပုဒ်တို့ကို မတွေ့ရ၊ ဝေဒနာ သုံးမျိုးတွဲနှင့် မြင်နိုင်၍ ထိခိုက်မှုလည်း ရှိခြင်း သုံးမျိုးတွဲတို့၌ကဲ့သို့ ထိုပုဒ်တို့လည်း ရှိသင့်သည် မဟုတ်လော"),
    23: ("", "", "",
         "Footnote: lokiya written with the standard term လောကီ as in the text (the note had the old wording လောကနှင့် သက်ဆိုင်သည်).",
         "ဤ ရေတွက်ချက်ကို စိစစ်ရမည်၊ လောကီလည်း မဟုတ်၊ လောကုတ္တရာလည်း မဟုတ်သော တရား ဟူ၍ မရှိ"),
    24: ("", "", "", "Footnote corrected: the Burmese note gave it as an uncertain reading in Roman Pāli; the Pāli footnote is the editor's question 'eight for root?'.",
         "ဟိတ်ဟူသော အကြောင်း၌ ရှစ်ခုလော"),
    25: ("", "", "", "Footnote corrected: as f6, the editor's question 'eight for root?', not a reading in Roman Pāli.",
         "ဟိတ်ဟူသော အကြောင်း၌ ရှစ်ခုလော"),
    26: ("", "", "", "Footnote corrected: as f6, the editor's question 'eight for root?', not a reading in Roman Pāli.",
         "ဟိတ်ဟူသော အကြောင်း၌ ရှစ်ခုလော"),
}

SPEC["6"] = {
    0: (3, S, "yes", "Number only (compound in the plural / neuter singular); Burmese does not mark it in this verse list.", ""),
    1: (3, S, "yes", "The Burmese already reads 'the remaining formations are formations', the wording of the other reading (English drops it too).", ""),
    2: (2, "ကြွင်းကျန်သော ခန္ဓာတို့သည် ခန္ဓာ ဖြစ်ကြသည်", "no", "The reading adds khandhā: 'the remaining aggregates are aggregates'.", "နောက်တွင်လည်း ဤနည်းတူ"),
    3: (5, "ခန္ဓာ ငါးပါး ရှိသော ဘဝ၌ {L}", "no", "The reading adds pañcavokāraṃ 'in five-aggregate existence'.", ""),
    4: (2, S, "yes", "Gender / number of the pronoun only; Burmese does not mark it.", ""),
    5: (2, S, "yes", "Gender only (avasesaṃ / avaseso); Burmese does not mark it.", ""),
    6: (2, S, "yes", "Gender / number only; Burmese does not mark it.", ""),
    7: (5, "{L} ; {L}", "yes",
        "The readings regroup the same words (uparivāre saṅkhepo / saṅkhepaṃ, no pana); the Burmese already reads 'abbreviated in the later sections', same sense, as English.", ""),
    8: (3, "{L} ; {L}", "yes", "Spelling or an emphatic -pi only; same 'like the section on persons' in Burmese.", ""),
    9: (2, S, "yes", SP_SAME, ""),
    10: (2, S, "yes", "Gender only (vibhajitabbā / vibhajitabbaṃ).", ""),
    11: (2, S, "yes", "Compound form only; 'past-and-future' in Burmese.", ""),
    12: (1, S, "yes", "Short final vowel only (dhātū / dhātu); the same plural question as elsewhere in Burmese.",
         "အခြား အတွဲလိုက် မေးဖြေခြင်းများနှင့် တိုက်ဆိုင် စစ်ဆေးရမည်"),
    13: (3, S, "yes", "The Burmese already reads 'the remaining body is body', the wording of the other reading (English drops it too).", ""),
    14: (1, S, "yes", "Only the relative yaṃ differs; same 'abbreviated' in Burmese.", ""),
    15: (2, "ကြွင်းကျန်သော ကိုယ်သည်", "no", "The reading adds kāyo: 'the remaining body' instead of 'the rest'.", ""),
    16: (2, "ကြွင်းကျန်သော ဓာတ်တို့သည် ဓာတ် ဖြစ်ကြသည်", "no", "The reading adds dhātū: 'the remaining elements are elements'.", ""),
    17: (2, S, "yes", "The Burmese already reads 'the remaining truth of suffering is the truth of suffering', the wording of the other reading (English drops it too).",
         "နောက်တွင်လည်း ဤနည်းတူ"),
    18: (4, "ကြွင်းကျန်သော ဒုက္ခသစ္စာသည် ဒုက္ခ မဟုတ်", "no", "The reading adds dukkhasaccaṃ: 'the remaining truth of suffering' instead of 'the rest'.",
         "ကြွင်းကျန်သော သစ္စာ သုံးပါးတို့၌လည်း ဤနည်းတူ"),
    19: (2, "ကြွင်းကျန်သော သစ္စာတို့သည် သစ္စာ ဖြစ်ကြသည်", "no", "The reading adds saccā: 'the remaining truths are truths'.", ""),
    20: (7, S, "yes",
         "Only the order of the two members of the compound differs; same sense. Lemma includes 'at the arising moment' because the Burmese note stands after it.",
         "ပုဂ္ဂိုလ်နှင့် နေရာအလိုက် ဖော်ပြချက်၌လည်း၊ ချုပ်ငြိမ်းခြင်းအလိုက် ဖော်ပြချက်၌လည်း ဤနည်းတူ"),
    21: (5, S, "yes", "Spelling only (upapatti / uppatti), lemma includes 'at the arising moment' because the Burmese note stands after it.", ""),
    22: (6, "အမြတ်ဆုံး မဂ်ကို ရရှိမည့်သူတို့၊ ထိုစိတ်၏ ဖြစ်ခြင်း ခဏ၌၊ မဂ်ကို ရရှိမည့် အခြားသူတို့", "no",
         "The reading adds tassa cittassa uppādakkhaṇe 'at the arising moment of that consciousness' (worded as the text words this frame elsewhere in pi-6); lemma widened to both groups because the Burmese note stands after 'the others'.",
         "ပုဂ္ဂိုလ်နှင့် နေရာအလိုက် ဖော်ပြချက်၌လည်း ဤနည်းတူ"),
    23: (2, "{L}၊ အကြင်နေရာ၌ အပိုင်းလည်း", "no", "The reading adds yatthakampi 'and the section on places'.", ""),
    24: (1, "ရရှိမည့်သူတို့၊ ထိုစိတ်၏ ဖြစ်ခြင်း ခဏ၌ ထိုသူတို့အား", "no",
         "The reading adds tassa cittassa uppādakkhaṇe 'at the arising moment of that consciousness' (worded as the text words this frame elsewhere in pi-6).",
         "ဖြစ်ပေါ်ခြင်းအလိုက် ဖော်ပြချက်၌ကား ပါဌ်ကွဲ မရှိ"),
    25: (2, "ဖြစ်နေစဉ်၊ ချုပ်ငြိမ်းခြင်း သမာပတ်ကို ဝင်စားနေသူတို့နှင့် အသညသတ်တို့၊ ထိုသူတို့အား", "no",
         "The reading adds 'those in the attainment of cessation and the non-percipient beings'; lemma includes tesaṃ because the Burmese note stands after it.", ""),
    26: (2, S, "yes", "Compound form only; 'present-and-past' in Burmese.", ""),
    27: (3, "အပါယ်နှင့် {L}", "no", "The reading adds apāyā 'from the states of misery'.", ""),
    28: (4, "အပါယ်နှင့် {L}", "no", "The reading adds apāyaṃ 'in the states of misery'.", ""),
    29: (2, S, "yes", "Compound form only; 'past-and-future' in Burmese.", ""),
    30: (2, "ကြွင်းကျန်သော သင်္ခါရများသည် သင်္ခါရများ ဖြစ်ကြသည်", "no", "The reading adds saṅkhārā: 'the remaining formations are formations'.", ""),
    31: (2, S, "yes", "Number only (pahīnā / pahīno); Burmese does not mark it.", "အနုသယအလိုက် ဖော်ပြချက်နှင့်ကား မညီ"),
    32: (1, S, "yes", SP_SAME, ""),
    33: (3, S, "yes", "Gender ending only (avaseso / avasesā).", ""),
    34: (3, "ပုဂ္ဂိုလ် သုံးယောက်တို့သည်", "no", "'Three persons' instead of 'the three possessing the path'.", ""),
    35: (3, "အဋ္ဌမ ပုဂ္ဂိုလ်နှင့် မဂ်နှင့် ပြည့်စုံသူ သုံးယောက်ကို", "no",
         "'The eighth person and the three possessing the path' instead of 'the four possessing the path'.", ""),
    36: (1, "ခုနစ်ယောက်တို့သည်", "no", "Another number: seven instead of eight.", ""),
    37: (1, "ငါးယောက်တို့သည်", "no", "Another number: five instead of six.", ""),
    38: (1, "ငါးယောက်တို့သည်", "no", "Another number: five instead of six.", ""),
}

SPEC["1"] = {
    0: (5, S, "yes", "Spelling only (ṇṇ / nn).", ""),
    1: (5, S, "yes", "Spelling and sandhi only.", ""),
    2: (5, S, "yes", SANDHI, ""),
    3: (4, S, "yes", SANDHI, ""),
    4: (6, S, "yes", SANDHI, ""),
    5: (4, S, "yes", SANDHI, ""),
    6: (3, S, "yes", SANDHI, ""),
    7: (2, S, "yes", "Spelling only (ṇṇ / nn).", ""),
    8: (2, S, "yes", "Spelling only (th / dh), the same word 'hospitality'.", ""),
    9: (3, "သုတ္တန် ခေါင်းစဉ်စာရင်း", "no", "'Discourse matrix' instead of 'discourse dyad matrix'.", ""),
    10: (1, S, "yes", SP_SAME, ""),
    11: (1, S, "yes", SP_SAME, ""),
    12: (3, S, "yes", "Spelling only (doubled consonant).", ""),
    13: (2, S, "yes", "Spelling only (doubled consonant).", ""),
    14: (3, S, "yes", "Spelling only (doubled consonant).", ""),
    15: (2, S, "yes", "Spelling only (doubled consonant).", ""),
    16: (2, S, "yes", "Only the prefix saṃ- differs; the Burmese of this synonym list does not show it.", ""),
    17: (2, S, "yes", SP_SAME, ""),
    18: (2, S, "yes", SP_SAME, ""),
    19: (1, S, "yes", SP_SAME, ""),
    20: (3, S, "yes", "Spelling only (dus / dūs), 'not hating'.", ""),
    21: (2, S, "yes", "Spelling only (doubled consonant).", ""),
    22: (2, S, "yes", "Spelling only (doubled consonant).", ""),
    23: (3, S, "yes", "Spelling only (doubled consonant).", ""),
    24: (1, S, "yes", SP_SAME, ""),
    25: (2, S, "yes", SANDHI, ""),
    26: (2, S, "yes", SANDHI, ""),
    27: (2, S, "yes", SANDHI, ""),
    28: (2, S, "yes", SANDHI, ""),
    29: (2, S, "yes", SANDHI, ""),
    30: (2, S, "yes", "Spelling only (a / ā).", ""),
    31: (2, S, "yes", "Spelling only (a / ā).", ""),
    32: (3, S, "yes", "Spelling only (doubled consonant).", ""),
    33: (4, S, "yes", SP_SAME, ""),
    34: (2, S, "yes", "Spelling only (doubled consonant).", ""),
    35: ("", "", "", "", ""),
    36: (2, S, "yes",
         "Differs from English: our termbase and text render patiṭṭhāho and paṭiggāho alike (ခိုင်မြဲစွာ စွဲကိုင်ခြင်း; the same list in ^1-1007 has paṭiggāho), so the reading reads the same in Burmese. Flag for the user.", ""),
    37: (2, S, "yes", SP_SAME, ""),
    38: (2, "ရုပ်သဘော ရှိ", "no", "rūpiya 'of material nature' is another word than rūpa 'matter'.", ""),
    39: (3, S, "yes", SANDHI, ""),
    40: (1, S, "yes", "Case ending only (cakkhu / cakkhuṃ).", ""),
    41: (1, S, "yes", SP_SAME, ""),
    42: (1, S, "yes", SP_SAME, ""),
    43: (1, S, "yes", SP_SAME, ""),
    44: (1, "လပိလက", "no",
         "lapilaka is an unknown taste word (English keeps it untranslated); written in Burmese script as a name. Flag for the user.", ""),
    45: (6, S, "yes", SP_SAME, ""),
    46: (3, S, "yes", SP_SAME, ""),
    47: (2, S, "yes", "Spelling only (-āyika / -āyita).", ""),
    48: (1, S, "yes", "uparima 'upper' is the same 'highest' here (of the arahant fruit); as English.", ""),
    49: (1, S, "yes", "Number only (rūpaṃ / rūpā); Burmese does not mark it.", ""),
    50: (2, S, "yes", SP_SAME, ""),
    51: (1, S, "yes", SP_SAME, ""),
    52: (1, S, "yes", SP_SAME, ""),
    53: (3, S, "yes", SP_SAME, ""),
    54: (3, "{L} ; {L}", "yes", "Spelling only; three forms of the same word.", ""),
    55: (2, S, "yes", "Spelling only (doubled consonant).", ""),
    56: (3, S, "yes", "Spelling only (nn / ṇṇ).", ""),
    57: (4, S, "yes", SP_SAME, ""),
    58: (2, S, "yes", "Gender only (nīvaraṇā / nīvaraṇāni); Burmese does not mark it.", ""),
    59: (10, S, "yes", "Spelling only (u / ū).", ""),
    60: (2, "ညီညွတ်သော", "no", "samaggatā 'united' is another word than sammaggatā 'gone rightly'.", ""),
    61: (2, S, "yes", SANDHI, ""),
    62: (2, S, "yes", SANDHI, ""),
    63: (3, "မျက်မှောက်ဘဝ၌ပင် သာယာစွာ နေထိုင်ခြင်း၏", "no", "'Of the happy dwelling' instead of 'of one dwelling happily'.", ""),
    64: (5, "တရားတို့ကို မှီ၍ အကြောင်း၊ အထောက်အပံ့ ဖြစ်ကြ၏", "no",
         "upādāya 'depending on' (termbase: မှီ၍) instead of uppādāya 'for the arising'; lemma widened to the clause because the Burmese note stands after the verb.", ""),
    65: (2, S, "yes", SP_SAME, ""),
    66: (1, S, "yes",
         "Differs from English: ca only adds 'and' to a two-member list that Burmese already joins (…နိဗ္ဗာန်လည်း); same sense. Flag for the user.", ""),
    67: (2, S, "yes", SANDHI, ""),
    68: (1, S, "yes", "Only the emphatic eva differs; same in Burmese.", ""),
}

p = H / f"inv-pi-{N}.tsv"
raw = p.read_bytes().decode("utf-8")
rows = list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
head = raw.split("\n", 1)[0].rstrip("\r").split("\t")
spec = SPEC[N]
assert len(spec) == len(rows), (len(spec), len(rows))
bad = []
for i, r in enumerate(rows):
    lem, oth, same, reason, foot = spec[i]
    keys = r["pali_keys"].split() if r["pali_keys"] != "heading" else []
    ds = [k for k in keys if k[0] == "d"]
    fs = [k for k in keys if k[0] == "f"]
    before = r["my_before"].replace("↩️", " ").rstrip()
    words = before.split()
    if ds:
        L = " ".join(words[-lem:]).lstrip("(“‘") if isinstance(lem, int) else lem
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
# keep every other column exactly
old = list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
fill = {"my_lemma", "my_other", "same_in_my", "reason", "my_footnote"}
assert all(o[h] == r[h] for o, r in zip(old, rows) for h in head if h not in fill)
p.write_bytes(out.encode("utf-8"))
print(N, "rows", len(rows), "d", sum(1 for r in rows if r["same_in_my"]), "same", sum(r["same_in_my"] == "yes" for r in rows),
      "different", sum(r["same_in_my"] == "no" for r in rows), "footnotes", sum(1 for r in rows if r["my_footnote"]))
