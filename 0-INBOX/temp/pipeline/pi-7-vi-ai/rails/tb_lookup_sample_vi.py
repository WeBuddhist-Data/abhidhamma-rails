"""Helper: print the pi-7 Vietnamese termbase entries for given Pāli words (exact, case-insensitive; a word
ending in '*' is a prefix search). Reads only the locked termbase.

usage: python -I -X utf8 -B tb_lookup_sample_vi.py word1 word2 pref* ...
"""
import pathlib
import sys
import unicodedata

TB = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-pali-vietnamese-termbase-plain.md")


def main():
    rows = []
    for line in TB.read_text(encoding="utf-8").splitlines():
        if ": {" in line:
            w, body = line.split(": {", 1)
            rows.append((unicodedata.normalize("NFC", w), body[:-1]))
    for q in sys.argv[1:]:
        q = unicodedata.normalize("NFC", q)
        pref = q.endswith("*")
        qq = q.rstrip("*").lower()
        hits = [(w, b) for w, b in rows if (w.lower().startswith(qq) if pref else w.lower() == qq)]
        if not hits:
            print(f"-- {q}: NONE")
        for w, b in hits[:12]:
            print(f"{w}: {b}")


if __name__ == "__main__":
    main()
