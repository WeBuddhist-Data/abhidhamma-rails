"""Fill inv-pi-5.tsv: my_lemma, my_other, same_in_my, reason, my_footnote.
D: row index -> (lemma, other, same, reason)   lemma: int = that many words from the end of my_before (↩️ dropped), or a string
                                               other: "{L}" = the lemma; one per ༼…༽ group joined by " ; "
F: row index -> footnote text (rows with an f key); rows not listed take the Burmese note without its brackets.
FR: row index -> reason for a footnote change.
usage: python -I -X utf8 -B fill_my_pi5.py
"""
import csv
import re
from pathlib import Path

H = Path(__file__).resolve().parent
S = "{L}"
SP = "Spelling only; reads the same in Burmese."
SA = "Sandhi or compounding only; reads the same in Burmese."
TI = "Only the quotative -ti differs; Burmese does not show it."
EVA = "Only the particle eva / ca differs; same sense in Burmese, as English."
NA = "The reading adds the negation na: 'not abandon' instead of 'abandon'; as English."
NAJ = "Only the quotative -ti of the editor's suggestion differs; same sense in Burmese, as English."
WIDE = " Lemma widened to the end of the clause because the Burmese note stands there."
DASH = (" The Burmese note stands after a dash that the Pāli definition does not have, so the lemma cannot reach back to"
        " the variant word without a dash (dash rule)")
EU = "နောက်တွင်လည်း ဤနည်းတူ"
EUR = "Footnote evamuparipi worded as in the other books (the note had «အထက်၌ / အောက်၌လည်း ဤနည်းတူ», 'above / below')."
AT = "အဋ္ဌကထာကို ကြည့်ပါ"
AN = "အစဉ်အတိုင်း အမေးသာ ဖြစ်သည်"
PU = "ရှေ့ အမေးတို့နှင့် နှိုင်းယှဉ်ရမည်"
SN = "“သံယုတ္တနိကာယ်”"
MN = "“မဇ္ဈိမနိကာယ်”"
AG = "“အင်္ဂုတ္တရနိကာယ်”"
RD = "Footnote: the sutta / commentary reading translated into Burmese, source kept as the note gives it (the note had it in Roman Pāli)."

