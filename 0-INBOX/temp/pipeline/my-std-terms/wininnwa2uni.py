"""WinInnwa (visual-order ASCII font encoding) -> Unicode Burmese.

Usage: python -I -X utf8 wininnwa2uni.py <in.wi.txt> <out.txt>

Input is antiword -m UTF-8.txt output: every WinInnwa byte appears as its
cp1252 character. Table built from the Religious Affairs Abhidhamma .doc files
(dhammadownload.com), checked against known Pāli words in context.
"""
import re
import sys

KINZI = ""  # placeholder: kinzi written after its consonant in WinInnwa

MAP = {
    # consonants
    "u": "က", "c": "ခ", "*": "ဂ", "C": "ဃ", "i": "င", "p": "စ", "q": "ဆ",
    "Z": "ဇ", "n": "ည", "ñ": "ည", "#": "ဋ", "X": "ဌ", "!": "ဍ", "P": "ဏ",
    "w": "တ", "x": "ထ", "'": "ဒ", '"': "ဓ", "e": "န", "E": "န", "y": "ပ",
    "z": "ဖ", "A": "ဗ", "b": "ဘ", "r": "မ", ",": "ယ", "&": "ရ", "½": "ရ",
    "v": "လ", "0": "ဝ", "o": "သ", "[": "ဟ", "V": "ဠ", "t": "အ",
    # independent vowels and ligatures
    "£": "ဣ", "þ": "ဤ", "O": "ဥ", "{": "ဧ", "ó": "ဿ", "Í": "ဉ", "Ó": "ဉာ",
    "|": "ဋ္ဌ", "@": "ဏ္ဍ", "¥": "ဋ္ဋ",
    # stacked consonants
    "ú": "္က", "©": "္ခ", "¾": "္ဂ", "¢": "္ဃ", "ö": "္စ", "ä": "္ဆ",
    "Æ": "္ဇ", "Ñ": "္ဈ", "³": "္ဋ", "²": "္ဌ", "Ö": "္ဏ", "å": "္တ",
    "Å": "္တ", "¬": "္ထ", "´": "္ဒ", "¨": "္ဓ", "¦": "္ဓ", "é": "္န",
    "Ü": "္ပ", "æ": "္ဖ", "Á": "္ဗ", "Ç": "္ဘ", "®": "္မ", "’": "္လ",
    # medials
    "s": "ျ", "j": "ြ", "M": "ြ", "N": "ြ", "B": "ြ", "`": "ြ",
    "G": "ွ", "S": "ှ", "§": "ှ", "Q": "ျှ", "R": "ျွ", "T": "ွှ",
    "<": "ြွ", ">": "ြွ", "I": "ှု",
    # vowels and finals
    "a": "ေ", "d": "ိ", "D": "ီ", "k": "ု", "K": "ု", "l": "ူ", "L": "ူ",
    "g": "ါ", "m": "ာ", "J": "ဲ", "H": "ံ", "h": "့", "Y": "့", "U": "့",
    "f": "်", ";": "း", ":": "ါ်", "ð": "ိံ",
    "F": KINZI, "ø": KINZI, "Ø": KINZI + "ိ", "Ð": KINZI + "ီ",
    # punctuation and signs
    "/": "။", "?": "၊", "ç": "၊", "\\": "၏", "í": "၍", "ü": "၌",
    "]": "‘", "}": "’", "Ã": "", "Ä": "",
}
DIGITS = {str(i): chr(0x1040 + i) for i in range(10)}

PREFIX = {"ေ", "ြ"}
RANK = {"ျ": 1, "ြ": 2, "ွ": 3, "ှ": 4, "ေ": 5, "ိ": 6, "ီ": 6, "ဲ": 6,
        "ု": 7, "ူ": 7, "ါ": 8, "ာ": 8, "ံ": 9, "့": 10, "်": 11, "း": 12}


def is_base(ch):
    o = ord(ch)
    return 0x1000 <= o <= 0x102A or ch == "ဿ" or 0x1040 <= o <= 0x1049


def map_chars(line):
    out = []
    n = len(line)
    for i, ch in enumerate(line):
        if ch == "0":
            prev = line[i - 1] if i else ""
            nxt = line[i + 1] if i + 1 < n else ""
            out.append("၀" if (prev.isdigit() or nxt.isdigit()) else "ဝ")
        elif ch in DIGITS:
            out.append(DIGITS[ch])
        elif ch in MAP:
            out.append(MAP[ch])
        else:
            out.append(ch)
    return "".join(out)


def reorder(s):
    res = []
    pending = []          # prefix marks (ေ ြ) waiting for their base
    i, n = 0, len(s)
    while i < n:
        ch = s[i]
        if ch in PREFIX or (ch == "ွ" and pending and pending[-1] == "ြ"):
            pending.append(ch)
            i += 1
            continue
        if is_base(ch):
            base = ch
            i += 1
            stacks, marks, kinzi = [], list(pending), False
            pending = []
            while i < n:
                c = s[i]
                if c == "္" and i + 1 < n:
                    stacks.append(s[i:i + 2]); i += 2
                elif c == KINZI:
                    kinzi = True; i += 1
                elif c in RANK and c not in PREFIX:
                    marks.append(c); i += 1
                else:
                    break
            # a prefix ေ/ြ seen after the base belongs to the next syllable,
            # so only marks gathered above are used
            marks.sort(key=lambda m: RANK[m])
            res.append(("င်္" if kinzi else "") + base + "".join(stacks) + "".join(marks))
            continue
        # non-Burmese char: flush dangling prefixes as they are
        res.extend(pending); pending = []
        res.append(ch if ch != KINZI else "င်္")
        i += 1
    res.extend(pending)
    out = "".join(res)
    out = out.replace("ဥ်", "ဉ်").replace("ဦ", "ဦ").replace("သြ", "ဩ").replace("စျ", "ဈ")
    return out


def convert(text):
    return "\n".join(reorder(map_chars(line)) for line in text.split("\n"))


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    t = open(src, encoding="utf-8").read()
    open(dst, "w", encoding="utf-8").write(convert(t))
