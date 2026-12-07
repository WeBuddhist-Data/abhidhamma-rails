"""The inline notes of pi-5, both languages side by side (brief step 6), written for pi-5 (2026-12-07). Reads the Hindi and
the Marathi out-pi1/ and the Pāli split chapters (the inline variant brackets «reading (eds.)»). Every variant segment
«पाठभेद / वर्तनी-भेद / लेखनभेद (eds.): reading» is aligned with its Marathi / Hindi twin (same block, bracket and segment
order) and with the Pāli bracket, and gets a proposed label, the same in both languages:
  - both languages already agree -> kept (a spelling-only test result is shown for reading);
  - they differ -> the spelling-only test: the variant against the Pāli words it replaces (the same number of words before
    the bracket), compared without diacritics, doubled consonants, ṃ / ṅ / ñ / ṇ before a stop, -ti / -nti, a / ā length,
    y / v glides; equal, or a one-letter difference in a long word -> वर्तनी-भेद / लेखनभेद, else पाठभेद.
Editions: the abbreviations named in the language as pi-2 / pi-3 / pi-4 (Sī., Syā., Kaṃ., Pī.); Ka. and «?» have no name in
pi-1 to pi-4 (a decision for the user). Brackets that are not variants (sutta references, notes on the debate signs) are
listed with a flag where the language has words the Pāli bracket lacks (added in translation).
-> notes-split.tsv, notes-hi.md, notes-mr.md (in ..). usage: notes_list.py"""
import sys, re, pathlib, unicodedata, importlib.util, csv
HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE.parent
nfc = lambda s: unicodedata.normalize("NFC", s)