D = {
    1: ("အမှန်တကယ် အဆုံးစွန် အနက်အားဖြင့် တွေ့ရသလော", S, "yes", "Spelling only (ttha / ṭṭha)." + WIDE),
    2: (1, S, "yes", "Only the particle ca differs (no ca vata re / no vata re); same sense in Burmese."),
    4: (1, S, "yes", "Case only (tava / tvaṃ, both the opponent addressed); same sense in Burmese, as English."),
    6: (3, S, "yes", EVA),
    7: (1, S, "yes", SP),
    8: (3, S, "yes", EVA),
    10: (1, "အညာတာဝိန္ဒြေကိုလည်း", "no", "aññātāvindriya 'the faculty of one who has final knowledge' replaces aññindriya; as English."),
    12: (1, S, "yes", SP),
    14: (1, S, "yes", SP),
    15: ("နှစ်ဆယ့်နှစ်ပါးကို မှီ၍", S, "yes", "Genitive plural / singular of the number only; same 'twenty-two' in Burmese." + WIDE),
    16: (1, S, "yes", "Only the emphatic eva differs (Burmese ပင်); same sense, as English."),
    17: ("( )", "(ဟုတ်ပါသည်)", "no", "Omission: the editor supplies the answer 'Yes'; as English."),
    19: (2, S, "yes", SP),
    24: (1, "{L} ; {L}", "yes", SP),
    30: ("ဥပမာ", S, "yes", "Only the particle hi / pi differs; same 'just as' in Burmese."),
    31: (1, S, "yes", SP + " (sammuti / sammati)."),
    35: ("ဤ", S, "yes", "Only the particle pi differs (yampidaṃ / yamidaṃ); same 'this' in Burmese."),
    38: (1, S, "yes", SP + " (thina / thīna)."),
    39: (2, S, "yes", SP),
    40: ("“ရဟန္တာသည် ရဟန္တာ အဖြစ်မှ ဆုတ်ယုတ်သည်”", S, "yes",
         "Only the particle ca differs (no ca vata re / no vata re); same sense." + DASH + ", so the lemma is the quoted statement."),
    41: ("( )", "(ဟုတ်ပါသည်)", "no", "Omission: the Cambodian edition has the answer 'Yes'; as English."),
    42: (1, "မဆုတ်ယုတ်သလော", "no", "The reading adds the negation: 'does not fall away'; as English."),
    43: (1, S, "yes", SP + " (name)."),
    45: (1, S, "yes", SP + " (name: Mahākoṭṭhika / Mahākoṭṭhita)."),
    50: (1, S, "yes", SP + " (l / ḷ)."),
    51: (2, S, "yes", SP),
    52: (2, "အသညသတ်", "no", "asaññasatta 'beings without perception' (the text's အသညသတ်) instead of 'beings with perception'; as English."),
    53: (2, "အသညသတ်", "no", "asaññasatta 'beings without perception' instead of 'beings with perception'; as English."),
    54: (2, "အသညသတ်", "no", "asaññasatta 'beings without perception' instead of 'beings with perception'; as English."),
    56: (1, S, "yes", TI),
    57: (3, S, "yes", "Compound and noun only (idhaparinibbāyī without puggalo); same 'one who attains final release here'."),
    58: (2, S, "yes", SA),
    59: (2, S, "yes", SA),
    60: (2, S, "yes", SA),
    61: (3, S, "yes", SA),
    62: ("(တစ်စိတ်တစ်ဒေသ မျက်မှောက်ပြုရမည့် အရာကို မျက်မှောက်ပြုပြီး၊)", "( )", "no", "The editor would drop the bracketed clause; as English."),
    64: (1, S, "yes", SP + " (abhabba / abhabbo)."),
    68: (2, S, "yes", SP + " (sandhi of karuṇā + adhimuttā)."),
    71: (1, S, "yes", TI + " (as English)."),
    72: (1, "မစွန့်ပယ်သလော", "no", NA),
    73: (1, "မစွန့်ပယ်သလော", "no", NA),
    74: (1, "မစွန့်ပယ်သလော", "no", NA),
    75: (1, "မစွန့်ပယ်သလော", "no", NA),
    76: (1, "မစွန့်ပယ်သလော", "no", NA),
    77: (1, "မစွန့်ပယ်သလော", "no", NA),
    78: (1, "မစွန့်ပယ်သလော", "no", NA),
    79: (1, "မစွန့်ပယ်သလော", "no", NA),
    80: (1, S, "yes", NAJ),
    81: (1, S, "yes", NAJ),
    82: (1, "မစွန့်ပယ်သလော", "no", NA),
    83: (1, "မစွန့်ပယ်သလော", "no", NA),
    84: (1, S, "yes", NAJ),
    85: (1, S, "yes", NAJ),
    93: (4, S, "yes", SA + WIDE),
    94: ("အကျိုး မရှိသော အတိတ် တရားတို့ – ထိုအရာတို့ ရှိသလော",
         "အကျိုး မရင့်ကျက်သေးသော အတိတ် တရားတို့ ထိုအရာတို့ မရှိသလော", "no",
         "'Past states whose result has not ripened, do they not exist?' instead of 'past states without result, do they exist?'; as English (the reading has no dash)."),
    95: ("ထိုအရာတို့ မရှိသလော",
         "အကျိုး ရင့်ကျက်ပြီးသော အတိတ် တရားတို့ ထိုအရာတို့ မရှိသလော ; အကျိုး မရင့်ကျက်သေးသော အတိတ် တရားတို့ ထိုအရာတို့ မရှိသလော",
         "no", "'Whose result has ripened' / 'has not ripened' instead of 'without result'; as English." + DASH
         + ", so the lemma is only the end of the question and each reading gives the whole clause. Flag for the user."),
    96: ("ထိုအရာတို့ မရှိသလော", "အကျိုး မရှိသော အတိတ် တရားတို့ ထိုအရာတို့ မရှိသလော", "no",
         "'Without result' instead of 'whose result has not ripened'; as English." + DASH
         + ", so the lemma is only the end of the question and the reading gives the whole clause. Flag for the user."),
    97: ("တရားတို့ – ထိုအရာတို့", "ချုပ်ငြိမ်းပြီးသော တရားတို့ ထိုအရာတို့", "no",
         "The reading adds niruddhā 'which have ceased'; as English."),
    98: ("ထိုအရာတို့ ရှိသလော", "ချုပ်ငြိမ်းပြီးသော အကျိုး မရင့်ကျက်သေးသော အတိတ် တရားတို့ ထိုအရာတို့ ရှိသလော", "no",
         "'Whose result has not ripened' instead of 'without result'; as English." + DASH
         + ", so the lemma is only the end of the question and the reading gives the whole clause. Flag for the user."),
    99: ("ထိုအရာတို့ မရှိသလော",
         "ချုပ်ငြိမ်းပြီးသော အကျိုး ရင့်ကျက်ပြီးသော အတိတ် တရားတို့ ထိုအရာတို့ မရှိသလော ; ချုပ်ငြိမ်းပြီးသော အကျိုး မရင့်ကျက်သေးသော အတိတ် တရားတို့ ထိုအရာတို့ မရှိသလော",
         "no", "'Whose result has ripened' / 'has not ripened' instead of 'without result'; as English." + DASH
         + ", so the lemma is only the end of the question and each reading gives the whole clause. Flag for the user."),
    100: ("ထိုအရာတို့ မရှိသလော", "ချုပ်ငြိမ်းပြီးသော အကျိုး မရှိသော အတိတ် တရားတို့ ထိုအရာတို့ မရှိသလော", "no",
          "'Without result' instead of 'whose result has not ripened'; as English." + DASH
          + ", so the lemma is only the end of the question and the reading gives the whole clause. Flag for the user."),
    104: (4, "အတိတ်နှင့် အနာဂတ်တို့၌ အစိတ်အပိုင်း", "no", "'A part in the past and future' instead of 'past and future, well divided'; as English."),
    105: ("မေထုန်ကို ဖြစ်စေရာ၊ သားသမီးတို့ဖြင့် ကျဉ်းကျပ်သော အိပ်ရာ၌ နေရာ၊ ကာသိ စန္ဒကူးကို ခံစားရာ၊ ပန်း၊ နံ့သာ၊ နံ့သာပျောင်းကို ဆောင်ရာ၊ ရွှေ ငွေကို သာယာရာသလော",
          S, "yes", "methunaṃ dhammaṃ only makes explicit what မေထုန် already says; as English." + WIDE),
    106: (1, S, "yes", "ye te / ye keci: Burmese အကြင်သူတို့ reads 'those who' and 'whoever' alike; English drops it too."),
    108: (2, "{L} ; {L}", "yes", SP + " (jānato / jānatā / jānatvā + ahaṃ)."),
    112: (1, S, "yes", SP + " (ū / u)."),
    116: (2, "{L} ; {L}", "yes", SP + " (tth / t / tt)."),
    118: (1, "မသွား ; မကြိုးစား", "no", "gamissāmi 'I shall not go' and samīhāmi 'I do not strive' instead of 'I shall not be able'; as English."),
    119: (1, "တစ်စုံတစ်ရာကိုမျှ", "no", "kiñci 'anything' instead of kañci 'anyone'; as English."),
    121: ("ဝိတက်နှင့် ဝိစာရ ရှိသည်”၊ ထိုသူ၌ နှုတ်ဖြင့် စကား ထွက်ခြင်း ရှိသလော", S, "yes", TI + WIDE),
    127: (1, S, "yes", SP + " (ḍ / ṭ)."),
    131: (1, "{L} ; {L}", "yes", "Other forms of the same future 'will dwell'; as English."),
    133: ("ဘုရားရှင်၏ သွေးကို ထွက်စေသူသည်… သံဃာကို သင်းခွဲသူသည် ဒုက္ခဟူသော စကားကို ပြောသည်၊ သံဃာကို သင်းခွဲသူသည် မဂ်ကို ပွားများသလော",
          S, "yes", "ruhira / lohita are two words for 'blood'; same 'one who sheds a Buddha's blood', as English." + WIDE),
    135: (1, S, "yes", "yamidaṃ / yadidaṃ, both 'that which'; as English."),
    139: (3, "သို့ဖြစ်လျှင် ; သို့ဖြစ်လျှင် ဤသို့ မဆိုသင့်", "no", "'In that case' alone, and 'in that case it should not be said'; as English."),
    141: (1, "ထိုးဖောက်၍ သိပြီ", "no", "paṭividdho 'penetrated' (termbase ထိုးဖောက်၍ သိ…) instead of 'obtained'; as English."),
    143: (3, "သို့ဖြစ်လျှင် ဤသို့ မဆိုသင့်", "no", "'In that case it should not be said'; as English."),
    158: (8, S, "yes", "Only the particle pi differs; same sense, as English." + WIDE),
    160: (8, "သညာ ရှိသော စိတ်သည် လွတ်မြောက်သည်၊ ပညာနှင့် စိတ် နှစ်ပါးစလုံး လွတ်မြောက်ကြသလော", "no",
          "sasaññaṃ 'with perception' instead of sapaññaṃ 'with wisdom'; as English." + WIDE),
    162: (3, "သို့ဖြစ်လျှင် ; သို့ဖြစ်လျှင် ဤသို့ မဆိုသင့်", "no", "'In that case' alone, and 'in that case it should not be said'; as English."),
    164: (8, S, "yes", SP + " (ṇṇ / nn)." + WIDE),
    166: (7, S, "yes", SA + WIDE),
    169: (6, S, "yes", SP + " (kiñci / kañci kāle, 'at some time')." + WIDE),
    170: (9, "သညာ ရှိသည်လည်း မဟုတ်၊ သညာ မရှိသည်လည်း မဟုတ်သော နယ်ပယ်၌ ဤသို့ ဆိုသင့်သလော", "no",
          "The editor drops the negation: 'should it be said'; as English."),
    171: ("“ဝေဒနာ”ဟူ၍ဖြစ်စေ၊ “ဝေဒနာ မဟုတ်”ဟူ၍ဖြစ်စေ", S, "yes",
          "Case only (dative / nominative of 'neither-painful-nor-pleasant feeling'); same in Burmese." + DASH + ", so the lemma is the end of the question."),
    173: (4, S, "yes", SP + " (kapiñjara / kapiñjala)."),
    174: (2, "အဝါရောင် ဆံထုံးကို", "no", "pītavaṇṭa- 'a yellow hair ornament' instead of 'a colourful one'; as English."),
    175: (5, "တည်ကြည်လျက် ဥပေက္ခာ ခြောက်ပါးတို့ ထင်ရှား တည်နေကြသလော", "no",
          "samāhito 'concentrated' (termbase တည်ကြည်…) instead of samohito 'joined with'; as English." + WIDE),
    177: (2, S, "yes", "anaññā / na aññā, both 'no other'; as English."),
    181: (1, S, "yes", SP + " (andhī / andha), 'blind'."),
    182: (1, S, "yes", "Another form (aorist) of the same verb 'beat'; English reads it the same."),
    183: ("”", S, "yes", SP + " The note stands after the closing quote, behind the note of d101, so the only suffix the lemma can be is the quote mark. Flag for the user."),
    185: ("ထိုဒုက္ခ ဖြစ်ပေါ်ခြင်း", S, "yes", "Gender only (dukkhasamudayaṃ / dukkhasamudayo); Burmese does not mark it."),
    186: (2, S, "yes", "Gender only (dukkhanirodhaṃ / dukkhanirodho); Burmese does not mark it."),
    188: (3, S, "yes", SA),
    190: (1, S, "yes", SP + " (paṭuppanna / paccuppanna)."),
    191: ("“ပစ္စုပ္ပန်ကို သိသော ဉာဏ်အကြောင်း ဆွေးနွေးချက်”", "“ပစ္စုပ္ပန်အကြောင်း ဆွေးနွေးချက်”", "no",
          "Title without 'knowledge': 'the discussion of the present'; as English."),
    194: (1, "လှံကို", "no", "The editor suggests sattiṃ 'spears' for iddhiṃ; as English."),
    195: (1, S, "yes", "Only the emphatic eva differs; same sense, as English."),
    197: ("“ပထဝီဓာတ်သည် မြင်နိုင်သော အရာ ဖြစ်သည်”", S, "yes",
          "passati / passasi: 'one sees' / 'you see'; the Burmese clause «… မြင်လျှင်» has no subject, so it reads the same." + DASH + ", so the lemma is the quoted statement. Differs from English's wording, but English drops it too."),
    198: (4, S, "yes", SP + " (i / ī)." + WIDE),
    199: (2, S, "yes", SA),
    202: (5, S, "yes", "phassasika / phassika, two forms of the same word 'contact-associated'; as English." + WIDE),
    203: (5, S, "yes", "anottappāsika / anottappika, two forms of the same word; as English." + WIDE),
    207: (2, S, "yes", SP + " (b / p)."),
    210: (2, "{L} ; {L}", "yes", "Other forms of the same 'not adverting'; as English."),
    211: (1, S, "yes", "Sandhi only (khippañhi veti / khippaṃhaveti), 'quickly passes away'."),
    215: (2, S, "yes", SP + " (kayākaya / kayakkaya)."),
    218: (10, S, "yes", "āvajjanā / āvaṭṭanā, both 'adverting'; as English." + WIDE),
    221: (1, "{L} ; {L}", "yes", SP + " (name)."),
    222: (1, "အမှန်ပင် ဤသို့လည်း မဆိုသင့် ; အမှန်ပင် ဤသို့ မဆိုသင့်", "no",
          "'Surely you must not say' instead of 'surely you must say'; as English. The Burmese verb ဆိုသင့်သည် stands after the note, so each reading carries the negated verb. Flag for the user."),
    225: (2, "အရူပဓာတ်၌", "no", "arūpadhātu 'the immaterial realm' (standard term အရူပဓာတ်) instead of the fine-material realm; as English."),
    226: (2, "အရူပဓာတ်၌", "no", "arūpadhātu 'the immaterial realm' (standard term အရူပဓာတ်) instead of the fine-material realm; as English."),
    237: (1, "ဤသို့ မဆိုသင့်ပါ", "no", "'That should not be said' instead of 'Yes'; as English."),
    238: (3, "{L} ; {L}", "yes", "Other forms of the same compound 'the deed of matricide'; as English."),
    242: (2, "{L} ; {L}", "yes", "Other forms of the same 'not adverting'; as English."),
    244: ("သေချာသော လမ်းကြောင်း၊ အကျုံးဝင်ခြင်း၊ လားရာ၊ အကျိုးကျေးဇူးနှင့် ချုပ်ငြိမ်းခြင်း",
          "သေချာသော လမ်းကြောင်း၊ အကျုံးဝင်ခြင်း၊ လားရာ၊ အကျိုးကျေးဇူး၊ ခန္ဓာ ငါးပါး ရှိသော ဘဝ ရှိခြင်း၊ ချုပ်ငြိမ်းခြင်း၊ မဂ်နှင့် ပြည့်စုံသူ၏ ခန္ဓာ ငါးပါး ရှိသော ဘဝ ; "
          "သေချာသော လမ်းကြောင်း၊ အကျုံးဝင်ခြင်း၊ လားရာ၊ အကျိုးကျေးဇူး၊ ခန္ဓာ ငါးပါး ရှိသော ဘဝ ရှိခြင်း၊ မဂ်နှင့် ပြည့်စုံသူ၏ ခန္ဓာ ငါးပါး ရှိသော ဘဝ မဟုတ်ခြင်း",
          "no", "Longer wordings of the summary verse (five-aggregate existence, the one possessing the path); as English."),
    246: ("“ဣ”ဟူ၍လည်း", S, "yes", SP + " (the syllable i / ī)."),
    247: ("“ဒု”ဟူ၍လည်း", S, "yes", SP + " (the syllable du / dū)."),
    249: (2, S, "yes", SP + " (bbh / bh)."),
    250: (2, "အနှစ် မရှိသော ; ဆင်းရဲကို ဖြစ်ပေါ်စေသော", "no",
          "nissārāni 'without substance' and dukkhudrayāni 'yielding suffering' instead of 'fraught with anguish'; as English."),
    252: (1, S, "yes", SP + " (rattindiva / rattidiva)."),
    254: (2, "{L} ; အသံအတိုင်း", "no", "yattha saddo reads the same 'where the sound is'; the editor's yathāsaddaṃ 'according to the sound' differs; as English."),
    258: (2, S, "yes", "asabyākato is taken as another form of the same 'irreverently, keeping it on the left'; English reads it the same. Not certain."),
    260: (4, S, "yes", SP + " (kapiñjara / kapiñjala)."),
    264: (1, S, "yes", "bhetvāna / bhinditvā, two forms of 'having split'."),
    266: (1, S, "yes", "abhidakkhiṇaṃ / padakkhiṇaṃ, both 'keeping it on the right'."),
    267: (1, S, "yes", "paṭivinetvā / paṭivinodetvā, both 'having removed'; as English."),
    271: (2, "{L} ; {L}", "yes", "Other forms of the same 'not adverting'; as English."),
    272: (1, S, "yes", SP + " (pesi / pesī)."),
    273: (1, "{L} ; {L}", "yes", "Other forms (middle / active) of the same 'comes forth'."),
    285: (6, S, "yes", SP + " (b / p)."),
    290: (4, S, "yes", SP + " (upādāya- / upādā-rūpa)."),
    291: (3, S, "yes", SP + " (the editor's ādhipacca-…-ika)."),
    292: (1, S, "yes", "padakkhiṇaṃ, the same 'keeping it on the right'."),
    293: (1, "{L} ; {L}", "yes", "Other forms of the same 'goes on'."),
    294: (1, "{L} ; {L}", "yes", "Other forms of the same 'goes on'."),
    300: (3, "ပျားရည် အဖျော်", "no", "madhupānaṃ 'honey drink' instead of 'madhuka drink'; as English."),
    303: (6, "လူတို့တွင် ခြင်္သေ့ ဖြစ်တော်မူသော ဘုရား၏ အကောင်းဆုံး တပည့်တို့", "no",
          "narasīha 'the lion among men' instead of 'the hero among men'; as English." + WIDE),
    304: (1, "နေကြသူတို့သည်", "no", "viharanti 'dwell' (termbase နေ…) instead of vicaranti 'go about'; as English."),
    308: (3, S, "yes", "'There is purification of the gift' / 'the gift is purified'; same sense, as English."),
    315: (1, S, "yes", "tassa / yañcassa; same 'since I …' in Burmese, as English."),
    317: (1, "မြှောက်ကြ", "no", "uccārenti 'lift up' instead of ucchādenti 'rub on'; as English."),
    328: (1, "{L} ; {L}", "yes", SP + " (ṇ / n)."),
    331: (1, S, "yes", SP + " (kuṭhārī / kudhārī), 'axes'."),
    332: (2, S, "yes", SP + " (sajoti / sañjoti)."),
    334: (1, S, "yes", SP + " (pp / p)."),
    335: (2, S, "yes", "bandha / bhaṇḍa; same 'elephant keepers, horse keepers', as English."),
    339: (2, S, "yes", "Gender only; Burmese does not mark it."),
    340: (2, S, "yes", "Case only; Burmese does not mark it."),
    342: (1, "မိုး ကောင်းစွာ ရွာပါစေ", "no", "suvuṭṭhikaṃ 'good rain' instead of suvatthi 'well-being'; as English."),
    348: (2, "ဝိညာဏ် ဖြစ်ခြင်း", "no", "viññāṇabhāva 'state of consciousness' instead of 'section of consciousness'; as English."),
    351: (1, "ပတာပန", "no", "Another hell: Patāpana instead of Mahātāpana; as English."),
}

