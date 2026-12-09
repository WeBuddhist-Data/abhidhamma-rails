"""pi-7 base counts (copied from ../../pi-7-plain/plain-fix/counts.py) (notes.md): per chapter blocks, «…», brackets, for the plain chapters (hi, mr) and the Pāli
(pali-before.md); and for the tracks in use (HEAD): blocks, ↩️, brackets, footnotes. usage: counts.py <track-hi> <track-mr>"""
import sys, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import common
from common import load, chunks, IDRE, BR
P = common._source_blocks()
pe = re.compile(r"…[pP]e…")
src = {lg: (common.BACKUP.parent / f"backup-{lg}-text" / f"pi-7-{common.LANGNAME if lg == common.LG else 'marathi'}-plain-rails_split_chapters") for lg in ("hi", "mr")}
import os
dev = os.environ.get("PI7_DEV")
data = {lg: load(pathlib.Path(dev) / lg if dev else src[lg]) for lg in ("hi", "mr")}
print("chapter\tblocks\tP_pe\tP_br\thi_ell\thi_br\tmr_ell\tmr_br")
T = [0] * 7
for k, (ch, bl, _) in enumerate(data["hi"]):
    ids = [i for i, _ in bl]
    pp = sum(len(pe.findall(P[i])) for i in ids if i in P); pb = sum(len(BR.findall(P[i])) for i in ids if i in P)
    he = sum(BR.sub("", c).count("…") for _, c in bl); hb = sum(len(BR.findall(c)) for _, c in bl)
    mbl = data["mr"][k][1]; assert [i for i, _ in mbl] == ids, ch
    me = sum(BR.sub("", c).count("…") for _, c in mbl); mb = sum(len(BR.findall(c)) for _, c in mbl)
    row = [len(ids), pp, pb, he, hb, me, mb]; T = [a + b for a, b in zip(T, row)]
    print(ch, *row, sep="\t")
print("TOTAL", *T, sep="\t")
print("Pāli blocks", len(P), "missing in hi:", len(set(P) - {i for _, bl, _ in data["hi"] for i, _ in bl}))
for a in sys.argv[1:]:
    t = pathlib.Path(a).read_text(encoding="utf-8"); body = t.split("\n---\n", 1)[1]
    print(a.split("/")[-1], "ids", len(re.findall(r"\^[0-9A-Za-z-]+[ \t]*$", body, re.M)), "↩️", body.count("↩️"),
          "brackets", len(BR.findall(re.sub(r"!\[\[[^\]]*\]\]", "", body))), "fn", len(re.findall(r"\[\^f\d+\](?!:)", body)),
          "dN", len(re.findall(r"\[\^d\d+\](?!:)", body)), "…", body.count("…"), "…पे०…", body.count("…पे०…"))
pb = pathlib.Path(common.PALI_SRC).read_text(encoding="utf-8")
print("pali-before ↩️", pb.count("↩️"), "[^dN] refs", len(re.findall(r"\[\^d\d+\](?!:)", pb)), "[^fN]", len(re.findall(r"\[\^f\d+\](?!:)", pb)), "…pe…", len(pe.findall(pb)))
