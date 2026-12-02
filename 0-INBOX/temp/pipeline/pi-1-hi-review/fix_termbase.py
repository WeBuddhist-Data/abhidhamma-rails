"""Hindi pi-1 termbase (user approved 2026-12-02): the standard-terms revision changed citta to चित्त in the text and
in «cittaṃ», but left «मन» in six entries for citta-kinds; they now read चित्त, as the text does. upādāya gets its
second sense, the one the text already uses in «चार महाभूतों से व्युत्पन्न». The text is not changed.
usage: fix_termbase.py [--write]"""
import re, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
FILES = [REPO / "AI_translation/hindi/pi-1-pali-hindi-termbase-plain.md",
         REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-1-pali-hindi-termbase-plain.md"]
CITTA = ["kiriyā abyākatā", "kiriyābyākataṃ", "kusalato", "akusalato", "akusalesu", "avasesaṃ akusalaṃ"]
UPA_OLD = "upādāya: {derived from, depending on the great elements, as in upādāya rūpaṃ (absolutive): उपादाय}"
UPA_NEW = ("upādāya: {derived matter, the category name in upādāya rūpaṃ and upādā dhammā: उपादाय; "
           "derived from, depending on, in catunnaṃ mahābhūtānaṃ upādāya (absolutive): व्युत्पन्न}")
for P in FILES:
    lines = P.read_text(encoding="utf-8").split("\n")
    out, n = [], 0
    for line in lines:
        m = re.match(r"^([^:{]+): \{", line)
        if m and m.group(1) in CITTA:
            new = re.sub(r"(?<![\u0900-\u097F])मन(?![\u0900-\u097F])", "चित्त", line)
            if new != line:
                print(f"  {line}\n  -> {new}"); n += 1
            line = new
        elif line == UPA_OLD:
            print(f"  {line}\n  -> {UPA_NEW}"); line = UPA_NEW; n += 1
        out.append(line)
    print(f"{P.relative_to(REPO)}: {n} entries")
    if "--write" in sys.argv:
        P.write_text("\n".join(out), encoding="utf-8", newline="")
