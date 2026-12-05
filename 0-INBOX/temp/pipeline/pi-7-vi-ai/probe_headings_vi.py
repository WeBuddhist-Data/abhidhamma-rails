"""Probe: run the sample builder's heading and count helpers on the 1-01 heading lines (prints only, writes nothing).

usage: python -I -X utf8 -B probe_headings_vi.py
"""
import re
import sys

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

seen = set()
for line in S.read_pali("1-01-kusalattika.md").splitlines():
    m = re.match(r"^#+ (?P<t>.*?) \^", line)
    if not m or m["t"] in seen:
        continue
    seen.add(m["t"])
    try:
        print(f"{m['t']}  =  {S.translate_heading_text(m['t'])}")
    except ValueError as e:
        print(f"{m['t']}  =  !! {e}")
print(S.count_loc("hetu", "nava"), "|", S.count_loc("hetu", "dve", neg=True), "|", S.cond_abl("atthi", True))
