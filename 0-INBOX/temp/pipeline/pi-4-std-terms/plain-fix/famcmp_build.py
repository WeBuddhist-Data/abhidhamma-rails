"""famcmp.tsv: each family of the pi-4 Hindi swap with the plain pi-4 form, the std form, pi-1's / pi-2's / pi-3's (block
counts std/plain from famcmp-raw.tsv, forms read with lk.py / famsub.py), the proposed form, its count in out-pi1
(log-pi1.tsv; for a dropped family the blocks where the plain wording stays), and «choice» where a verdict had to be made
(pi-1 and pi-2 differ, no earlier book has the term, the plain sense differs, a meaning error). Adapted from
../../pi-3-std-terms/plain-fix/famcmp_build.py (copied, not imported)."""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hi")); sys.path.insert(0, str(HERE))
raw = {r["key"]: r for r in csv.DictReader(open(HERE / "famcmp-raw.tsv", encoding="utf-8"), delimiter="\t")}
log = {}
for r in csv.reader(open(HERE / "log-pi1.tsv", encoding="utf-8"), delimiter="\t"):
    if r[0] == "swap-family": log[r[1]] = r[2]
P1, P2, P3, PL, C, M = "pi-1", "pi-2", "pi-3", "plain", "choice", "meaning"
S = "= std"
# key: (proposed, source, mark, note)
V = {
 "Puggalapaññatti (D35 title)": ("व्यक्तियों का विवरण (the title in use)", "title in use", C, "std «पुग्गलपञ्ञत्ति (व्यक्तियों की प्रज्ञप्ति)» is a bracket gloss; as pi-3 kept «तत्वों पर चर्चा»"),
 "X-puggalapaññatti (D38 chapter headings)": ("X प्रकार के व्यक्तियों का विवरण (plain)", "title in use", C, "the headings repeat the book title"),
 "uddeso (D38)": ("X प्रकारों की रूपरेखा", P1, "", "pi-1 / pi-3 «रूपरेखा» for uddesa"),
 "sammāsambuddha": ("सम्यक्सम्बुद्ध " + S, P1, "", "pi-1 / pi-2 / pi-3"),
 "paccekasambuddha": ("एकाकी बुद्ध (plain)", PL, C, "no earlier book; std प्रत्येकबुद्ध (D37); the plain is readable, not a meaning error"),
 "paññatti (D35)": ("विवरण (plain)", "title in use", C, "pi-1 / pi-2 नामकरण (paññatti = naming); std प्रज्ञप्ति (meaning error #14: «विवरण» loses the technical sense). Kept so the mātikā («व्यक्तियों का विवरण») matches the book title; alternative नामकरण in the mātikā and ^4-209, the title unchanged. NEW footnote proposed"),
 "samayavimutta (D37)": ("समय-समय पर मुक्त (plain)", PL, C, "no earlier book; std समयविमुक्त"),
 "asamayavimutta (D37)": ("समय से बँधे बिना मुक्त (plain)", PL, C, "no earlier book; std असमयविमुक्त"),
 "gotrabhū (D37, review #7)": ("आर्यों के गोत्र में प्रवेश करने वाला (plain)", PL, C, "no earlier book; std गोत्रभू"),
 "ubhatobhāgavimutta (D37)": ("दोनों प्रकार से मुक्त (plain)", PL, C, "no earlier book; std उभतोभागविमुक्त"),
 "paññāvimutta (D37)": ("प्रज्ञा द्वारा मुक्त (plain)", P2, C, "pi-2 «प्रज्ञा द्वारा मुक्ति» for paññāvimutti; std प्रज्ञाविमुक्त"),
 "saddhāvimutta (D37)": ("श्रद्धा द्वारा मुक्त (plain)", PL, C, "as paññāvimutta; std श्रद्धाविमुक्त"),
 "kāyasakkhī (D37)": ("कायसाक्षी " + S, M, C, "meaning error #2: the plain «शरीर से साक्षी» reads the physical body (the aṭṭhakathā: nāmakāya); NEW footnote"),
 "diṭṭhippatta (D37)": ("सही दृष्टि तक पहुँचा हुआ (plain)", PL, C, "no earlier book; std दृष्टिप्राप्त (the sammā family guarded: no सम्यक here)"),
 "dhammānusārī (D37)": ("धम्म का अनुसरण करने वाला (plain, dhamma = धम्म)", PL + " + pi-1 धम्म", C, "no earlier book; std धम्मानुसारी; the dhamma family turns the plain «शिक्षा» into धम्म"),
 "saddhānusārī (D37)": ("श्रद्धा का अनुसरण करने वाला (plain)", PL, C, "no earlier book; std श्रद्धानुसारी"),
 "sotāpanna (D37)": ("स्रोतापन्न " + S, P2, C, "pi-2 «स्रोतापत्ति के मार्ग / फल» (^2-807); the person name from the same word; plain «धारा में प्रवेश कर चुका»; NEW footnote"),
 "sotāpatti": ("स्रोतापत्ति " + S, P2, "", "pi-2 ^2-807"),
 "sakadāgāmī (D37)": ("सकृदागामी " + S, P2, C, "pi-2 «सकृदागामी के मार्ग / फल»; plain «एक बार लौटने वाला»; NEW footnote"),
 "anāgāmī (D37)": ("अनागामी " + S, P2, C, "pi-2 «अनागामी के मार्ग / फल»; plain «फिर न लौटने वाला»; NEW footnote"),
 "arahatta": ("अर्हत्-पद (plain)", P1, "", "pi-1 / pi-2 «अर्हत्-पद»"),
 "uddhaṃsota (D37)": ("ऊर्ध्वस्रोत, अकनिष्ठ लोक तक जाने वाला " + S, M, C, "meaning error #3 (the plain «ऊपर की धारा»); no earlier book; NEW footnote"),
 "puthujjana": ("पृथग्जन " + S, P1, "", "pi-1 / pi-2 (pi-1 f77)"),
 "nevasekkhanāsekkha": ("न शैक्ष, न अशैक्ष " + S, P1, "", ""),
 "asekkha": ("अशैक्ष " + S, P1, "", ""),
 "sekkha": ("शैक्ष व्यक्ति " + S, P1, "", "pi-1 शैक्ष (f14)"),
 "niyata (D47)": ("निश्चित नियति वाला (plain)", P1 + " निश्चित + plain", C, "pi-1 «निश्चित धम्म» (dhammas); std «नियत (निश्चित गति वाला)» (meaning error #1, relabelled: «नियति» itself is not wrong)"),
 "aniyata (D47)": ("अनिश्चित नियति वाला (plain)", P1 + " अनिश्चित + plain", C, "as niyata; std अनियत"),
 "bhabba (D39)": ("समर्थ " + S, P2, "", "pi-2 ×3"),
 "vimokkha": ("मुक्ति-अवस्था (plain)", P1, C, "pi-1 «तीन मुक्ति-अवस्थाएँ»; pi-2 विमोक्ष ×2; std विमोक्ष"),
 "cetovimutti": ("चेतोविमुक्ति " + S, P2, "", "pi-2 ×23 (pi-1 lacks)"),
 "paññāvimutti (review #8)": ("प्रज्ञा द्वारा मुक्ति (plain)", P2, "", "pi-2 «चेतोविमुक्ति और प्रज्ञा द्वारा मुक्ति»"),
 "samāpatti": ("ध्यान-अवस्था", P1, "", "pi-1 «ध्यान-अवस्थाओं» (f37), pi-2 ध्यान-अवस्था (f15); plain «ध्यान-उपलब्धि», std समापत्ति"),
 "āsava": ("आस्रव " + S, P1, "", ""), "kilesa": ("क्लेश " + S, P1, "", ""),
 "āvaraṇa: vipāka": ("विपाक की बाधा " + S, P2, "", ""),
 "khaya": ("क्षय " + S, P1, "", "pi-1 «क्षय का ज्ञान», pi-2 «आस्रवों के क्षय»"),
 "parikkhaya": ("के पूर्ण क्षय से " + S, P1 + " क्षय", C, "no earlier book has parikkhaya; follows pi-1's khaya क्षय (meaning error #16 family); plain «पूरी तरह नष्ट होने से»"),
 "indriyasaṃvara: manindriya": ("मन-इन्द्रिय " + S, P1, "", ""),
 "cakkhundriya": ("आँख-इन्द्रिय", P1, "", "pi-1 / pi-3 (std चक्षुरिन्द्रिय)"),
 "dukkhanirodhagāminī paṭipadā": ("दुःख / आस्रवों के अंत की ओर ले जाने वाला प्रगति का ढंग", P1, "", "pi-1 / pi-2 «… प्रगति के ढंग»; std «… निरोध की ओर ले जाने वाली प्रतिपदा»"),
 "khandha": ("स्कन्ध " + S, P1, "", ""), "āyatana": ("आयतन " + S, P1, "", ""), "dhātu": ("धातु " + S, P1, "", ""),
 "rūpakkhandha": ("रूप का स्कन्ध " + S, P1, "", ""), "viññāṇa": ("विज्ञान " + S, P1, "", ""), "vedanā": ("वेदना " + S, P1, "", ""),
 "saññā": ("संज्ञा " + S, P1, "", ""), "saṅkhāra": ("संस्कार " + S, P1, "", ""), "phoṭṭhabba": ("स्प्रष्टव्य " + S, P1, "", ""),
 "kusala": ("कुशल " + S, P1, "", ""), "akusala": ("अकुशल " + S, P1, "", ""),
 "samudaya": ("उत्पत्ति (plain); «उत्पत्ति का सत्य»", P1, "", "pi-1 / pi-2 / pi-3"),
 "nirodha": ("अंत (plain); «अंत का सत्य»", P1, "", "pi-1 / pi-2 / pi-3"),
 "saṃyojana": ("संयोजन " + S, P1, "", ""), "kamma": ("कम्म " + S, P1, "", ""), "sīla": ("शील, शीलवान " + S, P1, "", ""),
 "sati": ("स्मृति (noun); सजग (plain) for *sato / satimā*", P1 + " / " + P2, "", "pi-2 सजग ×23"),
 "samādhi": ("समाधि " + S, P1, "", ""), "samāhita": ("समाहित " + S, P2, "", "pi-2 ×4"),
 "kāma": ("इन्द्रिय-सुख (plain, spelling इन्द्रिय)", P1, "", "pi-1 / pi-2 «इन्द्रिय-सुखों»"),
 "micchatta": ("मिथ्यात्व " + S, P1, "", ""), "micchāpatha (review #13)": ("मिथ्या मार्ग " + S, P1, "", ""),
 "micchā": ("मिथ्या " + S, P1, "", ""), "sammā (diṭṭhi)": ("सम्यक " + S, P1, "", "not in «सही दृष्टि तक पहुँचा हुआ» (diṭṭhippatta)"),
 "abhiññā": ("उच्च ज्ञान (plain)", P1, "", "pi-1 / pi-2"),
 "vipassanā": ("विपश्यना " + S, P1, "", ""), "samatha": ("शमथ " + S, P1, "", ""),
 "anusañcetanā": ("बार-बार संचेतना " + S, P1 + " संचेतना", "", "pi-1 / pi-2 «चेतना, संचेतना»"),
 "cetanā": ("चेतना से " + S, P2, "", ""),
 "pamāda (D44)": ("लापरवाही (plain)", P2, "", "pi-2 ×19"),
 "bhava": ("भव " + S, P1, "", ""),
 "abhijjhā": ("अभिध्या " + S + "; लालची (plain) for *abhijjhālu*", P1, C, "*abhijjhālu*: no earlier book; std अभिध्यालु"),
 "byāpāda": ("व्यापाद " + S, P1, "", ""), "avijjā": ("अविद्या " + S, P1, "", ""), "thina": ("स्त्यान " + S, P1, "", ""),
 "middha": ("मिद्ध " + S, P1, "", ""), "kukkucca": ("कौकृत्य " + S, P1, "", "the noun"), "uddhacca": ("औद्धत्य " + S, P1, "", ""),
 "vicikicchā": ("विचिकित्सा " + S, P1, "", ""), "macchariya": ("मात्सर्य " + S, P1, "", ""), "māna": ("मान " + S, P1, "", "pi-1 28 / 8 blocks"),
 "domanassa": ("उदासी (plain)", P1, "", ""), "somanassa": ("प्रसन्नता (plain)", P1, "", ""),
 "upekkhā": ("उपेक्षा " + S, P1, "", ""),
 "vimutti": ("मुक्ति (plain)", P1, C, "pi-1 «विद्या, मुक्ति»; pi-2 विमुक्ति ×23; std विमुक्ति"),
 "ogha": ("ओघ " + S, P1, "", ""), "yoga": ("योग " + S, P1, "", ""),
 "anusaya": ("सुप्त प्रवृत्ति (plain)", P1, "", "pi-1 / pi-2"),
 "parāmāsa": ("परामर्श " + S, P1, "", ""), "diṭṭhisaṃyojana": ("दृष्टि का संयोजन " + S, P1, "", ""),
 "titthāyatana (pi-1 form)": ("मतवादों का आधार " + S, P1, "", ""),
 "sampajāna": ("स्पष्ट समझ रखने वाला (plain)", P1, "", "pi-1 / pi-2 «स्पष्ट समझ रखते हुए»"),
 "sampajañña": ("सम्प्रजन्य " + S, P1, "", "guarded: not in «स्पष्ट समझ रखने वाला»"),
 "paccavekkhaṇā": ("प्रत्यवेक्षण " + S, P1, "", ""),
 "vītarāga": ("राग से मुक्त (plain)", P2, C, "pi-2 has «राग से मुक्त» and «राग से रहित» (2 / 2); std «राग से रहित»"),
 "satthā": ("गुरु " + S, P1, "", ""),
 "dhamma (Teaching)": ("धम्म " + S, P1, "", "count 90 (+10: the dhammānusārī wording)"),
 "dhamma (states)": ("धम्म " + S, P1, "", ""),
}
rows = ["family\tplain_pi4\tstd\tpi1 (blocks: std/plain)\tpi2 (blocks: std/plain)\tpi3 (blocks: std/plain)\tproposed\tsource\tcount_out_pi1\tmark\tnote"]
import swap_rules as SR
fams = {r.key: r for r in SR.RULES if r.kind == "family"}
miss = []
for k, r in fams.items():
    rr = raw[k]
    plain = rr["plain_ex"]; std = rr["std_words"]
    if k not in V:
        miss.append(k); continue
    prop, src, mark, note = V[k]
    cnt = log.get(k, f"{rr['pi4_plain_hits']} blocks plain kept")
    rows.append("\t".join([k, plain, std, f"{rr['pi1_blocks']}: {rr['pi1_std']}/{rr['pi1_plain']}",
                           f"{rr['pi2_blocks']}: {rr['pi2_std']}/{rr['pi2_plain']}", f"{rr['pi3_blocks']}: {rr['pi3_std']}/{rr['pi3_plain']}",
                           prop, src, cnt, mark, note]))
if miss:
    sys.exit(f"no verdict for {miss}")
(HERE / "famcmp.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print(len(rows) - 1, "families,", sum(1 for x in V.values() if x[2] == C), "choice")
