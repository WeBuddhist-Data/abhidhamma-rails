"""pi-7 inline notes (brief step 7), 2026-12-08. The pi-7 Pāli carries its 22 variant readings as [^dN] notes
«main ༼eds༽ reading» (pali-before.md) and 5 editor's remarks in {…}; the Hindi has them inline as [...], the Marathi as {...}
(27 each, the same blocks and order: checked below). Every reading is read by hand against the Pāli with pi-4's rule, as
pi-5 / pi-6 were approved (an ending, vowel length, a doubled consonant, sandhi, a particle, a compound split, a synonym of
the same sense = spelling: वर्तनी-भेद / लेखनभेद; another or an added word = पाठभेद). The proposal is one note form in both
languages: «LABEL (editions): reading», a second reading after «;» with its own label, an edition's remark after «;» in the
language; editions named as pi-5 (Sī. श्रीलंकाई संस्करण / श्रीलंकन आवृत्ती, Syā. थाई संस्करण / थाई आवृत्ती, sabbattha सभी
संस्करण / सर्व आवृत्त्या), «Ka.» and «?» unchanged. Nothing is applied (Phase B).
-> ../notes-split.tsv, ../notes-hi.md, ../notes-mr.md. usage: notes7.py"""
import sys, re, csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE.parent
sys.path.insert(0, str(HERE))
from common import load

ED = {"hi": {"Sī.": "श्रीलंकाई संस्करण", "Syā.": "थाई संस्करण", "sabbattha": "सभी संस्करण", "Ka.": "Ka.", "?": "?"},
      "mr": {"Sī.": "श्रीलंकन आवृत्ती", "Syā.": "थाई आवृत्ती", "sabbattha": "सर्व आवृत्त्या", "Ka.": "Ka.", "?": "?"}}
