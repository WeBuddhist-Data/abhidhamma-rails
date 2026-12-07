"""Fill inv-pi-4.tsv: my_lemma, my_other, same_in_my, reason, my_footnote.
Spec per row index: (lemma, other, same, reason, footnote); "{L}" in other stands for the lemma, readings joined by " ; ".
usage: python -I -X utf8 -B fill_my_pi4.py
"""
import csv
import re
from pathlib import Path

H = Path(__file__).resolve().parent
S = "{L}"
SP = "Spelling only; reads the same in Burmese."
AN = "“အင်္ဂုတ္တရနိကာယ်”"
MN = "“မဇ္ဈိမနိကာယ်”"
EVA_NO = ("Differs from English (dropped there): the Burmese shows eva as သာ 'only'; the Thai reading ceva gives 'and' "
          "(…သည်လည်း), a slightly different statement. Flag for the user.")

SPEC = {
    0: ("ပစ္စေကဗုဒ္ဓါ", S, "yes", "Paccekasambuddha / paccekabuddha: two names of the same person, both ပစ္စေကဗုဒ္ဓါ.", ""),
    1: ("ရဟန္တာဖိုလ်ကို မျက်မှောက်ပြုရန်", "ရဟန္တာ ဖြစ်ရန်", "no", "'For arahantship' instead of 'for realizing the fruit of arahantship'.", ""),
    2: ("တုပြိုင်တတ်သူ", S, "yes", "Spelling only (ḷ / l).", ""),
    3: ("ပေါင်ခွင်နှင့် တူသော ပညာ ရှိသော ပုဂ္ဂိုလ်", S, "yes",
        "Spelling only (ucchaṅga / uccaṅgu); lemma includes ပုဂ္ဂိုလ် because the Burmese note stands after it.", ""),
    4: ("လေးစားကာ", S, "yes", "Compounding only (garuṃ katvā / garukatvā).", ""),
    5: ("ပြည့်စုံစွာ ကျင့်", S, "yes", "Spelling only (paripūra / paripūrī).", ""),
    6: ("အပြစ် နည်းသူ", S, "yes", "appavajja / appasāvajja both 'with little blame'; as English.", f"{AN} 4.135"),
    7: ("အကျယ် ရှင်းပြမှ သိသူ", S, "yes", "Spelling only (vipañcita / vipacita).", f"{AN} 4.133"),
    8: ("နွားလားနှင့် တူသော", S, "yes", "Spelling only (ī / i).", ""),
    9: ("အေးမြသူ", S, "yes", "Spelling only (ī / i).", ""),
    10: ("ကမ်းတစ်ဖက်သို့ ရောက်၍", S, "yes", "Sandhi only (pāraṅgato / pāragato).", ""),
    11: ("မှားယွင်းစွာလည်း ပြုမူ၏", S, "yes", "Spelling only (ārabhati / ārambhati).", ""),
    12: ("ဗိုလ်တို့၌", "ဖိုလ်တို့၌", "no", "phala 'fruits' is another word than bala 'powers'.", ""),
    13: ("ပြန်မလာမည့်သူ", S, "yes", "Agent noun / absolutive (anāgantā / anāgantvā); same 'not coming back' here, as English.", f"{AN} 4.171"),
    14: ("ပြန်လာသူ", "သောတာပန် သို့မဟုတ် သကဒါဂါမ်", "no", "'A stream-enterer or once-returner' instead of 'a returner'.", ""),
    15: ("ထိ၍", S, "yes", "Spelling only (phusitvā / phassitvā).", ""),
    16: ("ပညာ ရှိသော", S, "yes", "Ending only (-anto / -antā); same in Burmese.", ""),
    17: ("အပြည့်အဝ သိမြင်ခြင်းသို့ ရှေးရှုသူ", S, "yes", "Spelling only (n / ṇ).", ""),
    18: ("ကွယ်လွန်ခြင်းနှင့် နီးကပ်၍ဖြစ်စေ", S, "yes",
         "Compounding only (kālakiriyaṃ / kālaṃ kiriyaṃ); lemma widened to the clause because the Burmese note stands after it.", ""),
    19: ("စိတ်ဆိုးခြင်း၊ စိတ်ဆိုးထားသော အဖြစ်", S, "yes", "Spelling only (dussanā / dūsanā).", ""),
    20: ("ခိုင်ခိုင်မြဲမြဲ တည်ထားခြင်း", S, "yes", "Spelling only (aṭṭhapanā / āṭhapanā), as English.", "“ခွဲခြမ်းစိတ်ဖြာခြင်း” 891"),
    21: ("ကျေးဇူး ချေဖျက်ခြင်း၊ ကျေးဇူး ချေဖျက်ထားသော အဖြစ်", "{L} ; {L}", "yes", "Spelling only (makkhāyanā / makkhīyanā / makkhiyanā).", ""),
    22: ("သဝန်တိုမှု၊ သဝန်တိုခြင်း", S, "yes", "Spelling only (usūyā / ussuyā).", "“ခွဲခြမ်းစိတ်ဖြာခြင်း” 893"),
    23: ("ကောက်ကွေးခြင်း၊ ကောက်ကွေးသော အဖြစ်", "ကြမ်းတမ်းခြင်း၊ ကြမ်းတမ်းသော အဖြစ်", "no",
         "kakkhaḷatā 'hardness' (termbase ကြမ်းတမ်းခြင်း) is another word than kakkaratā 'crookedness'.",
         "“အသေးစား အကြောင်းအရာများကို ခွဲခြမ်းစိတ်ဖြာခြင်း”၏ နှစ်မျိုးတွဲ အကျယ် ဖော်ပြချက်၌လည်း ဤနည်းတူ"),
    24: ("စုစည်း၍ မယူနိုင်ခြင်း၊ နက်နက်နဲနဲ မသက်ဝင်နိုင်ခြင်း", S, "yes", "Spelling only (ṅ / ṃ, ṇ / n).", ""),
    25: ("ကောင်းစွာ ပြုသော ကံ၊ ဆိုးစွာ ပြုသော ကံတို့၏", S, "yes", "Spelling only (sukata / sukaṭa).", ""),
    26: ("မှန်ကန်စွာ ရောက်ရှိသော", "ညီညွတ်သော", "no", "samaggatā 'united' is another word than sammaggatā 'gone rightly' (as pi-1).", ""),
    27: ("ပြောင်းပြန် စွဲကိုင်ခြင်း", S, "yes", "Spelling only (vipariyāsa / vipariyesa).", "ပုဒ်၏ ဖြစ်ပုံကို စဉ်းစားရမည်"),
    28: ("ပစ္စေကဗုဒ္ဓါတို့", S, "yes",
         "Number only (Paccekasambuddhā / paccekabuddho), the class named in a coordination with a plural verb; same sense, as English.", ""),
    29: ("အခြားသူကို ရောင့်ရဲစေသူလည်း ဖြစ်၏",
         "အခြားသူကို ရောင့်ရဲစေသူလည်း ဖြစ်၏၊ ဤပုဂ္ဂိုလ်ကို “ရောင့်ရဲပြီးသူ”ဟု ခေါ်သည်", "no",
         "The reading adds ayaṃ vuccati puggalo titto 'this person is called satisfied' (the text's closing frame).", ""),
    30: ("ထို့အတူပင်", S, "yes", "Only the final niggahīta differs (evamevaṃ / evameva).", ""),
    31: ("လာလော့ အချင်း", S, "yes", "Sandhi only (ehambho / ehi bho), 'come, good man'.", f"{MN} 1.440၊ {AN} 3.28"),
    32: ("ခိုင်ခိုင်မာမာ ဆန့်ကျင်၏", S, "yes", "Spelling only (tth / ṭṭh).", f"{AN} 3.25"),
    33: ("အိုးခြမ်းကွဲဖြင့်ဖြစ်စေ", S, "yes", "Spelling only (kaṭhalā / kathalā), 'potsherd'.", f"အိုးခြမ်းကွဲဖြင့် (အဋ္ဌကထာ)၊ {AN} 3.25"),
    34: ("ပြည်ယို", S, "yes", "āsavaṃ deti / assavanoti both 'discharges'; as English.", ""),
    35: ("တရား နာကြားရန်", "{L} ; {L}", "yes",
         "MISPLACED, flag for the user: the Burmese word order puts the dhammassavanāya note before the gato/gantvā note, "
         "so by position d36 (gantā 'goes') stands after တရား နာကြားရန် (the words of d37) and d37 after ကျောင်းသို့ ခဏခဏ သွားသူ "
         "(the words of d36). Both read the same in Burmese (gantā / gato / gantvā all 'goes', as English), so the track copy drops both; "
         "only the AI_translation file shows the crossed places.", ""),
    36: ("ကျောင်းသို့ ခဏခဏ သွားသူ", S, "yes",
         "Spelling only (ṇ / n). MISPLACED with d36 (see there): its words တရား နာကြားရန် stand before the d36 marker.", ""),
    37: ("မှောက်ထားသော အိုး", S, "yes", "Spelling only (kk / k); lemma includes အိုး because the Burmese note stands after it.", f"{AN} 3.30"),
    38: ("နှမ်း၊ ဆန်", S, "yes", "Compounding only (tilā taṇḍulā / tilataṇḍulā).", f"{AN} 3.30"),
    39: ("မြေပေါ်ရှိ", S, "yes", "Spelling only (th / ṭh).", ""),
    40: ("ညီညွတ်စွာ ပေါင်းစည်းသည်သာ", "ညီညွတ်စွာ ပေါင်းစည်းသည်လည်း", "no", EVA_NO, f"{AN} 3.133"),
    41: ("ပြန်လည် ဆက်စပ်သည်သာ", "ပြန်လည် ဆက်စပ်သည်လည်း", "no", EVA_NO, f"{AN} 3.133"),
    42: ("ဝမ်းမြောက်စွာ ဆက်ဆံသည်သာ", "ဝမ်းမြောက်စွာ ဆက်ဆံသည်လည်း", "no", EVA_NO, f"{AN} 3.133"),
    43: ("ထိုသူသည် အကြင်သူတို့၏", S, "yes",
         "All editions lack the pronoun so 'he'; the subject is understood from the sentence, same sense in Burmese, as English.", f"{AN} 3.100"),
    44: ("လက်ခံ", S, "yes", "Spelling only (paṭiggaṇhāti / patigaṇhāti).",
         "“ရူပသိဒ္ဓိ ဋီကာ”နှင့်ကား ညီ၏"),
    45: ("ဆက်လက် ဖြစ်ပွားနေလိမ့်မည်", S, "yes", "Spelling only (pavattinī / pavattanī), as English.", f"{AN} 3.26"),
    46: ("ပညတ်၏", S, "yes", "Spelling only (a / ā).", ""),
    47: ("", "", "", "Bare reading pisuṇāvāco (decisions 13a), spelling only: rendered as the text has it.",
         "ကုန်းတိုက်သော စကားကို ပြောသူ"),
    48: ("ကြမ်းတမ်းသော စကားကို ပြောသူ", S, "yes", "Spelling only (a / ā).", "“ဒီဃနိကာယ်” 3.115"),
    49: ("မိစ္ဆာဒိဋ္ဌိ ရှိသူ", S, "yes", "Spelling only (i / ī).", ""),
    50: ("သမ္မာဒိဋ္ဌိ ရှိသူ", S, "yes", "Spelling only (i / ī).", ""),
    51: ("သင့်လျော်သော ဉာဏ်ပေါ်မှု ရှိ၍ လျင်မြန်သော ဉာဏ်ပေါ်မှု မရှိသူ", S, "yes",
         "Spelling only (ppaṭibhāno / paṭibhāṇo); lemma is the whole name because the Burmese note stands after it.", f"{AN} 4.132"),
    52: ("", "", "", "Bare reading pakkavaṇṇī (decisions 13a), spelling only: rendered as the text has it.",
         "မှည့်သော အဆင်း ရှိသော"),
    53: ("စိမ်းသော အဆင်း ရှိသော သရက်သီး", S, "yes",
         "Spelling only (i / ī); lemma includes သရက်သီး because the Burmese note stands after it.", f"{AN} 4.105"),
    54: ("ကွေးခြင်း", S, "yes", "Spelling only (m / mm).", ""),
    55: ("နွားလား", S, "yes", "Spelling only (balībaddā / balibaddhā).", ""),
    56: ("မိမိ အုပ်ရှိ နွားတို့ကို ကြမ်းကြုတ်၍", S, "yes", "saka- / sa- both 'own'; same 'fierce to its own herd', as English.", f"{AN} 4.108"),
    57: ("မြွေဆိုး", S, "yes", "Spelling only (ī / i).", ""),
    58: ("ခဏခဏ အမျက်ဒေါသ မထွက်", S, "yes", "naheva kho / neva kho, both 'not'; the Burmese negation is in the verb, same.", f"{AN} 4.110"),
    59: ("ပရနိမ္မိတဝသဝတ္တီ နတ်တို့", S, "yes", "Compounding only.", ""),
    60: ("ဝါးရက်သမား အမျိုး", S, "yes", "Spelling only (n / ṇ).", ""),
    61: ("ဆင်းရဲသော", S, "yes", "Spelling only (l / ḷ).", "“အင်္ဂုတ္တရနိကာယ်”ကို ကြည့်ပါ"),
    62: ("ဂုဏ်သတင်း ဆောင်ယူချက်", S, "yes", "Suffix only (hārikāya / hāriyā); same in Burmese.", ""),
    63: ("လက်ကို လျက်သူ", S, "yes", "Spelling only (p / v).", ""),
    64: ("ဒယ်အိုး၏ နှုတ်ခမ်းမှ", S, "yes", "Spelling only (ḷ / l).", f"{MN} 2.7"),
    65: ("နှစ်ရက်ခြား", S, "yes", "Spelling only (dvīhika / dvāhika).", ""),
    66: ("ဇီးကွက် အတောင်ကိုလည်း", S, "yes", "Spelling only (ū / u).", ""),
    67: ("ညနေ အပါအဝင် နေ့စဉ် သုံးကြိမ်", S, "yes", "Sandhi only (sāya / sāyaṃ).", f"{MN} 2.7"),
    68: ("ဘိသိက်ခံ", S, "yes", "muddhāvasitta / muddhābhisitta both 'head-anointed'; as English.", ""),
    69: ("အဆောင်သစ်", "{L} ; ယဇ်ပူဇော်ရာ အဆောင်သစ်", "no",
         "Thai santāgāra is a spelling of 'hall' (same); Sri Lankan yaññāgāra 'sacrificial hall' differs; as English.", ""),
    70: ("ကြမ်းသော သမင်သားရေ", "ခွာ ပါသော သမင်သားရေ", "no", "khurājina 'antelope hide with the hooves' instead of 'rough antelope hide'.", ""),
    71: ("ကုတ်လျက်", S, "yes", "Spelling only (kaṇḍuva / kaṇḍūya).", ""),
    72: ("(ယဇ်အတွက် မြင်း ဤမျှကို သတ်ကြစေ)", "( )", "no",
         "Omission: the Sri Lankan edition lacks the clause. The Burmese note's tail (likewise in the Kandaraka sutta) has no footnote in the Pāli root.", ""),
    73: ("ယဇ်ခင်းရန် မြက် ဤမျှကို ရိတ်ကြစေ”ဟု", S, "yes",
         "barihisa / parihiṃsa, a spelling of the same word 'for the strewing', as English; lemma widened to the clause because the Burmese note stands after ”ဟု.",
         f"{MN} 2.9"),
    74: ("ဝေးကွာစွာ ကျင့်သူ", "ထိုအမှုကို မကျင့်သူ", "no", "anācārī 'not engaging in it' instead of ārācārī 'living apart'; as English.", ""),
    75: ("တံစိုး ယူခြင်း၊ လှည့်ဖြားခြင်း၊ ကောက်ကျစ်ခြင်း၊ ကွေ့ဝိုက်သော နည်းလမ်း", S, "yes",
         "Spelling only (sāciyoga / sāviyoga), 'crooked means'.", ""),
    76: ("", "", "", "Footnote as in the Burmese note.",
         f"{MN} 2 ကန္ဒရကသုတ်နှင့် {AN} 1 အတ္တန္တပသုတ်ကိုလည်း ကြည့်ပါ"),
    77: ("ထိနမိဒ္ဓကို", S, "yes", "Spelling only (i / ī).", ""),
    78: ("တရားကို သိ၍ တရားနှင့် လျော်သော တရားကို ကျင့်ကြံသူ", "{L} ; {L}", "yes",
         "The readings repeat the negation na on each member; the Burmese negation မဟုတ် after the note already covers the whole clause, same sense, as English.", ""),
    79: ("မှားယွင်းစွာ ပြုမူခြင်းမှ ဖြစ်သော", S, "yes", "Spelling only (mbh / bbh).", f"{AN} 5.142"),
    80: ("ဤသူက", S, "yes", "Only the particle pana differs; the Burmese does not show it, as English.", f"{AN} 5.141"),
    81: ("ခိုင်ခိုင်မာမာ မရပ်တည်နိုင်", S, "yes", "Spelling only (nth / tth).", f"{AN} 5.141"),
    82: ("ကြွေးကြော်သံကိုပင်", "{L} ; {L}", "yes", "ussāraṇa / ussādana, forms of the same word 'war-shout' here; as English.", f"{AN} 5.141"),
    83: ("ဆက်လက် မထိန်းသိမ်းနိုင်", S, "yes", "sandhāretuṃ / santānetuṃ both 'keep up' here; as English.", f"{AN} 5.75"),
    84: ("ထုတ်ဖော်၍", S, "yes", "Spelling only (i / ī).", ""),
    85: ("ကိုယ်တိုင်", S, "yes", "Only the emphatic yeva differs; the Burmese does not show it.", ""),
    86: ("", "", "", "Commentary reading (decisions case 7) translated: ūhasati / uhasati 'smiles'.",
         f"ပြုံးရယ်၏ (အဋ္ဌကထာ)၊ {AN} 5.75"),
    87: ("အလိုနည်းခြင်းကိုသာ", S, "yes", "appicchatā / appiccha, abstract or adjective, same 'having few wishes'; as English.", f"{AN} 5.181"),
    88: ("ဤမျှဖြင့် လုံလောက်ခြင်းကိုသာ", S, "yes", "Spelling only (tth / ṭṭh).", ""),
    89: ("အကြီးမှူးလည်း", S, "yes", "mokkha here a short form of pāmokkha 'chief'; as English.", ""),
    90: ("ထောပတ်", S, "yes", "Spelling only (navanīta / nonīta), 'butter'.", ""),
    91: ("ဒုက္ခ၏ အဆုံးကို ပြုသူ", S, "yes", "dukkhassantakaro hoti / dukkhassantaṃ karoti, both 'makes an end of suffering'; as English.",
         "နောက်တွင်လည်း ဤနည်းတူ"),
    92: ("ကောင်း၏", S, "yes", "Spelling only (sādhu / sāhu), 'good'.", "နေရာ သုံးခုလုံး၌လည်း ဤနည်းတူ"),
    93: ("ဝီရိယသည်", S, "yes", "Spelling only (ī / i).", ""),
    94: ("ရဟန္တာဖိုလ်ကို မျက်မှောက်ပြုရန်", "ရဟန္တာ ဖြစ်ရန်", "no", "'For arahantship' instead of 'for realizing the fruit of arahantship' (as d2).", f"{AN} 8.59"),
}

