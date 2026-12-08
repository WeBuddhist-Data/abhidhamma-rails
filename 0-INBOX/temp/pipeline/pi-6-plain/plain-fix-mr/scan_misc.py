"""Phase A scans on a draft (written for pi-5, used for pi-6, 2026-12-07): footnote markers in reading order and paired with their
definitions (after the last block of the last chapter), Pāli in round brackets in running text (outside the inline notes
«[…]»), धर्म / कर्म (कर्मान्त allowed), …पे०… count. usage: scan_misc.py DIR -> prints one line per check"""
import sys, re, pathlib, unicodedata
d = pathlib.Path(sys.argv[1])
files = sorted(d.glob("*.md"), key=lambda p: ((int(p.stem.split("-")[0]) if p.stem[0].isdigit() else 0), p.stem))
t = "".join(unicodedata.normalize("NFC", p.read_text(encoding="utf-8")) for p in files)
defs = re.findall(r"(?m)^\[\^f(\d+)\]: ", t)
body = re.sub(r"(?m)^\[\^f\d+\]: .*$", "", t)
marks = [int(x) for x in re.findall(r"\[\^f(\d+)\](?!:)", body)]
print("footnotes: markers", len(marks), "definitions", len(defs), "| markers in order 1..N:", marks == list(range(1, len(marks) + 1)),
      "| definitions in order:", [int(x) for x in defs] == list(range(1, len(defs) + 1)),
      "| definitions only in the last file:", all("[^f" not in re.sub(r"\[\^f\d+\](?!:)", "", p.read_text(encoding="utf-8")) for p in files[:-1]))
heads = [l for l in t.splitlines() if l.startswith("#") and "[^f" in l]
print("markers in headings:", len(heads))
nob = re.sub(r"\[[^\]]*\]", " ", body)
pb = re.findall(r"\([^)]*[a-zāīūṃñṅṇṭḍḷ]{3,}[^)]*\)", nob)
print("Pāli / Latin in round brackets outside the notes:", len(pb), pb[:5])
print("धर्म:", len(re.findall(r"धर्म", nob)), "| कर्म (not कर्मान्त):", len(re.findall(r"कर्म(?!ान्त)", nob)), "| कर्मान्त:", len(re.findall("कर्मान्त", nob)),
      "| in the notes too:", len(re.findall(r"धर्म|कर्म(?!ान्त)", t)))
print("…पे०…:", t.count("…पे०…"))
