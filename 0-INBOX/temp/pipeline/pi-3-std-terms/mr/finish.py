"""Steps 2-3 end to end for the Marathi pi-3: swap (make_std.build), rework (rework.py), loans (loans.py), first-use Pāli
brackets and footnotes, per chapter, then «…पे०…» (pe.py). Reads only the backup of the plain chapters. With --write, writes
the plain Marathi chapters (AI_translation/marathi/pi-3-marathi-plain-rails_split_chapters/) and the logs in this folder;
stops before writing if any count is off.

Brackets (brackets.tsv, bracket_mr): at the first occurrence of each term in each chapter, in a content line (not a
heading), on a line whose own Pāli line has the term, where the forms differ: «संस्कार (सङ्खार)», after the whole word with
its attached postposition («स्कन्धांच्या संग्रहाने (सङ्गह)»).
Footnotes (footnotes-mr.tsv, 10): at the first occurrence of the term in each chapter (same anchoring), after the
bracket, as «[^n]»; n runs through the book in reading order. The definitions «[^n]: …» go at the end of the chapter file.
Adapted from ../hi/finish.py (pi-3: the Pāli anchors, FN_SKIP ^3-352, the संग्रह note on संग्रह / संगृहीत) and
../../pi-2-std-terms/mr/finish.py (the Marathi stems, SUFX, the हेतू and काम patterns), with the step-6 lessons built in:
the हेतू note only on a root-sense हेतू, काम only on bare kāma, योग also on *ayoganiya*, the sense-organ brackets only on
the organ's own genitive (not inside चक्षुविज्ञान, श्रोत्रेन्द्रिय …), no bracket where the line's Pāli lacks the form.
usage: finish.py [--write] [--stage3] [--stage4]
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, csv, collections
from common import *
from engine import Pali
import make_std, rework, loans
import pe    # mr/pe.py: the «…pe…» → «…पे०…» stage

HERE_ = pathlib.Path(__file__).resolve().parent
# after the stem: nothing, a vowel sign / anusvāra, or an attached postposition (not a virama, not व; ../../pi-2-std-terms/mr)
SUFX = r"(?:[ािीुूेैोौंँ][" + L + r"]*|(?:च|ल|न|त|श|स|क|प|म|ब|ह|द)[" + L + r"]*)?"
# Pāli anchor per bracket / footnote term (IAST, on the lower-cased, bracket-free Pāli of the block)
L_ = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
PA = {
    "kusala": r"kusal MINUS " + L_ + r"akusal", "akusala": L_ + r"akusal", "abyākata": r"byākat", "khandha": r"khandh",
    "saññā": r"saññ", "saṅkhāra": r"saṅkhār", "viññāṇa": r"viññāṇ", "phassa": r"phass", "phoṭṭhabba": r"phoṭṭhabb",
    "vitakka": r"vitakk", "pīti": r"pīti", "upekkh": r"upekkh", "upekkhā": r"upekkh", "sati": r"\bsat(?:i|indriy|ipaṭṭhān)",
    "vīriya": r"vīriy", "jīvitindriya": r"jīvitindriy", "manasikāra": r"manasikār|\bmanasi\b", "ārammaṇ": r"ārammaṇ",
    "ārammaṇa": r"ārammaṇ", "lokiya": r"lokiy", "lokuttara": r"lokuttar", "jhāna": r"jhān", "āsava": r"āsav", "gantha": r"ganth",
    "parāmāsa": r"parāmās", "kilesa": r"kiles", "avijjā": r"avijj", "paccaya": r"paccay", "paṭiccasamuppāda": r"paṭiccasamuppād",
    "sekkha": r"sekkh MINUS asekkh", "sambojjhaṅga": r"sambojjhaṅg", "micchā": r"micch", "satipaṭṭhāna": r"satipaṭṭhān",
    "sammappadhāna": r"sammappadhān", "iddhipāda": r"iddhipād", "appamaññā": r"appamaññ", "cakkhu": r"cakkh",
    "somanassa": r"somanass", "saḷāyatana": r"saḷāyatan", "aṭṭhaṅgika": r"aṭṭhaṅgik", "saṅgaha": r"saṅgah(?!it) MINUS " + L_ + r"asaṅgah(?!it)|āsaṅgah",
    "sampayutta": r"sampayutt", "saddhā": r"saddh", "paññā": r"paññ", "taṇhā": r"taṇh", "magga": r"magg", "ariya": r"ariy",
    "mettā": r"mett", "asekkha": r"asekkh", "bojjhaṅga": r"bojjhaṅg", "sammā": r"sammā(?!sambuddh)|sammatt", "sacca": r"sacc",
    "iddhi": L_ + r"iddh(?!ipād)", "padhāna": L_ + r"padhān", "sota": L_ + r"sot", "ghāna": L_ + r"ghān", "jivhā": r"j[iī]vh",
    "domanassa": r"domanass", "asaṅgaha": r"asaṅgah(?!it)|āsaṅgah", "saṅgahita": L_ + r"saṅgahit", "asaṅgahita": r"asaṅgahit",
    "vippayutta": r"vippayutt", "sampayoga": r"sampayog", "vippayoga": r"vippayog",
    # step 6: saṅgaha also on the compound member (khandhasaṅgahena), asaṅgaha also in saṅgahāsaṅgaha (^3-170), yoga also ayoganiya (^3-453)
    # footnote-only keys
    "hetu": L_ + r"het[uū]|sahetuk|" + L_ + r"ahetuk|hetusampayutt|hetuvippayutt|pahātabbahetuk|maggahetuk",
    "gantha (kāyagantha)": r"ganth", "yoga": L_ + r"a?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog", "sekkha / asekkha": r"sekkh",
    "kāma": L_ + r"kām(?:a|ā|ehi|esu|e|ānaṃ|aṃ)\b", "saṅgaha (footnote)": r"saṅgah",
}
# Marathi forms to look for, per key (default: the term column); a list = any of them
HF = {"gantha (kāyagantha)": ["ग्रन्थ", "कायग्रन्थ"], "sekkha / asekkha": ["शैक्ष", "अशैक्ष"], "kāma": ["काम"],
      "saṅgaha (footnote)": ["संग्रह", "संगृहीत"]}
LT = L
# the हेतू note only on a root-sense हेतू (pi-1 / pi-2 step-6 lesson; ../../pi-2-std-terms/mr/finish.py)
FN_HX = {
    "hetu": (r"(?<![" + LT + r"\-])(?<!हे )(?<!हा )(?<!(?<![" + LT + r"])ही )हेतू(?:ं)?(?=(?:शी| असलेल| नसलेल|सह|पासून| आहे| आहेत))"
             r"|(?<=स्वतः )हेतू"),
    # काम only on the bare kāma, not on कामावचर, कामलोकातील or काम 'work'
    "kāma": r"(?<![" + LT + r"\-])काम(?:ां(?=[" + LT + r"])|(?![" + LT + r"\-]))(?! कर)",
}
# a bracket's own Marathi pattern where the term's form also has a non-term use: सम्यक; the sense organs only in their own
# genitive («चक्षूचे आयतन», «श्रोत्राचा धातू»), not inside चक्षुविज्ञान, श्रोत्रेन्द्रिय, जिह्वाविज्ञान (other Pāli words)
BR_HX = {"sammā": r"(?<![" + LT + r"\-])सम्यक(?! रीतीने)(?![" + LT + r"\-])",
         "cakkhu": r"(?<![" + LT + r"\-])चक्षू(?=च)", "sota": r"(?<![" + LT + r"\-])श्रोत्रा(?=च)",
         "ghāna": r"(?<![" + LT + r"\-])घ्राणा(?=च)", "jivhā": r"(?<![" + LT + r"\-])जिह्वे(?=च)",
         "micchā": r"(?<![" + LT + r"\-])मिथ्या(?![" + LT + r"\-])"}

def rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


BR = [r for r in rows(STD / "brackets.tsv") if r["bracket_mr"] != r["term_mr"]]
FNS = rows(STD / "footnotes-mr.tsv")
# iCloud can hand back an evicted file empty: stop rather than build without the approved tables (62 brackets, 10 notes)
if len(BR) != 62 or len(FNS) != 10:
    sys.exit(f"brackets.tsv / footnotes-mr.tsv not read in full ({len(BR)} / {len(FNS)}): run brctl download and retry")
HEAD = re.compile(r"^#")


# pi-1 step 6 (review6-hi.md §2 of pi-1): blocks where a footnote's term is not in the footnote's sense. hetu at ^1-1344 / ^1-1345
# (ṭhānakusalatā: «hetū paccayāti ubhayampetaṃ aññamaññavevacanaṃ», cause and condition, not the roots), so 4-03 gets
# no hetu note (the old [^57] is gone).
FN_SKIP = {"saṅgaha (footnote)": {"3-352"}}   # step 6: ^3-352 *saṅgahaṃ gatā* (included in the ninth exposition) is not the count sense of the note
FN_SKIP_EXPECTED = 1          # chapters that lose their note through FN_SKIP (ch 10: no other संग्रह / संगृहीत)
# step 6: the sīlabbatupādāna note says «यहाँ भी …», a back-reference to the sīlabbataparāmāsa note. Where that note does
# not come before it in the chapter (4-02), the full text is used.
FN_ALT = {}                  # pi-3 has no sīlabbatupādāna note
FN_ALT_EXPECTED = 0
# a footnote whose anchor differs from the bracket of the same Pāli key: the संग्रह note goes on the first संग्रह or संगृहीत
FN_KEY = {"saṅgaha": "saṅgaha (footnote)"}
TMP = re.compile(r"\[\^K(\d+)\]")

HYPH_OK = {"sambojjhaṅga", "paṭisambhidā (attha-, dhamma-, nirutti-, paṭibhāna-)", "paṭisambhidā"}   # the awakening factors are written X-सम्बोध्यंग: the bracket follows the compound


def stems(form):
    """the term and its oblique stems: वेदना → वेदने-, जिह्वा → जिह्वे- (../../pi-2-std-terms/mr/finish.py)"""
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


PLINES = {}   # block -> its Pāli lines (bracket-free, lower-cased), aligned one to one with the Marathi lines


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
                        e = x.end()
                        if hx:                                   # the whole word (with its postposition)
                            y = re.match(r"[" + L + r"]*", line[e:]); e += y.end()
                        return bi, pos + x.start(), pos + e, line[x.start():e]
            pos += len(line) + 1
    return None


def place(data, P, blog, flog):
    errors = []; tmp = []; skipped = []; alts = []
    for ci, (ch, bl, tail) in enumerate(data):
        # brackets
        for r in BR:
            key = r["pali"]; forms = HF.get(key, [r["term_mr"]])
            if key not in PA:
                errors.append(f"no Pāli anchor for bracket {key}"); continue
            hit = first_hit(bl, P, key, forms, hx=BR_HX.get(key))
            if not hit: continue
            bi, s, e, word = hit
            b = bl[bi]; m, restore = mask(b[1])
            ins = " (" + r["bracket_mr"].split(" (", 1)[1]           # « (सङ्खार)»
            if key == "upādā rūpa" and not word.startswith("उपादाय रूप"):
                ins = " (उपादा)"                                     # the adjective alone: its Pāli upādā
            m = m[:e] + ins + m[e:]
            b[1] = restore(m)
            blog.append((ch, key, b[0], word + ins))
        # footnotes, after the bracket if there is one; a temporary label [^Kk] first, numbered in reading order below
        for r in FNS:
            key = FN_KEY.get(r["pali"], r["pali"])
            forms = HF.get(key, [x.strip() for x in r["term"].replace("(", "/").replace(")", "").split("/") if x.strip()])
            hit = first_hit(bl, P, key, forms, skip=FN_SKIP.get(key, ()), hx=FN_HX.get(key))
            if not hit:
                if FN_SKIP.get(key) and first_hit(bl, P, key, forms):
                    skipped.append((ch, key))
                continue
            bi, s, e, word = hit
            b = bl[bi]; m, restore = mask(b[1])
            after = re.match(r" \((?!\d+\))[^()]*\)", m[e:])      # a Pāli bracket, not a list number «(5)» (pi-2 step 6)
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
    errors += rework.apply(data, rlog, pali_raw())    # fix6: Pāli-anchored (step 6)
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
            f.write("rule\tblock\tpali_count\tmarathi_count\tresolution\treason\n")
            for row in mm:
                f.write("\t".join(map(str, row)) + "\n")
        print("written", OUT if "--write" in sys.argv else HERE_ / "stage4")


if __name__ == "__main__":
    main()
