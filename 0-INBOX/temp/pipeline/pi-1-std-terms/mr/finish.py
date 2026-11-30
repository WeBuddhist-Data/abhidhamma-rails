"""Steps 2-3 end to end for the Marathi pi-1: swap (make.build), agreement (agree.py), rework (rework.py), first-use
Pāli brackets and footnotes, per chapter. Reads only the backup of the plain chapters (backup-mr-plain/). With --write,
writes the plain Marathi chapters (AI_translation/marathi/pi-1-marathi-plain-rails_split_chapters/) and the logs in this
folder; stops before writing if any count is off.

Brackets (brackets.tsv, the Marathi column): at the first occurrence of each term in each chapter, in a content line
(not a heading), in a block whose Pāli has the term, where the forms differ: «संस्कार (सङ्खार)»; after the whole word,
so after an attached postposition («संस्कारांचा (सङ्खार)»). Footnotes (footnotes-mr.tsv, 15): at the first occurrence of
the term in each chapter (same anchoring), after the bracket, as «[^n]», n running through the book in reading order;
the definitions «[^n]: …» at the end of the chapter file, after the last block, separated by a blank line (as the Hindi).
Finish brief (2026-11-30): the loans stage (loans.py) after the rework, and the «…पे०…» stage (../pe.py) last.
usage: finish.py [--write]
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, csv, collections
from common import *
from engine import Pali
import swapbuild as make, agree, rework, loans
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import pe    # ../pe.py: the «…pe…» → «…पे०…» stage (finish brief item 2)

HERE_ = pathlib.Path(__file__).resolve().parent
# Pāli anchors (as the Hindi finish.py, with the step-6 corrections: magga without kummagga, upādā without upādāya)
PA = {
    "kusala": r"kusal MINUS \bakusal|(?<!mah)ākusal|kusalat", "akusala": r"\bakusal|(?<!mah)ākusal", "abyākata": r"byākat",
    "ekaggatā": r"ekaggat", "khandha": r"khandh MINUS khandharas|āpattikkhandh|dukkhakkhandh", "saññā": r"saññ", "saṅkhāra": r"saṅkhār",
    "viññāṇa": r"viññāṇ", "phassa": r"phass", "phoṭṭhabba": r"phoṭṭhabb", "vitakka": r"vitakk", "pīti": r"pīti",
    "upekkhā": r"upekkh MINUS anupekkh", "sati": r"\bsati\b|satindriy|sammāsati|micchāsati|satibal|satisambojjh|satipaṭṭhān|\basati\b",
    "vīriya": r"vīriy|viriy", "jīvitindriya": r"jīvitindriy", "manasikāra": r"manasikār", "sampajañña": r"sampajañ",
    "hiri": r"(?<!a)hir[iī]", "ottappa": r"(?<!an)ottapp", "ahirika": r"ahir[iī]k", "anottappa": r"anottapp", "adosa": r"\bados",
    "abhijjhā": r"(?<!an)abhijjh", "byāpāda": r"byāpād MINUS (?<![a-zāīūṃñṅṇṭḍḷ])abyāpād", "samatha": r"samath",
    "vipassanā": r"vipassan", "kiriyā": r"kiriy MINUS sacchikiriy|\bakiriy|kiriyatā", "ārammaṇa": r"ārammaṇ|ārabbh",
    "lokiya": r"lokiy", "lokuttara": r"lokuttar", "jhāna": r"jhān", "āsava": r"(?<!parām)āsav MINUS koṭṭhāsav",
    "gantha": r"ganth", "parāmāsa": r"parāmās|parāmaṭṭh", "kilesa": r"kiles|kiliṭṭh", "avijjā": r"avijj",
    "vicikicchā": r"vicikicch", "uddhacca": r"uddhacc", "kukkucca": r"kukkucc", "thina": r"thīn|\bthin(?!at)", "issā": r"\bissā|issāsaṃyojan|issāk",
    "macchariya": r"macchar|macchera", "rāga": r"rāg", "paṭigha": r"(?<!p)paṭigh(?!āt)", "sakkāyadiṭṭhi": r"sakkāyadiṭṭh",
    "sīlabbataparāmāsa": r"sīlabbataparāmās", "viññāṇañcāyatana": r"ṇañcāyatan", "upādā rūpa": r"upādā(?!n|y)",
    "viññatti": r"viññatt", "paccaya": r"paccay MINUS idappaccayat", "paṭiccasamuppanna": r"paṭiccasamuppann",
    "paṭiccasamuppāda": r"paṭiccasamuppād", "puthujjana": r"puthujjan", "sekkha": r"sekkh", "sambojjhaṅga": r"sambojjhaṅg",
    "passaddhi": r"passaddh", "micchā": r"micch", "sañcetanā": r"sañcetan(?!āhār)", "paccavekkhaṇā": r"paccavekkh",
    "saddhā": r"saddh MINUS passaddh", "paññā": r"paññ MINUS paññatt", "dosa": r"dos MINUS \bados", "taṇhā": r"taṇh",
    "diṭṭhi": r"diṭṭh(?:i|ī|u|āsav|ogh)", "magga": r"magg MINUS kummagg", "ariya": r"ariy", "mettā": r"mett", "anabhijjhā": r"anabhijjh",
    "abyāpāda": r"(?<![a-zāīūṃñṅṇṭḍḷ])abyāpād", "asekkha": r"asekkh", "bojjhaṅga": r"bojjhaṅg", "kāyagantha": r"kāyaganth",
    "sīlabbatupādāna": r"sīlabbatupādān", "ākiñcaññāyatana": r"ākiñcaññāyatan", "ākāsānañcāyatana": r"ākāsānañcāyatan",
    "nevasaññānāsaññāyatana": r"nevasaññānāsaññāyatan", "sammā": r"sammā(?!sambuddh)|sammatt",
    # footnote-only keys
    "kiriya": r"kiriy MINUS sacchikiriy|\bakiriy|kiriyatā", "hetu": r"het[uū]", "gantha (kāyagantha)": r"ganth",
    "yoga": r"(?<![a-zāīūṃ])a?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog", "sekkha / asekkha": r"sekkh",
    "upādā(ya) rūpa": r"upādā(?!n|y?iṇ)|upādāya",
}
# Marathi forms to look for, per key (default: the term column); a list = any of them
MF = {"gantha (kāyagantha)": ["ग्रन्थ", "कायग्रन्थ"], "sekkha / asekkha": ["शैक्ष", "अशैक्ष"],
      "upādā(ya) rūpa": ["उपादाय रूप", "उपादाय"], "upādā rūpa": ["उपादाय रूप", "उपादाय"]}
# after the stem: nothing, a vowel sign / anusvāra, or an attached postposition (not a virama, not व: «योग्य», «शीलव्रत…»)
SUFX = r"(?:[ािीुूेैोौंँ][" + L + r"]*|(?:च|ल|न|त|श|स|क|प|म|ब|ह|द)[" + L + r"]*)?"


def rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


BR = [r for r in rows(STD / "brackets.tsv") if r["bracket_mr"] != r["term_mr"]]
FNS = rows(STD / "footnotes-mr.tsv")
HEAD = re.compile(r"^#")

# the Hindi step-6 correction 1 (review6-hi.md): hetu at ^1-1344 / ^1-1345 is 'cause' (ṭhānakusalatā: «hetū paccayāti
# ubhayampetaṃ aññamaññavevacanaṃ»), not the roots of the footnote, so no hetu note there.
# The Marathi step-6 corrections 1 and 2 (mr/review6-mr.md): cittahetukaṃ at ^1-666 / 667 (3-02), ^1-769 / 770 (3-03)
# and ^1-1201 (4-02) is 'having citta as its cause' too, so no note there; 3-02 and 3-03 then have none, and the 4-02
# note moves to the first root sense, ^1-1268 (dassanena pahātabbahetukā).
FN_SKIP = {"hetu": {"1-1344", "1-1345", "1-666", "1-667", "1-769", "1-770", "1-1201"}}
FN_SKIP_EXPECTED = 3                      # chapters left without the note: 3-02, 3-03, 4-03
FN_AT = {("4-02-nikkhepakandam", "hetu"): "1-1268"}
# The alternative note texts (footnotes-mr.tsv, column footnote_alt), approved 2026-11-30 with the step-6 corrections:
# - sīlabbatupādāna (the Hindi step-6 correction 10): the note says «येथेही …», a back-reference to the
#   sīlabbataparāmāsa note; where that note does not come first in the chapter (4-02), the alternative text stands alone;
# - kiriya (review note 4): where क्रिया qualifies dhammā («ye ca dhammā kiriyā …», 3-01, 4-01, 4-02) the note covers the
#   cetasikas too. In 2-05 it qualifies the manodhātu, and in 5 (^1-1386) the Marathi reads «क्रिया अव्याकृत चित्त»: the
#   approved text («… चित्त») stands there.
FN_ALT = {"sīlabbatupādāna": lambda ch, bid, seen: "sīlabbataparāmāsa" not in seen,
          "kiriya": lambda ch, bid, seen: bool(re.search(r"dhammā kiriyā", PALI_LOW.get(bid, "")))}
FN_ALT_EXPECTED = {"sīlabbatupādāna": 1, "kiriya": 3}
PALI_LOW = {}
TMP = re.compile(r"\[\^K(\d+)\]")
AGREE_EXPECTED = (3257, 4800)          # agree.py: nouns with a change / words changed (frozen after the review)
BR_EXPECTED, FN_EXPECTED = 437, 79    # 81 before the step-6 corrections, which drop the हेतू notes of 3-02 and 3-03
HYPH_OK = {"sambojjhaṅga"}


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


def first_hit(bl, P, pali_key, forms, skip=()):
    pr = Pali(PA[pali_key]); rx = term_rx(forms, pali_key)
    for bi, b in enumerate(bl):
        if b[0] in skip or pr.count(P[b[0]]) == 0:
            continue
        m, _ = mask(b[1])
        pos = 0
        for line in m.split("\n"):
            if not HEAD.match(line):
                x = rx.search(line)
                if x:
                    return bi, pos + x.start(), pos + x.end(), x.group(0)
            pos += len(line) + 1
    return None


def place(data, P, blog, flog):
    errors = []; tmp = []; skipped = []; alts = []
    for ci, (ch, bl, tail) in enumerate(data):
        for r in BR:
            key = r["pali"]; forms = MF.get(key, [r["term_mr"]])
            if key not in PA:
                errors.append(f"no Pāli anchor for bracket {key}"); continue
            hit = first_hit(bl, P, key, forms)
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
            key = r["pali"]; forms = MF.get(key, [x.strip() for x in r["term"].replace("(", "/").replace(")", "").split("/")])
            hit = first_hit(bl, P, key, forms, skip=FN_SKIP.get(key, ()))
            if not hit:
                if FN_SKIP.get(key) and first_hit(bl, P, key, forms):
                    skipped.append((ch, key))
                continue
            bi, s, e, word = hit
            b = bl[bi]; m, restore = mask(b[1])
            after = re.match(r" \([^()]*\)", m[e:])
            if after: e += after.end()
            k = len(tmp)
            m = m[:e] + f"[^K{k}]" + m[e:]
            b[1] = restore(m)
            tmp.append((ch, key, b[0], word, r["footnote"], r.get("footnote_alt") or ""))
            if (ch, key) in FN_AT and b[0] != FN_AT[(ch, key)]:
                errors.append(f"footnote {key} in {ch} at {b[0]}, expected {FN_AT[(ch, key)]}")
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
    if len(skipped) != FN_SKIP_EXPECTED:
        errors.append(f"footnotes skipped by FN_SKIP: {skipped} (expected {FN_SKIP_EXPECTED})")
    n_alt = collections.Counter(k for _, k, _ in alts)
    if FN_ALT_EXPECTED is not None and dict(n_alt) != FN_ALT_EXPECTED:
        errors.append(f"footnotes with the footnote_alt text: {alts} (expected {FN_ALT_EXPECTED})")
    print("FN_ALT used:", alts)
    out = []
    for ch, bl, tail in data:
        if defs[ch]:
            assert not tail.strip(), (ch, tail)
            last = bl[-1]
            last[1] = last[1].rstrip("\n") + "\n\n" + "\n".join(defs[ch]) + "\n"
        out.append((ch, bl, tail))
    return out, errors


def build():
    data, rows_, mm, errors = make.build()
    if errors:
        sys.exit("swap errors: " + "; ".join(errors[:5]))
    agree.LOG.clear()
    agree.run(data)
    n_words = sum(len(r[4].split("; ")) for r in agree.LOG)
    if (len(agree.LOG), n_words) != AGREE_EXPECTED:
        errors.append(f"agreement: {len(agree.LOG)} nouns / {n_words} words changed, expected {AGREE_EXPECTED}")
    left = sum(len(re.findall("[-]", c)) for _, bl, _ in data for _, c in bl)
    if left: errors.append(f"{left} gender tags left")
    rlog = []
    errors += rework.apply(data, rlog)
    return data, rows_, mm, rlog, errors


def main():
    data, rows_, mm, rlog, errors = build()
    P = pali_index()
    PALI_LOW.update(P)
    llog = []                                    # finish brief item 3: the Urdu-Persian loans (loans.py)
    errors += loans.apply(data, P, llog)
    blog, flog = [], []
    data, e2 = place(data, P, blog, flog)
    errors += e2
    plog = []                                    # finish brief item 2: «…» → «…पे०…», anchored to the Pāli (../pe.py)
    e3, n_pe = pe.mark(data, pali_raw(), plog)
    errors += e3
    for ch_, kind, desc, n, exp, ids in llog:
        print(f"{'OK ' if n == exp else 'BAD'} loan {n:3d}/{exp:3d} {desc[:90]}")
    print("…पे०…", n_pe, "in", len(plog), "blocks")
    for ch_, kind, desc, n, exp, ids in rlog:
        print(f"{'OK ' if n == exp or exp is None else 'BAD'} rework {kind:7} {n:3d}/{exp} {desc[:80]}  {ids[:4]}")
    print("agreement changes", len(agree.LOG), "brackets", len(blog), "footnotes", len(flog))
    if (len(blog), len(flog)) != (BR_EXPECTED, FN_EXPECTED):
        errors.append(f"brackets / footnotes {len(blog)} / {len(flog)}, expected {BR_EXPECTED} / {FN_EXPECTED}")
    for e in errors: print("ERR", e)
    if "--write" in sys.argv:
        if errors: sys.exit("errors: nothing written")
        save(data, OUT)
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
        print("written", OUT)


if __name__ == "__main__":
    main()