p = H / "inv-pi-4.tsv"
raw = p.read_bytes().decode("utf-8")
rows = list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
old = [dict(r) for r in rows]
head = raw.split("\n", 1)[0].rstrip("\r").split("\t")
assert len(SPEC) == len(rows), (len(SPEC), len(rows))
bad = []
for i, r in enumerate(rows):
    lem, oth, same, reason, foot = SPEC[i]
    keys = r["pali_keys"].split() if r["pali_keys"] != "heading" else []
    ds = [k for k in keys if k[0] == "d"]
    fs = [k for k in keys if k[0] == "f"]
    before = re.sub(r"\s+", " ", r["my_before"].replace("↩️", " ")).rstrip()
    if ds:
        L = lem
        if not L or not before.endswith(L):
            bad.append((i, "lemma not a suffix", L, before[-50:]))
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
fill = {"my_lemma", "my_other", "same_in_my", "reason", "my_footnote"}
assert all(o[h] == r[h] for o, r in zip(old, rows) for h in head if h not in fill)
nl = "\r\n" if "\r\n" in raw else "\n"
out = "\t".join(head) + nl + "".join("\t".join(r[h] for h in head) + nl for r in rows)
p.write_bytes(out.encode("utf-8"))
print("pi-4 rows", len(rows), "d rows", sum(1 for r in rows if r["same_in_my"]), "same", sum(r["same_in_my"] == "yes" for r in rows),
      "different", sum(r["same_in_my"] == "no" for r in rows), "footnotes", sum(1 for r in rows if r["my_footnote"]))
