"""Mismatch resolutions for swap_rules.py (Marathi pi-3), per rule: block -> (action, reason), as in ../hi/extra_res.py:
ok = counts differ but every Marathi match is the term (apply); apply = the Pāli lacks the word but the Marathi renders it
implicitly; skip = leave the block; custom = own subs. Every entry was settled by reading the Pāli block next to the
Marathi (show.py)."""
R = {}


def group(rule, action, reason, ids):
    d = R.setdefault(rule, {})
    for i in ids.split():
        d[i] = (action, reason)


def custom(rule, block, reason, subs):
    R.setdefault(rule, {})[block] = ("custom", reason, subs)


def get(rule):
    return R.get(rule, {})

# ---------------- citta: the summary verses (^3-227, ^3-455): the Pāli names *cittaṃ* / *cittena* once each; the Marathi
# spells out the abbreviated compounds (visaṃsaṭṭhaṃ, samuṭṭhāna, sahabhu, anuparivatti), each «चित्त-…»
group("citta", "ok", "summary verse: *visaṃsaṭṭhaṃ samuṭṭhāna-sahabhu anuparivatti* abbreviate the citta compounds; the Marathi "
      "names चित्त in each («चित्ताशी न मिसळलेले, चित्तातून उद्भवणारे …»); every मन there is citta", "3-227 3-455")
