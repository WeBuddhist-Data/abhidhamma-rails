"""Second pass for blocks whose lines don't pair with the Pāli (expanded or
abbreviated text, inline notes): block-level replacements, all three copies."""
import glob, re, sys
sys.path.insert(0, "0-INBOX/temp/pipeline/my-std-terms")
import swap_text as S
FIX = {  # book: [(block-Pāli word regex or block id, old, new)]
    2: [(r"viññāṇ", "သိစိတ်", "ဝိညာဏ်")],
    4: [("4-M-7", "စိတ်အစွန်းအထင်း", "အာသဝ")],
    6: [("6-2-185", "ခံစားမှု ခန္ဓာ", "ဝေဒနာက္ခန္ဓာ")],
    7: [("7-61-45", "ကုသိုလ်လည်း မဟုတ်၊ အကုသိုလ်လည်း မဟုတ်သော", "အဗျာကတ"),
        ("7-61-45", "ခံစားမှု သုံးမျိုးတွဲ", "ဝေဒနာ သုံးမျိုးတွဲ")],
}
for n, fixes in FIX.items():
    blocks = S.pali_blocks(str(n))
    files = [f"AI_translation/burmese/pi-{n}-burmese-plain.md",
             f"3-TRANSFORMATIONS/Translations/my-Contemporary-Burmese-Abhidhamma/pi-{n}-burmese-plain.md"] + \
        sorted(glob.glob(f"AI_translation/burmese/pi-{n}-burmese-plain-rails_split_chapters/*.md"))
    for f in files:
        raw = open(f, "rb").read(); crlf = b"\r\n" in raw
        lines = raw.decode("utf-8").replace("\r\n", "\n").split("\n")
        idx, cnt = [], 0
        for i, l in enumerate(lines):
            if l.strip() and not l.startswith("![["):
                idx.append(i)
            m = S.ID_END.search(l)
            if not m:
                continue
            bid = m.group(1); pali = " ".join(blocks.get(bid, []))
            for key, old, new in fixes:
                hit = (bid == key) if re.match(r"\d", key) else bool(re.search(key, pali))
                if hit:
                    for j in idx:
                        rx = re.compile(S.tolerant(re.escape(old).replace("\ ", " ")))
                        lines[j], k = rx.subn(S.subst(new), lines[j]); cnt += k
            idx = []
        out = "\n".join(lines)
        open(f, "wb").write((out.replace("\n", "\r\n") if crlf else out).encode("utf-8"))
        if cnt: print(f, cnt)
