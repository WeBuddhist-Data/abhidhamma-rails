"""Marathi pi-4 termbase draft in line with the draft text (out-pi1-final/, else out-pi1/). Adapted from
../plain-fix/termfix.py (copied, not imported). Both termbases have the same 2144 keys in the same order: the plain one in use
(../backup-mr-plain/, = HEAD) and the approved std (../pi-4-pali-marathi-termbase-std.md). Per sense, on the plain entry:
  - MAP: the plain rendering with the substitutions of the families whose Pāli anchor matches the key (rules_mr.py) and of
    the rework items (rework_mr.py); found in the text and changed -> the mapped form;
  - else the plain one found and the std one not -> plain; the std found and the plain not -> std;
  - both found -> the one with more hits in the blocks whose Pāli has the key (equal: plain);
  - neither -> the mapped form (or plain), listed.
The book title stays the plain entry («व्यक्तींचे वर्णन», no bracket gloss). DRAFT: writes tb-draft-mr.md only (--write)."""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FIX.parent / "mr")); sys.path.insert(0, str(FIX))
import rules_mr, rework_mr
from common import load as _load, pali_raw as _pr
STD = FIX.parent / "pi-4-pali-marathi-termbase-std.md"
PLAIN = FIX.parent / "backup-mr-plain/pi-4-pali-marathi-termbase-plain.md"
TD = FIX / "out-pi1-final" if (FIX / "out-pi1-final").exists() else FIX / "out-pi1"
CLEAN = lambda t: re.sub(r"\s+", " ", re.sub(r"\[\^[fd]\d+\]", "", t))
TEXT = CLEAN("".join(p.read_text(encoding="utf-8") for p in sorted(TD.glob("*.md"))))
ENTRY = re.compile(r"^([^:{]+): \{(.*)\}\s*$")
VERB = re.compile(r"\s+\S+णे$")
_PR = {i: re.sub(r"\[[^\]]*\]", " ", x).lower() for i, x in _pr().items()}
_DB = {i: CLEAN(c) for _, bl, _ in _load(TD) for i, c in bl}


def senses(body):
    return [s.rsplit(": ", 1) for s in body.split("; ")]


def found(r, text=None):
    text = TEXT if text is None else text
    parts = [x.strip() for x in r.split("…") if x.strip()]
    return bool(parts) and all(x in text for x in parts)


def stem_rx(r):
    """each word without its final vowel sign(s), any ending, in order: the citation form «झालेला» finds «झालेल्या»"""
    ws = [re.sub(r"[ािीुूृेैोौंँ्]+$", "", w) for w in r.replace("…", " ").split()]
    ws = [w for w in ws if w]
    return re.compile(r"(?<![ऀ-ॣॱ-ॿ])" + r"\S*\s+".join(re.escape(w) for w in ws) + r"\S*") if ws and len(ws[0]) > 1 else None


def found_loose(r, text=None):
    text = TEXT if text is None else text
    if found(r, text) or (VERB.search(r) is not None and found(VERB.sub("", r), text)):
        return True
    rx = stem_rx(VERB.sub("", r) if VERB.search(r) else r)
    return bool(rx and rx.search(text))


def in_blocks(key, r):
    kx = re.compile(r"(?<![a-zāīūṃñṅṇṭḍḷ])" + re.escape(key.lower()))
    ids = [i for i, x in _PR.items() if kx.search(x)]
    return sum(1 for i in ids if found_loose(r, _DB.get(i, "")))


def mapped(key, r):
    k = key.lower()
    for f in rules_mr.FAMILIES:
        if f.pali.pos.search(k):
            for a, b in f.subs:
                try:
                    r = (re.sub(a, b, r) if isinstance(a, str) else a.sub(b, r))
                except Exception:
                    pass
    for sc, kind, desc, rx, rep, exp in rework_mr.FIXES:
        if not sc:
            r = re.sub(rx, rep, r)
    return r


def entries(path):
    return {m.group(1): m.group(2) for m in map(ENTRY.match, path.read_text(encoding="utf-8").split("\n")) if m}


# key -> renderings per sense, where the mapping cannot tell (the mātikā lists rewritten whole, the sense doors)
MANUAL = {
    "cakkhundriyaṃ": ["डोळा-इन्द्रिय", "डोळा-इन्द्रिय"], "manindriyaṃ": ["मन-इन्द्रिय", "मन-इन्द्रिय"],
    "dhammike": ["धम्माला धरून"], "dhamma savaṇāya": ["धम्म … ऐकणे"], "saññī": ["संज्ञा"],
    "Kittāvatā āyatanānaṃ": ["आयतन … काय काय"], "ettāvatā āyatanānaṃ": ["आयतन … इतकेच"],
    "Kittāvatā dhātūnaṃ": ["धातू … काय काय"], "ettāvatā dhātūnaṃ": ["धातू … इतकेच"],
    "cakkhuviññāṇa": ["डोळ्याद्वारे होणारे विज्ञान"], "sotaviññāṇa": ["कानाद्वारे होणारे विज्ञान"],
    "ghānaviññāṇa": ["नाकाद्वारे होणारे विज्ञान"], "jivhāviññāṇa": ["जिभेद्वारे होणारे विज्ञान"],
    "kāyaviññāṇa": ["शरीराद्वारे होणारे विज्ञान"], "manoviññāṇa": ["मनाद्वारे होणारे विज्ञान"],
}
STDE = entries(STD)
out, changes, miss, st = [], [], [], {}
for line in PLAIN.read_text(encoding="utf-8").split("\n"):
    m = ENTRY.match(line)
    if not m or m.group(1) == "puggalapaññatti":
        out.append(line); continue
    key = m.group(1); pp = senses(m.group(2)); ss = senses(STDE.get(key, m.group(2)))
    new = []
    for j, p in enumerate(pp):
        if len(p) != 2:
            new.append(p); continue
        s = ss[j] if j < len(ss) and len(ss[j]) == 2 else p
        if key in MANUAL:
            st["manual"] = st.get("manual", 0) + 1; new.append([p[0], MANUAL[key][j]]); continue
        mp = mapped(key, p[1]); fp, fs, fm = found_loose(p[1]), found_loose(s[1]), found_loose(mp)
        if mp != p[1] and fm:
            c, r = "map", mp
        elif fp and not fs:
            c, r = "plain", p[1]
        elif fs and not fp:
            c, r = "std", s[1]
        elif fp and fs:
            c, r = ("both-std", s[1]) if in_blocks(key, s[1]) > in_blocks(key, p[1]) else ("both-plain", p[1])
        else:
            c, r = "none", mp
            miss.append((key, mp, s[1]))
        st[c] = st.get(c, 0) + 1; new.append([p[0], r])
    nl = f"{key}: {{" + "; ".join(": ".join(x) for x in new) + "}"
    if nl != line:
        changes.append((key, m.group(2), nl))
    out.append(nl)
print("per sense:", st)
for key, o, n in changes:
    print(f"CHG {key}: {' ; '.join(x[-1] for x in senses(o))}  →  {' ; '.join(x[-1] for x in senses(ENTRY.match(n).group(2)))}")
print(f"\nentries {sum(1 for l in out if ENTRY.match(l))}; changed from plain {len(changes)}; not found in the text {len(miss)}")
for k, r, s in miss:
    print("  NOT IN TEXT", k, "|", r, "| std:", s)
if "--write" in sys.argv:
    (FIX / "tb-draft-mr.md").write_text("\n".join(out), encoding="utf-8", newline="")
    print("written", FIX / "tb-draft-mr.md")
