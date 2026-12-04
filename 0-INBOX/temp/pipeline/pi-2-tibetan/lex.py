"""Longest-match reading of unpunctuated word lists."""


def table(rows):
    return dict(r.split("|", 1) for r in rows.strip().split("\n"))


def reader(lex, joiner="། "):
    def read(clause):
        words, out, i = clause.split(), [], 0
        while i < len(words):
            for k in range(min(9, len(words) - i), 0, -1):
                key = " ".join(words[i:i + k])
                if key in lex:
                    out.append(lex[key])
                    i += k
                    break
            else:
                return None
        return joiner.join(x for x in out if x)
    return read


import pathlib
SYN = table((pathlib.Path(__file__).resolve().parent / "syn.txt").read_text(encoding="utf-8"))
