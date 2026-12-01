"""Steps 2-3 end to end: swap (make_std.build), rework (rework.py), first-use Pāli brackets and footnotes, per chapter.
Reads only the backup of the plain chapters. With --write, writes the plain Hindi chapters
(AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters/) and the logs in this folder; stops before writing if any
count is off.

Brackets (brackets.tsv): at the first occurrence of each term in each chapter, in a content line (not a heading),
in a block whose Pāli has the term, where the forms differ: «संस्कार (सङ्खार)». Not for राग (same form) or निर्वाण.
Footnotes (footnotes-hi.tsv, 18): at the first occurrence of the term in each chapter (same anchoring), after the
bracket, as «[^n]»; n runs through the book so the labels stay unique in the merged book file. The definitions
«[^n]: …» go at the end of the chapter file, after the last block, separated by a blank line (see report, step 4).
Adapted for pi-2 (2026-12-01) from ../../pi-1-std-terms/hi/finish.py, with the pi-1 step-6 lessons built in from the start:
the हेतु note only on a root-sense हेतु (FN_HX), the शीलव्रतोपादान «भी» text only after the शीलव्रतपरामर्श note (FN_ALT), काम only
on bare kāma, no bracket where the line's Pāli lacks that form (upādā, not upādāya; micchā, not micchāpatho), the markers
numbered in reading order. The loans stage (loans.py) runs after the rework, the «…पे०…» stage (pe.py, a copy of ../../pi-1-std-terms/pe.py) last.
usage: finish.py [--write] [--stage3]   (--stage3 writes hi/stage3/: the text after the rework and loans, before brackets)
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, csv, collections
from common import *
from engine import Pali
import make_std, rework, loans
import pe    # hi/pe.py: the «…pe…» → «…पे०…» stage

HERE_ = pathlib.Path(__file__).resolve().parent
SUFX = r"(?:ों|ो|ाओं|ाएँ|ओं|एँ|ें|याँ|यों)?"
# Pāli anchor per bracket / footnote term (IAST, on the lower-cased, bracket-free Pāli of the block)
PA = {
    "kusala": r"kusal MINUS (?<![a-zāīūṃñṅṇṭḍḷ])akusal|(?<!mah)ākusal|kusalatā", "akusala": r"(?<![a-zāīūṃñṅṇṭḍḷ])akusal|(?<!mah)ākusal",
    "abyākata": r"byākat", "ekaggatā": r"ekaggat", "khandha": r"khandh MINUS khandharas|dukkhakkhandh", "saññā": r"saññ",
    "saṅkhāra": r"saṅkhār", "viññāṇa": r"viññāṇ", "phassa": r"phass", "phoṭṭhabba": r"phoṭṭhabb", "vitakka": r"vitakk", "pīti": r"pīti",
    "upekkhā": r"upekkh MINUS anupekkh", "sati": r"\bsati\b|satindriy|sammāsati|micchāsati|satibal|satisambojjh|\basati\b|satiyā|satiṃ\b|upekkhāsati",
    "vīriya": r"vīriy|viriy", "jīvitindriya": r"jīvitindriy", "manasikāra": r"manasikār", "sampajañña": r"sampajañ",   # step 6: not on sampajānakārī (major #1)
    "hiri": r"(?<!a)hir[iī]", "ottappa": r"(?<![aā]n)ottapp", "ahirika": r"ahir[iī]k", "anottappa": r"[aā]nottapp", "adosa": r"\bados",
    "abhijjhā": r"(?<!an)[aā]bhijjh", "byāpāda": r"byāpād MINUS (?<![a-zāīūṃñṅṇṭḍḷ])abyāpād", "samatha": r"samath",
    "vipassanā": r"vipassan", "kiriyā": r"kiriy MINUS sacchikiriy|\bakiriy|kiriyat|pāpakiriy", "ārammaṇa": r"ārammaṇ",   # step 6: not on ārabbha (^2-885)
    "lokiya": r"lokiy", "lokuttara": r"lokuttar", "jhāna": r"jhān", "āsava": r"(?<!parām)āsav MINUS koṭṭhāsav",
    "gantha": r"ganth", "parāmāsa": r"parāmās", "kilesa": r"kiles|kiliṭṭh", "avijjā": r"avijj",   # step 6: not on parāmaṭṭha (^2-33, ^2-751)
    "vicikicchā": r"vicikicch MINUS vicikicchati", "uddhacca": r"uddhacc", "kukkucca": r"kukkucc", "thina": r"thīn|thin(?!at)",
    "issā": r"\bissā|issāsaṃyojan|issāk", "macchariya": r"macchar|macchera", "paṭigha": r"(?<![a-zāīūṃñṅṇṭḍḷ])paṭigh(?!āt)|paṭighānusay|paṭighasaṃyojan",
    "sakkāyadiṭṭhi": r"sakkāyadiṭṭh", "sīlabbataparāmāsa": r"sīlabbataparāmās", "viññāṇañcāyatana": r"ṇañcāyatan",
    "upādā rūpa": r"upādā(?!n|y)", "viññatti": r"viññatt", "paccaya": r"paccay MINUS idappaccayat", "paṭiccasamuppanna": r"paṭiccasamuppann",
    "paṭiccasamuppāda": r"paṭiccasamuppād", "puthujjana": r"puthujjan", "sekkha": r"sekkh", "sambojjhaṅga": r"sambojjhaṅg",
    "passaddhi": r"passaddh", "micchā": r"micch(?!āpath|att)", "sañcetanā": r"sañcetan", "paccavekkhaṇā": r"paccavekkh",
    "satipaṭṭhāna": r"satipaṭṭhān", "sammappadhāna": r"sammappadhān", "iddhipāda": r"iddhipād", "anupassanā": r"[aā]nupassan",   # step 6: not on anupassī (^2-205 …)
    "appamaññā": r"appamaññ", "vimutti": r"vimutt", "vimokkha": r"vimokkh", "samāpatti": r"samāpatt", "anusaya": r"[aā]nusay",
    "vipariyāsa": r"vipariyās|vipallās", "nekkhamma": r"nekkhamm", "sikkhāpada": r"sikkhāpad", "paṭisambhidā": r"paṭisambhid",
    "sotāpatti": r"sotāpatt", "sasaṅkhārika": r"sasaṅkhārik", "paṭipadā": r"paṭipad", "abhiññā": r"[aā]bhiññ(?!eyy)|abhijān",   # step 6: not on sasaṅkhārena (^2-280 …)
    "cakkhu": r"cakkh(?!andh)", "vāyāma": r"vāyām", "somanassa": r"somanass", "saḷāyatana": r"saḷāyatan", "aṭṭhaṅgika": r"aṭṭhaṅgik",
    "cuti": r"(?<![a-zāīūṃñṅṇṭḍḷ])cut[io]|cavan", "micchācāra": r"micchācār", "asaññasatta": r"asaññasatt",
    "saddhā": r"saddh MINUS passaddh", "paññā": r"paññ MINUS paññatt", "dosa": r"dos MINUS \bados", "taṇhā": r"taṇh",
    "diṭṭhi": r"diṭṭh(?:i|ī|u|āsav|ogh)", "magga": r"magg MINUS kummagg", "ariya": r"ariy", "mettā": r"mett", "anabhijjhā": r"anabhijjh",
    "abyāpāda": r"(?<![a-zāīūṃñṅṇṭḍḷ])abyāpād", "asekkha": r"asekkh", "bojjhaṅga": r"bojjhaṅg", "kāyagantha": r"kāyaganth",
    "sīlabbatupādāna": r"sīlabbatupādān", "ākiñcaññāyatana": r"ākiñc(?:aññ)?āyatan", "ākāsānañcāyatana": r"ākāsānañcāyatan",
    "nevasaññānāsaññāyatana": r"nevasaññānāsaññāyatan", "sammā": r"sammā(?!sambuddh)|sammatt", "sacca": r"sacc",
    "arahatta": r"arahatt", "sakadāgāmi": r"sakadāgām", "iddhi": r"(?<![a-zāīūṃñṅṇṭḍḷ])iddh(?!ipād)", "padhāna": r"(?<![a-zāīūṃñṅṇṭḍḷ])padhān",
    "sota": r"(?<![a-zāīūṃñṅṇṭḍḷ])sot(?:a|e|o|ena|aṃ|in|āyatan)(?!patt|pann)", "ghāna": r"ghān", "jivhā": r"jivh", "domanassa": r"domanass",
    # footnote-only keys
    "kiriya": r"kiriy MINUS sacchikiriy|\bakiriy|kiriyat|pāpakiriy",
    "hetu": r"(?<![a-zāīūṃñṅṇṭḍḷ])het[uū]\b|sahetuk|(?<![a-zāīūṃñṅṇṭḍḷ])ahetuk|hetusampayutt|hetuvippayutt|kusalahet|byākatahet|pahātabbahetuk|hetū dhamm",
    "gantha (kāyagantha)": r"ganth", "yoga": r"(?:\b|kāma|bhava|diṭṭhi|avijjā)yog|yogakkhem", "sekkha / asekkha": r"sekkh",   # step 6: (a)yogakkhemakāmā (^2-514)
    "upādā(ya) rūpa": r"upādā(?!n|y?iṇ|y?inn)|upādāy",
    "paṭisambhidā (attha-, dhamma-, nirutti-, paṭibhāna-)": r"paṭisambhid",
    "kāma": r"(?<![a-zāīūṃñṅṇṭḍḷ])kām(?:a|ā|ehi|esu|e|ānaṃ|aṃ)\b", "vibhava": r"vibhav",
}
# Hindi forms to look for, per key (default: the term column); a list = any of them
HF = {"gantha (kāyagantha)": ["ग्रन्थ", "कायग्रन्थ"], "sekkha / asekkha": ["शैक्ष", "अशैक्ष"],
      "upādā(ya) rūpa": ["उपादाय रूप", "उपादाय"],   # pi-1 step 6: the marker after the whole term «उपादाय रूप[^n]»
      "upādā rūpa": ["उपादाय रूप", "उपादाय"], "paṭisambhidā (attha-, dhamma-, nirutti-, paṭibhāna-)": ["प्रतिसम्भिदा"],
      "vibhava": ["विभव", "विभवतृष्णा"], "kāma": ["काम"]}
# the हेतु note only on a root-sense हेतु (pi-1 step-6 lesson): the Hindi contexts of the root sense
FN_HX = {"hetu": r"(?:हेतु(?:ओं)? (?:रूपी|वाल[ाेी]|से (?:रहित|जुड़|अलग))|(?:कुशल|अकुशल|अव्याकृत|तीन|छह|नौ|कितने) हेतु|हेतुओं (?:से|वाल))"}
# step 6: a bracket's own Hindi pattern where the term's form also has a non-term use (adverbial सम्यक रूप से, ^2-175)
BR_HX = {"sammā": r"(?<![ऀ-ॿ\-])सम्यक(?! रूप से)(?![ऀ-ॿ\-])"}


def rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


BR = [r for r in rows(STD / "brackets.tsv") if r["bracket_hi"] != r["term_hi"]]
FNS = rows(STD / "footnotes-hi.tsv")
HEAD = re.compile(r"^#")


# pi-1 step 6 (review6-hi.md §2 of pi-1): blocks where a footnote's term is not in the footnote's sense. hetu at ^1-1344 / ^1-1345
# (ṭhānakusalatā: «hetū paccayāti ubhayampetaṃ aññamaññavevacanaṃ», cause and condition, not the roots), so 4-03 gets
# no hetu note (the old [^57] is gone).
FN_SKIP = {}
FN_SKIP_EXPECTED = 0          # chapters that lose their note through FN_SKIP
# step 6: the sīlabbatupādāna note says «यहाँ भी …», a back-reference to the sīlabbataparāmāsa note. Where that note does
# not come before it in the chapter (4-02), the full text is used.
FN_ALT = {"sīlabbatupādāna": ("sīlabbataparāmāsa",
          "यहाँ “शील” का अर्थ सदाचार नहीं, बल्कि बाहरी नियम है: नियमों और व्रतों को ही शुद्धि का मार्ग मानकर उन्हें कसकर पकड़े रहना।")}
FN_ALT_EXPECTED = 1          # chapter 6 (^2-233): its शीलव्रतोपादान note comes without a शीलव्रतपरामर्श note before it
TMP = re.compile(r"\[\^K(\d+)\]")

HYPH_OK = {"sambojjhaṅga", "paṭisambhidā (attha-, dhamma-, nirutti-, paṭibhāna-)", "paṭisambhidā"}   # the awakening factors are written X-सम्बोध्यंग: the bracket follows the compound


def term_rx(forms, key=""):
    alt = "|".join(sorted((re.escape(f) for f in forms), key=len, reverse=True))
    pre = r"(?<![" + L + r"])" if key in HYPH_OK else r"(?<![" + L + r"\-])"
    return re.compile(pre + r"(?:" + alt + r")" + SUFX + r"(?![" + L + r"\-])")


PLINES = {}   # block -> its Pāli lines (bracket-free, lower-cased), aligned one to one with the Hindi lines (verify_hi)


def first_hit(bl, P, pali_key, forms, start=None, skip=(), hx=None):
    """first (block index, start, end, word) of the term in a content line whose own Pāli line has the term (pi-2: line-level
    anchoring, so no bracket or note lands on a line whose Pāli lacks the form, e.g. micchāpatho, upādāya rūpaṃ)"""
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
                        return bi, pos + x.start(), pos + x.end(), x.group(0)
            pos += len(line) + 1
    return None


def place(data, P, blog, flog):
    errors = []; tmp = []; skipped = []; alts = []
    for ci, (ch, bl, tail) in enumerate(data):
        # brackets
        for r in BR:
            key = r["pali"]; forms = HF.get(key, [r["term_hi"]])
            if key not in PA:
                errors.append(f"no Pāli anchor for bracket {key}"); continue
            hit = first_hit(bl, P, key, forms, hx=BR_HX.get(key))
            if not hit: continue
            bi, s, e, word = hit
            b = bl[bi]; m, restore = mask(b[1])
            ins = " (" + r["bracket_hi"].split(" (", 1)[1]           # « (सङ्खार)»
            if key == "upādā rūpa" and not word.startswith("उपादाय रूप"):
                ins = " (उपादा)"                                     # the adjective alone: its Pāli upādā
            m = m[:e] + ins + m[e:]
            b[1] = restore(m)
            blog.append((ch, key, b[0], word + ins))
        # footnotes, after the bracket if there is one; a temporary label [^Kk] first, numbered in reading order below
        for r in FNS:
            key = r["pali"]; forms = HF.get(key, [r["term"]])
            hit = first_hit(bl, P, key, forms, skip=FN_SKIP.get(key, ()), hx=FN_HX.get(key))
            if not hit:
                if FN_SKIP.get(key) and first_hit(bl, P, key, forms):
                    skipped.append((ch, key))
                continue
            bi, s, e, word = hit
            if key in FN_HX:                     # the marker right after हेतु(ओं), not after the whole context
                e = s + len(re.match(r".*?हेतु(?:ओं)?", word).group(0))
            b = bl[bi]; m, restore = mask(b[1])
            after = re.match(r" \([^()]*\)", m[e:])
            if after: e += after.end()
            k = len(tmp)
            m = m[:e] + f"[^K{k}]" + m[e:]
            b[1] = restore(m)
            tmp.append((ch, key, b[0], word, r["footnote"]))
    # step 6: number the markers in reading order through the book (chapters in book order, then position)
    n_fn = 0; defs = collections.defaultdict(list); keys_seen = collections.defaultdict(list)
    for ch, bl, tail in data:
        for b in bl:
            def num(x):
                nonlocal n_fn
                n_fn += 1
                ch_, key, bid, word, text = tmp[int(x.group(1))]
                if key in FN_ALT and FN_ALT[key][0] not in keys_seen[ch]:
                    text = FN_ALT[key][1]; alts.append((ch, key, bid))
                keys_seen[ch].append(key)
                defs[ch].append(f"[^{n_fn}]: {text}")
                flog.append((ch, key, bid, n_fn, word))
                return f"[^{n_fn}]"
            b[1] = TMP.sub(num, b[1])
    if len(flog) != len(tmp):
        errors.append(f"footnotes: {len(flog)} numbered of {len(tmp)} placed")
    if len(skipped) != FN_SKIP_EXPECTED:
        errors.append(f"footnotes skipped by FN_SKIP: {skipped} (expected {FN_SKIP_EXPECTED})")
    if FN_ALT_EXPECTED is not None and len(alts) != FN_ALT_EXPECTED:
        errors.append(f"footnotes with FN_ALT text: {alts} (expected {FN_ALT_EXPECTED})")
    # definitions at the end of each chapter, after its last block
    out = []
    for ch, bl, tail in data:
        if defs[ch]:
            assert not tail.strip(), (ch, tail)
            last = bl[-1]
            last[1] = last[1].rstrip("\n") + "\n\n" + "\n".join(defs[ch]) + "\n"
        out.append((ch, bl, tail))
    return out, errors


def main():
    data, rows_, mm, errors = make_std.build()
    if errors:
        sys.exit("swap errors: " + "; ".join(errors[:5]))
    rlog = []
    errors += rework.apply(data, rlog)
    P = pali_index()
    PLINES.update({i: [re.sub(r"\[[^\]]*\]", " ", l).lower() for l in t.split("\n") if l.strip()] for i, t in pali_raw().items()})
    llog = []                                    # finish brief item 3: the Urdu-Persian loans (loans.py)
    errors += loans.apply(data, P, llog)
    if "--stage3" in sys.argv:
        save(data, HERE_ / "stage3"); print("written stage3", "errors:", errors[:8])
    blog, flog = [], []
    data, e2 = place(data, P, blog, flog)
    errors += e2
    plog = []                                    # finish brief item 2: «…» → «…पे०…», anchored to the Pāli (../pe.py)
    e3, n_pe = pe.mark(data, pali_raw(), plog)
    errors += e3
    for ch_, kind, desc, n, exp, ids in llog:
        print(f"{'OK ' if n == exp else 'BAD'} loan {n:3d}/{exp} {desc[:90]}")
    print("…पे०…", n_pe, "in", len(plog), "blocks")
    for ch_, kind, desc, n, exp, ids in rlog:
        print(f"{'OK ' if n == exp else 'BAD'} rework {ch_:5} {n:3d}/{exp} {desc[:90]}  {ids[:4]}")
    print("brackets", len(blog), "footnotes", len(flog), "FN_ALT", sum(1 for x in flog if x[1] == "sīlabbatupādāna"))
    for e in errors: print("ERR", e)
    if "--write" in sys.argv or "--stage4" in sys.argv:
        if errors and "--stage4" not in sys.argv: sys.exit("errors: nothing written")
        if "--write" in sys.argv:
            save(data, OUT)
        else:
            save(data, HERE_ / "stage4")
        with open(HERE_ / "brackets-placed.tsv", "w", encoding="utf-8") as f:
            f.write("chapter\tpali\tblock\ttext\n" + "".join("\t".join(map(str, x)) + "\n" for x in blog))
        with open(HERE_ / "footnotes-placed.tsv", "w", encoding="utf-8") as f:
            f.write("chapter\tpali\tblock\tn\tterm\n" + "".join("\t".join(map(str, x)) + "\n" for x in flog))
        with open(HERE_ / "rework-log.tsv", "w", encoding="utf-8") as f:
            f.write("chapter\tkind\tfix\tcount\texpected\tblocks\n")
            for ch_, kind, desc, n, exp, ids in rlog:
                f.write(f"{ch_}\t{kind}\t{desc}\t{n}\t{exp}\t{' '.join(ids)}\n")
        with open(HERE_ / "loans-log.tsv", "w", encoding="utf-8") as f:
            f.write("kind\trule\tcount\texpected\tblocks\n")
            for ch_, kind, desc, n, exp, ids in llog:
                f.write(f"{kind}\t{desc}\t{n}\t{exp}\t{' '.join(ids)}\n")
        with open(HERE_ / "pe-log.tsv", "w", encoding="utf-8") as f:
            f.write("chapter\tblock\tmarked\n" + "".join(f"{c}\t{b}\t{k}\n" for c, b, k in plog))
        with open(HERE_ / "swap-counts.tsv", "w", encoding="utf-8") as f:
            f.write("kind\trule\tchanges\texpected\tpali_count_in_changed_blocks\n")
            for kind, key, n, exp, tp, ok in rows_:
                f.write(f"{kind}\t{key}\t{n}\t{exp}\t{tp}\n")
        with open(HERE_ / "mismatches.tsv", "w", encoding="utf-8") as f:
            f.write("rule\tblock\tpali_count\thindi_count\tresolution\treason\n")
            for row in mm:
                f.write("\t".join(map(str, row)) + "\n")
        print("written", OUT if "--write" in sys.argv else HERE_ / "stage4")


if __name__ == "__main__":
    main()
