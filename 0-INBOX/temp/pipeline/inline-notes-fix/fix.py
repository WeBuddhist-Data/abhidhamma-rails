"""Move the Pali notes still left inline into footnotes/durchens, the way English has them (2026-12-09):
Hindi, Marathi, Bengali pi-2 (^2-619 remark = Pali f7; "( )" bhavatanha line = f19; "( )" vibhavatanha
line = d93) and Russian pi-4 (^4-182 citation = Pali f30). Markers are renumbered 1, 2, 3... in text order
within each kind; each file keeps its own definition layout. Subtitle copies are rebuilt from the main
text (after checking that a rebuild of the old main equals the old subtitle body).
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/inline-notes-fix/fix.py [--write]"""
import re, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(R / "0-INBOX/temp/pipeline/pi-2-subtitle-markers"))
import make_subtitle_copy as MS  # noqa: E402

T = "3-TRANSFORMATIONS/Translations/"
HI = [(" [यह पाठ मूल सूची में नहीं है, पर व्याख्या में सभी पांडुलिपियों में मिलता है]।", "[^f9001]।",
       "यह पाठ मूल सूची में नहीं है, पर व्याख्या में सभी पांडुलिपियों में मिलता है।"),
      ("( ) [(यहाँ भव की तृष्णा क्या है?)] ", "( )[^f9002] ", "(यहाँ भव की तृष्णा क्या है?)"),
      ("( ) [(यहाँ अनस्तित्व की तृष्णा क्या है?) (?)] ", "( )[^d9003] ",
       "( ) ༼संपादक का सुझाव༽ (यहाँ अनस्तित्व की तृष्णा क्या है?)")]
MR = [(" [हा पाठ मूळ यादीत नाही, पण विवरणात सर्व हस्तलिखितांमध्ये आढळतो].", "[^f9001].",
       "हा पाठ मूळ यादीत नाही, पण विवरणात सर्व हस्तलिखितांमध्ये आढळतो."),
      ("( ) [(त्यांपैकी भवाची तृष्णा म्हणजे काय)] ", "( )[^f9002] ", "(त्यांपैकी भवाची तृष्णा म्हणजे काय)"),
      ("( ) [(त्यांपैकी भव नष्ट होण्याची तृष्णा म्हणजे काय) (?)] ", "( )[^d9003] ",
       "( ) ༼संपादकाची सूचना༽ (त्यांपैकी भव नष्ट होण्याची तृष्णा म्हणजे काय)")]
BN = [(" [এই পাঠটি মাতিকায় নেই, কিন্তু নির্দেশে সমস্ত পুস্তকে দেখা যায়]।", "[^f9001]।",
       "এই পাঠটি মাতিকায় নেই, কিন্তু নির্দেশে সমস্ত পুস্তকে দেখা যায়।"),
      ("( ) [(তন্মধ্যে ভবতৃষ্ণা কোনটি)] ", "( )[^f9002] ", "(তন্মধ্যে ভবতৃষ্ণা কোনটি)")]
RU_NOTE = "См. Ma. Ni. 2, Кандарака-сутта; и A. Ni. 1, Аттантапа-сутта."
RU = [(" [см. ma. ni. ↩️ 2, Кандарака-сутта; и a. ni. 1, Аттантапа-сутта], ", "[^f9001], ↩️ ", RU_NOTE)]
RU_AI = [(" [см. ma. ni. 2, Кандарака-сутта; и a. ni. 1, Аттантапа-сутта], ", "[^f9001], ", RU_NOTE)]

# (file, edits, Pali subtitle root or None) ; subtitle copies are handled from their main file
JOBS = [(T + "hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain.md", HI, "1-SOURCES/Text/pi-2-subtitle.md"),
        ("AI_translation/hindi/pi-2-hindi-plain.md", HI, None),
        (T + "mr-Contemporary-Marathi-Abhidhamma/pi-2-marathi-plain.md", MR, "1-SOURCES/Text/pi-2-subtitle.md"),
        ("AI_translation/marathi/pi-2-marathi-plain.md", MR, None),
        (T + "bn-Contemporary-Bengali-Abhidhamma/pi-2-bengali-plain.md", BN, "1-SOURCES/Text/pi-2-subtitle.md"),
        (T + "ru-Contemporary-Russian-Abhidhamma/pi-4-russian-plain.md", RU, "1-SOURCES/Text/pi-4-subtitle.md"),
        ("AI_translation/russian/pi-4-russian-plain.md", RU_AI, None)]

DEF = re.compile(r"^\[\^([df])(\d+)\]: (.*)$")
MARK = re.compile(r"\[\^([df])(\d+)\](?!:)")


