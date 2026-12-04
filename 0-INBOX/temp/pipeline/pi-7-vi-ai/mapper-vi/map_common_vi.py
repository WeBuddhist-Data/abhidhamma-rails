"""Shared helpers for the pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword maps (pi-7-vi-ai/mapper-vi/).

Importing this module writes nothing: sys.dont_write_bytecode is set before the pi-6 modules (and through them the
pi-5 … pi-1 modules) are loaded, none of their build functions is called, and the pi-6 modules are loaded with the
pi-6 folder on sys.path and removed from sys.modules again afterwards (check_parts_vi.py hashes every pi-1 … pi-6
*.mapped.md and the six approved keyword maps before and after the import).

    import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    from map_common_vi import *

Main pieces
- read_keywords(part) / read_vietnamese(part) / read_pali(part)    pi-7 paths; a segment = the non-empty lines up to
                              and including the line that ends with ^id (pi-4 segments()); chapter stems with
                              hyphenated numbers (1-01-kusalattika, 5-20-…) work unchanged. A part name ending in
                              ".sample" («1-01-kusalattika.sample») reads the base part's keywords, cut to the first
                              SAMPLE_LINES[base] lines.
- present(value, text)        the pi-5 / pi-6 presence check (pi-1 check on editorial_text(text): translated editorial
                              brackets and the translated label of a variant bracket count as text, the Pāli after the
                              colon of «[dị bản (…): X]» does not)
- present_strict, pick, join, compose, span, editorial_text        the pi-5 helpers (via pi-6)
- CORE, MATRIX, SATI_BARE, KH, KD, PG, NAMES, lc, NDE, GAP, pi1_value … pi5_value, context3 … context5   (re-exported)
- FORMULAS6, YM6, X_ADJ6, X_NOUN6, context6, value6     the pi-6 frame words / terms / slots / rules / chain
- pi6_value(kw, kws, text)    the approved pi-6 chain (value6 without a part table): context6 -> pi-6 FORMULAS -> YM ->
                              two-word composition -> the pi-5 chain -> pi-4 … pi-1
- pi6_module(stem)            load one finished pi-6 part script read-only (e.g. "map_2-01_vi") for its tables
- pi1_map_values … pi6_map_values(kw)    Counter of the values the approved Vietnamese maps give
- en(bid)                     {kw: english} of the pi-7 English map (meaning cross-check only; no Russian)
- build_part(part, resolver)  writes <part>.mapped.md (LF); stops on an unmapped keyword; refuses ", " in a value
- verify(part, allowed=None)  the brief's structural check + the presence check; `allowed` = {(id, kw): reason}
- prior_hashes()              sha256 of every pi-1 … pi-6 *.mapped.md and of the pi-1 … pi-6 Vietnamese keyword maps
The pi-7 tables (FORMULAS = the Paṭṭhāna frame words, PT = pi-7 terms, condition_value() = the 24 conditions in their
forms, context7(), value7()) live in map_sample_vi.py; later part scripts import them from there.
"""
import hashlib
import importlib
import importlib.util
import pathlib
import sys
import unicodedata
from collections import Counter

sys.dont_write_bytecode = True

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
PIPE = ROOT / "0-INBOX" / "temp" / "pipeline"
PRIOR_DIRS = [PIPE / f"pi-{n}-vi-ai" / "mapper-vi" for n in (1, 2, 3, 4, 5, 6)]
PI6_DIR = PIPE / "pi-6-vi-ai" / "mapper-vi"
VI_DIR = ROOT / "AI_translation" / "vietnamese" / "pi-7-vietnamese-plain-zeroshot_split_chapters"
PI_DIR = ROOT / "AI_translation" / "pali" / "pi-7_split_chapters"
MAPS = {n: ROOT / "AI_translation" / "vietnamese" / f"pi-{n}-keywords-by-reference-pali-vietnamese-plain.md"
        for n in (1, 2, 3, 4, 5, 6)}
EN_MAP = ROOT / "AI_translation" / "english" / "pi-7-keywords-by-reference-pali-english-plain.md"

