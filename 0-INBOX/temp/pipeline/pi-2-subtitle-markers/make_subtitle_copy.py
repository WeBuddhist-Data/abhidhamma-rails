"""Make a translation's subtitle copy (one block per ↩️ piece) the way the colleague's pi-1 copies are made:
build_subtitle.py, then every text piece preceded by a transclusion of the same piece of the Pāli subtitle copy.
body(source, root_sub) is checked against their pi-1 copies: python make_subtitle_copy.py --check"""
import re, subprocess, sys, tempfile
from pathlib import Path
REPO = Path(__file__).resolve().parents[4]
BUILD = REPO / "0-INBOX/temp/pipeline/pi-1-subtitle/build_subtitle.py"
ID = re.compile(r" (\^[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)$")
lf = lambda b: b.decode("utf-8").replace("\r\n", "\n")


def built(source):
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "b.md"
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(BUILD), str(source), str(out), "--title", "x"],
                           capture_output=True, text=True, encoding="utf-8")
        assert not r.returncode, r.stdout + r.stderr
        return lf(out.read_bytes()).partition("\n---\n")[2]


def pieces(body):
    """[(id, text with its ID)] of the text pieces, without transclusion lines."""
    out = []
    for p in body.split("\n\n"):
        q = "\n".join(l for l in p.strip("\n").split("\n") if not l.startswith("![["))
        m = ID.search(q)
        if m and not q.startswith("#"):
            out.append((m.group(1), q))
    return out


def body(source, root_sub):
    out = []
    for p in built(source).strip("\n").split("\n\n"):
        q = "\n".join(l for l in p.strip("\n").split("\n") if not l.startswith("![["))
        if not q:
            continue
        m = ID.search(q)
        if m and not q.startswith("#"):
            out.append(f"![[{root_sub}#{m.group(1)}]]")
        out.append(q)
    return "\n\n".join(out) + "\n"


if __name__ == "__main__" and "--check" in sys.argv:
    T = REPO / "3-TRANSFORMATIONS/Translations"
    S = Path(__file__).parent / "sub"
    git = __import__("os").environ["LOCALAPPDATA"] + "/GitHubDesktop/app-3.6.10/resources/app/git/cmd/git.exe"
    for f in ("hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain", "mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain"):
        theirs = lf(subprocess.run([git, "show", f"HEAD:3-TRANSFORMATIONS/Translations/{f}-subtitle.md"], capture_output=True, cwd=REPO).stdout).partition("\n---\n")[2]
        mine = body(S / (Path(f).name + "-src.md"), "1-SOURCES/Text/pi-1-subtitle.md")
        sq = lambda s: re.sub(r"\n{2,}", "\n\n", s.strip("\n"))
        print(Path(f).name, "same as theirs:", sq(mine) == sq(theirs), "| pieces:", len(pieces(mine)), len(pieces(theirs)), pieces(mine) == pieces(theirs))
