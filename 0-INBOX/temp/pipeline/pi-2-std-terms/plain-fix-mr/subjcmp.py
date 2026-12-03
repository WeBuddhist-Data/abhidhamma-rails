"""compare subjfix.LOG between the same and pi1 modes (block -> words changed)"""
import sys, pathlib, subprocess, json, collections
FIX = pathlib.Path(__file__).resolve().parent
res = {}
for mode in ("same", "pi1"):
    code = f"""
import sys, runpy, json
sys.argv = ['rerun_mr.py'] + (['--pi1'] if '{mode}' == 'pi1' else [])
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    runpy.run_path('rerun_mr.py', run_name='__main__')
import subjfix
print(json.dumps([[x[0], x[3]] for x in subjfix.LOG], ensure_ascii=False))
"""
    out = subprocess.run([sys.executable, "-X", "utf8", "-c", code], cwd=FIX, capture_output=True, text=True, encoding="utf-8").stdout.strip().split("\n")[-1]
    d = collections.defaultdict(list)
    for b, ch in json.loads(out):
        d[b].append(ch)
    res[mode] = d
for b in sorted(set(res["same"]) | set(res["pi1"])):
    a, c = res["same"].get(b, []), res["pi1"].get(b, [])
    na, nc = sum(len(x.split("; ")) for x in a), sum(len(x.split("; ")) for x in c)
    if na != nc:
        print(b, na, nc)
        print("   same:", "; ".join(a)[:300]); print("   pi1: ", "; ".join(c)[:300])
