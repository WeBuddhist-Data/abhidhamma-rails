"""Translate 1-SOURCES/Text/pi-1-subtitle.md into Tibetan with the Gemini API.

Adapted from ../pi-2-tibetan/translate.py. The output has the same layout as the
source (same block IDs, same line breaks). Blocks already in the output file are
kept as they are, so hand corrections there survive a re-run.

Run from anywhere:
    python translate.py --dry-run      count only, no API calls
    python translate.py --limit 40     trial: the next 40 untranslated texts
    python translate.py                everything (resumes where it stopped)

The API key is read from GEMINI_API_KEY, or asked for with hidden input.
It is sent only in the request header to Google and is never written to disk.
"""

import argparse
import getpass
import json
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
VAULT = HERE.parents[3]
SOURCE = VAULT / "1-SOURCES/Text/pi-1-subtitle.md"
OUTPUT = VAULT / "1-SOURCES/Text/bo-1-subtitle.md"
CACHE = HERE / "cache.jsonl"
BACKUP = HERE / "bo-1-subtitle.before-script.md"

ID_RE = re.compile(r"[ \t]*\^([\w-]+)[ \t]*$")
HEADING_RE = re.compile(r"^(#+)\s+")
TIBETAN_RE = re.compile(r"[ༀ-࿿]")
FOOTREF_RE = re.compile(r"\[\^[\w-]+\]")
PEYYALA_RE = re.compile(r"…pe…|…")
LABELS = {"(Ka)": "(ཀ) ", "(Kha)": "(ཁ) ", "(Ga)": "(ག) "}


def parse(text):
    """Return [(block_id, heading_marks, text)] in file order."""
    lines = text.replace("\r\n", "\n").split("\n")
    if lines[0] == "---":
        lines = lines[lines.index("---", 1) + 1:]
    items, buf = [], []
    for line in lines:
        if not line.strip() or line.startswith(("[^", "![[")):
            continue  # blank lines and Pali variant footnotes
        buf.append(line.rstrip())
        match = ID_RE.search(line)
        if not match:
            continue
        buf[-1] = ID_RE.sub("", buf[-1])
        body = "\n".join(b for b in buf if b).strip()
        heading = HEADING_RE.match(body)
        marks = heading.group(1) if heading else ""
        if heading:
            body = body[heading.end():]
        items.append((match.group(1), marks, FOOTREF_RE.sub("", body)))
        buf = []
    if buf:
        sys.exit(f"Text without a block ID at the end of a file: {buf[:3]}")
    ids = [i[0] for i in items]
    if len(ids) != len(set(ids)):
        sys.exit("Duplicate block IDs.")
    return items


def load_done(items):
    """Return {block_id: Tibetan}. The output file wins over the cache."""
    pali = {i[0]: i[2] for i in items}
    done = {}
    if CACHE.exists():
        for line in CACHE.read_text(encoding="utf-8").splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if pali.get(row["id"]) == row["pali"]:
                done[row["id"]] = row["bo"]
    if OUTPUT.exists():
        for block_id, _marks, bo in parse(OUTPUT.read_text(encoding="utf-8-sig")):
            if block_id not in pali:
                sys.exit(f"The output has a block ID that the source lacks: ^{block_id}")
            done[block_id] = bo
    return done


def fill_repeats(items, done):
    """Give identical Pali texts the same Tibetan, without asking again."""
    memory = {}
    for block_id, _marks, pali in items:
        if block_id in done:
            memory.setdefault(pali, done[block_id])
    for block_id, _marks, pali in items:
        if block_id not in done and pali in memory:
            done[block_id] = memory[pali]