# sample parts: a part name «<base>.sample» = the first N keyword lines of <base>
SAMPLE_LINES = {"1-01-kusalattika": 150}


def prior_hashes():
    """sha256 of every pi-1 … pi-6 mapped file and keyword map (approved outputs this module must never rewrite)."""
    out = {}
    for d in PRIOR_DIRS:
        for f in sorted(d.glob("*.mapped.md")):
            out[str(f)] = hashlib.sha256(f.read_bytes()).hexdigest()
    for f in MAPS.values():
        out[str(f)] = hashlib.sha256(f.read_bytes()).hexdigest()
    return out


# ---------------------------------------------------------------------------- pi-6 modules (read-only)
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_SWAP = ("map_common_vi", "map_sample_vi")
_saved_mods = {n: sys.modules.get(n) for n in _SWAP}
_saved_path = list(sys.path)
try:
    for _n in _SWAP:
        sys.modules.pop(_n, None)
    P6 = _load("pi6_map_common_vi", PI6_DIR / "map_common_vi.py")
    # the pi-6 map_sample_vi does `import map_common_vi as M` with the pi-6 folder on sys.path
    sys.modules["map_common_vi"] = P6
    sys.path.insert(0, str(PI6_DIR))
    S6 = _load("pi6_map_sample_vi", PI6_DIR / "map_sample_vi.py")
finally:
    sys.path[:] = _saved_path
    for _n in _SWAP:
        if _saved_mods[_n] is not None:
            sys.modules[_n] = _saved_mods[_n]
        else:
            sys.modules.pop(_n, None)


def pi6_module(stem):
    """Load one finished pi-6 part script read-only (stem e.g. "map_2-01_vi"; importing it builds nothing) for its
    tables. The pi-6 folder is on sys.path and the pi-6 map_common_vi / map_sample_vi are under their own names only
    during the call."""
    saved = {n: sys.modules.get(n) for n in _SWAP}
    path = list(sys.path)
    try:
        sys.modules["map_common_vi"], sys.modules["map_sample_vi"] = P6, S6
        sys.path.insert(0, str(PI6_DIR))
        return _load("pi6_" + stem.replace("-", "_"), PI6_DIR / f"{stem}.py")
    finally:
        sys.path[:] = path
        for n in _SWAP:
            if saved[n] is not None:
                sys.modules[n] = saved[n]
            else:
                sys.modules.pop(n, None)


present, present1, present_strict, editorial_text = P6.present, P6.present1, P6.present_strict, P6.editorial_text
pick, join, compose, span = P6.pick, P6.join, P6.compose, P6.span
lc, NDE, GAP = P6.lc, P6.NDE, P6.GAP
CORE, MATRIX, SATI_BARE, KH, KD, PG, NAMES = P6.CORE, P6.MATRIX, P6.SATI_BARE, P6.KH, P6.KD, P6.PG, P6.NAMES
pi1_value, pi2_value, pi3_value, pi4_value, pi5_value = (P6.pi1_value, P6.pi2_value, P6.pi3_value, P6.pi4_value,
                                                         P6.pi5_value)
context3, context4, context5 = P6.context3, P6.context4, P6.context5
FORMULAS6, YM6, X_ADJ6, X_NOUN6, context6, value6 = S6.FORMULAS, S6.YM, S6.X_ADJ, S6.X_NOUN, S6.context6, S6.value6
segments = P6.segments


def pi6_value(kw, kws, text=None):
    """The approved pi-6 value of a keyword (pi-6 chain without a part table or segment overrides)."""
    return value6(kw, kws, None, text or "")


_MAP_CACHE = {}


def _map_values(n, kw):
    if n not in _MAP_CACHE:
        c = {}
        for line in MAPS[n].read_text(encoding="utf-8").splitlines():
            if "] " not in line:
                continue
            for pair in line.split("] ", 1)[1].split(", "):
                if "=" in pair:
                    k, v = pair.split("=", 1)
                    c.setdefault(k, Counter())[v] += 1
        _MAP_CACHE[n] = c
    return _MAP_CACHE[n].get(kw, Counter())


def pi1_map_values(kw):
    return _map_values(1, kw)


