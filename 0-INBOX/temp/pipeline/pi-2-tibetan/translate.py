"""Translate 1-SOURCES/Text/pi-2-subtitle.md into Tibetan with the Gemini API.

Run from anywhere:
    python translate.py --limit 40     trial: first 40 segments only
    python translate.py                everything (resumes from the cache)

The API key is read from GEMINI_API_KEY, or asked for with hidden input.
It is sent only in the request header to Google and is never written to disk.
"""

import argparse
import datetime
import getpass
import glob
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
VAULT = HERE.parents[3]
SOURCE = VAULT / "1-SOURCES/Text/pi-2-subtitle.md"
TRACK = "bo-Contemporary-Tibetan-Abhidhamma"
OUTPUT = VAULT / f"3-TRANSFORMATIONS/Translations/{TRACK}/pi-2-tibetan-plain-subtitle.md"
CACHE = HERE / "cache.jsonl"

ID_RE = re.compile(r"[ \t]*\^([\w-]+)[ \t]*$")
HEADING_RE = re.compile(r"^(#+)\s+")
TIBETAN_RE = re.compile(r"[ༀ-࿿]")
FOOTREF_RE = re.compile(r"\[\^[\w-]+\](?!:)")


def parse(text):
    """Return a list of items: ('seg', id, heading_marks, text) or ('raw', line)."""
    lines = text.replace("\r\n", "\n").split("\n")
    if lines[0] == "---":
        lines = lines[lines.index("---", 1) + 1:]
    items, buf = [], []
    for line in lines:
        if not line.strip():
            continue
        if line.startswith("[^"):
            items.append(("raw", line))
            continue
        buf.append(line.rstrip())
        match = ID_RE.search(line)
        if not match:
            continue
        buf[-1] = ID_RE.sub("", buf[-1])
        body = "\n".join(buf).strip()
        heading = HEADING_RE.match(body)
        marks = heading.group(1) if heading else ""
        if heading:
            body = body[heading.end():]
        items.append(("seg", match.group(1), marks, body))
        buf = []
    if buf:
        sys.exit(f"Text without a block ID at the end of the source: {buf[:3]}")
    return items


def reference_excerpt(limit=12000):
    files = glob.glob(str(VAULT / "3-TRANSFORMATIONS/Translations/bo-*.md"))
    if not files:
        return ""
    return Path(files[0]).read_text(encoding="utf-8")[:limit]


def build_prompt(batch, reference):
    payload = [{"id": s[1], "pali": s[3]} for s in batch]
    prompt = (
        "You are translating the Pali Vibhanga (Abhidhamma Pitaka, Book 2) into Tibetan "
        "(Unicode Tibetan script), in clear, plain, modern literary Tibetan.\n"
        "Rules:\n"
        "- Return one item for every input id, in the same order.\n"
        "- The segments are consecutive subtitle pieces; a sentence often continues into "
        "the next one. Translate only the words of each piece in that piece. Never move "
        "content between pieces.\n"
        "- Keep the same number of line breaks inside each piece.\n"
        "- Translate repetitions and lists in full. Where the Pali has ...pe..., write "
        "an ellipsis there and do not expand it.\n"
        "- Keep footnote markers such as [^d1] exactly as they are.\n"
        "- Use the same Tibetan term for the same Pali term every time.\n"
        "- Add no explanations, notes, ids or Pali.\n"
    )
    if reference:
        prompt += (
            "\nTERMINOLOGY AND STYLE REFERENCE (existing Tibetan Abhidhamma text; "
            "follow its technical terms; do not translate or repeat it):\n"
            f"<reference>\n{reference}\n</reference>\n"
        )
    return prompt + "\nSEGMENTS:\n" + json.dumps(payload, ensure_ascii=False)


def call_gemini(prompt, key, model):
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.2,
            "responseMimeType": "application/json",
            "responseSchema": {
                "type": "ARRAY",
                "items": {
                    "type": "OBJECT",
                    "properties": {"id": {"type": "STRING"}, "bo": {"type": "STRING"}},
                    "required": ["id", "bo"],
                },
            },
        },
    }
    request = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
    )
    for attempt in range(6):
        try:
            with urllib.request.urlopen(request, timeout=300) as response:
                data = json.load(response)
            parts = data["candidates"][0]["content"]["parts"]
            return json.loads("".join(p.get("text", "") for p in parts))
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", "replace")[:600]
            if error.code not in (429, 500, 502, 503, 504):
                sys.exit(f"Gemini refused the request (HTTP {error.code}):\n{detail}")
            problem = f"HTTP {error.code}"
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            problem = f"network error: {error}"
        except (KeyError, IndexError, ValueError):
            return []  # empty or cut-off answer: the caller splits the batch
        wait = 15 * 2 ** attempt
        print(f"  {problem}; retrying in {wait}s", flush=True)
        time.sleep(wait)
    sys.exit("Gemini kept failing. Run the script again later; it will resume.")