F = {
    4: "ဋီကာကို ကြည့်ပါ",
    21: "အဘယ် သုံးပါးတို့နည်း (" + AG + " 3.47)",
    28: "ဒုက္ခ (" + SN + " 2.15)",
    34: "မတွေ့ရသောအခါ (" + MN + " 1.244)",
    35: "ထို (" + MN + " 1.244)",
    40: EU,
    44: "မဟာကစ္စာန (" + MN + " 1.202 စသည်)",
    46: "ကျင့်စဉ်တို့သည် (အဋ္ဌကထာ)",
    67: "မညှဉ်းပန်းတတ်ကြသော (" + AG + " 6.54)",
    90: "ပူပန်ဖွယ် ရှိသော (" + SN + " 2.64)၊ ထိုပါဌ်ကပင် ပို၍ သင့်လျော်သည်",
    107: "“မဟာဝဂ်” 353၊ အဓိပ္ပာယ်အားဖြင့် တူသည်၊ " + AG + " 5.210 ကို ကြည့်ပါ",
    114: "အကြင် ဈာန် ဝင်စားသူတို့သည် (“ဥဒါန်း”)",
    121: EU,
    127: AG + " 10.72",
    128: AG + " 10.72၊ “ကဏ္ဋက သုတ်”ကို မှီ၍ မေးသည်",
    137: "ရှိသမျှ (" + SN + " 4.28)",
    180: "မသေခြင်းအတွက် ပြင်းထန်သော အကျင့်ကို (" + SN + " 1.137)",
    197: EU,
    202: "ဖဿ၏ အဖော် ဖြစ်သော အရာတို့ (အဋ္ဌကထာ)",
    219: "“ခုဒ္ဒကပါဌ” 8.9၊ “ခုဒ္ဒကပါဌ”၌၊ အနည်းငယ် ကွဲပြားသည်",
    224: AG + " 6.63၊ “နိဗ္ဗေဓိက သုတ်”၌",
    229: AG + " 6.63၊ “နိဗ္ဗေဓိက သုတ်”၌",
    230: "အာနန္ဒာ (" + SN + " 2.25)",
    231: "အာနန္ဒာ (" + SN + " 2.25)",
    232: "အာနန္ဒာ (" + SN + " 2.25)",
    235: "ပေါတလိပုတ္တ (" + MN + " 3.300)",
    238: "“အဖကို သတ်ခြင်း ကံ”၊ “ရဟန္တာကို သတ်ခြင်း ကံ” ဟူသော ပုဒ်တို့၌လည်း ထို့အတူ",
    241: "“ဒီဃနိကာယ်” 3.305၊ 353",
    242: "ဤကျမ်း၏ ဆွေးနွေးချက် 484 ကို ကြည့်ပါ",
    255: "နောက်ဘဝ၌ (" + AG + " 10.17)",
    269: MN + " 3.409၊ “မဟာတဏှာသင်္ခယ သုတ်”၌",
    273: "ဖြစ်လာ၏ (" + SN + " 1.235)",
    277: "အကုသိုလ် ဖြစ်၏ (" + MN + " 2.194)",
    278: "ကုသိုလ် ဖြစ်၏ (" + MN + " 2.104)",
    285: MN + " 2.81 ကို ကြည့်ပါ",
    288: MN + " 2.148၊ “လဋုကိကောပမ သုတ်”၌",
    293: "ဖြစ်၏ (" + MN + " 2.460)",
    294: "ဖြစ်၏ (" + MN + " 2.460)",
    300: "သို့သော် “မဟာဝဂ်” 300 ကို ကြည့်ပါ",
    314: AG + " 3.33၊ “သာရိပုတ္တ သုတ်”၌",
    319: "“ဒီဃနိကာယ်” 3.305၊ 353",
    321: MN + " 3.69၊ “အာနေဉ္ဇသပ္ပာယ သုတ်”၌",
    322: "ရဟန်းတို့၊ ဤသို့လျှင် ပုဂ္ဂိုလ်သည် (" + AG + " 7.15)",
    326: MN + " 1.283၊ ထိုနေရာ၌ “အခြင်းအရာ မကောင်းသော၊ သိအောင် ပြရ ခက်ခဲသော” စသော ပုဒ်တို့ကိုလည်း တွေ့ရသည်",
    329: "ပြုကြ၏ (" + MN + " 3.250၊ " + AG + " 3.36)",
    352: "မသေခြင်းအတွက် ပြင်းထန်သော အကျင့်ကို (" + SN + " 1.137)",
}
for i in (72, 73, 74, 75):
    F[i] = AT
