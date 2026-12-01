"""Steps 2-3 end to end for the Marathi pi-2: swap (make.build), agreement (agree.py), rework (rework.py), loans (loans.py),
first-use Pāli brackets and footnotes, «…पे०…» (pe.py), per chapter. Reads only the backup of the plain chapters
(../backup-mr-plain/). With --write, writes the plain Marathi chapters (AI_translation/marathi/pi-2-marathi-plain-rails_
split_chapters/) and the logs in this folder; stops before writing if any count is off.

Adapted from ../hi/finish.py (pi-2 Hindi: line-level anchoring, the step-6 lessons) and ../../pi-1-std-terms/mr/finish.py
(the Marathi forms: the oblique stems and attached postpositions, footnote_alt).
Brackets (brackets.tsv, the Marathi column): at the first occurrence of each term in each chapter, in a content line (not a
heading) whose own Pāli line has the term, where the forms differ: «संस्कार (सङ्खार)»; after the whole word, so after an
attached postposition («संस्कारांचा (सङ्खार)»). Footnotes (footnotes-mr.tsv, 20): at the first occurrence of the term in
each chapter (same anchoring), after the bracket, as «[^n]», n running through the book in reading order; the definitions
«[^n]: …» at the end of the chapter file, after the last block, separated by a blank line.
The step-6 lessons, built in from the start: the हेतू note only on a root-sense हेतू (FN_HX), never on the cause sense
(«X हे हेतू असलेला», hetu paccaya); the शीलव्रतोपादान note's «येथेही» text only after the शीलव्रतपरामर्श note, else the
approved footnote_alt; काम only on bare kāma (not on कामावचर or a compound); no bracket where the line's Pāli lacks that
form (upādā, not upādāya; micchā, not micchāpatho; sampajañña, not sampajānakārī; ārammaṇa, not ārabbha); every marker has
exactly one definition.
usage: finish.py [--write] [--stage3]
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, csv, collections
from common import *
from engine import Pali
import make, agree, rework, loans, pe

HERE_ = pathlib.Path(__file__).resolve().parent
# Pāli anchor per bracket / footnote term (IAST, on the lower-cased, bracket-free Pāli of the line), as ../hi/finish.py
PA = {
    "kusala": r"kusal MINUS (?<![a-zāīūṃñṅṇṭḍḷ])akusal|(?<!mah)ākusal|kusalatā", "akusala": r"(?<![a-zāīūṃñṅṇṭḍḷ])akusal|(?<!mah)ākusal",
    "abyākata": r"byākat", "ekaggatā": r"ekaggat", "khandha": r"khandh MINUS khandharas|dukkhakkhandh", "saññā": r"saññ",
    "saṅkhāra": r"saṅkhār", "viññāṇa": r"viññāṇ", "phassa": r"phass", "phoṭṭhabba": r"phoṭṭhabb", "vitakka": r"vitakk", "pīti": r"pīti",
    "upekkhā": r"upekkh MINUS anupekkh", "sati": r"\bsati\b|satindriy|sammāsati|micchāsati|satibal|satisambojjh|\basati\b|satiyā|satiṃ\b|upekkhāsati",
    "vīriya": r"vīriy|viriy", "jīvitindriya": r"jīvitindriy", "manasikāra": r"manasikār", "sampajañña": r"sampajañ",
    "hiri": r"(?<!a)hir[iī]", "ottappa": r"(?<![aā]n)ottapp", "ahirika": r"ahir[iī]k", "anottappa": r"[aā]nottapp", "adosa": r"\bados",
    "abhijjhā": r"(?<!an)[aā]bhijjh", "byāpāda": r"byāpād MINUS (?<![a-zāīūṃñṅṇṭḍḷ])abyāpād", "samatha": r"samath",
    "vipassanā": r"vipassan", "kiriyā": r"kiriy MINUS sacchikiriy|\bakiriy|kiriyat|pāpakiriy", "ārammaṇa": r"ārammaṇ",
    "lokiya": r"lokiy", "lokuttara": r"lokuttar", "jhāna": r"jhān", "āsava": r"(?<!parām)āsav MINUS koṭṭhāsav",
    "gantha": r"ganth", "parāmāsa": r"parāmās", "kilesa": r"kiles|kiliṭṭh", "avijjā": r"avijj",
    "vicikicchā": r"vicikicch MINUS vicikicchati", "uddhacca": r"uddhacc", "kukkucca": r"kukkucc", "thina": r"thīn|thin(?!at)",
    "issā": r"\bissā|issāsaṃyojan|issāk", "macchariya": r"macchar|macchera", "paṭigha": r"(?<![a-zāīūṃñṅṇṭḍḷ])paṭigh(?!āt)|paṭighānusay|paṭighasaṃyojan",
    "rāga": r"rāg",
    "sakkāyadiṭṭhi": r"sakkāyadiṭṭh", "sīlabbataparāmāsa": r"sīlabbataparāmās", "viññāṇañcāyatana": r"ṇañcāyatan",
    "upādā rūpa": r"upādā(?!n|y)", "viññatti": r"viññatt", "paccaya": r"paccay MINUS idappaccayat", "paṭiccasamuppanna": r"paṭiccasamuppann",
    "paṭiccasamuppāda": r"paṭiccasamuppād", "puthujjana": r"puthujjan", "sekkha": r"sekkh", "sambojjhaṅga": r"sambojjhaṅg",
    "passaddhi": r"passaddh", "micchā": r"micch(?!āpath|att)", "sañcetanā": r"sañcetan", "paccavekkhaṇā": r"paccavekkh",
    "satipaṭṭhāna": r"satipaṭṭhān", "sammappadhāna": r"sammappadhān", "iddhipāda": r"iddhipād", "anupassanā": r"[aā]nupassan",
    "appamaññā": r"appamaññ", "vimutti": r"vimutt", "vimokkha": r"vimokkh", "samāpatti": r"samāpatt", "anusaya": r"[aā]nusay",
    "vipariyāsa": r"vipariyās|vipallās", "nekkhamma": r"nekkhamm", "sikkhāpada": r"sikkhāpad", "paṭisambhidā": r"paṭisambhid",
    "sotāpatti": r"sotāpatt", "sasaṅkhārika": r"sasaṅkhārik", "paṭipadā": r"paṭipad", "abhiññā": r"[aā]bhiññ(?!eyy)|abhijān",
    "cakkhu": r"cakkh(?!andh)", "vāyāma": r"vāyām", "somanassa": r"somanass", "saḷāyatana": r"saḷāyatan", "aṭṭhaṅgika": r"aṭṭhaṅgik",
    "cuti": r"(?<![a-zāīūṃñṅṇṭḍḷ])cut[io]|cavan", "micchācāra": r"micchācār", "asaññasatta": r"asaññasatt",
    "saddhā": r"saddh MINUS passaddh", "paññā": r"paññ MINUS paññatt", "dosa": r"dos MINUS \bados", "taṇhā": r"taṇh",
    "diṭṭhi": r"diṭṭh(?:i|ī|u|āsav|ogh)", "magga": r"magg MINUS kummagg", "ariya": r"ariy", "mettā": r"mett", "anabhijjhā": r"anabhijjh",
    "abyāpāda": r"(?<![a-zāīūṃñṅṇṭḍḷ])abyāpād", "asekkha": r"asekkh", "bojjhaṅga": r"bojjhaṅg", "kāyagantha": r"kāyaganth",
    "sīlabbatupādāna": r"sīlabbatupādān", "ākiñcaññāyatana": r"ākiñc(?:aññ)?āyatan", "ākāsānañcāyatana": r"ākāsānañcāyatan",
    "nevasaññānāsaññāyatana": r"nevasaññānāsaññāyatan", "sammā": r"sammā(?!sambuddh)|sammatt", "sacca": r"sacc",
    "arahatta": r"arahatt", "sakadāgāmi": r"sakadāgām", "iddhi": r"(?<![a-zāīūṃñṅṇṭḍḷ])iddh(?!ipād)", "padhāna": r"(?<![a-zāīūṃñṅṇṭḍḷ])padhān",
    "sota": r"(?<![a-zāīūṃñṅṇṭḍḷ])sot(?:a|e|o|ena|aṃ|in|āyatan)(?!patt|pann)", "ghāna": r"ghān", "jivhā": r"j[iī]vh", "domanassa": r"domanass",
    # footnote-only keys
    "kiriya": r"kiriy MINUS sacchikiriy|\bakiriy|kiriyat|pāpakiriy",
    "hetu": r"(?<![a-zāīūṃñṅṇṭḍḷ])het[uū]\b|sahetuk|(?<![a-zāīūṃñṅṇṭḍḷ])ahetuk|hetusampayutt|hetuvippayutt|kusalahet|byākatahet|pahātabbahetuk|hetū dhamm",
    "gantha (kāyagantha)": r"ganth", "yoga": r"(?:\b|kāma|bhava|diṭṭhi|avijjā)yog|yogakkhem", "sekkha / asekkha": r"sekkh",
    "upādā(ya) rūpa": r"upādā(?!n|y?iṇ|y?inn)|upādāy",
    "paṭisambhidā (attha-, dhamma-, nirutti-, paṭibhāna-)": r"paṭisambhid",
    "kāma": r"(?<![a-zāīūṃñṅṇṭḍḷ])kām(?:a|ā|ehi|esu|e|ānaṃ|aṃ)\b", "vibhava": r"vibhav",
}
# Marathi forms to look for, per key (default: the term column); a list = any of them
MF = {"gantha (kāyagantha)": ["ग्रन्थ", "कायग्रन्थ"], "sekkha / asekkha": ["शैक्ष", "अशैक्ष"],
      "upādā(ya) rūpa": ["उपादाय रूप", "उपादाय"], "upādā rūpa": ["उपादाय रूप", "उपादाय"],
      "paṭisambhidā (attha-, dhamma-, nirutti-, paṭibhāna-)": ["प्रतिसम्भिदा"], "vibhava": ["विभव", "विभवतृष्णा"], "kāma": ["काम"]}
# own Marathi patterns where the form also has a non-term use (step-6 lessons)
LT = r"ऀ-ॣॱ-ॿ"
FN_HX = {
    # the हेतू note only on a root-sense हेतू (pi-1 step 6): हेतू (not «X हे हेतू असलेला», the cause sense) with, without,
    # joined to, apart from the roots; the named roots; «N हेतू»
    "hetu": (r"(?<![" + LT + r"\-])(?<!हे )(?<!हा )(?<!(?<![" + LT + r"])ही )हेतू(?:ं)?(?=(?:शी| असलेल| नसलेल|सह|पासून| आहे| आहेत| असतात| नसतात| प्रकट))"
             r"|(?<=कुशल )हेतू|(?<=अकुशल )हेतू|(?<=अव्याकृत )हेतू|(?<=तीन )हेतू|(?<=सहा )हेतू|(?<=नऊ )हेतू|(?<=किती )हेतू|(?<=स्वतः )हेतू"),
    # काम only on the bare kāma (कामां-, काम), not on कामावचर, the compounds or काम 'work'
    "kāma": r"(?<![" + LT + r"\-])काम(?:ां(?=[" + LT + r"])|(?![" + LT + r"\-]))(?! कर)",
    # step 6: the प्रतिपदा note also on «प्रतिपदेविषयी…» (SUFX does not take व), the first use in ch 6, 11, 15, 16, 17
    "paṭipadā": r"(?<![" + LT + r"\-])प्रतिपद(?=[ाे])",
}
BR_HX = {"sammā": r"(?<![" + LT + r"\-])सम्यक(?! रीतीने)(?![" + LT + r"\-])",
         # step 6: «(पटिपदा)» on the first use, «प्रतिपदेविषयी…» included (as the note); «(मिच्छा)» only on a bare मिथ्या, never
         # inside मिथ्याचार (the double bracket at ^2-205, ^2-487, ^2-703)
         "paṭipadā": FN_HX["paṭipadā"], "micchā": r"(?<![" + LT + r"\-])मिथ्या(?![" + LT + r"\-])"}
# after the stem: nothing, a vowel sign / anusvāra, or an attached postposition (not a virama, not व)
SUFX = r"(?:[ािीुूेैोौंँ][" + L + r"]*|(?:च|ल|न|त|श|स|क|प|म|ब|ह|द)[" + L + r"]*)?"


def rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


BRK = [r for r in rows(STD / "brackets.tsv") if r["bracket_mr"] != r["term_mr"]]
FNS = rows(STD / "footnotes-mr.tsv")
HEAD = re.compile(r"^#")
# footnote_alt (footnotes-mr.tsv): the sīlabbatupādāna note where no sīlabbataparāmāsa note comes before it in the chapter;
# the kiriya note where क्रिया qualifies dhammā (the note covers the cetasikas too)
FN_ALT = {"sīlabbatupādāna": lambda ch, bid, seen: "sīlabbataparāmāsa" not in seen,
          "kiriya": lambda ch, bid, seen: bool(re.search(r"dhammā kiriyā|kiriyā dhammā", PALI_LOW.get(bid, "")))}
FN_ALT_EXPECTED = None       # set from frozen.py below
PALI_LOW = {}
FN_ALT_USED = []
TMP = re.compile(r"\[\^K(\d+)\]")
try:
    from frozen import FROZEN
except ImportError:
    FROZEN = {}
AGREE_EXPECTED = FROZEN.get("agree")      # agree.py: (nouns with a change, words changed), frozen after the review
BR_EXPECTED, FN_EXPECTED = FROZEN.get("brackets"), FROZEN.get("footnotes")
HYPH_OK = {"sambojjhaṅga", "paṭisambhidā (attha-, dhamma-, nirutti-, paṭibhāna-)", "paṭisambhidā"}
PLINES = {}


def stems(form):
    """the term and its oblique stems: वेदना → वेदने-, स्कन्ध → स्कन्धा-"""
    out = {form}
    if form.endswith("ा"): out.add(form[:-1] + "े")
    return out


def term_rx(forms, key=""):
    allf = set()
    for f in forms:
        allf |= stems(f)
    alt = "|".join(sorted((re.escape(f) for f in allf), key=len, reverse=True))
    pre = r"(?<![" + L + r"])" if key in HYPH_OK else r"(?<![" + L + r"\-])"
    return re.compile(pre + r"(?:" + alt + r")" + SUFX + r"(?![" + L + r"\-])")


def first_hit(bl, P, pali_key, forms, skip=(), hx=None):
    """first (block index, start, end, word) of the term in a content line whose own Pāli line has the term"""
    pr = Pali(PA[pali_key]); rx = re.compile(hx) if hx else term_rx(forms, pali_key)
    for bi, b in enumerate(bl):
        if b[0] in skip or pr.count(P[b[0]]) == 0:
            continue
        m, _ = mask(b[1])
        pls = PLINES[b[0]]
        hls = m.split("\n")
        content = [k for k, l in enumerate(hls) if l.strip()]
        pos = 0
        for k, line in enumerate(hls):
            if not HEAD.match(line) and line.strip():
                ci = content.index(k)
                if ci < len(pls) and pr.count(pls[ci]):
                    x = rx.search(line)
                    if x:
                        e = x.end()
                        if hx:                                   # the whole word (with its postposition)
                            y = re.match(r"[" + L + r"]*", line[e:]); e += y.end()
                        return bi, pos + x.start(), pos + e, line[x.start():e]
            pos += len(line) + 1
    return None


def place(data, P, blog, flog):
    errors = []; tmp = []; alts = []
    for ci, (ch, bl, tail) in enumerate(data):
        for r in BRK:
            key = r["pali"]; forms = MF.get(key, [r["term_mr"]])
            if key not in PA:
                errors.append(f"no Pāli anchor for bracket {key}"); continue
            hit = first_hit(bl, P, key, forms, hx=BR_HX.get(key))
            if not hit: continue
            bi, s, e, word = hit
            b = bl[bi]; m, restore = mask(b[1])
            ins = " (" + r["bracket_mr"].split(" (", 1)[1]
            if key == "upādā rūpa" and not word.startswith("उपादाय रूप"):
                ins = " (उपादा)"
            m = m[:e] + ins + m[e:]
            b[1] = restore(m)
            blog.append((ch, key, b[0], word + ins))
        for r in FNS:
            key = r["pali"]
            forms = MF.get(key, [x.strip() for x in r["term"].replace("(", "/").replace(")", "").split("/")])
            hit = first_hit(bl, P, key, forms, hx=FN_HX.get(key))
            if not hit:
                continue
            bi, s, e, word = hit
            b = bl[bi]; m, restore = mask(b[1])
            after = re.match(r" \((?!\d+\))[^()]*\)", m[e:])      # a Pāli bracket, not a list number «(5)» (step 6, [^180])
            if after: e += after.end()
            k = len(tmp)
            m = m[:e] + f"[^K{k}]" + m[e:]
            b[1] = restore(m)
            tmp.append((ch, key, b[0], word, r["footnote"], r.get("footnote_alt") or ""))
    n_fn = 0; defs = collections.defaultdict(list); keys_seen = collections.defaultdict(list)
    for ch, bl, tail in data:
        for b in bl:
            def num(x):
                nonlocal n_fn
                n_fn += 1
                ch_, key, bid, word, text, alt = tmp[int(x.group(1))]
                if key in FN_ALT and FN_ALT[key](ch, bid, keys_seen[ch]):
                    if not alt: errors.append(f"no footnote_alt text for {key}")
                    text = alt; alts.append((ch, key, bid))
                keys_seen[ch].append(key)
                defs[ch].append(f"[^{n_fn}]: {text}")
                flog.append((ch, key, bid, n_fn, word))
                return f"[^{n_fn}]"
            b[1] = TMP.sub(num, b[1])
    if len(flog) != len(tmp):
        errors.append(f"footnotes: {len(flog)} numbered of {len(tmp)} placed")
    n_alt = collections.Counter(k for _, k, _ in alts)
    if FN_ALT_EXPECTED is not None and dict(n_alt) != FN_ALT_EXPECTED:
        errors.append(f"footnotes with the footnote_alt text: {alts} (expected {FN_ALT_EXPECTED})")
    print("FN_ALT used:", alts)
    FN_ALT_USED[:] = alts
    if FROZEN.get("fn_alt") is not None and [list(x) for x in alts] != FROZEN["fn_alt"]:
        errors.append(f"footnote_alt use changed: {alts}")
    for ch, bl, tail in data:
        if defs[ch]:
            assert not tail.strip(), (ch, tail)
            last = bl[-1]
            last[1] = last[1].rstrip("\n") + "\n\n" + "\n".join(defs[ch]) + "\n"
    return data, errors


def build():
    data, rows_, mm, errors = make.build()
    if errors:
        sys.exit("swap errors: " + "; ".join(errors[:5]))
    agree.LOG.clear()
    agree.run(data)
    n_words = sum(len(r[4].split("; ")) for r in agree.LOG)
    if AGREE_EXPECTED is not None and (len(agree.LOG), n_words) != AGREE_EXPECTED:
        errors.append(f"agreement: {len(agree.LOG)} nouns / {n_words} words changed, expected {AGREE_EXPECTED}")
    print("agreement", len(agree.LOG), "nouns", n_words, "words")
    left = sum(len(re.findall("[-]", c)) for _, bl, _ in data for _, c in bl)
    if left: errors.append(f"{left} gender tags left")
    rlog = []
    errors += rework.apply(data, rlog)
    return data, rows_, mm, rlog, errors


def main():
    data, rows_, mm, rlog, errors = build()
    P = pali_index()
    PALI_LOW.update(P)
    PLINES.update({i: [re.sub(r"\[[^\]]*\]", " ", l).lower() for l in t.split("\n") if l.strip()] for i, t in pali_raw().items()})
    llog = []
    errors += loans.apply(data, P, llog)
    if "--stage3" in sys.argv:
        save(data, HERE_ / "stage3"); print("written stage3")
    f6log = []
    errors += rework.apply_fix6(data, P, f6log)      # step 6 (review6-mr.md): after the loans, before brackets / footnotes / «…पे०…»
    rlog += f6log
    blog, flog = [], []
    data, e2 = place(data, P, blog, flog)
    errors += e2
    plog = []
    e3, n_pe = pe.mark(data, pali_raw(), plog)
    errors += e3
    for ch_, kind, desc, n, exp, ids in llog:
        print(f"{'OK ' if n == exp else 'BAD'} loan {n:3d}/{exp} {desc[:90]}")
    print("…पे०…", n_pe, "in", len(plog), "blocks")
    for ch_, kind, desc, n, exp, ids in rlog:
        print(f"{'OK ' if n == exp else 'BAD'} rework {kind:7} {n:3d}/{exp} {desc[:80]}  {ids[:4]}")
    print("brackets", len(blog), "footnotes", len(flog))
    if "--freeze" in sys.argv:
        fz = {"agree": (len(agree.LOG), sum(len(r[4].split("; ")) for r in agree.LOG)), "brackets": len(blog), "footnotes": len(flog),
              "fn_alt": [list(x) for x in FN_ALT_USED]}
        for ch_, kind, desc, n, exp, ids in rlog:
            key = {"subjfix": "subjfix", "the passive": "passive"}.get(desc.split(":")[0].split(" participle")[0], None)
            if desc.startswith("subjfix:"): fz["subjfix"] = n
            elif desc.startswith("the passive participle"): fz["passive"] = n
            elif desc.startswith("dative subjects"): fz["dative"] = n
            elif kind == "fix6": fz["fix6:" + desc] = n
            else: fz["rework:" + desc] = n
        for ch_, kind, desc, n, exp, ids in llog:
            fz["loan:" + desc] = n
        with open(HERE_ / "frozen.py", "w", encoding="utf-8") as f:
            f.write('"""Frozen counts of the Marathi pi-2 build (agree.py, rework.py, loans.py, brackets, footnotes); finish.py stops if one differs."""\n')
            f.write("FROZEN = {\n" + "".join(f"    {k!r}: {v!r},\n" for k, v in fz.items()) + "}\n")
        print("frozen", len(fz))
    if BR_EXPECTED is not None and (len(blog), len(flog)) != (BR_EXPECTED, FN_EXPECTED):
        errors.append(f"brackets / footnotes {len(blog)} / {len(flog)}, expected {BR_EXPECTED} / {FN_EXPECTED}")
    for e in errors: print("ERR", e)
    if "--write" in sys.argv or "--stage4" in sys.argv:
        if errors and "--stage4" not in sys.argv: sys.exit("errors: nothing written")
        save(data, OUT if "--write" in sys.argv else HERE_ / "stage4")
        with open(HERE_ / "brackets-placed.tsv", "w", encoding="utf-8") as f:
            f.write("chapter\tpali\tblock\ttext\n" + "".join("\t".join(map(str, x)) + "\n" for x in blog))
        with open(HERE_ / "footnotes-placed.tsv", "w", encoding="utf-8") as f:
            f.write("chapter\tpali\tblock\tn\tterm\n" + "".join("\t".join(map(str, x)) + "\n" for x in flog))
        with open(HERE_ / "rework-log.tsv", "w", encoding="utf-8") as f:
            f.write("kind\tfix\tcount\texpected\tblocks\n")
            for ch_, kind, desc, n, exp, ids in rlog:
                f.write(f"{kind}\t{desc}\t{n}\t{exp}\t{' '.join(ids)}\n")
        with open(HERE_ / "loans-log.tsv", "w", encoding="utf-8") as f:
            f.write("kind\trule\tcount\texpected\tblocks\n")
            for ch_, kind, desc, n, exp, ids in llog:
                f.write(f"{kind}\t{desc}\t{n}\t{exp}\t{' '.join(ids)}\n")
        with open(HERE_ / "pe-log.tsv", "w", encoding="utf-8") as f:
            f.write("chapter\tblock\tmarked\n" + "".join(f"{c}\t{b}\t{k}\n" for c, b, k in plog))
        with open(HERE_ / "agree-log.tsv", "w", encoding="utf-8") as f:
            f.write("block\tgender\tnoun\tnumber\tchanges\n" + "".join("\t".join(r) + "\n" for r in agree.LOG))
        with open(HERE_ / "swap-counts.tsv", "w", encoding="utf-8") as f:
            f.write("kind\trule\tchanges\texpected\tpali_count_in_changed_blocks\n")
            for kind, key, n, exp, tp, ok in rows_:
                f.write(f"{kind}\t{key}\t{n}\t{exp}\t{tp}\n")
        with open(HERE_ / "mismatches.tsv", "w", encoding="utf-8") as f:
            f.write("rule\tblock\tpali_count\tmarathi_count\tresolution\treason\n")
            for row in mm:
                f.write("\t".join(map(str, row)) + "\n")
        print("written", OUT if "--write" in sys.argv else HERE_ / "stage4")


if __name__ == "__main__":
    main()
