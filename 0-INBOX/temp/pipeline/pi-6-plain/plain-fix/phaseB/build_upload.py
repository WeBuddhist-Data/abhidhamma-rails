"""Phase B (pi-5; pi-6 copy 2026-12-08: the pi-6 D table, 26 brackets / 27 segments): the upload copy of the Hindi / Marathi track (as pi-4's phaseB/build_upload.py; AI_translation keeps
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
    D = [   # pi-6 (2026-12-08): 26 brackets, 27 पाठभेद segments; the readings translated here (thin ones: report)
     ("शेष, संस्कार हैं", ["शेष संस्कार, संस्कार हैं"]),                                  # D1 ^6-2-26
     ("शेष स्कन्ध", ["शेष स्कन्ध, स्कन्ध हैं"]),                                          # D2 ^6-2-28
     ("अंतिम जन्म लेने वालों में", ["पाँच समूहों वाले भव में अंतिम जन्म लेने वालों में"]),      # D3 ^6-2-87
     ("पर आगे खंड संक्षेप में है", ["पर आगे के खंड में संक्षेप है (uparivāre saṅkhepo)",
                                   "पर आगे के खंड में संक्षेप है (uparivāre saṅkhepaṃ)"]),   # D4 ^6-3-23
     ("व्यक्ति वाले भाग के समान", ["व्यक्ति वाले भाग के भी समान"]),                          # D5 ^6-3-26
     ("शेष, शरीर है", ["शेष शरीर, शरीर है"]),                                              # D6 ^6-4-10
     ("संक्षिप्त किया गया है", ["जो संक्षिप्त किया गया है"]),                                 # D7 ^6-4-11
     ("छोड़कर शेष", ["छोड़कर शेष शरीर"]),                                                  # D8 ^6-4-11
     ("शेष धातु", ["शेष धातु, धातु हैं"]),                                                 # D9 ^6-4-12
     ("शेष, दुःख का सत्य है", ["शेष दुःख का सत्य, दुःख का सत्य है"]),                        # D10 ^6-5-10
     ("शेष, दुःख नहीं है", ["शेष दुःख का सत्य, दुःख नहीं है"]),                              # D11 ^6-5-11
     ("शेष सत्य", ["शेष सत्य, सत्य हैं"]),                                                 # D12 ^6-5-12
     ("मार्ग से अलग और तृष्णा से अलग चित्त", ["तृष्णा से अलग और मार्ग से अलग चित्त"]),         # D13 ^6-5-33
     ("जन्म के चित्त", ["उत्पत्ति के चित्त"]),                                              # D14 ^6-5-61
     ("सर्वोच्च मार्ग प्राप्त करेंगे", ["सर्वोच्च मार्ग प्राप्त करेंगे, उस चित्त के उत्पन्न होने के क्षण में"]),  # D15 ^6-5-69
     ("व्यक्ति वाला भाग", ["व्यक्ति वाला भाग भी, स्थान वाला भाग भी"]),                        # D16 ^6-5-95
     ("सर्वोच्च मार्ग प्राप्त करेंगे", ["सर्वोच्च मार्ग प्राप्त करेंगे, उस चित्त के उत्पन्न होने के क्षण में"]),  # D17 ^6-5-97
     ("चित्त के चलते समय", ["चित्त के चलते समय, समाप्ति की ध्यान-अवस्था में लीन लोगों में, संज्ञा-रहित प्राणियों में"]),  # D18 ^6-5-122
     ("संज्ञा-रहित प्राणियों के लोक से", ["दुर्गति से, संज्ञा-रहित प्राणियों के लोक से"]),       # D19 ^6-5-162
     ("संज्ञा-रहित प्राणियों के लोक में", ["दुर्गति में, संज्ञा-रहित प्राणियों के लोक में"]),     # D20 ^6-5-162
     ("शेष संस्कार", ["शेष संस्कार, संस्कार हैं"]),                                         # D21 ^6-6-10
     ("मार्ग से युक्त तीन व्यक्ति", ["तीन व्यक्ति"]),                                        # D22 ^6-10-441
     ("मार्ग से युक्त चार व्यक्तियों", ["आठवें व्यक्ति और मार्ग से युक्त तीन व्यक्तियों"]),       # D23 ^6-10-441
     ("आठ", ["सात"]),                                                                     # D24 ^6-10-465
     ("छह", ["पाँच"]), ("छह", ["पाँच"]),                                                  # D25, D26 ^6-10-466
    ]
else:
    ED = {"Sī.": "श्रीलंकन आवृत्ती", "Syā.": "थाई आवृत्ती", "Kaṃ.": "कंबोडियन आवृत्ती", "Pī.": "पी.टी.एस. आवृत्ती",
          "अनेक प्रतींमध्ये": "अनेक आवृत्त्या", "सर्वत्र": "सर्व आवृत्त्या", "उदानात": "उदान"}
    SP = "लेखनभेद"
    nj = ("सोडतो", ["सोडत नाही"])
    njf = ("सोडते", ["सोडत नाही"])
    D = [   # pi-6 (2026-12-08): 26 brackets, 27 पाठभेद segments
     ("उरलेले हे संस्कार", ["उरलेले संस्कार हे संस्कार"]),                                  # D1 ^6-2-26
     ("उरलेले स्कन्ध", ["उरलेले स्कन्ध हे स्कन्ध"]),                                        # D2 ^6-2-28
     ("जन्म घेणाऱ्या शेवटच्या जन्मात असलेल्यांच्या",
      ["पाच समूह असलेल्या भवात जन्म घेणाऱ्या शेवटच्या जन्मात असलेल्यांच्या"]),              # D3 ^6-2-87
     ("पण पुढे विभाग संक्षिप्त करण्यात आले आहेत", ["पण पुढच्या विभागात संक्षेप आहे (uparivāre saṅkhepo)",
                                                 "पण पुढच्या विभागात संक्षेप आहे (uparivāre saṅkhepaṃ)"]),  # D4 ^6-3-23
     ("“ज्याच्या बाबतीत” भागासारखा", ["“ज्याच्या बाबतीत” भागासारखाही"]),                    # D5 ^6-3-26
     ("उरलेले हे शरीर", ["उरलेले शरीर हे शरीर"]),                                          # D6 ^6-4-10
     ("संक्षिप्त", ["जे संक्षिप्त केले आहे"]),                                               # D7 ^6-4-11
     ("वगळून उरलेला", ["वगळून उरलेले शरीर"]),                                              # D8 ^6-4-11
     ("उरलेले धातू", ["उरलेले धातू हे धातू"]),                                              # D9 ^6-4-12
     ("उरलेले हे दुःखाचे सत्य", ["उरलेले दुःखाचे सत्य हे दुःखाचे सत्य"]),                      # D10 ^6-5-10
     ("उरलेले हे दुःख", ["उरलेले दुःखाचे सत्य हे दुःख"]),                                    # D11 ^6-5-11
     ("उरलेली सत्ये", ["उरलेली सत्ये ही सत्ये"]),                                           # D12 ^6-5-12
     ("मार्गापासून आणि तृष्णेपासून वेगळ्या चित्ताच्या उत्पन्न होण्याच्या क्षणी",
      ["तृष्णेपासून आणि मार्गापासून वेगळ्या चित्ताच्या उत्पन्न होण्याच्या क्षणी"]),            # D13 ^6-5-33
     ("जन्म घेतानाच्या चित्ताच्या उत्पन्न होण्याच्या क्षणी",
      ["उत्पत्तीच्या चित्ताच्या उत्पन्न होण्याच्या क्षणी"]),                                  # D14 ^6-5-61
     ("जे इतर मार्ग प्राप्त करतील, त्यांच्या",
      ["त्या चित्ताच्या उत्पन्न होण्याच्या क्षणी, जे इतर मार्ग प्राप्त करतील, त्यांच्या"]),  # D15 ^6-5-69
     ("“ज्याच्या बाबतीत” भाग", ["“ज्याच्या बाबतीत” भागही, “जिथे” भागही"]),                   # D16 ^6-5-95
     ("सर्वोच्च मार्ग प्राप्त करतील, त्यांच्या",
      ["सर्वोच्च मार्ग प्राप्त करतील, त्या चित्ताच्या उत्पन्न होण्याच्या क्षणी त्यांच्या"]),   # D17 ^6-5-97
     ("चित्त चालू असताना",
      ["चित्त चालू असताना, लोप पावण्याच्या ध्यान-प्राप्तीत असलेल्यांच्या, संज्ञा नसलेल्या प्राण्यांच्या"]),  # D18 ^6-5-122
     ("संज्ञा नसलेल्या प्राण्यांच्या लोकातून मृत्यू पावणाऱ्यांच्या",
      ["दुर्गतीतून, संज्ञा नसलेल्या प्राण्यांच्या लोकातून मृत्यू पावणाऱ्यांच्या"]),            # D19 ^6-5-162
     ("संज्ञा नसलेल्या प्राण्यांच्या लोकात जन्म घेणाऱ्यांच्या",
      ["दुर्गतीत, संज्ञा नसलेल्या प्राण्यांच्या लोकात जन्म घेणाऱ्यांच्या"]),                  # D20 ^6-5-162
     ("उरलेले संस्कार", ["उरलेले संस्कार हे संस्कार"]),                                      # D21 ^6-6-10
     ("मार्गाने युक्त तीन व्यक्ती", ["तीन व्यक्ती"]),                                        # D22 ^6-10-441
     ("मार्गाने युक्त चार व्यक्ती", ["आठवी व्यक्ती आणि मार्गाने युक्त तीन व्यक्ती"]),           # D23 ^6-10-441
     ("आठ", ["सात"]),                                                                     # D24 ^6-10-465
     ("सहा", ["पाच"]), ("सहा", ["पाच"]),                                                  # D25, D26 ^6-10-466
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
assert not bad and n_d == len(D) == 26, (n_d, len(D))
body = "".join(out)
assert "[पाठभेद" not in body and "[" + SP not in body and "पाठभेद (" not in body
t = head + "\n---\n" + body.rstrip("\n") + "\n\n" + "\n".join(f"[^d{k}]: {d}" for k, d in enumerate(defs, 1)) + "\n"
dst.write_text(t, encoding="utf-8", newline="")
left = len(re.findall(r"(?<![!\[])\[(?![\^\[])[^\]]*\]", body))
print(f"{lg}: durchens {n_d} ({n_seg} reading segments), spelling segments dropped {n_sp} "
      f"(spelling-only brackets {n_spb}), other inline notes left {left}")