def problem_with(segment, bo):
    if not bo:
        return "missing"
    pali = segment[3]
    if not TIBETAN_RE.search(bo) and re.search(r"[^\W\d_]", pali):
        return "no Tibetan text"
    if sorted(FOOTREF_RE.findall(pali)) != sorted(FOOTREF_RE.findall(bo)):
        return "footnote markers differ"
    if pali.count("\n") != bo.count("\n"):
        return "line count differs"
    return None


def translate(batch, key, model, reference, done, flagged):
    for _ in range(2):
        answer = call_gemini(build_prompt(batch, reference), key, model)
        got = {
            a.get("id"): re.sub(r"[ \t]*\^[\w-]+[ \t]*$", "", a.get("bo", "").strip())
            for a in answer if isinstance(a, dict)
        }
        left = []
        with CACHE.open("a", encoding="utf-8") as cache:
            for segment in batch:
                bo = got.get(segment[1], "")
                if problem_with(segment, bo):
                    left.append(segment)
                    continue
                done[segment[1]] = bo
                cache.write(json.dumps({"id": segment[1], "pali": segment[3], "bo": bo},
                                       ensure_ascii=False) + "\n")
        if not left:
            return
        batch = left
    if len(batch) > 1:
        middle = len(batch) // 2
        translate(batch[:middle], key, model, reference, done, flagged)
        translate(batch[middle:], key, model, reference, done, flagged)
    else:
        flagged.append((batch[0][1], problem_with(batch[0], got.get(batch[0][1], ""))))


def batches(segments, max_chars, max_items=60):
    batch, size = [], 0
    for segment in segments:
        if batch and (size + len(segment[3]) > max_chars or len(batch) >= max_items):
            yield batch
            batch, size = [], 0
        batch.append(segment)
        size += len(segment[3])
    if batch:
        yield batch


def render(items, done, model):
    total = sum(1 for i in items if i[0] == "seg")
    have = sum(1 for i in items if i[0] == "seg" and i[1] in done)
    out = [
        "---",
        "title: Vibhaṅga - Plain Tibetan (subtitles)",
        "file_type: translation",
        "root_text: 1-SOURCES/Text/pi-2-subtitle.md",
        "lang_tag: bo",
        "language: tibetan",
        f"translated_by: {model} (Gemini API), 0-INBOX/temp/pipeline/pi-2-tibetan/translate.py",
        f"segment_id_coverage: {have} of {total}",
        f"last_updated: {datetime.date.today().isoformat()}",
        "status: draft",
        "---",
        "",
    ]
    for item in items:
        if item[0] == "raw":
            out += [item[1], ""]
            continue
        _, block_id, marks, _pali = item
        if block_id not in done:
            continue
        if marks:
            out += [f"{marks} {done[block_id]} ^{block_id}", ""]
        else:
            out += [f"![[1-SOURCES/Text/pi-2-subtitle.md#^{block_id}]]", "",
                    f"{done[block_id]} ^{block_id}", ""]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(out), encoding="utf-8", newline="\n")
    return have, total


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = argparse.ArgumentParser()
    args.add_argument("--model", default="gemini-3.6-flash")
    args.add_argument("--limit", type=int, help="translate only the first N segments")
    args.add_argument("--max-chars", type=int, default=5000)
    args.add_argument("--dry-run", action="store_true", help="count only, no API calls")
    opts = args.parse_args()

    items = parse(SOURCE.read_text(encoding="utf-8-sig"))
    segments = [i for i in items if i[0] == "seg"]
    ids = [s[1] for s in segments]
    if len(ids) != len(set(ids)):
        sys.exit("Duplicate block IDs in the source.")

    done = {}
    if CACHE.exists():
        source_text = {s[1]: s[3] for s in segments}
        for line in CACHE.read_text(encoding="utf-8").splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if source_text.get(row["id"]) == row["pali"]:
                done[row["id"]] = row["bo"]

    wanted = segments[:opts.limit] if opts.limit else segments
    todo = [s for s in wanted if s[1] not in done]
    plan = list(batches(todo, opts.max_chars))
    print(f"{len(segments)} segments, {len(done)} already done, "
          f"{len(todo)} to translate in {len(plan)} requests")
    if opts.dry_run:
        return

    flagged = []
    if plan:
        key = os.environ.get("GEMINI_API_KEY") or getpass.getpass(
            "Paste your Gemini API key (hidden; right-click to paste), then Enter: ")
        key = key.strip()
        if not key:
            sys.exit("No key given.")
        reference = reference_excerpt()
        for number, batch in enumerate(plan, 1):
            print(f"request {number}/{len(plan)}: ^{batch[0][1]} to ^{batch[-1][1]}", flush=True)
            translate(batch, key, opts.model, reference, done, flagged)
            if number % 10 == 0:
                render(items, done, opts.model)

    have, total = render(items, done, opts.model)
    print(f"\nWrote {OUTPUT}\n{have} of {total} segments translated.")
    if flagged:
        print("Not accepted (run again to retry):")
        for block_id, why in flagged:
            print(f"  ^{block_id}: {why}")


if __name__ == "__main__":
    main()
