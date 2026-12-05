import re, sys, io
R = r"D:\Work\OpenPecha\abhidhamma-rails"
P = R + r"\AI_translation\pali\pi-7_split_chapters" + "\\"
V = R + r"\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters" + "\\"
T = R + r"\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md"
CH = ["5-09-anulomapaccaniya-tika.md", "5-10-anulomapaccaniya-duka.md", "5-11-anulomapaccaniya-dukatika.md",
      "5-12-anulomapaccaniya-tikaduka.md", "5-13-anulomapaccaniya-tikatika.md", "5-14-anulomapaccaniya-dukaduka.md"]
IDR = re.compile(r"\^([\w-]+)\s*$")

def lines(path):
    return [l.rstrip() for l in open(path, encoding="utf-8").read().split("\n") if l.strip()]

def bid(l):
    m = IDR.search(l)
    return m.group(1) if m else ""

def pairs(ch):
    a, b = lines(P + ch), lines(V + ch)
    return a, b
