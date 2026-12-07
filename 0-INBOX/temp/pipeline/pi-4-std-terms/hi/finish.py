"""Steps 2-3 end to end: swap (make_std.build), rework (rework.py), first-use Pāli brackets and footnotes, per chapter.
Reads only the backup of the plain chapters. With --write, writes the plain Hindi chapters
(AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/) and the logs in this folder; stops before writing if any
count is off.

Brackets (brackets.tsv): at the first occurrence of each term in each chapter, in a content line (not a heading),
in a line whose Pāli has the term, where the forms differ: «स्रोतापन्न (सोतापन्न)». Not for राग, समापत्ति (same form).
Footnotes (footnotes-hi.tsv, 8): at the first occurrence of the term in each chapter (same anchoring), after the
bracket, as «[^n]»; n runs through the book so the labels stay unique in the merged book file. The definitions
«[^n]: …» go at the end of the chapter file, after the last block, separated by a blank line (see report, step 4).
Adapted for pi-4 (2026-12-03) from ../../pi-3-std-terms/hi/finish.py (copied, not imported), with pi-3's lessons in from the
start: no bracket where the line's Pāli lacks that form; markers numbered in reading order; guards on the table sizes.
pi-4: the sekkha note in its person wording (footnote_alt, review #12) wherever the context is persons (every pi-4 use);
the कायसाक्षी note at the first कायसाक्षी (not at samayavimutta); sakadāgāmi (compound) and sakadāgāmī (person) kept
apart by their Hindi contexts (BR_HX); no kiriya / hetu / upādāya / paccaya notes (not in footnotes-hi.tsv).
The loans stage (loans.py) runs after the rework, the «…पे०…» stage (pe.py) last.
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
L_ = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
PA = {   # pi-4: every key of brackets.tsv (93) and footnotes-hi.tsv (8)
    "kusala": r"kusal MINUS " + L_ + r"akusal", "akusala": L_ + r"akusal|(?<=kusal)ākusal", "khandha": r"khandh", "saññā": r"saññ",
    "saṅkhāra": r"saṅkhār", "viññāṇa": r"viññāṇ", "phassa": r"phass", "phoṭṭhabba": r"phoṭṭhabb", "vitakka": r"vitakk",
    "pīti": r"pīti", "upekkhā": r"upekkh", "sati": r"\bsat(?:i|indriy|ipaṭṭhān)|sammāsati|anussati|paṭissati|muṭṭhassat|upaṭṭhitassat",
    "vīriya": r"v[iī]riy", "jīvitindriya": r"jīvitindriy", "sampajañña": r"sampajaññ", "hiri": L_ + r"hiri(?!k)|hirimā|hirī",
    "ottappa": L_ + r"ottapp", "ahirika": r"ahirik", "anottappa": r"anottapp", "adosa": r"adoso|adosa", "abhijjhā": r"abhijjh",
    "byāpāda": r"byāpād MINUS " + L_ + r"abyāpād", "samatha": r"samath", "vipassanā": r"vipassan", "lokuttara": r"lokuttar", "jhāna": r"jhān",
    "āsava": r"āsav", "parāmāsa": r"parāmās", "kilesa": r"kiles", "avijjā": r"avijj", "vicikicchā": r"vicikicch",
    "uddhacca": r"uddhacc", "kukkucca": r"kukkucc", "thina": r"th[iī]n", "issā": L_ + r"iss[āu]|issukī|issāy", "macchariya": r"macchar|macche",
    "sīlabbataparāmāsa": r"sīlabbataparāmās", "puthujjana": r"puthujjan", "sekkha": r"sekkh MINUS asekkh", "passaddhi": r"passaddh",
    "micchā": r"micch", "paccavekkhaṇā": r"paccavekkh", "sammappadhāna": r"sammappadhān", "vimutti": r"vimutti",
    "vimokkha": r"vimokkh", "vipariyāsa": r"vipariyās", "nekkhamma": r"nekkhamm", "sotāpatti": r"sotāpatti",
    "sasaṅkhārika": r"sasaṅkhārik", "paṭipadā": r"paṭipad", "abhiññā": r"abhiññ", "cakkhu": r"cakkh", "somanassa": r"somanass",
    "aṭṭhaṅgika": r"aṭṭhaṅgik", "cuti": r"\bcut|cavamān", "micchācāra": r"micchācār", "paññatti": r"paññatt",
    "sotāpanna": r"sotāpann", "kāyasakkhī": r"kāyasakkh", "saddhānusārī": r"saddhānusār", "paccekasambuddha": r"paccekasambuddh|paccekabuddh",
    "uddhaṃsota": r"uddhaṃsot", "thera": L_ + r"ther[oa]", "pabbajjā": r"pabbaj", "saddhā": r"saddh", "paññā": r"paññ(?!att)",
    "dosa": r"dos[oaā]", "diṭṭhi": r"diṭṭh", "magga": r"magg MINUS sammaggat", "ariya": r"ariy", "anabhijjhā": r"anabhijjh",
    "abyāpāda": r"abyāpād|abyāpann", "asekkha": r"asekkh", "sammā": r"sammā(?!sambuddh)|sammatt|\bsamā\b|\bsamādiṭṭh", "sacca": r"sacc",
    "arahatta": r"arahatt", "sakadāgāmi": r"sakadāgāmi(?:phal|magg)", "iddhi": L_ + r"iddh", "padhāna": L_ + r"padhān",
    "sota": L_ + r"sot(?!āpa)", "ghāna": r"ghān", "jivhā": r"j[iī]vh", "domanassa": r"domanass",
    "sakadāgāmī": r"sakadāgām(?:ī|ino|issa)\b", "saddhāvimutta": r"saddhāvimutt", "arahanta": r"\barah(?!att)",
    "paññāvimutta": r"paññāvimutt(?!i)", "ubhatobhāgavimutta": r"ubhatobhāgavimutt", "diṭṭhippatta": r"diṭṭhippatt",
    "sammāsambuddha": r"sammāsambuddh", "akaniṭṭha": r"akaniṭṭh", "rāga": r"rāg", "samāpatti": r"samāpatt",
    # footnote-only keys
    "sekkha / asekkha": r"sekkh", "kāma": L_ + r"kām(?:a|ā|ehi|esu|e|ānaṃ|aṃ)",  # pi-4: no \b, so the compounds count (kāmarāga ^4-42, kāmesumicchācāra ^4-132, kāmāsava)
}
# Hindi forms to look for, per key (default: the term column); a list = any of them
HF = {"sekkha / asekkha": ["शैक्ष", "अशैक्ष"], "kāma": ["काम"],
      "saddhā": ["श्रद्धा", "श्रद्धावान"]}   # step 6 (review6 minor 13): *saddhā* (adj.) «श्रद्धावान» at ^4-13 is the first in ch 2
FN_HX = {}
# a bracket's own Hindi pattern where the term's form also has another use in pi-4
BR_HX = {
    "sammā": r"(?<![ऀ-ॿ\-])सम्यक(?! रूप से)(?![ऀ-ॿ\-])",
    "magga": r"(?<![ऀ-ॿ\-])(?<!मिथ्या )(?<!\(मिच्छा\) )(?<!निश्चित )(?<!सम्यक )(?<!\(सम्मा\) )मार्ग(?! पर चल)(?:ों)?(?![ऀ-ॿ\-])",
    # not paṭipanno, micchāpatho, niyāma; step 6 (review6 minor 7): not *sammaggatā* «सम्यक मार्ग पर पहुँचे हुए» (no *magga*)
    "diṭṭhi": r"(?<![ऀ-ॿ\-])(?<!दिव्य )(?<!मनुष्यों की )दृष्टि(?:यों)?(?![ऀ-ॿ\-])",           # not dibbena cakkhunā, atikkantamānusakena
    "sakadāgāmi": r"(?<![ऀ-ॿ\-])सकृदागामी(?= के फल)",                                       # the compound member (sakadāgāmiphala)
    "sakadāgāmī": r"(?<![ऀ-ॿ\-])सकृदागामी(?! के फल)(?![ऀ-ॿ\-])",                             # the person
}


# step 6 (fix6-brief.md, review6-hi.md)
BR_SKIP_ALL = {"T-1"}            # minor 11: the homage line as approved pi-1 / pi-2 / pi-3, with no brackets
BR_SKIP = {"kusala": ("4-156",)}  # minor 6: *parisā … kusalā hoti sahitāsahitassa*, kusala 'skilled', the only such use in pi-4
BR_ONCE = [{"sakadāgāmi", "sakadāgāmī"}]   # minor 12: one Hindi term, two Pāli stems: one bracket per chapter, at the first


def rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


BR = [r for r in rows(STD / "brackets.tsv") if r["bracket_hi"] != r["term_hi"]]
FNS = rows(STD / "footnotes-hi.tsv")
# iCloud can hand back an evicted file empty: stop rather than build without the approved tables (93 rows, 91 with a
# bracket that differs from the term; 8 notes)
if len(BR) != 91 or len(FNS) != 8:
    sys.exit(f"brackets.tsv / footnotes-hi.tsv not read in full ({len(BR)} / {len(FNS)}): run brctl download and retry")
HEAD = re.compile(r"^#")


FN_SKIP = {}                 # pi-4: no block where a note's term is in another sense
FN_SKIP_EXPECTED = 0
# review #12: the sekkha note in the person wording (footnote_alt) where the context is persons: in pi-4 every use is a
# person (sekkhā / asekkho puggalā, the mātikā items, ^4-11, ^4-19); a dhamma context would keep the approved text.
FN_ALT_PERSON = {"sekkha / asekkha"}
FN_ALT = {}
FN_ALT_EXPECTED = None
FN_KEY = {}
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
        once_done = set()
        skip_all = tuple(b[0] for b in bl if b[0] in BR_SKIP_ALL)
        for r in BR:
            key = r["pali"]; forms = HF.get(key, [r["term_hi"]])
            if key not in PA:
                errors.append(f"no Pāli anchor for bracket {key}"); continue
            grp = next((g for g in BR_ONCE if key in g), None)
            if grp:
                if id(grp) in once_done: continue
                once_done.add(id(grp))
                cands = []
                for r2 in BR:
                    if r2["pali"] in grp:
                        h2 = first_hit(bl, P, r2["pali"], HF.get(r2["pali"], [r2["term_hi"]]), skip=skip_all,
                                       hx=BR_HX.get(r2["pali"]))
                        if h2: cands.append((h2[0], h2[1], r2, h2))
                if not cands: continue
                _, _, r, hit = min(cands, key=lambda c: (c[0], c[1])); key = r["pali"]
            else:
                hit = first_hit(bl, P, key, forms, skip=skip_all + tuple(BR_SKIP.get(key, ())), hx=BR_HX.get(key))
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
            key = FN_KEY.get(r["pali"], r["pali"]); forms = HF.get(key, [r["term"]])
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
            text = r["footnote"]
            if key in FN_ALT_PERSON and r.get("footnote_alt", "").strip():
                text = r["footnote_alt"].strip(); alts.append((ch, key, b[0]))     # review #12: the person wording
            tmp.append((ch, key, b[0], word, text))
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
    print("brackets", len(blog), "footnotes", len(flog), "sekkha person wording", sum(1 for x in flog if x[1] in FN_ALT_PERSON))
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