for i in (76, 77, 78, 79, 82, 83):
    F[i] = AN
for i in (80, 81, 84, 85):
    F[i] = PU
F[17] = "နောက်ဆက်တွဲ အကြိမ် သုံးကြိမ်၌လည်း ဤနည်းတူ"
F[133] = "အခြား နေရာတို့၌ကား ruhiruppādako ဟူ၍သာ တွေ့ရသည်"

FR = {
    21: RD, 28: RD, 34: RD, 35: RD, 44: RD, 46: RD, 67: RD, 90: RD, 114: RD, 137: RD, 180: RD, 202: RD, 230: RD, 231: RD,
    232: RD, 235: RD, 255: RD, 273: RD, 277: RD, 278: RD, 293: RD, 294: RD, 322: RD, 329: RD, 352: RD,
    40: EUR, 121: EUR, 197: EUR,
    107: "Footnote: 'a. ni. 5.210 passitabbaṃ' is 'see A. Ni. 5.210'; the note split it as «5.210၊ ကြည့်ပါ».",
    128: "Footnote: sutta name put in “…” with သုတ် (normalised).",
    219: "Footnote: book name put in “…” (normalised).",
    224: "Footnote: 'in the Nibbedhika sutta': locative ၌ added, sutta name in “…” (normalised).",
    229: "Footnote: 'in the Nibbedhika sutta': locative ၌ added, sutta name in “…” (normalised).",
    238: "Footnote: the Pāli words of the tail (pitughāta-, arahantaghātakammassa) given in the text's Burmese wording instead of Roman Pāli.",
    241: "Footnote: the two paragraph numbers divided by ၊ as in the other citations.",
    269: "Footnote: sutta name in “…” (normalised).",
    285: "Footnote: ကို added ('see …').",
    288: "Footnote: sutta name in “…” (normalised).",
    300: "Footnote corrected: 'mahāva. 300 pana passitabbaṃ' is 'but see Mahāva. 300' (decisions.md d155); the note said 'see also'.",
    314: "Footnote: sutta name in “…” (normalised).",
    319: "Footnote: the two paragraph numbers divided by ၊ as in the other citations.",
    321: "Footnote: sutta name in “…” (normalised).",
    326: "Footnote: the Pāli words dvākāre duviññāpaye given in the text's Burmese wording (svākāre / suviññāpaye of the same line) instead of Roman Pāli; dissanti 'are found' as တွေ့ရသည်.",
    133: "Footnote keeps the Pāli word in Roman script: the remark is about the word form ruhira- / lohita-, which Burmese renders alike (both သွေး).",
}

