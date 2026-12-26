"""Delete and post again the table of contents of the pi-1 subtitle copies (user, 2026-12-03: "reupload toc just in case
(both in testing and prod)"). The old sections are saved first; after a gateway error on the POST the environment is read
again before anything is retried, so no second table is made. On prod the new toc_id goes into the note's frontmatter.
usage: reupload_toc.py testing | reupload_toc.py prod --confirm prod"""
import json, re, sys, time
from pathlib import Path
W = Path(__file__).resolve().parent
REPO = W.parents[3]
sys.path.insert(0, str(REPO / "4-SYSTEM/Skills/library-upload/scripts"))
from webuddhist import envs, payloads
from webuddhist.api import ApiError, Client
ENV = sys.argv[1]
if ENV not in ("testing", "prod") or (ENV == "prod" and sys.argv[2:4] != ["--confirm", "prod"]):
    sys.exit("usage: testing | prod --confirm prod")
T = "3-TRANSFORMATIONS/Translations/"
COPIES = [("hi", T + "hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain-subtitle.md", {"testing": "lkIzYLkgWHPkGJ3J7xHul", "prod": "jMfBXf76IMTMETbHKQHb7"}),
          ("mr", T + "mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain-subtitle.md", {"testing": "QOvaGYVK6IVuqppsOBcy1", "prod": "Gk0RU5pnYtpzvW40neXVK"}),
          ("en", T + "en-Contemporary-English-Abhidhamma/en-dhammasangani-ai-subtitle.md", {"testing": "Cjo4XWTtojEIDTBoUV2NU", "prod": "jmEnobZUU91yucW0YSoW1"})]
if "--pi2" in sys.argv:
    COPIES = [("hi", T + "hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain-subtitle.md", {"testing": "CuFjRu62MGos2O2uTpSjW", "prod": "yCDR8sKxGtWXJ1orPbiC2"}),
              ("mr", T + "mr-Contemporary-Marathi-Abhidhamma/pi-2-marathi-plain-subtitle.md", {"testing": "rmPemJXs3b22Ddn8LNyb6", "prod": "A1yVxC3c54ylyuXm5rvVc"})]
if "--only" in sys.argv:                                   # one language: --only hi
    COPIES = [x for x in COPIES if x[0] == sys.argv[sys.argv.index("--only") + 1]]
c = Client(envs.get(ENV))


def get(p):
    for i in range(7):
        try:
            return c.get(p)
        except ApiError as e:
            if e.status in (500, 502, 503, 504) and i < 6:
                time.sleep(3 * (i + 1)); continue
            raise


def flat(secs):
    for s in secs or []:
        yield list(s["title"].values())[0], s["span"]["start"], s["span"]["end"]
        yield from flat(s.get("subsections"))


for lang, note, ids in COPIES:
    eid, path = ids[ENV], REPO / note
    want = payloads.build(path, "translation")["toc"]
    url = f"/v2/editions/{eid}/table-of-contents"
    old = get(url)
    (W / "sub" / f"toc-{'pi2-' if '--pi2' in sys.argv else ''}{ENV}-{lang}-before.json").write_text(json.dumps(old, ensure_ascii=False), encoding="utf-8")
    for t in old:
        c.delete(f"/v2/table-of-contents/{t['id']}")
    try:
        c.post(url, {"sections": want})
    except ApiError as e:
        if e.status not in (500, 502, 503, 504):
            raise
        for _ in range(12):                                # it may still be landing
            time.sleep(10)
            if get(url):
                break
        else:
            sys.exit(f"{lang}: the POST failed ({e.status}) and no table of contents arrived; the old one is in sub/")
    new = get(url)
    ok = len(new) == 1 and list(flat(new[0]["sections"])) == list(flat(want))
    print(f"{ENV} {lang}: deleted {[t['id'] for t in old]}, posted {[t['id'] for t in new]}; {len(list(flat(want)))} sections, exactly the note's: {ok}", flush=True)
    if not ok:
        sys.exit("stopped")
    if ENV == "prod":
        b = path.read_bytes().decode("utf-8")
        n, k = re.subn(r"(?m)^toc_id: \S+", "toc_id: " + new[0]["id"], b, count=1)
        assert k == 1
        path.write_bytes(n.encode("utf-8"))
        print("   toc_id written in the note's frontmatter")