SP = {"hi": "वर्तनी-भेद", "mr": "लेखनभेद"}
P_, S_ = "पाठभेद", "spelling"
# (block, Pāli main, eds, reading, proposed, why, remark hi, remark mr, doubtful)
V = [
 ("7-1-1", "paccayo", "Syā.", "paccayoti", S_, "the quotative particle -ti", "", "", ""),
 ("7-1-6", "kiñci kāle", "Syā.", "kañci kālaṃ", S_, "case endings (locative / accusative of the same words)", "", "", ""),
 ("7-1-15", "kabaḷīkāro", "Ka., Sī., Syā.", "kabaḷiṅkāro", S_, "ī / iṅ, the same word", "", "", ""),
 ("7-2-352", "arūpe", "sabbattha", "āruppe", S_, "arūpa / āruppa, the same sense (formless)", "", "", "⚑ doubtful: āruppa is a derived noun; पाठभेद if the user reads it as another word"),
 ("7-2-408", "pahīne kilese", "Syā.", "pahīnakilese", S_, "compound split", "", "", ""),
 ("7-2-408", "vikkhambhite kilese", "Syā.", "vikkhambhitakilese", S_, "compound split", "", "", ""),
 ("7-2-427", "nānākkhaṇikā", "Ka.", "nānākhaṇikā", S_, "doubled consonant", "", "", ""),
 ("7-U209", "nahetumūlakaṃ", "Syā.", "nahetumūlake", S_, "ending", "", "", ""),
 ("7-3-53", "samphaṃ palapati", "Sī., Syā.", "pharusaṃ bhaṇati, samphaṃ palapati", P_, "added words", "", "", ""),
 ("7-3-57", "nānākkhaṇikā", "Ka.", "nānākhaṇikā", S_, "doubled consonant", "", "", ""),
 ("7-U258", "gaṇetabbaṃ", "Syā.", "gahetabbaṃ", P_, "another word (to count / to take)", "", "", ""),
 ("7-4-103", "kammaṃ vipākassa", "Syā.", "kammavipākassa", S_, "compound (kammaṃ vipākassa / kammavipākassa)", "", "", "⚑ doubtful: the compound changes the construction; पाठभेद if the user reads it so"),
 ("7-4-111", "kātabbā", "Sī.", "kātabbaṃ", S_, "ending", "", "", ""),
 ("7-7-53", "Naanantarampi", "Ka.", "naanantarepi", S_, "case ending", "", "", ""),
 ("7-8-40", "nānākkhaṇikā", "Syā., Ka.", "nānākhaṇikā", S_, "doubled consonant", "", "", ""),
 ("7-11-45", "Ācayagāmī", "Sī., Syā.", "ācayagāmi", S_, "vowel length", "आगे भी ऐसा ही", "पुढेही असेच", ""),
 ("7-12-1", "nevasekkhanāsekkho", "Sī.", "nevasekhānāsekho", S_, "doubled consonant, vowel length", "", "", ""),
 ("7-12-1", "nevasekkhanāsekkho", "Syā., Ka.", "nevasekkhānāsekkho", S_, "vowel length", "", "", ""),
 ("7-13-77", "tasseva", "?", "paṭhamassa jhānassa", P_, "other words", "", "", ""),
 ("7-13-77", "tasseva", "?", "nevasaññānāsaññāyatanassa", P_, "other words", "अन्य तीन के वर्गीकरणों में देखना चाहिए", "इतर तिहेरी गटांत पाहावे", ""),
 ("7-24-19", "Ākāsānañcāyatanaṃ", "Syā.", "ākāsānañcāyatanakiriyaṃ", P_, "an added word (kiriya)", "आगे भी तीनों स्थानों पर ऐसा ही", "पुढेही तिन्ही ठिकाणी असेच", ""),
 ("7-30-1", "thinamiddhanīvaraṇaṃ", "Syā.", "thīnamiddhanīvaraṇaṃ", S_, "vowel length", "", "", ""),
 ("7-34-1", "thinaṃ", "Sī., Syā.", "thīnaṃ", S_, "vowel length", "", "", ""),
]
# the editor's remarks (Pāli {…}, no edition, no reading): not variants
E = [
 ("7-61-45", "ito paṭṭhāya yāva ajjhattārammaṇattikā sabbapotthakesu akusalābyākatapadāni na dissanti, vedanāttika sanidassanattikesu viya nanu tehipi bhavitabbaṃ",
  "यहाँ से “स्वयं से संबंधित आलम्बन वाले तीन के वर्गीकरण” तक सभी प्रतियों में अकुशल और अव्याकृत पद नहीं दिखते; वेदना वाले और दिखाई देने वाले आदि तीन के वर्गीकरणों की तरह क्या उनमें भी ये नहीं होने चाहिए?"),
 ("7-64-14", "ayaṃ saṅkhyā vicāretabbā, nalokiyanalokuttaradhammo nāma natthi",
  "यह संख्या जाँचनी चाहिए; ऐसा कोई धम्म नहीं है जो न लौकिक हो और न लोकोत्तर।"),
 ("7-66-73", "hetuyā aṭṭha?", "हेतु-प्रत्यय में आठ?"), ("7-66-82", "hetuyā aṭṭha?", "हेतु-प्रत्यय में आठ?"),
 ("7-69-24", "hetuyā aṭṭha?", "हेतु-प्रत्यय में आठ?"),
]
BR = {"hi": re.compile(r"\[(?!\^)([^\]]*)\]"), "mr": re.compile(r"\{([^}]*)\}")}
now = {}
for lg, d in (("hi", HERE / "out-pi1"), ("mr", WORK / "plain-fix-mr" / "out-pi1")):
    now[lg] = [(bid, m.group(1)) for _, bl, _ in load(d) for bid, c in bl for m in BR[lg].finditer(c)]
assert [b for b, _ in now["hi"]] == [b for b, _ in now["mr"]], "the two languages' brackets differ"
order = [b for b, _ in now["hi"]]
want = sorted([v[0] for v in V if not (v[0] == "7-12-1" and v[2] != "Sī.")] + [e[0] for e in E], key=order.index)
assert want == order, (want, order)


