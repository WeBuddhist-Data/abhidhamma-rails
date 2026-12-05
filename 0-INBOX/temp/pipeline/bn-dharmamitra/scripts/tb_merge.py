"""Merge reviewer TSVs, report stem-group inconsistencies, write termbase files + lock glossary.

  python3 tb_merge.py check            # merge + inconsistency report (work/tb_inconsistent.txt)
  python3 tb_merge.py write            # apply work/tb_overrides.tsv, write per-book termbases + lock-glossary.tsv
"""
import collections
import json
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).parent
W = HERE / "work"
V = pathlib.Path("/Users/tashitsering/Desktop/work/Obsidian/abhidhamma-rails")
TRACK = V / "3-TRANSFORMATIONS/Translations/bn-Contemporary-Bengali-Abhidhamma"
ENDINGS = sorted(["ānaṃ", "ehi", "ebhi", "assa", "āya", "āni", "ena", "smiṃ", "asmiṃ", "esu", "ato", "aṃ",
                  "ā", "o", "e", "u", "ū", "ī", "i", "ṃ", "a", "ino", "inaṃ", "āyo", "āhi", "āsu", "āni"],
                 key=len, reverse=True)


def nfc(s):
    return unicodedata.normalize("NFC", s)


def pstem(k):
    k = nfc(k.lower())
    for e in ENDINGS:
        if k.endswith(e) and len(k) - len(e) >= 3:
            return k[:-len(e)]
    return k


def load():
    sel = json.load(open(W / "tb_selected.json"))
    by = {r["key"]: r for r in sel}
    dec = {}
    for f in sorted((W / "batches").glob("batch*.out.tsv")):
        for line in f.read_text(encoding="utf-8").split("\n"):
            if not line.strip():
                continue
            c = line.split("\t") + ["", "", ""]
            dec[c[0]] = {"rend": c[1].strip(), "src": c[2].strip(), "note": c[3].strip()}
    ov = W / "tb_overrides.tsv"
    if ov.exists():
        for line in ov.read_text(encoding="utf-8").split("\n"):
            if line.strip() and not line.startswith("#"):
                c = line.split("\t") + ["", ""]
                dec[c[0]] = {"rend": c[1].strip(), "src": c[2].strip() or "REVIEW", "note": c[3].strip() if len(c) > 3 else ""}
    return sel, by, dec


def check():
    sel, by, dec = load()
    missing = [r["key"] for r in sel if r["key"] not in dec]
    print("selected", len(sel), "decided", len(dec), "missing", len(missing), missing[:10])
    c = collections.Counter(d["src"] for d in dec.values())
    print(dict(c))
    groups = collections.defaultdict(list)
    for r in sel:
        d = dec.get(r["key"])
        if d and d["rend"] != "SKIP":
            groups[pstem(r["key"])].append((r["key"], d["rend"].split(" ;; ")[0], r["freq"]))
    out = []
    for s, items in groups.items():
        rs = {x[1] for x in items}
        if len(rs) > 1:
            out.append(f"{s}: " + " | ".join(f"{k}={rr} ({f})" for k, rr, f in sorted(items, key=lambda x: -x[2])))
    (W / "tb_inconsistent.txt").write_text("\n".join(out), encoding="utf-8")
    print("stem groups with differing renderings:", len(out))


def write():
    sel, by, dec = load()
    lock = []
    books = {1: [], 2: [], 3: []}
    for r in sel:
        d = dec.get(r["key"])
        if not d or d["rend"] == "SKIP" or not d["rend"]:
            continue
        rends = [x.strip() for x in d["rend"].split(";;")]
        senses = r["senses"]
        if len(rends) < len(senses):
            rends += [rends[-1]] * (len(senses) - len(rends))
        body = "; ".join(f"{g}: {t}" for g, t in zip(senses, rends))
        line = f"{r['key']}: {{{body}}}"
        for b, f in r["books"].items():
            books[int(b)].append((f, line))
        # lock: first sense's rendering (the most frequent sense); multi-sense keys lock only if all senses agree
        if len(set(rends)) == 1:
            g = " ".join(senses).lower()
            mode = "member" if (re.search(r"stem|compound member|first member|heading member|compound final", g)
                                and not r["key"].endswith("ṃ")) else "word"
            lock.append((r["key"], nfc(rends[0]), d["src"], mode, pstem(r["key"])))
    for b, lines in books.items():
        lines.sort(key=lambda x: -x[0])
        (W / f"pi-{b}-pali-bengali-termbase-plain.md").write_text("\n".join(l for _, l in lines) + "\n", encoding="utf-8")
        print(f"pi-{b}: {len(lines)} entries")
    # base form per Pāli stem group: an inflected key whose rendering only adds a case word/ending to
    # the group's most frequent rendering is locked to that base (the API inflects it itself)
    grp = collections.defaultdict(collections.Counter)
    freq = {r["key"]: r["freq"] for r in sel}
    for k, rr, s_, m, st in lock:
        grp[st][rr] += freq[k]
    lock2 = []
    for k, rr, s_, m, st in lock:
        base = grp[st].most_common(1)[0][0]
        if rr != base and rr.startswith(base):
            rr = base
        lock2.append((k, rr, s_, m))
    lock = [(k, r, s_ + "\t" + m) for k, r, s_, m in lock2]
    (W / "lock-glossary.tsv").write_text(
        "# Pāli key<TAB>locked Bengali<TAB>source (TPS = attested in TPS, NEW = reviewer's, REVIEW = changed in consistency review)<TAB>match (member = anywhere in a word, word = whole word or end of a compound)\n"
        + "\n".join(f"{k}\t{r}\t{s}" for k, r, s in lock) + "\n", encoding="utf-8")
    print("locks", len(lock))


if __name__ == "__main__":
    {"check": check, "write": write}[sys.argv[1]]()
