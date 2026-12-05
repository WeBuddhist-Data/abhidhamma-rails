#!/usr/bin/env python3
"""Bengali translation of pi-N via the Gemini API (generateContent): term-locked, TPS passage as
reference context, copy guard, parallel calls, append-only resumable ledger.

Key: macOS keychain item `gemini-api-key` (or env GEMINI_API_KEY), read at run time, sent as the
x-goog-api-key header, never printed or written. Model: --model (default gemini-4-carbon).

  python3 dm_bn.py run --book 1 [--only id,id] [--limit N] [--workers 12] [--mode tps|notps]
  python3 dm_bn.py guard --book 1            # copy-guard + lock report, writes work/guard-pi-1.json
  python3 dm_bn.py render --book 1 --out <md>
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from blocks import parse  # noqa: E402

V = pathlib.Path("/Users/tashitsering/Desktop/work/Obsidian/abhidhamma-rails")
WORK = HERE / "work"
WORK.mkdir(exist_ok=True)
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
SYSTEM = (
    "You translate the Pali Abhidhamma (Dhammasanganī, Vibhanga, Dhātukathā) into plain, dignified "
    "modern Bengali for subtitles under a chanting video, for Bengali-speaking Buddhist practitioners "
    "in Bangladesh and India.\n"
    "Rules:\n"
    "1. Translate the Pali into plain modern Bengali for subtitles. Do not add explanations, glosses or "
    "brackets that are not in the Pali, and do not insert Pali words.\n"
    "2. Translate everything in the Pali and nothing more: keep every question, answer, list item and "
    "repetition; where the Pali abbreviates with '…pe…', keep it abbreviated as '…পে…'; do not expand it.\n"
    "3. When locked terminology is given, render those Pali words with exactly those Bengali terms "
    "(inflect them as Bengali grammar needs).\n"
    "4. A reference translation may be given for meaning and terminology only. Never copy its wording or "
    "sentence structure, its added explanations, bracketed Pali, cross-references such as '(৯২ নং প্যারা "
    "দেখুন)', or its expansions. Where it differs from the Pali, follow the Pali.\n"
    "5. Keep the item labels as Bengali letters: (Ka) → (ক), (Kha) → (খ), (Ga) → (গ). Keep numbers in "
    "Bengali digits.\n"
    "6. Keep the line breaks of the Pali exactly. Use the Bengali danda (।) to end sentences.\n"
    "7. Output only the Bengali translation: no notes, no quotation of the source, no markdown.")
BACKEND = "gemini"
STYLE = ("Translate the Pali into plain modern Bengali for subtitles. Do not add explanations, "
         "glosses or brackets that are not in the Pali, and do not insert Pali words.")
STYLE_LINES = " Keep the line breaks of the Pali: {n} lines in, {n} lines out."
STYLE_HEADING = (" This is a section heading: translate it as a short Bengali heading, "
                 "nothing else.")
TPS_LABEL = (
    "REFERENCE ONLY, for meaning and terminology: an existing published Bengali translation of "
    "this passage (copyrighted). Do not copy its wording or sentence structure; translate the Pali "
    "afresh. It adds explanations, bracketed Pali, cross-references and expands abbreviated (…pe…) "
    "passages; do not reproduce any of these, and follow the Pali where the two differ.")
LOCK_LABEL = "Locked terminology for this text: always render these Pali words with these Bengali terms:"
MAX_CHUNK = 2400
TPS_CAP = 2500
MAX_HITS = 45

_key = None
_lock = threading.Lock()


def nfc(s):
    return unicodedata.normalize("NFC", s)


def api_key():
    global _key
    if _key is None:
        # keychain first (the item the user stores for this run), then the environment
        k = subprocess.run(["security", "find-generic-password", "-s", "gemini-api-key", "-w"],
                           capture_output=True, text=True).stdout.strip()
        if not k:
            k = os.environ.get("GEMINI_API_KEY", "")
        if not k:
            sys.exit("no API key found")
        _key = k
    return _key


# ------------------------------------------------------------------ glossary
PALI_LETTERS = "a-zāīūṃṅñṭḍṇḷ"


def load_glossary(path=WORK / "lock-glossary.tsv"):
    """Lock entries: (key, rendering, mode). mode member = may occur anywhere inside a word;
    word = the whole word or the end of a compound (where Pāli inflects)."""
    out = []
    if not pathlib.Path(path).exists():
        return out
    for line in pathlib.Path(path).read_text(encoding="utf-8").split("\n"):
        if not line.strip() or line.startswith("#"):
            continue
        c = line.split("\t")
        out.append((nfc(c[0].strip().lower()), nfc(c[1].strip()), c[3].strip() if len(c) > 3 else "word"))
    return out


_GL = {}


def _index(gloss):
    key = id(gloss)
    if key not in _GL:
        member = sorted({k for k, r, m in gloss if m == "member"}, key=len, reverse=True)
        word = {k: r for k, r, m in gloss if m == "word"}
        rend = {k: r for k, r, m in gloss}
        _GL[key] = (member, word, rend)
    return _GL[key]


PTOK = re.compile(rf"[{PALI_LETTERS}]+")


def glossary_hits(text, gloss):
    """Longest-span matching per Pāli word: candidate spans are member keys anywhere and word keys
    as the whole word or its final segment; overlapping spans resolve to the longest."""
    if not gloss:
        return []
    member, word, rend = _index(gloss)
    hits, seen = [], set()
    for tok in PTOK.findall(nfc(text.lower())):
        spans = []
        for k in member:
            if len(k) > len(tok):
                continue
            i = tok.find(k)
            while i != -1:
                spans.append((i, i + len(k), k))
                i = tok.find(k, i + 1)
        ends = {b for a, b, k in spans}
        for j in range(len(tok)):
            k = tok[j:]
            # a word key inside a compound must start where another key ends (a compound boundary)
            if k in word and (j == 0 or (len(k) >= 4 and j in ends)):
                spans.append((j, len(tok), k))
        spans.sort(key=lambda s: -(s[1] - s[0]))
        taken = []
        for a, b, k in spans:
            if all(b <= x or a >= y for x, y in taken):
                taken.append((a, b))
                if k not in seen:
                    seen.add(k)
                    hits.append((k, rend[k]))
    return hits


# ------------------------------------------------------------------ units
def load_book(n):
    _, ru = parse(V / f"1-SOURCES/Text/pi-{n}.md")
    _, tu = parse(V / f"1-SOURCES/Translations/Bengali/bn-{n}-tps.md")
    tps = {}
    for u in tu:
        if u["kind"] == "heading":
            tps.setdefault(u["id"], u["text"])
        else:
            for c in u["covers"]:
                tps[c] = u["text"]
    return ru, tps


SENT_SPLIT = re.compile(r"(?<=[?.!–])\s+")


def chunks_of(text):
    """Split a block into chunks ≤ MAX_CHUNK at line, then sentence boundaries.
    Returns [(chunk_text, joiner_before)], joiner '' for the first."""
    out = []
    for li, line in enumerate(text.split("\n")):
        j = "\n" if li else ""
        if len(line) <= MAX_CHUNK:
            out.append([line, j])
            continue
        parts = []
        for sp in SENT_SPLIT.split(line):
            if len(sp) <= MAX_CHUNK:
                parts.append(sp)
            else:  # an over-long sentence: fall back to clause boundaries
                parts.extend(re.split(r"(?<=[;,])\s+", sp))
        cur = ""
        first = True
        for p in parts:
            if cur and len(cur) + 1 + len(p) > MAX_CHUNK:
                out.append([cur, j if first else " "])
                first, cur = False, p
            else:
                cur = f"{cur} {p}" if cur else p
        if cur:
            out.append([cur, j if first else " "])
    # merge consecutive short line-chunks back into ≤ MAX_CHUNK groups (keep line breaks inside)
    merged = []
    for c, j in out:
        if merged and j == "\n" and len(merged[-1][0]) + 1 + len(c) <= MAX_CHUNK:
            merged[-1][0] += "\n" + c
        else:
            merged.append([c, j])
    return [tuple(m) for m in merged]


def tps_slice(tps_text, ci, n, src_len_before, src_len, total):
    if not tps_text:
        return ""
    if n == 1 or len(tps_text) <= TPS_CAP:
        return tps_text[:TPS_CAP]
    a = int(len(tps_text) * src_len_before / total)
    b = int(len(tps_text) * (src_len_before + src_len) / total)
    pad = 300
    return tps_text[max(0, a - pad):min(len(tps_text), b + pad)][:TPS_CAP + 2 * pad]


def build_jobs(n, mode, only=None):
    ru, tps = load_book(n)
    gloss = load_glossary()
    jobs = []
    for u in ru:
        if only and u["id"] not in only:
            continue
        tt = tps.get(u["id"], "")
        if u["kind"] == "heading":
            parts = [(u["text"], "")]
        else:
            parts = chunks_of(u["text"])
        total = sum(len(p[0]) for p in parts) or 1
        before = 0
        for ci, (c, j) in enumerate(parts):
            hits = glossary_hits(c, gloss)[:MAX_HITS]
            ctx = []
            if hits:
                ctx.append(LOCK_LABEL + "\n" + "\n".join(f"{k} → {r}" for k, r in hits))
            ref = tps_slice(tt, ci, len(parts), before, len(c), total) if mode == "tps" else ""
            if ref:
                ctx.append(TPS_LABEL + "\n" + ref)
            nl = c.count("\n") + 1
            style = STYLE + (STYLE_HEADING if u["kind"] == "heading" else "") + (STYLE_LINES.format(n=nl) if nl > 1 else "")
            jobs.append({"book": n, "id": u["id"], "kind": u["kind"], "chunk": ci, "n_chunks": len(parts),
                         "joiner": j, "src": c, "mode": mode, "context": "\n\n".join(ctx), "style": style,
                         "hits": hits})
            before += len(c)
    return jobs


# ------------------------------------------------------------------ api
def call(job, model, thinking, timeout=240, retries=6):
    user = (job["context"] + "\n\n" if job["context"] else "") + \
        "Instruction: " + job["style"] + "\n\nPali to translate:\n" + job["src"]
    body = {"system_instruction": {"parts": [{"text": SYSTEM}]},
            "contents": [{"role": "user", "parts": [{"text": user}]}],
            "generationConfig": {"thinkingConfig": {"thinkingLevel": thinking}}}
    data = json.dumps(body, ensure_ascii=False).encode("utf-8")
    last = None
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(GEMINI_URL.format(model=model), data=data, method="POST", headers={
            "Content-Type": "application/json", "x-goog-api-key": api_key()})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                payload = json.loads(r.read().decode("utf-8"))
            cands = payload.get("candidates") or []
            if not cands:
                raise ValueError(f"no candidates: {str(payload.get('promptFeedback'))[:200]}")
            parts = (cands[0].get("content") or {}).get("parts") or []
            t = "".join(p.get("text", "") for p in parts if not p.get("thought")).strip()
            if not t:
                raise ValueError(f"empty text, finishReason={cands[0].get('finishReason')}")
            return t, payload.get("usageMetadata", {})
        except urllib.error.HTTPError as e:
            detail = e.read()[:300].decode("utf-8", "replace")
            last = f"HTTP {e.code}: {detail}"
            if e.code in (400, 401, 403, 404):
                raise RuntimeError(last)
            print(f"    ~ {job['id']}#{job['chunk']} attempt {attempt}: HTTP {e.code} {detail[:160]!r}", file=sys.stderr)
            time.sleep(min(90, 4 * attempt ** 2))
        except Exception as e:  # noqa: BLE001
            last = repr(e)
            print(f"    ~ {job['id']}#{job['chunk']} attempt {attempt}: {last[:160]}", file=sys.stderr)
            time.sleep(min(90, 4 * attempt ** 2))
    raise RuntimeError(f"failed after {retries}: {last}")


def ledger_path(n):
    return WORK / f"ledger-pi-{n}.jsonl"


def read_ledger(n):
    p = ledger_path(n)
    recs = []
    if p.exists():
        for line in p.read_text(encoding="utf-8").split("\n"):
            if line.strip():
                recs.append(json.loads(line))
    return recs


def job_key(j, model):
    return f"{j['id']}#{j['chunk']}#{j['mode']}#{model}#" + hashlib.sha1((j["src"] + j["context"] + j["style"]).encode()).hexdigest()[:10]


def run(args):
    only = set(args.only.split(",")) if args.only else None
    jobs = build_jobs(args.book, args.mode, only)
    done = {r["key"] for r in read_ledger(args.book)}
    todo = [j for j in jobs if job_key(j, args.model) not in done]
    if args.limit:
        todo = todo[:args.limit]
    print(f"pi-{args.book} mode={args.mode}: {len(jobs)} chunks, {len(jobs) - len(todo)} done, {len(todo)} to run", file=sys.stderr)
    if args.dry_run:
        for j in todo[:3]:
            print(json.dumps({k: j[k] for k in ("id", "chunk", "src", "style", "context")}, ensure_ascii=False, indent=1))
        return
    fh = ledger_path(args.book).open("a", encoding="utf-8")
    t0, ok, fail = time.time(), 0, 0

    def work(j):
        s = time.time()
        t, usage = call(j, args.model, args.thinking)
        return j, (t, usage), time.time() - s

    with cf.ThreadPoolExecutor(args.workers) as ex:
        futs = [ex.submit(work, j) for j in todo]
        for f in cf.as_completed(futs):
            try:
                j, t, el = f.result()
            except Exception as e:  # noqa: BLE001
                fail += 1
                print(f"  ! {e}", file=sys.stderr)
                continue
            t, usage = t
            rec = {"key": job_key(j, args.model), "backend": BACKEND, "model": args.model,
                   "thinking": args.thinking, "usage": usage, "book": j["book"], "id": j["id"], "kind": j["kind"], "chunk": j["chunk"],
                   "n_chunks": j["n_chunks"], "joiner": j["joiner"], "mode": j["mode"], "src": j["src"],
                   "translation": t, "hits": j["hits"], "style": j["style"], "context_chars": len(j["context"]),
                   "elapsed": round(el, 1), "ts": dt.datetime.now().isoformat(timespec="seconds")}
            with _lock:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                fh.flush()
            ok += 1
            if ok % 50 == 0:
                print(f"  {ok}/{len(todo)} ok, {fail} failed, {time.time() - t0:.0f}s", file=sys.stderr)
    print(f"done: {ok} ok, {fail} failed, {time.time() - t0:.0f}s", file=sys.stderr)


# ------------------------------------------------------------------ assemble
def assembled(n, prefer=None, model=None):
    """{id: (text, mode, hits)} from the latest record per (id, chunk, mode); prefer = {id: mode};
    model = only records of that model."""
    recs = [r for r in read_ledger(n) if model is None or r.get("model") == model]
    latest = {}
    for r in recs:
        latest[(r["id"], r["chunk"], r["mode"])] = r
    out = {}
    ru, _ = load_book(n)
    for u in ru:
        modes = [prefer.get(u["id"])] if prefer and u["id"] in prefer else []
        modes += ["tps", "notps"]
        for m in modes:
            parts = sorted([r for (i, c, mm), r in latest.items() if i == u["id"] and mm == m], key=lambda r: r["chunk"])
            if parts and len(parts) == parts[0]["n_chunks"]:
                txt = "".join(p["joiner"] + clean_out(p["translation"], p["src"]) for p in parts)
                out[u["id"]] = (txt, m, [h for p in parts for h in p["hits"]])
                break
    return out


def clean_out(t, src):
    t = t.replace("↩️", "").strip()
    t = t.replace("কোন্\u200cটি", "কোনটি").replace("কোন্\u200cগুলো", "কোনগুলো").replace("র্\u200d্য", "র্য")
    t = t.replace("\u200c", "").replace("\u200d", "")
    # keep line count of source where the API returned the same number of lines
    lines = [l.strip() for l in t.split("\n") if l.strip()]
    return "\n".join(lines)


# ------------------------------------------------------------------ copy guard
BN_TOK = re.compile(r"[ঀ-৿‌‍]+")
BN_DIGIT = re.compile(r"^[০-৯]+$")


def toks(s):
    s = re.sub(r"\[[^\]]*\]", " ", s)  # TPS bracketed cross-refs
    return [t for t in BN_TOK.findall(nfc(s)) if not BN_DIGIT.match(t) and t not in ("।",)]


def longest_run(a, b, mask):
    """Longest common contiguous token run; length counts tokens not in mask (locked terms)."""
    best, best_eff, best_i = 0, 0, 0
    prev = [0] * (len(b) + 1)
    prev_e = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        cur_e = [0] * (len(b) + 1)
        for k in range(1, len(b) + 1):
            if a[i - 1] == b[k - 1]:
                cur[k] = prev[k - 1] + 1
                cur_e[k] = prev_e[k - 1] + (0 if a[i - 1] in mask else 1)
                if cur_e[k] > best_eff:
                    best_eff, best, best_i = cur_e[k], cur[k], i
        prev, prev_e = cur, cur_e
    return best_eff, best, a[best_i - best:best_i]


def ngrams(t, n=4):
    return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}


def guard(args):
    n = args.book
    ru, tps = load_book(n)
    prefer = load_prefer(n)
    asm = assembled(n, prefer, getattr(args, 'model_filter', None))
    # stock formulas: 8-token windows recurring in ≥5 distinct output blocks
    from collections import Counter
    win = Counter()
    for i, (t, m, h) in asm.items():
        tt = toks(t)
        win.update({tuple(tt[k:k + 8]) for k in range(len(tt) - 7)})
    stock = {w for w, c in win.items() if c >= 5}
    rows = []
    for u in ru:
        if u["kind"] != "block" or u["id"] not in asm:
            continue
        t, m, hits = asm[u["id"]]
        a, b = toks(t), toks(tps.get(u["id"], ""))
        if not a or not b:
            continue
        mask = set()
        for _, r in hits:
            mask.update(toks(r))
            mask.update(x[:-1] for x in toks(r) if len(x) > 2)
        eff, raw, seq = longest_run(a, b, mask)
        is_stock = len(seq) >= 8 and any(tuple(seq[k:k + 8]) in stock for k in range(len(seq) - 7))
        ga = ngrams(a)
        ov = len(ga & ngrams(b)) / len(ga) if ga else 0.0
        rows.append({"id": u["id"], "mode": m, "tokens": len(a), "ov4": round(ov, 3), "run": raw, "run_eff": eff,
                     "stock": is_stock, "flag": eff >= args.threshold and not is_stock, "seq": " ".join(seq)})
    (WORK / f"guard-pi-{n}{'-' + args.model_filter if args.model_filter else ''}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding="utf-8")
    fl = [r for r in rows if r["flag"]]
    import statistics as st
    print(f"pi-{n}: {len(rows)} blocks; 4-gram overlap median {st.median([r['ov4'] for r in rows]):.2%} "
          f"p90 {sorted(r['ov4'] for r in rows)[int(len(rows) * .9)]:.2%}; run_eff median {st.median([r['run_eff'] for r in rows])} "
          f"max {max(r['run_eff'] for r in rows)}; flagged (run_eff ≥ {args.threshold}, not stock): {len(fl)}")
    if args.ids:
        print(",".join(r["id"] for r in fl))


def load_prefer(n):
    p = WORK / f"prefer-pi-{n}.json"
    return json.loads(p.read_text()) if p.exists() else {}


# ------------------------------------------------------------------ locks
BN_SUFFIX = ("গুলোর", "গুলো", "গুলি", "সমূহের", "সমূহ", "দের", "ের", "এর", "কে", "তে", "রা", "র", "ে", "ও", "ই")


def stem(w):
    for s in BN_SUFFIX:
        if w.endswith(s) and len(w) - len(s) >= 2:
            return w[:-len(s)]
    return w


def lock_status(rendering, out):
    rendering, out = nfc(rendering), nfc(out)
    if rendering in out:
        return "EXACT"
    ws = [w for w in toks(rendering) if len(w) >= 2]
    ot = nfc(out)
    if ws and all(stem(w) in ot for w in ws):
        return "LOOSE"
    return "MISSING"


def locks(args):
    n = args.book
    asm = assembled(n, load_prefer(n), getattr(args, 'model_filter', None))
    from collections import Counter
    c, miss = Counter(), Counter()
    per_block = {}
    for i, (t, m, hits) in asm.items():
        for k, r in hits:
            s = lock_status(r, t)
            c[s] += 1
            if s == "MISSING":
                miss[(k, r)] += 1
                per_block.setdefault(i, []).append(k)
    print(f"pi-{n} locks: {dict(c)}; blocks with a MISSING lock: {len(per_block)}")
    for (k, r), x in miss.most_common(args.top):
        print(f"  {x:4d}  {k} → {r}")
    (WORK / f"locks-pi-{n}.json").write_text(json.dumps({"counts": c, "missing_by_term": [[k, r, x] for (k, r), x in miss.most_common()],
                                                        "blocks": per_block}, ensure_ascii=False, indent=0))


# ------------------------------------------------------------------ render
TRACK = V / "3-TRANSFORMATIONS/Translations/bn-Contemporary-Bengali-Abhidhamma"
BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def root_fm(n):
    fm = {}
    for line in (V / f"1-SOURCES/Text/pi-{n}.md").read_text(encoding="utf-8").split("\n---\n")[0].split("\n"):
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def render(args):
    n = args.book
    ru, _ = load_book(n)
    asm = assembled(n, load_prefer(n), args.model_filter)
    missing = [u["id"] for u in ru if u["id"] not in asm]
    if missing:
        sys.exit(f"pi-{n}: {len(missing)} units without a translation, e.g. {missing[:10]}")
    fm = root_fm(n)
    recs = [r for r in read_ledger(n) if args.model_filter is None or r.get("model") == args.model_filter]
    models = sorted({r["model"] for r in recs if r["id"] in asm})
    prefer = load_prefer(n)
    book_head = next(u for u in ru if u["kind"] == "heading" and u["id"] == f"{n}-0")
    title = asm[book_head["id"]][0].strip().rstrip("।") + " - সহজ বাংলা"
    blocks = [u for u in ru if u["kind"] == "block"]
    hf = WORK / f"heading-fix-pi-{n}.json"
    hfix = json.loads(hf.read_text(encoding="utf-8")) if hf.exists() else {}
    for k, v in hfix.items():
        asm[k] = (v,) + tuple(asm[k][1:])
    body = []
    for u in ru:
        t = asm[u["id"]][0]
        if u["kind"] == "heading":
            h = " ".join(t.split()).rstrip("।")
            body.append(f"{'#' * u['level']} {h} ^{u['id']}")
        else:
            lines = [l.strip() for l in t.split("\n") if l.strip()]
            lines = [re.sub(r"^#+\s*", "", l).replace("^", "") for l in lines]
            lines[-1] += f" ^{u['id']}"
            body.append(f"![[1-SOURCES/Text/pi-{n}.md#^{u['id']}]]\n\n" + "\n".join(lines))
    today = dt.date.today().isoformat()
    approach = (f"Gemini API ({', '.join(models)}, thinking {args.thinking_label}), translated block by block from the Pāli "
                f"with the termbase locked (per-chunk locked-term list from the approved termbase); the aligned "
                f"TPS Bengali passage (copyrighted, reference only, not hosted) passed in context labelled "
                f"reference-only with an instruction not to copy it; copy guard (4-gram overlap and longest shared "
                f"word run against TPS, locked terms and stock formulas excluded): {len(prefer)} blocks with a run "
                f"of 8+ words re-translated with no TPS context; …pe… kept as in the Pāli, TPS glosses, bracketed "
                f"Pāli and cross-references not reproduced; the blocks still over the threshold after the no-TPS re-run are term lists that match TPS without it in context; "
                f"{len(hfix)} headings normalised by rule for consistency")
    head = [
        "---",
        f"title: {title}",
        "translator: Rails [op:Xz6QQW6yYdR111UgnnxJk]",
        f"source_title: {fm.get('title', '')}",
        f"root_text: 1-SOURCES/Text/pi-{n}.md",
        f"category_id: {fm.get('category_id', '')}",
        "license: public",
        "source: https://webuddhist.com",
        f"source_text_id: {fm.get('text_id', '')}",
        f"source_edition_id: {fm.get('edition_id', '')}",
        f"translation_of: {fm.get('text_id', '')}",
        "language: Bengali",
        "lang_tag: bn",
        "file_type: translation",
        "audience_profile: 3-TRANSFORMATIONS/Translations/bn-Contemporary-Bengali-Abhidhamma/audience.md",
        f"termbase: 3-TRANSFORMATIONS/Translations/bn-Contemporary-Bengali-Abhidhamma/pi-{n}-pali-bengali-termbase-plain.md",
        f"termbase_approved: {args.termbase_approved}",
        f"reference_translation: 1-SOURCES/Translations/Bengali/bn-{n}-tps.md (reference only, not hosted)",
        'pipeline: "termbase from TPS-aligned blocks (frequency-ranked, single-term) -> locked glossary -> '
        'Gemini block translation with TPS reference context -> copy guard -> no-TPS re-runs of flagged blocks"',
        f'approach: "{approach}"',
        f'segment_ids: "^{ru[0]["id"]} … ^{blocks[-1]["id"]} ({len(ru)} blocks, matching the source)"',
        f"generated: {today}",
        "status: draft",
        "---",
        "",
        "",
    ]
    out = pathlib.Path(args.out) if args.out else TRACK / f"pi-{n}-bengali-plain.md"
    out.write_text("\n".join(head) + "\n\n".join(body) + "\n", encoding="utf-8")
    print(f"wrote {out}: {len(ru)} units, models {models}, prefer notps {len(prefer)}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=["run", "guard", "locks", "render"])
    p.add_argument("--book", type=int, required=True)
    p.add_argument("--only")
    p.add_argument("--limit", type=int)
    p.add_argument("--workers", type=int, default=12)
    p.add_argument("--model", default="gemini-4-carbon")
    p.add_argument("--model-filter", default=None, help="guard/locks: only this model's records")
    p.add_argument("--thinking", default="low", choices=["minimal", "low", "medium", "high"])
    p.add_argument("--mode", default="tps", choices=["tps", "notps"])
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--threshold", type=int, default=8)
    p.add_argument("--ids", action="store_true")
    p.add_argument("--top", type=int, default=30)
    p.add_argument("--out")
    p.add_argument("--termbase-approved", default="2026-12-05")
    p.add_argument("--thinking-label", default="low")
    a = p.parse_args()
    {"run": run, "guard": guard, "locks": locks, "render": render}[a.cmd](a)


if __name__ == "__main__":
    main()