def renumber(body):
    """Markers numbered 1, 2, 3... in text order per kind; definitions follow, groups kept in their order."""
    lines = body.split("\n")
    defs, def_idx, order = {}, [], []
    for i, l in enumerate(lines):
        m = DEF.match(l)
        if m:
            defs[(m.group(1), m.group(2))] = m.group(3)
            def_idx.append(i)
            if m.group(1) not in order:
                order.append(m.group(1))
    seen = {"d": {}, "f": {}}
    for i, l in enumerate(lines):
        if i in def_idx:
            continue
        for m in MARK.finditer(l):
            k, n = m.group(1), m.group(2)
            if n not in seen[k]:
                seen[k][n] = str(len(seen[k]) + 1)
    assert set(defs) == {(k, n) for k in seen for n in seen[k]}, "markers and definitions differ"
    new = [MARK.sub(lambda m: f"[^{m.group(1)}{seen[m.group(1)][m.group(2)]}]", l) if i not in def_idx else None
           for i, l in enumerate(lines)]
    first, last = def_idx[0], def_idx[-1]
    assert all(i in def_idx or not lines[i].strip() for i in range(first, last + 1)), "definitions not in one block"
    block = []
    for k in order:
        if block:
            block.append("")
        inv = {v: n for n, v in seen[k].items()}
        block += [f"[^{k}{j}]: {defs[(k, inv[str(j)])]}" for j in range(1, len(seen[k]) + 1)]
    return "\n".join([x for x in new[:first] if x is not None] + block + new[last + 1:])


def fix(text, edits):
    fm, sep, body = text.partition("\n---\n")
    for old, new, _ in edits:
        assert body.count(old) == 1, f"not exactly once: {old[:40]!r}"
        body = body.replace(old, new)
    if not DEF.search("\n".join(l for l in body.split("\n") if DEF.match(l))):  # no definitions yet
        body = body.rstrip("\n") + "\n"
        lead = "\n"
    else:
        lead = ""
    adds = []
    for _, new, note in edits:
        lab = re.search(r"\[\^([df]\d+)\]", new).group(1)
        adds.append((lab, note))
    # put the new definitions into the existing block (or start one at the end)
    lines = body.split("\n")
    idx = [i for i, l in enumerate(lines) if DEF.match(l)]
    if idx:
        for lab, note in adds:
            same = [i for i in idx if lines[i].startswith(f"[^{lab[0]}")]
            at = (same[-1] if same else idx[-1]) + 1
            lines.insert(at, f"[^{lab}]: {note}")
            idx = [i for i, l in enumerate(lines) if DEF.match(l)]
        body = "\n".join(lines)
    else:
        body = body.rstrip("\n") + "\n" + lead + "\n".join(f"[^{lab}]: {note}" for lab, note in adds) + "\n"
    return fm + sep + renumber(body)


def rd(p):
    raw = (R / p).read_bytes()
    return raw.decode("utf-8").replace("\r\n", "\n"), b"\r\n" in raw


def sub_body(main_text, root_sub):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "m.md"
        f.write_bytes(main_text.encode("utf-8"))
        return MS.body(f, root_sub)


strip_notes = lambda s: re.sub(r"\s+", " ", MARK.sub("", "\n".join(l for l in s.split("\n") if not DEF.match(l))))
out = {}
for path, edits, root_sub in JOBS:
    old, crlf = rd(path)
    new = fix(old, edits)
    # text check: apart from the moved notes and their markers, nothing changed
    o, n = strip_notes(old), strip_notes(new)
    for oldtxt, newtxt, _ in edits:
        o = o.replace(re.sub(r"\s+", " ", MARK.sub("", oldtxt)), re.sub(r"\s+", " ", MARK.sub("", newtxt)))
    assert o == n, f"{path}: text changed beyond the notes"
    nd = lambda s, k: len(re.findall(rf"(?m)^\[\^{k}\d+\]: ", s))
    print(f"{path}: durchens {nd(old, 'd')} -> {nd(new, 'd')}, footnotes {nd(old, 'f')} -> {nd(new, 'f')}, "
          f"lines changed {sum(a != b for a, b in zip(old.split(chr(10)), new.split(chr(10))))}")
    out[path] = (new, crlf)
    if root_sub:
        sp = path[:-3] + "-subtitle.md"
        stext, scrlf = rd(sp)
        sfm, _, sbody = stext.partition("\n---\n")
        sq = lambda s: re.sub(r"\n{2,}", "\n\n", s.strip("\n"))
        ws = lambda ps: [(i, re.sub(r"\s+", " ", t)) for i, t in ps]
        if sq(sub_body(old, root_sub)) == sq(sbody):
            lead = sbody[:len(sbody) - len(sbody.lstrip("\n"))]
            nsub = sfm + "\n---\n" + lead + sub_body(new, root_sub)
            how = "rebuilt from the main text"
        else:
            # copies that keep the main text's line breaks inside pieces: same edits, then compare pieces
            assert ws(MS.pieces(sub_body(old, root_sub))) == ws(MS.pieces(sbody)), f"{sp}: old pieces differ"
            nsub = fix(stext, edits)
            how = "edited in place"
        nb = nsub.partition("\n---\n")[2]
        assert ws(MS.pieces(nb)) == ws(MS.pieces(sub_body(new, root_sub))), f"{sp}: new pieces differ from main"
        same_defs = [l for l in nb.split("\n") if DEF.match(l)] == [l for l in new.split("\n") if DEF.match(l)]
        print(f"   {sp}: {how}; pieces {len(MS.pieces(sbody))} -> {len(MS.pieces(nb))}; "
              f"notes same as main: {same_defs}")
        out[sp] = (nsub, scrlf)
if "--write" in sys.argv:
    for p, (t, crlf) in out.items():
        (R / p).write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print("written", len(out), "files")
else:
    print("dry run: add --write")
