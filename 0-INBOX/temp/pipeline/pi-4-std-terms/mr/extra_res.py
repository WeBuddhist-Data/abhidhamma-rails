"""Mismatch resolutions for swap_rules.py (Hindi pi-4), per rule: block -> (action, reason), as in
../../pi-3-std-terms/hi/extra_res.py: ok = counts differ but every Hindi match is the term (apply);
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

# ---------------- read by hand (show.py), 2026-12-03
group("nirodha", "ok", "^4-M-5: the plain spells the four truths out («दुःख के अंत का सत्य, दुःख के अंत के मार्ग का सत्य»: "
      "nirodhasaccaṃ, maggasaccaṃ); both अंत are nirodha, as pi-3's «दुःख के निरोध के मार्ग»", "4-M-5")
group("dhamma (states)", "apply", "^4-60 *akusalamūlaṃ*: the plain «हानिकर अवस्थाओं की जड़» (mūlaṃ जड़, approved); अवस्थाओं "
      "renders the akusala states the root belongs to: «अकुशल धम्मों की जड़»", "4-60")
group("kamma", "apply", "^4-14 *ānantarikā*: the approved entry «अगले ही जन्म में निश्चित फल देने वाले कम्म करने वाला»; "
      "the Pāli word has no *kamm-*", "4-14")