def style_guide(items, done):
    """Pali-Tibetan pairs from the Matika, plus a piece of the earlier draft."""
    sample = re.compile(r"^(0|1-0|1-M-.*|1-M1-.*|1-M2-([1-9]|1[3-9]|4[4-9]|5\d|6\d|7[5-9]|8[0-2]))$")
    pairs = [{"pali": p, "bo": done[i]} for i, _m, p in items if i in done and sample.match(i)]
    guide = ""
    if pairs:
        guide += (
            "\nAPPROVED EXAMPLES (follow their wording, terms and sentence patterns):\n"
            + json.dumps(pairs, ensure_ascii=False) + "\n"
        )
    for path in VAULT.glob("3-TRANSFORMATIONS/Translations/bo-*.md"):
        text = path.read_text(encoding="utf-8")
        start = text.find("### སེམས་སྐྱེ་བའི་ལེའུ")
        if start >= 0:
            guide += (
                "\nSECONDARY REFERENCE for terms of the later chapters (an earlier draft; "
                "where it differs from the approved examples, the examples win; do not "
                f"translate or repeat it):\n<reference>\n{text[start:start + 8000]}\n</reference>\n"
            )
        break
    return guide


def build_prompt(batch, guide, recent):
    payload = [{"id": s[0], "pali": s[2]} for s in batch]
    prompt = (
        "You are translating the Pali Dhammasangani (Abhidhamma Pitaka, Book 1) into "
        "Tibetan (Unicode Tibetan script), in clear literary Tibetan prose.\n"
        "Rules:\n"
        "- Return one item for every input id, in the same order.\n"
        "- The segments are consecutive subtitle pieces; a sentence often continues into "
        "the next one. Translate only the words of each piece in that piece. Never move "
        "content between pieces.\n"
        "- Keep the same number of line breaks inside each piece.\n"
        "- Write the line labels (Ka), (Kha), (Ga) as (ཀ), (ཁ), (ག) followed by a space.\n"
        "- Translate repetitions and lists in full. Write each '…pe…' of the Pali as a "
        "single '…' character and do not expand it.\n"
        "- Use the same Tibetan term for the same Pali term every time.\n"
        "- Add no explanations, notes, ids or Pali.\n"
        "- Translate 'mātikā' as མངོན་པ. Never write མ་མོ.\n"
        + guide
    )
    if recent:
        prompt += (
            "\nTHE PIECES JUST BEFORE THESE, already translated (for continuity):\n"
            + json.dumps(recent, ensure_ascii=False) + "\n"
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
    pali = segment[2]
    if re.search(r"(?<![ཀ-ྼ])མ་མོ", bo):  # not the end of ལམ་མོ
        return "uses the rejected term for matika"
    if not TIBETAN_RE.search(bo) and re.search(r"[^\W\d_]", pali.replace("…pe…", "")):
        return "no Tibetan text"
    if "^" in bo:
        return "stray block ID or footnote marker"
    pali_lines, bo_lines = pali.split("\n"), bo.split("\n")
    if len(pali_lines) != len(bo_lines):
        return "line count differs"
    for source, target in zip(pali_lines, bo_lines):
        label = LABELS.get(source.split(" ")[0])
        if label and not target.startswith(label):
            return "line label differs"
    if len(PEYYALA_RE.findall(pali)) != bo.count("…"):
        return "number of ellipses differs"
    return None


def translate(batch, key, model, guide, recent, done, flagged):
    got = {}
    for _ in range(2):
        answer = call_gemini(build_prompt(batch, guide, recent), key, model)
        got = {
            a.get("id"): "\n".join(
                line.strip() for line in a.get("bo", "").strip().split("\n") if line.strip()
            )
            for a in answer if isinstance(a, dict)
        }
        left = []
        with CACHE.open("a", encoding="utf-8") as cache:
            for segment in batch:
                bo = got.get(segment[0], "")
                if problem_with(segment, bo):
                    left.append(segment)
                    continue
                done[segment[0]] = bo
                cache.write(json.dumps({"id": segment[0], "pali": segment[2], "bo": bo},
                                       ensure_ascii=False) + "\n")
        if not left:
            return
        batch = left
    if len(batch) > 1:
        middle = len(batch) // 2
        for half in (batch[:middle], batch[middle:]):
            translate(half, key, model, guide, recent, done, flagged)
    else:
        flagged.append((batch[0][0], problem_with(batch[0], got.get(batch[0][0], ""))))


def batches(segments, max_chars, max_items=60):
    batch, size = [], 0
    for segment in segments:
        if batch and (size + len(segment[2]) > max_chars or len(batch) >= max_items):
            yield batch
            batch, size = [], 0
        batch.append(segment)
        size += len(segment[2])
    if batch:
        yield batch


def render(items, done, model):
    fill_repeats(items, done)
    have = sum(1 for i in items if i[0] in done)
    out = [
        "---",
        "title: ཆོས་ཡང་དག་པར་བསྡུས་པ། (subtitles)",
        "language: Tibetan",
        "script: Tibetan (Unicode)",
        "file_type: translation",
        "lang_tag: bo",
        "verse_id_format: book-verse",
        "root_text: 1-SOURCES/Text/pi-1-subtitle.md",
        'source_description: "AI draft translation from the Pali, not human-reviewed. '
        f'Matika (up to 1-M2-142) by Claude; later blocks by {model} through '
        '0-INBOX/temp/pipeline/pi-1-tibetan/translate.py."',
        f"segment_id_coverage: {have} of {len(items)}",
        "status: draft",
        "---",
        "",
    ]
    for block_id, marks, _pali in items:
        if block_id in done:
            prefix = f"{marks} " if marks else ""
            if not marks:  # every text block transcludes its Pali block
                out += [f"![[1-SOURCES/Text/pi-1-subtitle.md#^{block_id}]]", ""]
            out += [f"{prefix}{done[block_id]} ^{block_id}", ""]
    temp = OUTPUT.with_suffix(".tmp")
    temp.write_text("\n".join(out), encoding="utf-8", newline="\n")
    temp.replace(OUTPUT)
    return have


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = argparse.ArgumentParser()
    args.add_argument("--model", default="gemini-3.6-flash")
    args.add_argument("--limit", type=int, help="translate only the next N untranslated texts")
    args.add_argument("--max-chars", type=int, default=5000)
    args.add_argument("--dry-run", action="store_true", help="count only, no API calls")
    opts = args.parse_args()

    items = parse(SOURCE.read_text(encoding="utf-8-sig"))
    done = load_done(items)
    fill_repeats(items, done)

    todo, seen = [], set()
    for item in items:
        if item[0] not in done and item[2] not in seen:
            seen.add(item[2])
            todo.append(item)
    if opts.limit:
        todo = todo[:opts.limit]
    plan = list(batches(todo, opts.max_chars))
    print(f"{len(items)} blocks, {len(done)} already done, "
          f"{len(todo)} distinct texts to translate in {len(plan)} requests")
    if opts.dry_run or not plan:
        return

    key = os.environ.get("GEMINI_API_KEY") or getpass.getpass(
        "Paste your Gemini API key (hidden; right-click to paste), then Enter: ")
    key = key.strip()
    if not key:
        sys.exit("No key given.")
    if OUTPUT.exists() and not BACKUP.exists():
        shutil.copyfile(OUTPUT, BACKUP)

    guide = style_guide(items, done)
    position = {item[0]: n for n, item in enumerate(items)}
    flagged = []
    try:
        for number, batch in enumerate(plan, 1):
            print(f"request {number}/{len(plan)}: ^{batch[0][0]} to ^{batch[-1][0]}", flush=True)
            fill_repeats(items, done)
            start = position[batch[0][0]]
            recent = [{"pali": p, "bo": done[i]}
                      for i, _m, p in items[max(0, start - 5):start] if i in done]
            translate(batch, key, opts.model, guide, recent, done, flagged)
            if number % 5 == 0:
                render(items, done, opts.model)
    finally:
        # also on Ctrl+C or an API failure: write what has been accepted so far
        have = render(items, done, opts.model)
        print(f"\nWrote {OUTPUT}\n{have} of {len(items)} blocks translated.")
    if flagged:
        print("Not accepted (run again to retry):")
        for block_id, why in flagged:
            print(f"  ^{block_id}: {why}")


if __name__ == "__main__":
    main()
