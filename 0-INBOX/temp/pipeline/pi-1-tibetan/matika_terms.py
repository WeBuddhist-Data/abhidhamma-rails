"""Terms of the matika, read back from its translated lines: Pali term -> Tibetan predicate."""
import re

import translate as t

items = t.parse(t.SOURCE.read_text(encoding="utf-8-sig"))
done = t.load_done(items)
TERM = {}
for block_id, marks, pali in items:
    if marks or "M" not in block_id or block_id not in done:
        continue
    src = [x.strip() for x in re.findall(r"\([A-Za-z]+\)([^(]+)", pali)]
    out = re.split(r"(?:^|\s)\(?[ཀ-ཨ]\)? ", done[block_id].replace("\n", " "))
    out = [x.strip() for x in out if x.strip()]
    for p, bo in zip(src, out):
        p = p.split(".")[0].lower().strip()
        bo = bo.split("།")[0].rstrip("་")
        m = (re.fullmatch(r"ཆོས་རྣམས་ནི་(.+?)(?:་ཡིན་ནོ|འོ)", bo)
             or re.fullmatch(r"(.+?)་རྣམས་ནི་ཆོས་རྣམས་སོ", bo)
             or re.fullmatch(r"(.+?)(?:འི|་ཀྱི|་གི|་གྱི|་ཡི)་ཆོས་རྣམས", bo)
             or re.fullmatch(r"(.+?)་ཆོས་རྣམས", bo))
        if not m:
            continue
        words = p.split()
        if "dhammā" in words:
            words.remove("dhammā")
            TERM.setdefault(" ".join(words), m[1])
