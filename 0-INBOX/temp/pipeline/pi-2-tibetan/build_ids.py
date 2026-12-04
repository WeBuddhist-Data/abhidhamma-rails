"""Heading texts of the source, for heading generators."""
import pathlib
import re

SOURCE = pathlib.Path(__file__).resolve().parents[4] / "1-SOURCES/Text/pi-2-subtitle.md"


def headings(prefix):
    for line in SOURCE.read_text(encoding="utf-8-sig").split("\n"):
        m = re.match(r"#+\s+(.*?)\s*\^([\w-]+)\s*$", line)
        if m and m[2].startswith(prefix):
            yield m[2], re.sub(r"\[\^[\w-]+\]", "", m[1]).strip()
