import re, subprocess, sys
ID = re.compile(r"\^([0-9A-Za-z][\w-]*)\s*$")
def blocks(text):
    if text.startswith("---"):
        text = text[text.index("\n---\n", 4) + 5:]
    out, buf = {}, []
    for line in text.split("\n"):
        if not line.strip() or line.startswith("![["):
            continue
        buf.append(line)
        m = ID.search(line)
        if m:
            out[m.group(1)] = "\n".join(buf); buf = []
    return out
for n in range(1, 8):
    tr = f"3-TRANSFORMATIONS/Translations/my-Contemporary-Burmese-Abhidhamma/pi-{n}-burmese-plain.md"
    bk = f"AI_translation/burmese/pi-{n}-burmese-plain.md"
    new = blocks(open(tr, encoding="utf-8").read().replace("\r\n", "\n"))
    old = blocks(subprocess.run(["git", "show", f"HEAD:{tr}"], capture_output=True, encoding="utf-8").stdout)
    book = blocks(open(bk, encoding="utf-8").read().replace("\r\n", "\n"))
    mk = sum(1 for k in old if old[k].count("↩️") != new.get(k, "").count("↩️"))
    same = sum(1 for k in new if re.sub(r" ↩️", "", new[k]) == book.get(k))
    print(f"pi-{n}: blocks {len(new)} (HEAD {len(old)}), marker count differs in {mk}, track==book {same}/{len(new)}",
          "| leftover old words:", sum(new[k].count(w) for k in new for w in ["ခံစားမှု", "အစုအဝေး", "စွမ်းရည်", "သိစိတ်", "စိတ်အစွန်းအထင်း"]))
