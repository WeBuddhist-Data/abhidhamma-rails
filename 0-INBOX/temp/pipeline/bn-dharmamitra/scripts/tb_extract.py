"""Frequency-ranked Pāli keys + TPS Bengali candidate renderings from aligned block pairs.

Key inventory: single-word keys of the existing pi-N Vietnamese/Russian/Burmese termbases
(English sense glosses reused); frequency counted in the Pāli root of each book; Bengali
candidates scored by block co-occurrence (precision x recall) over the TPS-aligned pairs.

Writes work/tb_candidates.json: [{key, books:{N:freq}, freq, df, glosses, cands:[(bn, a, df, score)],
examples:[(id, pali, bn)]}]
"""
import collections
import json
import math
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from blocks import parse  # noqa: E402

V = pathlib.Path("/Users/tashitsering/Desktop/work/Obsidian/abhidhamma-rails")
OUT = pathlib.Path(__file__).parent / "work"
OUT.mkdir(exist_ok=True)
TB = V / "3-TRANSFORMATIONS/Translations"
ENTRY_RE = re.compile(r"^(.+?):\s*\{(.*)\}\s*$")
PALI_TOK = re.compile(r"[a-zāīūṃṅñṭḍṇḷ]+")
BN_SPLIT = re.compile(r"[\s,;:?!।॥\(\)\[\]\{\}\"'“”‘’–—…/*_.]+")
BN_DIGITS = re.compile(r"^[০-৯0-9\-]+$")


def nfc(s):
    return unicodedata.normalize("NFC", s)


def load_termbase(path):
    out = {}
    for line in path.read_text(encoding="utf-8").split("\n"):
        m = ENTRY_RE.match(line.strip())
        if not m:
            continue
        key, senses = m.group(1).strip(), m.group(2)
        glosses = []
        for s in senses.split(";"):
            s = s.strip()
            if ":" in s:
                g, _ = s.rsplit(":", 1)
                glosses.append(g.strip())
        out[key] = glosses
    return out


def key_matcher(key):
    k = nfc(key.lower())
    if len(k) >= 6:
        return re.compile(re.escape(k))
    return re.compile(r"(?<![a-zāīūṃṅñṭḍṇḷ])" + re.escape(k))


def bn_tokens(text):
    text = nfc(text)
    toks = set()
    for w in BN_SPLIT.split(text):
        w = w.strip("-")
        if not w or BN_DIGITS.match(w):
            continue
        toks.add(w)
        if "-" in w:
            for p in w.split("-"):
                if p and not BN_DIGITS.match(p):
                    toks.add(p)
    return toks


def main():
    pairs = []  # (book, id, pali, bn)
    for n in (1, 2, 3):
        _, ru = parse(V / f"1-SOURCES/Text/pi-{n}.md")
        _, tu = parse(V / f"1-SOURCES/Translations/Bengali/bn-{n}-tps.md")
        root = {u["id"]: u for u in ru}
        tps_by_root = {}
        for u in tu:
            if u["kind"] == "heading":
                tps_by_root[u["id"]] = u["text"]
            else:
                for c in u["covers"]:
                    tps_by_root[c] = u["text"]
        for u in ru:
            if u["id"] in tps_by_root:
                pairs.append((n, u["id"], nfc(u["text"]), tps_by_root[u["id"]]))
    print("aligned pairs", len(pairs), file=sys.stderr)

    # key inventory
    keys = {}
    for n in (1, 2, 3):
        for lang in ("vietnamese", "russian", "burmese"):
            p = next(TB.glob(f"*/pi-{n}-pali-{lang}-termbase-plain.md"))
            for k, g in load_termbase(p).items():
                if " " in k.strip():
                    continue
                kk = nfc(k.strip())
                low = kk.lower()
                e = keys.setdefault(low, {"key": kk, "glosses": []})
                for x in g:
                    if x not in e["glosses"]:
                        e["glosses"].append(x)
    print("single-word keys", len(keys), file=sys.stderr)

    lows = [nfc(p[2].lower()) for p in pairs]
    bntok = [bn_tokens(p[3]) for p in pairs]
    tok_df = collections.Counter(t for s in bntok for t in s)
    N = len(pairs)

    rows = []
    for low, e in keys.items():
        rx = key_matcher(low)
        pos, books, freq = [], collections.Counter(), 0
        for i, txt in enumerate(lows):
            c = len(rx.findall(txt))
            if c:
                pos.append(i)
                freq += c
                books[pairs[i][0]] += c
        if not pos:
            continue
        a = collections.Counter(t for i in pos for t in bntok[i])
        n = len(pos)
        cands = []
        for t, ac in a.items():
            if ac < 2 and n > 2:
                continue
            score = (ac / n) * (ac / tok_df[t])
            cands.append((t, ac, tok_df[t], round(score, 4)))
        cands.sort(key=lambda x: -x[3])
        ex = sorted(pos, key=lambda i: len(pairs[i][2]))[:2]
        rows.append({"key": e["key"], "glosses": e["glosses"], "freq": freq, "df": n,
                     "books": dict(books), "cands": cands[:8],
                     "examples": [(f"{pairs[i][0]}:{pairs[i][1]}", pairs[i][2][:260], pairs[i][3][:300]) for i in ex]})
    rows.sort(key=lambda r: -r["freq"])
    (OUT / "tb_candidates.json").write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding="utf-8")
    fc = collections.Counter()
    for r in rows:
        fc["≥50" if r["freq"] >= 50 else "10-49" if r["freq"] >= 10 else "3-9" if r["freq"] >= 3 else "1-2"] += 1
    print("keys found in text", len(rows), dict(fc), file=sys.stderr)


if __name__ == "__main__":
    main()
