"""Mismatch resolutions for swap_rules.py (Hindi pi-3), per rule: block -> (action, reason), as in
../../pi-2-std-terms/hi/extra_res.py: ok = counts differ but every Hindi match is the term (apply);
apply = the Pāli lacks the word but the Hindi renders it implicitly; skip = leave the block; custom = own subs.
Every entry was settled by reading the Pāli block next to the Hindi (show.py)."""
R = {}
HONLY = {}


def group(rule, action, reason, ids):
    d = R.setdefault(rule, {})
    for i in ids.split():
        d[i] = (action, reason)


def custom(rule, block, reason, subs):
    R.setdefault(rule, {})[block] = ("custom", reason, subs)


def get(rule):
    return R.get(rule, {})

# ---------------- citta: the cittasaṃsaṭṭhasamuṭṭhāna… compounds (one Pāli compound, the Hindi repeats चित्त per member)
group("citta", "ok", "the citta compounds (cittasaṃsaṭṭhasamuṭṭhāna, -sahabhū, -ānuparivattī): one Pāli word, the Hindi names "
      "चित्त once per member («चित्त से घुला-मिला, चित्त से उत्पन्न और चित्त का अनुसरण करने वाला»); every मन there is citta",
      "3-145 3-146 3-188 3-224 3-227 3-292 3-314 3-349 3-396 3-445 3-455 3-504")