def eds(e, lg):
    return ", ".join(ED[lg][x.strip()] for x in e.split(","))


def cur(lg, bid, k):
    """the current label of the k-th reading of the block in the language"""
    br = [t for b, t in now[lg] if b == bid]
    labs = [m.group(1) for t in br for m in re.finditer(r"(पाठभेद|वर्तनी-भेद|लेखनभेद)", t)]
    if bid == "7-12-1":
        labs = labs * 2 if len(labs) == 1 else labs
    return labs[k] if k < len(labs) else "(none: translated)"


rows, seen = [], {}
for bid, main, e, read, prop, why, rh, rm, dbt in V:
    k = seen.get(bid, 0); seen[bid] = k + 1
    out = dict(block=bid, kind="variant", pali_main=main, eds=e, reading=read, hi_now=cur("hi", bid, k), mr_now=cur("mr", bid, k),
               proposed=P_ if prop == P_ else "spelling", why=why, doubtful=dbt)
    for lg, rem in (("hi", rh), ("mr", rm)):
        lab = P_ if prop == P_ else SP[lg]
        out["text_" + lg] = f"{lab} ({eds(e, lg)}): {read}" + (f"; {rem}" if rem else "")
    rows.append(out)
for bid, pa, hi in E:
    mr = [t for b, t in now["mr"] if b == bid][0]
    rows.append(dict(block=bid, kind="editor's remark", pali_main="", eds="", reading=pa, hi_now=cur("hi", bid, 0),
                     mr_now="(none: translated)", proposed="no label (not a variant)", why="the edition's remark, not a reading",
                     doubtful="⚑ Hindi labels it पाठभेद and leaves it in Pāli; Marathi translates it",
                     text_hi=f"टिप्पणी: {hi}", text_mr=mr if mr.startswith("टीप:") else f"टीप: {mr}"))
with open(WORK / "notes-split.tsv", "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(rows)
var = [r for r in rows if r["kind"] == "variant"]
for lg in ("hi", "mr"):
    np = sum(1 for r in var if r[lg + "_now"] == P_); ns = sum(1 for r in var if r[lg + "_now"] == SP[lg])
    pp = sum(1 for r in var if r["proposed"] == P_)
    rel = sum(1 for r in var if (r[lg + "_now"] == P_) != (r["proposed"] == P_) or r[lg + "_now"].startswith("(none"))
    md = [f"# pi-7 {'Hindi' if lg == 'hi' else 'Marathi'} inline notes, DRAFT for approval (2026-12-08)", "",
          f"{len(now[lg])} brackets in {len(set(order))} blocks: {len(var)} variant readings (the Pāli's 22 notes; ^7-12-1 holds two "
          f"readings) and {len(E)} editor's remarks. Variants now {np} {P_} / {ns} {SP[lg]}"
          f"{' / ' + str(len(var) - np - ns) + ' translated without a label' if len(var) - np - ns else ''}; proposed {pp} {P_} / "
          f"{len(var) - pp} {SP[lg]} (the same split in both languages); {rel} relabelled. One form «LABEL (editions): reading», "
          "a second reading or the edition's remark after «;»; editions as pi-5, Ka. and «?» unchanged. No commentary names "
          "(अट्ठकथा / टीका) in the pi-7 notes.", "",
          "| # | block | now | proposed text | Pāli main | why | doubtful / flag |", "|---|---|---|---|---|---|---|"]
    for k, r in enumerate(rows, 1):
        md.append(f"| {k} | ^{r['block']} | {r[lg + '_now']} | {r['text_' + lg]} | {r['pali_main']} | {r['why']} | {r['doubtful']} |")
    (WORK / f"notes-{lg}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(lg, f"variants {len(var)}: now {np} / {ns}; proposed {pp} / {len(var) - pp}; relabelled {rel}; remarks {len(E)}")
