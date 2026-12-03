"""Never sends. What would the pi-1 subtitle patches do to the table of contents and the segment types?"""
import sys, time
from pathlib import Path
sys.path.insert(0, "4-SYSTEM/Skills/library-upload/scripts"); sys.path.insert(0, "0-INBOX/temp/pipeline/pi-2-subtitle-markers")
import line_patch as LP
from webuddhist import envs, payloads, spans as SP
from webuddhist.api import Client, ApiError
T = "3-TRANSFORMATIONS/Translations/"
NOTES = {"hi": T + "hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain-subtitle.md", "mr": T + "mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain-subtitle.md", "en": T + "en-Contemporary-English-Abhidhamma/en-dhammasangani-ai-subtitle.md"}
ED = {"testing": {"hi": "lkIzYLkgWHPkGJ3J7xHul", "mr": "QOvaGYVK6IVuqppsOBcy1", "en": "Cjo4XWTtojEIDTBoUV2NU"}, "prod": {"hi": "jMfBXf76IMTMETbHKQHb7", "mr": "Gk0RU5pnYtpzvW40neXVK", "en": "jmEnobZUU91yucW0YSoW1"}}
class C(Client):
    def get(self, path, timeout=60):
        for i in range(7):
            try: return super().get(path, timeout)
            except ApiError as e:
                if e.status in (500, 502, 503, 504) and i < 6: time.sleep(3 * (i + 1)); continue
                raise
def flat(secs, d=0):
    for s in secs or []:
        yield (list(s["title"].values())[0], s["span"]["start"], s["span"]["end"]); yield from flat(s.get("subsections"), d + 1)
for env in ("testing", "prod"):
    c = C(envs.get(env))
    for lang, note in NOTES.items():
        e = ED[env][lang]; p = payloads.build(Path(note).resolve(), "translation")
        new, sn = p["edition"]["content"], p["edition"]["segmentation"]["segments"]
        old, so = LP.content_of(c, e), LP.pages(c, f"/v2/editions/{e}/segmentation/segments")
        Lo, Ln = LP.lines_of(so), LP.lines_of(sn)
        ops = sorted(({"type": "replace", "start": a, "end": b, "text": new[x:y]} for (a, b), (x, y) in zip(Lo, Ln) if old[a:b] != new[x:y]), key=lambda o: -o["start"])
        toc = c.get(f"/v2/editions/{e}/table-of-contents"); have = list(flat(toc[0]["sections"]))
        want = list(flat(p["toc"])); assert len(want) == len(have), (len(want), len(have))
        def run(ops):
            sp, ls, tx = [(a, b) for _, a, b in have], list(Lo), old
            for o in ops:
                sp, ls, tx = SP.apply_op_to_spans(sp, o), SP.apply_op_to_spans(ls, o), SP.apply_op_to_text(tx, o)
            return [(h[0], s, (w[1], w[2])) for h, s, w in zip(have, sp, want) if s != (w[1], w[2])], ls == Ln, tx == new
        starts = {a for _, a, _ in have}
        def inner(o):                                   # keep the line's unchanged first characters out of the edit
            if o["start"] not in starts: return o
            a, b, n = old[o["start"]:o["end"]], o["text"], 0
            while n < min(len(a), len(b)) - 1 and a[n] == b[n]: n += 1
            return {**o, "start": o["start"] + n, "text": b[n:]} if n else o
        ops2 = [inner(o) for o in ops]
        bad, l1, t1 = run(ops); bad2, l2, t2 = run(ops2)
        types = [(x.get("type"), y.get("type")) for x, y in zip(so, sn) if x.get("type") != y.get("type")]
        print(f"{env} {lang}: ops {len(ops)}; contents sections {len(have)} (titles same as the note: {[h[0] for h in have] == [w[0] for w in want]}); "
              f"matches the note now: {[(h[1], h[2]) for h in have] == [(w[1], w[2]) for w in want]}; whole-line edits: sections displaced {len(bad)} {bad[:1]}, lines exact {l1}, text exact {t1}; gentler edits: displaced {len(bad2)}, lines exact {l2}, text exact {t2}; segment types that differ: {len(types)} {types[:2]}", flush=True)
