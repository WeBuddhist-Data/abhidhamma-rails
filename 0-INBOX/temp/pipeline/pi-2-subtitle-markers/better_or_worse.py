"""For every pi-1 subtitle piece whose text changes: does it end like its Pāli piece (sentence / comma / …pe… / line end)?
Counts before and after, and lists the pieces that ended like the Pāli before and no longer do."""
import re, subprocess, os, sys
sys.path.insert(0, "0-INBOX/temp/pipeline/pi-2-subtitle-markers")
import make_subtitle_copy as MS
G = os.environ["LOCALAPPDATA"] + "/GitHubDesktop/app-3.6.10/resources/app/git/cmd/git.exe"
T = "3-TRANSFORMATIONS/Translations/"
F = {"hi": T + "hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain-subtitle.md", "mr": T + "mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain-subtitle.md", "en": T + "en-Contemporary-English-Abhidhamma/en-dhammasangani-ai-subtitle.md"}
P = dict(MS.pieces(MS.lf(open("1-SOURCES/Text/pi-1-subtitle.md", "rb").read()).partition("\n---\n")[2]))
def end(q):
    s = re.sub(r"\[\^[^\]]+\]", "", MS.ID.sub("", q)).rstrip().rstrip("”’\"')")
    if re.search(r"(…pe…|…पे०…|\.\.\.(pe|etc)?\.*|…(pe|etc)?\.?…?)[.।]?$", s): return "pe"
    return {"।": "stop", ".": "stop", "?": "q", ",": "comma", ";": "comma", "–": "dash", ":": "dash"}.get(s[-1:], "word")
for l, f in F.items():
    a = dict(MS.pieces(MS.lf(subprocess.run([G, "show", "HEAD:" + f], capture_output=True).stdout).partition("\n---\n")[2])); b = dict(MS.pieces(MS.lf(open(f, "rb").read()).partition("\n---\n")[2]))
    ids = list(P); ch = [i for i in ids if a[i] != b[i]]
    m0 = sum(end(a[i]) == end(P[i]) for i in ch); m1 = sum(end(b[i]) == end(P[i]) for i in ch)
    worse = [i for i in ch if end(a[i]) == end(P[i]) and end(b[i]) != end(P[i])]
    print(f"{l}: changed pieces {len(ch)}; end like the Pāli piece: before {m0}, after {m1}; matched before but not after: {len(worse)}")
    tail = lambda q: re.sub(r"\s+", " ", re.sub(r"\[\^[^\]]+\]", "", MS.ID.sub("", q)))[-58:]
    for i in worse: print(f"   {i}\n      Pāli   …{tail(P[i])}\n      before …{tail(a[i])}\n      after  …{tail(b[i])}")
