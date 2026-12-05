"""F1: run the rails builders with writing switched off (dry) or on (--write), compare with the chapter files on disk.

usage: python -I -X utf8 -B f1_run.py [--write] [--ch 1-01,2-01 | --from 1-01 --to 2-17] [--clusters N] [--find REGEX]
                                      [--lines N] [--ids]
Console only; --write runs the builders as they are (they write their own files)."""
import argparse
import collections
import concurrent.futures as cf
import contextlib
import difflib
import io
import pathlib
import re
import runpy
import sys
import traceback

RAILS = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
OUT = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")


def run_one(arg):
    num, write, dump, width = arg
    dumps = []
    cap = {}
    p = RAILS / f"build_rails_{num}_vi.py"
    real = pathlib.Path.write_text
    old = {x.name: x.read_text(encoding="utf-8") for x in OUT.glob(f"{num}-*.md")}

    def fake(self, data, *a, **k):
        if pathlib.Path(self).resolve().parent == OUT.resolve():
            cap[self.name] = data
        if write:
            return real(self, data, *a, **k)
        return len(data)

    pathlib.Path.write_text = fake
    sys.argv = [str(p)]
    buf = io.StringIO()
    err = ""
    try:
        with contextlib.redirect_stdout(buf):
            runpy.run_path(str(p), run_name="__main__")
    except SystemExit as e:
        if e.code:
            err = f"exit {e.code}\n" + buf.getvalue()[-3000:]
    except BaseException:  # noqa: BLE001
        err = traceback.format_exc()[-2500:]
    finally:
        pathlib.Path.write_text = real
    diffs = []
    for name, new in cap.items():
        a, b = old.get(name, "").split("\n"), new.split("\n")
        if len(a) != len(b):
            err += f"\nLINE COUNT {name} {len(a)} -> {len(b)}"
        pend, dp = [], []
        for k, (x, y) in enumerate(zip(a, b), 1):
            m = re.search(r" (\^\S+)$", y)
            if x != y:
                pend.append((k, x, y))
            if dump:
                dp += [y[max(0, mm.start() - width):mm.end() + width] for mm in re.finditer(dump, y)]
            if m:
                for (kk, xx, yy) in pend:
                    diffs.append((num, kk, m.group(1), xx, yy))
                pend = []
                dumps += [(num, m.group(1), z) for z in dp]
                dp = []
        for (kk, xx, yy) in pend:
            diffs.append((num, kk, "?", xx, yy))
    if not cap and not err:
        err = "no chapter written"
    return num, err, diffs, dumps


TOK = re.compile(r"\s+|[^\s]+")


def frags(x, y):
    a, b = TOK.findall(x), TOK.findall(y)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            yield "".join(a[i1:i2]).strip(), "".join(b[j1:j2]).strip(), \
                "".join(a[max(0, i1 - 40):i1]), "".join(a[i2:i2 + 16])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--ch")
    ap.add_argument("--from", dest="fr", default="1-01")
    ap.add_argument("--to", default="5-20")
    ap.add_argument("--clusters", type=int, default=40)
    ap.add_argument("--find")
    ap.add_argument("--dump")
    ap.add_argument("--lines", type=int, default=0)
    ap.add_argument("--frag", type=int, default=0)
    ap.add_argument("--width", type=int, default=60)
    ap.add_argument("--ids", action="store_true")
    ap.add_argument("--workers", type=int, default=2, choices=(1, 2))     # coordinator: never more than 2 (RAM)
    o = ap.parse_args()
    nums = sorted(p.name[len("build_rails_"):-len("_vi.py")] for p in RAILS.glob("build_rails_*-*_vi.py"))
    nums = o.ch.split(",") if o.ch else [n for n in nums if o.fr <= n <= o.to]
    with cf.ProcessPoolExecutor(min(o.workers, len(nums)), max_tasks_per_child=1) as ex:   # memory freed per chapter
        res = list(ex.map(run_one, [(n, o.write, o.dump, o.width) for n in nums]))
    if o.dump:
        dd = [z for r in res for z in r[3]]
        for z in dd[:o.lines or 40]:
            print(*z, sep=' | ')
        print(len(dd), 'matches')
        for r in res:
            if r[1]:
                print('ERR', r[0], r[1])
        return
    res = [r[:3] for r in res]
    tot = 0
    for num, err, d in res:
        if err:
            print("ERR", num, err)
        tot += len(d)
    print("changed:", tot, "lines;", " ".join(f"{n} {len(d)}" for n, e, d in res if d))
    cl = collections.defaultdict(list)
    for num, err, d in res:
        for (n, k, bid, x, y) in d:
            for a, b, ca, cb in frags(x, y):
                cl[(a, b)].append((n, bid, ca, cb))
    if o.ids:
        for num, err, d in res:
            if d:
                print(num, " ".join(sorted({x[2] for x in d}, key=lambda s: s)))
    for (a, b), v in sorted(cl.items(), key=lambda t: -len(t[1]))[:o.clusters]:
        print(f"{len(v)}x [{v[0][0]} {v[0][1]}] …{v[0][2][-40:]}«{a}» -> «{b}»{v[0][3][:30]}")
    if len(cl) > o.clusters:
        print("clusters in all:", len(cl))
    if o.frag:
        seen = set()
        for (a, b), v in cl.items():
            for (n, bid, ca, cb) in v:
                key = f"{ca[-o.width:]}«{a}» -> «{b}»{cb[:o.width]}"
                if key in seen or (o.find and not re.search(o.find, bid + "$ " + key)):
                    continue
                seen.add(key)
                if len(seen) <= o.frag:
                    print(n, bid, "|", key)
        print(len(seen), "distinct")
    if o.lines:
        c = 0
        for num, err, d in res:
            for (n, k, bid, x, y) in d:
                if o.find and not (re.search(o.find, y) or re.search(o.find, x) or re.search(o.find, bid)):
                    continue
                print(n, k, bid, "\n  OLD", x, "\n  NEW", y)
                c += 1
                if c >= o.lines:
                    return


if __name__ == "__main__":
    main()
