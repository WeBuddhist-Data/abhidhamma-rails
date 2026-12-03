"""bdiff.py <dirA> <dirB> <block> : word diff of one block"""
import sys, re, pathlib, difflib
def blocks(d):
    out = {}
    for f in sorted(pathlib.Path(d).glob("*.md")):
        for c in re.findall(r".*?\^[0-9A-Za-z-]+[ \t]*(?:\n|$)", f.read_text(encoding="utf-8"), re.S):
            out[re.search(r"\^([0-9A-Za-z-]+)[ \t]*\n?$", c).group(1)] = c
    return out
if __name__ == "__main__":
    A, B = blocks(sys.argv[1]), blocks(sys.argv[2])
    for bid in sys.argv[3:]:
        a, b = A[bid].split(" "), B[bid].split(" ")
        out = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == "equal":
                out.append(" ".join(a[i1:i2]) if i2 - i1 < 6 else " ".join(a[i1:i1+2]) + " … " + " ".join(a[i2-2:i2]))
            else:
                out.append("[" + " ".join(a[i1:i2]) + " → " + " ".join(b[j1:j2]) + "]")
        print(f"^{bid}: " + " ".join(out)); print()
