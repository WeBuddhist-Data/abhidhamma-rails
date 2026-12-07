"""Burmese-script Pāli <-> Roman Pāli, and termbase parsing helpers."""
import re

CONS = {"က": "k", "ခ": "kh", "ဂ": "g", "ဃ": "gh", "င": "ṅ", "စ": "c", "ဆ": "ch",
        "ဇ": "j", "ဈ": "jh", "ဉ": "ñ", "ည": "ññ", "ဋ": "ṭ", "ဌ": "ṭh", "ဍ": "ḍ",
        "ဎ": "ḍh", "ဏ": "ṇ", "တ": "t", "ထ": "th", "ဒ": "d", "ဓ": "dh", "န": "n",
        "ပ": "p", "ဖ": "ph", "ဗ": "b", "ဘ": "bh", "မ": "m", "ယ": "y", "ရ": "r",
        "လ": "l", "ဝ": "v", "သ": "s", "ဟ": "h", "ဠ": "ḷ", "ဿ": "ss"}
INDEP = {"အ": "", "ဣ": "i", "ဤ": "ī", "ဥ": "u", "ဦ": "ū", "ဧ": "e", "ဩ": "o"}
MED = {"ျ": "y", "ြ": "r", "ွ": "v", "ှ": "h"}


def my2pi(w):
    """Regular Burmese-script Pāli to Roman. Naturalized forms (asat) come out
    without the final vowel, e.g. ဝိတက် -> vitak."""
    w = w.replace("င်္", "ṅ\u0000")
    out = []
    i, n = 0, len(w)
    while i < n:
        ch = w[i]
        if ch == "\u0000":
            i += 1; continue
        if ch in CONS or ch in INDEP:
            if ch in INDEP:
                cons, vowel_default = "", ("a" if ch == "အ" else INDEP[ch])
            else:
                cons, vowel_default = CONS[ch], "a"
            i += 1
            med = ""
            while i < n and w[i] in MED:
                med += MED[w[i]]; i += 1
            v = None; asat = False; nasal = ""
            j = i
            marks = ""
            while j < n and w[j] in "ေိီုူါာံ့်း္":
                marks += w[j]; j += 1
            i = j
            if "္" in marks:
                out.append(cons + med); continue
            if "်" in marks:
                asat = True
            if "ေ" in marks and ("ာ" in marks or "ါ" in marks):
                v = "o"
            elif "ေ" in marks:
                v = "e"
            elif "ိ" in marks and "ု" in marks:
                v = "o"   # naturalized -ို-
            elif "ိ" in marks:
                v = "i"
            elif "ီ" in marks:
                v = "ī"
            elif "ု" in marks:
                v = "u"
            elif "ူ" in marks:
                v = "ū"
            elif "ာ" in marks or "ါ" in marks:
                v = "ā"
            if "ံ" in marks:
                nasal = "ṃ"
            if asat and v is None:
                out.append(cons + med)
            else:
                if ch in INDEP and v is not None and ch != "အ":
                    out.append(v + nasal)
                else:
                    out.append(cons + med + (v if v is not None else vowel_default) + nasal)
            continue
        if ch == "ṅ":
            out.append("ṅ"); i += 1; continue
        i += 1
    return "".join(out)


ENTRY = re.compile(r"^(.+?): \{(.*)\}\s*$")


def parse_termbase(path):
    """Return list of (lineno, key, [(gloss, burmese), ...], raw_line)."""
    rows = []
    for ln, line in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        m = ENTRY.match(line)
        if not m:
            continue
        key, body = m.group(1), m.group(2)
        senses = []
        for part in split_senses(body):
            if ": " in part:
                g, b = part.rsplit(": ", 1)
            else:
                g, b = "", part
            senses.append((g.strip(), b.strip()))
        rows.append((ln, key, senses, line))
    return rows


def split_senses(body):
    """Split on '; ' only where the next sense has its own 'gloss: value'."""
    parts, cur, depth = [], "", 0
    for ch in body:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        cur += ch
        if cur.endswith("; ") and depth == 0:
            parts.append(cur[:-2]); cur = ""
    parts.append(cur)
    # glue back pieces that have no ': ' (they were part of a gloss)
    out = []
    for p in parts:
        if out and ": " not in out[-1].split(";")[-1] and ": " not in p:
            out[-1] += "; " + p
        else:
            out.append(p)
    return out
