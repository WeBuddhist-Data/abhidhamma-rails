"""The colleague's final-scan fixes (../mr/postfix.py RULES), applied to the loaded data (not to the written chapters).
SKIP: rules whose wording the plain profile / pi-1 renderings no longer produce (set by rework_mr.py)."""
import sys, pathlib, fnmatch, re
HERE = pathlib.Path(__file__).resolve().parent
src = (HERE.parent / "mr/postfix.py").read_text(encoding="utf-8")
RULES = eval(re.search(r"RULES = (\[.*?\n\])", src, re.S).group(1))
SKIP = set()
NEW = []       # (chapter glob, old, new, expected, why) added for pi-1
LOG = []


def apply(data):
    errors = []
    for glob, old, new, exp, why in [r for r in RULES if r[1] not in SKIP] + NEW:
        n = 0
        for ch, bl, _ in data:
            if not fnmatch.fnmatch(ch, glob):
                continue
            for b in bl:
                c = b[1].count(old)
                if c:
                    n += c; b[1] = b[1].replace(old, new)
        LOG.append((n, exp, old, new, why))
        if exp is not None and n != exp:
            errors.append(f"postfix {old} -> {new}: {n} != {exp}")
    return errors