def mod(folder):
    spec = importlib.util.spec_from_file_location(f"common_{folder}", WORK / folder / "common.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


C = {"hi": mod("plain-fix"), "mr": mod("plain-fix-mr")}
LAB = {"hi": ("पाठभेद", "वर्तनी-भेद"), "mr": ("पाठभेद", "लेखनभेद")}
ED = {"hi": {"Sī.": "श्रीलंकाई संस्करण", "Syā.": "थाई संस्करण", "Kaṃ.": "कंबोडियाई संस्करण", "Pī.": "पी.टी.एस. संस्करण"},
      "mr": {"Sī.": "श्रीलंकन आवृत्ती", "Syā.": "थाई आवृत्ती", "Kaṃ.": "कंबोडियन आवृत्ती", "Pī.": "पी.टी.एस. आवृत्ती"}}
BRK = re.compile(r"\[(?!\^)([^\]]*)\]")
SEG = re.compile(r"(पाठभेद|वर्तनी-भेद|लेखनभेद) \(([^)]*)\):\s*([^;]*)")


def blocks(lg):
    c = C[lg]
    return [(i, nfc(t)) for _, bl, _ in c.load(c.HERE / "out-pi1") for i, t in bl]


def pali_blocks():
    c = C["hi"]
    return {i: t for _, bl, _ in c.load(c.PALI) for i, t in bl}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r"[^a-z ]", "", s)
    s = re.sub(r"([bcdghjklmnprstvy])h?\1", r"\1", s)            # doubled consonants
    s = re.sub(r"m(?=[kgcjtdpb])|n(?=[kgcjtdpb])", "n", s)
    s = re.sub(r"n?ti\b", "", s); s = re.sub(r"[yv]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def lev(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1]


def spelling_only(main, var):
    a, b = norm(main), norm(var)
    if not a or not b:
        return None
    if a == b or a.replace(" ", "") == b.replace(" ", ""):
        return True
    return lev(a, b) <= 1 and len(a) >= 6


LABS = r"(पाठभेद|वर्तनी-भेद|लेखनभेद)"
REMARK = re.compile(r"oloketabb|anulomapañh|saṃsandetabb|pucchā|lakkhaṇaṃ|dissati|bhavitabb|yuttataraṃ|viya|paṭiññā|nikāye")
NOTPROSE = re.compile(r"पाठभेद|वर्तनी-भेद|लेखनभेद|संस्करण\S*|आवृत्त\S*|प्रतीं\S*|सर्वत्र|अनेक|कई|सभी|में|उदान\S*|टीका|"
                      r"निकाय|संयुत्त|अंगुत्तर|मज्झिम|दीघ|धम्मपद|सुत्तनिपात|महावग्ग|चु(?:ल्)?ळ?ल?वग्ग|चूळवग्ग|खुद्दकपाठ|इतिवुत्तक|"
                      r"विमानवत्थु|पुग्गलपञ्ञत्ति|पेतवत्थु|थेरगाथा|जातक|आदि|इत्यादी|पाराजिक|पाचित्तिय|अपदान|पटिसम्भिदामग्ग|महानिद्देस|चूळनिद्देस")


def segs(b):
    """a bracket -> [(label, eds, reading)], [other parts]"""
    out, rest = [], []
    for part in re.split(r";\s*", b):
        m1 = re.match(LABS + r" \(([^)]*)\):\s*(.*)$", part.strip())
        m2 = re.match(LABS + r":\s*(.*)$", part.strip())
        if m1:      # also «LABEL (eds): r1, (eds2): r2» (one label over two readings)
            bits = re.split(r",\s*\(([^)]*)\):\s*", m1.group(3).strip())
            out.append((m1.group(1), m1.group(2), bits[0].strip()))
            out += [(m1.group(1), bits[k], bits[k + 1].strip()) for k in range(1, len(bits) - 1, 2)]
        elif m2:
            xs = list(re.finditer(r"([^,()]+?)\s*\(([^)]*)\)", m2.group(2)))
            out += [(m2.group(1), x.group(2), x.group(1).strip(" ,")) for x in xs] or [(m2.group(1), "", m2.group(2))]
        elif out and re.match(r"\(([^)]*)\):\s*(.*)$", part.strip()):      # «LABEL (eds): r1; (eds2): r2»
            m3 = re.match(r"\(([^)]*)\):\s*(.*)$", part.strip())
            out.append((out[-1][0], m3.group(1), m3.group(2).strip()))
        elif part.strip():
            rest.append(part.strip())
    return out, rest


# the 34 readings the two languages label differently, read by hand against the Pāli (pi-4's rule: an ending, sandhi, a
# particle (ca, pi, eva, hi), a compound split, a synonym with the same sense = spelling; another word = पाठभेद)
SP, RD = "spelling", "पाठभेद"
MANUAL = {("5-1", "no vata re"): (SP, "particle ca"), ("5-260", "no vata re"): (SP, "particle ca"),
          ("5-111", "cattāro"): (SP, "emphatic va"), ("5-232", "dukkhaṃ"): (SP, "emphatic eva"),
          ("5-233", "yathāpi"): (SP, "yathā hi / yathāpi, particle"), ("5-235", "yamidaṃ"): (SP, "particle pi"),
          ("5-274", "sotāpattiphalaṃ patto"): (SP, "compound split"), ("5-275", "sakadāgāmiphalaṃ patto"): (SP, "compound split"),
          ("5-276", "anāgāmiphalaṃ patto"): (SP, "compound split"), ("5-277", "arahattaṃ patto"): (SP, "compound split"),
          ("5-317", "jānatāhaṃ"): (SP, "ending (jānato / jānatā ahaṃ)"), ("5-317", "jānatvāhaṃ"): (SP, "ending"),
          ("5-325", "kiñci"): (SP, "DOUBTFUL: kañci / kiñci, the pronoun's ending (someone / something)"),
          ("5-332", "atthi vitakkavicārā"): (SP, "the quotation's iti"), ("5-335", "yadidaṃ"): (SP, "pronoun ending"),
          ("5-353", "paṭisaṅkhāniruddhā"): (SP, "particle pi"), ("5-386", "adukkhamasukhā vedanā"): (SP, "case ending"),
          ("5-405", "dudrabhinti"): (SP, "dundubhi / dudrabhi, a corrupt spelling of the same word"),
          ("5-463", "atthi"): (SP, "emphatic eva"), ("5-476", "phassikāti"): (SP, "DOUBTFUL: phassasikā / phassikā, the same coinage"),
          ("5-476", "anottappikāti"): (SP, "DOUBTFUL: as phassikā"), ("5-485", "khippaṃhaveti"): (SP, "sandhi (khippañhi veti)"),
          ("5-564", "anāvaṭṭantassa"): (SP, "ending -anta / -enta"), ("5-635", "upapajjaṃ"): (SP, "ending"),
          ("5-650", "… kapiñjalaṃ"): (SP, "l / r"), ("5-707", "akusalaṃ"): (SP, "ending"), ("5-707", "kusalaṃ"): (SP, "ending"),
          ("5-777", "ādhipaccasaṃvattanikaṃ"): (SP, "suffix -ika / -iya, same sense"), ("5-785", "vattate"): (SP, "ending"),
          ("5-333", "vihessati"): (RD, "another verb (vihassati / vihessati)"), ("5-333", "viharissati"): (RD, "another verb"),
          ("5-484", "anāvajjhantassa"): (RD, "another verb (āvaṭṭati / āvajjhati)"),
          ("5-539", "potaliputtassa"): (RD, "DOUBTFUL: another name (Pāṭaliputta / Potaliputta)")}
PB = pali_blocks()
L = {lg: blocks(lg) for lg in ("hi", "mr")}
rows, other, mism, grouped = [], {"hi": [], "mr": []}, [], {"hi": 0, "mr": 0}
for lg in ("hi", "mr"):
    grouped[lg] = sum(len(re.findall(LABS + r":", t)) for _, t in L[lg])
V = {}
for lg in ("hi", "mr"):
    for i, t in L[lg]:
        pt = PB.get(i, "")
        p_remark = bool(REMARK.search(" ".join(BRK.findall(pt))))
        seen = {}
        for b in BRK.findall(t):
            ss, rest = segs(b)
            for lab, eds, read in ss:
                k = (i, norm(read)); seen[k] = seen.get(k, 0) + 1
                V.setdefault((i, norm(read), seen[k]), {})[lg] = (lab, eds, read)
            prose = [w for w in re.findall(r"[ऀ-ॿ]+", " ".join(rest + ([] if ss else [b]))) if not NOTPROSE.fullmatch(w)]
            if not ss:
                other[lg].append((i, b, bool(prose) and not p_remark))
            elif prose and not p_remark:
                other[lg].append((i, b, True))
for (i, nr, occ), d in V.items():
    if len(d) < 2:
        mism.append(f"^{i}: «{next(iter(d.values()))[2]}» only in {'Hindi' if 'hi' in d else 'Marathi'}")
        continue
    (lh, eh, read), (lm, em, _) = d["hi"], d["mr"]
    pt = PB.get(i, "")
    main = ""
    for x in BRK.finditer(pt):
        if any(norm(v.group(1)) == nr for v in re.finditer(r"([^,()]+?)\s*\(([^)]*)\)", x.group(1))):
            w = len(read.split()); main = " ".join(re.sub(r"[“”‘’'\"?.,!…–]", " ", pt[:x.start()]).split()[-w:]); break
    so = spelling_only(main, read)
    if (lh == "पाठभेद") == (lm == "पाठभेद"):
        prop = "पाठभेद" if lh == "पाठभेद" else "spelling"; why = "kept (both agree)"
    elif (i, read) in MANUAL:
        prop, why = MANUAL[(i, read)]; why = "read: " + why
    else:
        prop = "spelling" if so else "पाठभेद"
        why = "UNREAD, spelling-only test" if so is not None else "UNREAD, no Pāli match: पाठभेद (the safer label)"
    rows.append(dict(block=i, n=occ, hi=lh, mr=lm, proposed=prop, why=why, test="" if so is None else ("spelling" if so else "reading"),
                     eds=eh, eds_mr=em, reading=read, pali_main=main))
order = {i: k for k, (i, _) in enumerate(L["hi"])}
rows.sort(key=lambda r: (order.get(r["block"], 0), r["n"]))
with open(WORK / "notes-split.tsv", "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(rows)


def eds_lang(e, lg):
    return ", ".join(ED[lg].get(x.strip(), x.strip()) for x in e.split(","))


for lg in ("hi", "mr"):
    P, S = LAB[lg]
    cur_p = sum(1 for r in rows if r[lg] == "पाठभेद"); new_p = sum(1 for r in rows if r["proposed"] == "पाठभेद")
    ch = [r for r in rows if (r[lg] == "पाठभेद") != (r["proposed"] == "पाठभेद")]
    md = [f"# pi-5 {'Hindi' if lg == 'hi' else 'Marathi'} inline notes, DRAFT for approval (2026-12-07)", "",
          f"{len(set(r['block'] for r in rows))} blocks with variant notes (the brief's «137» are the 137 lines that carry them), {len(rows)} variant "
          f"segments; now {cur_p} {P} / {len(rows) - cur_p} {S}; proposed {new_p} / {len(rows) - new_p} (the same split in both "
          f"languages); {len(ch)} relabelled. Editions in the language: " + ", ".join(f"{k} = {v}" for k, v in ED[lg].items()) +
          "; Ka. and «?» kept (no name in pi-1 to pi-4: a decision).", "",
          "| # | block | now | proposed | editions (in the language) | reading | Pāli main text | why |", "|---|---|---|---|---|---|---|---|"]
    for k, r in enumerate(rows, 1):
        pr = P if r["proposed"] == "पाठभेद" else S
        md.append(f"| {k} | ^{r['block']} | {r[lg]} | {pr}{' ⚑' if pr != r[lg] else ''} | {eds_lang(r['eds' if lg == 'hi' else 'eds_mr'], lg)} | "
                  f"{r['reading']} | {r['pali_main']} | {r['why']} |")
    oth = other[lg]
    md += ["", f"Hindi notes in the grouped form «LABEL: reading (eds), reading (eds)»: {grouped[lg]} (Marathi always one label per "
           "reading; proposed: the one form «LABEL (eds): reading» in both).", "",
           f"## Other brackets ({len(oth)}): references and notes on the debate", "",
           f"With words in the language where the Pāli brackets of the block have no remark word of the short list (read: each "
           f"translates its Pāli remark; the bracket count equals the Pāli's in every block, 354): {sum(1 for o in oth if o[2])}.", ""]
    md += [f"- ^{i}: [{b}]" for i, b, x in oth if x]
    latin = [f"^{i}: [{b}]" for i, b, x in oth if re.search(r"[a-zāīū]{2,}\.", b) and not re.search(LABS, b)]
    md += ["", f"Latin references left in non-variant brackets: {len(latin)}", ""] + [f"- {x}" for x in latin]
    (WORK / f"notes-{lg}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(lg, f"variant segments {len(rows)}: now {cur_p} / {len(rows) - cur_p}; proposed {new_p} / {len(rows) - new_p}; "
              f"relabelled {len(ch)}; other brackets {len(oth)} (with words {sum(1 for o in oth if o[2])}); Latin refs {len(latin)}")
print("blocks with variants", len(set(r["block"] for r in rows)), "; grouped (Hindi / Marathi):", grouped, "; unmatched:", len(mism))
(WORK / "notes-unmatched.txt").write_text("\n".join(mism) + "\n", encoding="utf-8")