def pi2_map_values(kw):
    return _map_values(2, kw)


def pi3_map_values(kw):
    return _map_values(3, kw)


def pi4_map_values(kw):
    return _map_values(4, kw)


def pi5_map_values(kw):
    return _map_values(5, kw)


def pi6_map_values(kw):
    return _map_values(6, kw)


_EN = {}


def en(bid):
    """{kw: english} for one block of the pi-7 English map (meaning cross-check only)."""
    if not _EN:
        for line in EN_MAP.read_text(encoding="utf-8").splitlines():
            if not line.startswith("[") or "] " not in line:
                continue
            b, rest = line.split("] ", 1)
            d = _EN.setdefault(b[1:], {})
            for pair in rest.split(", "):
                if "=" in pair:
                    k, v = pair.split("=", 1)
                    d.setdefault(k, v)
    return _EN.get(bid, {})


# ---------------------------------------------------------------------------- reading (pi-7 paths)
def base_part(part):
    """«1-01-kusalattika.sample» -> ("1-01-kusalattika", 150); «1-00-paccaya» -> ("1-00-paccaya", None)."""
    if part.endswith(".sample"):
        b = part[: -len(".sample")]
        return b, SAMPLE_LINES[b]
    return part, None


def read_keywords(part):
    base, n = base_part(part)
    out = []
    for line in (HERE / f"{base}.keywords.md").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        bid, rest = line.split("] ", 1)
        out.append((bid[1:], [k.strip() for k in rest.split(", ")]))
    return out[:n] if n else out


def keyword_lines(part):
    base, n = base_part(part)
    lines = [l for l in (HERE / f"{base}.keywords.md").read_text(encoding="utf-8").splitlines() if l.strip()]
    return lines[:n] if n else lines


def read_vietnamese(part):
    return segments(VI_DIR / f"{base_part(part)[0]}.md")


def read_pali(part):
    return segments(PI_DIR / f"{base_part(part)[0]}.md")


# ---------------------------------------------------------------------------- build and verify
def build_part(part, resolver):
    """resolver(bid, kw, kws) -> Vietnamese value. Stops on an unmapped keyword. Writes <part>.mapped.md."""
    lines, missing = [], []
    for bid, kws in read_keywords(part):
        pairs = []
        for kw in kws:
            try:
                v = resolver(bid, kw, kws)
            except KeyError:
                missing.append((bid, kw))
                v = "???"
            if v is None:
                missing.append((bid, kw))
                v = "???"
            v = unicodedata.normalize("NFC", v)
            assert ", " not in v, (bid, kw, v)
            pairs.append(f"{kw}={v}")
        lines.append(f"[{bid}] " + ", ".join(pairs))
    if missing:
        raise SystemExit(f"{part}: unmapped keywords: {missing}")
    (HERE / f"{part}.mapped.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return len(lines)


def verify(part, allowed=None, show=50):
    allowed = allowed or {}
    a = [l.split("] ", 1) for l in keyword_lines(part)]
    b = [l.split("] ", 1) for l in (HERE / f"{part}.mapped.md").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert [x[0] for x in a] == [x[0] for x in b], part
    bad = [i for (i, x), (_, y) in zip(a, b)
           if [k.strip() for k in x.split(", ")] != [k.split("=", 1)[0] for k in y.split(", ")]]
    vi = read_vietnamese(part)
    nde, miss, exc = 0, [], []
    for bid, rest in b:
        bid = bid[1:]
        text = vi.get(bid)
        for pair in rest.split(", "):
            kw, v = pair.split("=", 1)
            if v == NDE:
                nde += 1
            elif text is None or not present(v, text):
                (exc if (bid, kw) in allowed else miss).append((bid, kw, v))
    print(part, "lines", len(a), "bad", bad, "| no-direct-equivalent", nde, "| presence misses", len(miss),
          "| listed exceptions", len(exc))
    for m in miss[:show]:
        print("   MISS", *m)
    for e in exc:
        print("   EXCEPTION", *e, "--", allowed[(e[0], e[1])])
    return bad, nde, miss
