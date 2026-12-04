"""Last resort: clauses already translated for book 1 (same formulas)."""
import contextlib
import io
import pathlib
import sys

# book 1's modules import their own translate.py, not the one in this folder
_dir = str(pathlib.Path(__file__).resolve().parents[1] / "pi-1-tibetan")
sys.path.insert(0, _dir)
with contextlib.redirect_stdout(io.StringIO()):
    import fill_manual
sys.path.remove(_dir)


def translate(s):
    return fill_manual.clause(s)
