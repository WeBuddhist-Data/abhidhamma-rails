from r5_lint import C
alt3 = "|".join((c[:-1] + "a?" if c.endswith("a") else c) for c in sorted(C, key=len, reverse=True))