NOTE = re.compile(r"\[(?!\[|\^)[^\[\]\n]*\]")
MY = (H.parents[3] / "AI_translation/burmese/pi-5-burmese-plain.md").read_text(encoding="utf-8")


def full_before(bid, idx):
    buf = []
    for line in MY.split("\n"):
        if not line.strip() or line.startswith("![["):
            buf = []
            continue
        buf.append(line)
        if re.search(r"\^" + re.escape(bid) + r"\s*$", line):
            seg = "\n".join(buf)
            m = list(NOTE.finditer(seg))[idx - 1]
            return re.sub(r"\s+", " ", seg[:m.start()].replace("↩️", " ")).rstrip()
    raise KeyError(bid)


p = H / "inv-pi-5.tsv"
raw = p.read_bytes().decode("utf-8")
rows = list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
old = [dict(r) for r in rows]
head = raw.split("\n", 1)[0].rstrip("\r").split("\t")
bad = []
for i, r in enumerate(rows):
    keys = r["pali_keys"].split() if r["pali_keys"] != "heading" else []
    ds = [k for k in keys if k[0] == "d"]
    fs = [k for k in keys if k[0] == "f"]
    before = full_before(r["block"], int(r["idx"]))
    reason = []
    if ds:
        if i not in D:
            bad.append((i, "no D spec")); continue
        lem, oth, same, why = D[i]
        L = " ".join(before.split()[-lem:]) if isinstance(lem, int) else lem
        if not before.endswith(L):
            bad.append((i, "lemma not a suffix", L, before[-40:]))
        n_r = len(re.findall("༼", r["pali_defs"].split(" || ")[0]))
        others = [x.strip() for x in oth.replace(S, L).split(" ; ")]
        if len(others) != n_r:
            bad.append((i, "readings", n_r, others))
        if same == "yes" and any(o != L for o in others):
            bad.append((i, "same=yes but other differs"))
        if same == "no" and all(o == L for o in others):
            bad.append((i, "same=no but every other equals lemma"))
        if re.search(r"[A-Za-zāīūṃṅñṭḍṇḷ]", " ".join(others)):
            bad.append((i, "Roman in other"))
        r["my_lemma"], r["my_other"], r["same_in_my"] = L, " ; ".join(others), same
        reason.append(why)
    else:
        if i in D:
            bad.append((i, "D spec on a row without d"))
        r["my_lemma"] = r["my_other"] = r["same_in_my"] = ""
    if fs:
        foot = F.get(i)
        if foot is None:
            if ds:
                bad.append((i, "d+f row needs an explicit footnote")); foot = ""
            else:
                foot = r["my_bracket"].strip()
                assert foot.startswith("[") and foot.endswith("]"), (i, foot)
                foot = foot[1:-1].strip()
        r["my_footnote"] = foot
        if i in FR:
            reason.append(FR[i])
    else:
        r["my_footnote"] = ""
        if i in F:
            bad.append((i, "footnote on a row without f"))
    r["reason"] = " ".join(reason)
    for k in ("my_lemma", "my_other", "reason", "my_footnote"):
        if re.search(r"[\t\n\r]", r[k]) or "seed" in r[k].lower():
            bad.append((i, "bad char", k))
    if re.search("[—–]", r["my_other"] + r["my_footnote"]):
        bad.append((i, "dash"))
for b in bad:
    print("BAD", b)
if bad:
    raise SystemExit(1)
fill = {"my_lemma", "my_other", "same_in_my", "reason", "my_footnote"}
assert all(o[h] == r[h] for o, r in zip(old, rows) for h in head if h not in fill)
nl = "\r\n" if "\r\n" in raw else "\n"
out = "\t".join(head) + nl + "".join("\t".join(r[h] for h in head) + nl for r in rows)
p.write_bytes(out.encode("utf-8"))
print("rows", len(rows), "d", sum(1 for r in rows if r["same_in_my"]), "same", sum(r["same_in_my"] == "yes" for r in rows),
      "different", sum(r["same_in_my"] == "no" for r in rows), "footnotes", sum(1 for r in rows if r["my_footnote"]),
      "footnote changes", len([i for i in FR]))
