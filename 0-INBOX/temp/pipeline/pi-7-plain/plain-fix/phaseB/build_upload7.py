"""Phase B (pi-5; pi-7 copy 2026-12-08: the pi-7 D table, 5 brackets / 5 segments; 18 spelling segments in 17 brackets dropped, the 5 editor's remarks stay inline): the upload copy of the Hindi / Marathi track (as pi-4's phaseB/build_upload.py; AI_translation keeps
every note inline):
  • the 83 brackets with a reading variant (पाठभेद; 92 segments) become durchens [^dN]:
    «<lemma> ༼<editions in the language>༽ <the other reading in the language> ༼…༽ …», " | " between editions, the marker
    right after the lemma (after a footnote marker there, before a closing ” or a comma that ends the lemma); the rest of
    the note (a comment or a reference) kept after «;»; a spelling segment in the same bracket is dropped;
  • the brackets with spelling notes only (वर्तनी-भेद / लेखनभेद) are dropped, with the space before them (as pi-4, also when
    they carry a comment);
  • definitions at the end, after the footnote definitions and a blank line.
Edition names as pi-2 to pi-4; «Ka.» and «?» stay as they are (user, 2026-12-07); many / all editions as pi-2
(कई / सभी संस्करण, अनेक / सर्व आवृत्त्या); canon references stay as written.
D: one entry per bracket, in book order: (lemma = the text right before the note, [the other reading per पाठभेद segment]).
usage: build_upload.py hi|mr IN OUT"""
import re, sys, pathlib
lg, src, dst = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
if lg == "hi":
    ED = {"Sī.": "श्रीलंकाई संस्करण", "Syā.": "थाई संस्करण", "Kaṃ.": "कंबोडियाई संस्करण", "Pī.": "पी.टी.एस. संस्करण",
          "कई संस्करणों में": "कई संस्करण", "सभी संस्करणों में": "सभी संस्करण", "उदान में": "उदान"}
    SP = "वर्तनी-भेद"
    nj = ("छोड़ देता है", ["नहीं छोड़ता"])
    njf = ("छोड़ देती है", ["नहीं छोड़ती"])
    D = [   # pi-7 (2026-12-08): 5 brackets, 5 पाठभेद segments; the readings translated here
     ("व्यर्थ बकवास करता है", ["कठोर वचन बोलता है, व्यर्थ बकवास करता है"]),                 # D1 ^7-3-53
     ("गिनना चाहिए", ["ग्रहण करना चाहिए"]),                                               # D2 ^7-U258
     ("उसी के लिए", ["पहले ध्यान के लिए"]),                                               # D3 ^7-13-77
     ("उसी के लिए", ["नैवसंज्ञानासंज्ञायतन के लिए"]),                                       # D4 ^7-13-77
     ("आकाशानन्त्यायतन", ["आकाशानन्त्यायतन का केवल क्रिया रूपी चित्त"]),                   # D5 ^7-24-19
    ]
else:
    ED = {"Sī.": "श्रीलंकन आवृत्ती", "Syā.": "थाई आवृत्ती", "Kaṃ.": "कंबोडियन आवृत्ती", "Pī.": "पी.टी.एस. आवृत्ती",
          "अनेक प्रतींमध्ये": "अनेक आवृत्त्या", "सर्वत्र": "सर्व आवृत्त्या", "उदानात": "उदान"}
    SP = "लेखनभेद"
    nj = ("सोडतो", ["सोडत नाही"])
    njf = ("सोडते", ["सोडत नाही"])
    D = [   # pi-7 (2026-12-08): 5 brackets, 5 पाठभेद segments
     ("निरर्थक बडबड करतो", ["कठोर बोलतो, निरर्थक बडबड करतो"]),                               # D1 ^7-3-53
     ("मोजावी", ["ग्रहण करावी"]),                                                          # D2 ^7-U258
     ("त्याचसाठी", ["पहिल्या ध्यानासाठी"]),                                                 # D3 ^7-13-77
     ("त्याचसाठी", ["नैवसंज्ञानासंज्ञायतनासाठी"]),                                          # D4 ^7-13-77
     ("आकाशानन्त्यायतन", ["आकाशानन्त्यायतनातील क्रिया चित्त"]),                            # D5 ^7-24-19
    ]
F = r"(?:\[\^f\d+\])?"
def segs(b):
    """split a bracket's text on «; » outside parentheses"""
    out, d, cur = [], 0, ""
    for i, ch in enumerate(b):
        d += (ch == "(") - (ch == ")")
        if ch == ";" and d == 0 and b[i + 1:i + 2] == " ":
            out.append(cur); cur = ""; continue
        cur += ch
    return [s.strip() for s in out + [cur]]
def eds(s):
    s = s.strip()
    if s in ED: return ED[s]
    if "निकाय" in s: return " | ".join(x.strip() for x in s.split(";"))
    return " | ".join(ED.get(x.strip(), x.strip()) for x in s.split(","))
t = src.read_text(encoding="utf-8")
assert "[^d" not in t, "already built"
head, body = t.split("\n---\n", 1)
BR = re.compile(r"(" + F + r")( ?)\[(?!\^)([^\]]*)\]")
out, pos, n_d, n_seg, n_sp, n_spb, defs, bad = [], 0, 0, 0, 0, 0, [], []
for m in BR.finditer(body):
    b = m.group(3); ss = segs(b)
    kinds = ["v" if s.startswith("पाठभेद (") else "s" if s.startswith(SP + " (") else "c" for s in ss]
    if "v" not in kinds and "s" not in kinds: continue                      # a reference note: stays inline
    pre = body[pos:m.start()]
    if "v" not in kinds:                                                     # spelling only: dropped
        n_spb += 1; n_sp += kinds.count("s")
        out.append(pre + m.group(1)); pos = m.end(); continue
    lemma, vs = D[n_d]; n_d += 1
    vv = [s for s, k in zip(ss, kinds) if k == "v"]; n_sp += kinds.count("s"); n_seg += len(vv)
    tail = lemma[-1] if lemma[-1] in "”," else ""
    if not ("".join(out[-3:]) + pre + m.group(1)).endswith(lemma + m.group(1)) or len(vv) != len(vs):
        bad.append((n_d, lemma, pre[-40:], len(vv), len(vs))); out.append(pre + m.group(0)); pos = m.end(); continue
    parts = []
    for s, v in zip(vv, vs):
        mm = re.match(r"पाठभेद \((.*)\): (.*)$", s); parts.append(f"༼{eds(mm.group(1))}༽ {v}")
    com = [s for s, k in zip(ss, kinds) if k == "c"]
    defs.append(lemma.rstrip("”,") + " " + " ".join(parts) + "".join("; " + c for c in com))
    assert len(pre) >= len(tail); out.append(pre[:len(pre) - len(tail)] + m.group(1) + f"[^d{n_d}]" + tail); pos = m.end()
out.append(body[pos:])
for x in bad: print("MISMATCH", x)
assert not bad and n_d == len(D) == 5, (n_d, len(D))
body = "".join(out)
assert "[पाठभेद" not in body and "[" + SP not in body and "पाठभेद (" not in body
t = head + "\n---\n" + body.rstrip("\n") + "\n\n" + "\n".join(f"[^d{k}]: {d}" for k, d in enumerate(defs, 1)) + "\n"
dst.write_text(t, encoding="utf-8", newline="")
left = len(re.findall(r"(?<![!\[])\[(?![\^\[])[^\]]*\]", body))
print(f"{lg}: durchens {n_d} ({n_seg} reading segments), spelling segments dropped {n_sp} "
      f"(spelling-only brackets {n_spb}), other inline notes left {left}")
