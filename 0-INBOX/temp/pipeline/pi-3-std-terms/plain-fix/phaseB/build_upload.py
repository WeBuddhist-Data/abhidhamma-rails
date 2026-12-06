"""Phase B: the upload copy of the Hindi / Marathi pi-3 track (as ../../../pi-2-std-terms/plain-fix/build_upload_hi.py and
plain-fix-mr/build_upload_mr.py; AI_translation keeps every note inline):
  • the 4 reading variants (पाठभेद) become durchens [^dN]: «<lemma> ༼<editions in the language>༽ <the other reading in the
    language>», " | " between editions, the marker right after the lemma (after a footnote marker there); definitions at
    the end, after the footnote definitions and a blank line;
  • the 7 spelling notes (वर्तनी-भेद / लेखनभेद) are dropped, with the space before them.
The Pāli root has the same readings as durchens (1-SOURCES/Text/pi-3.md [^d1] [^d5] [^d9] [^d11]).
usage: build_upload.py hi|mr IN OUT"""
import re, sys, pathlib
lg, src, dst = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
F = r"(\[\^f\d+\])?"
if lg == "hi":
    SL, TH, KA = "श्रीलंकाई संस्करण", "थाई संस्करण", "कंबोडियाई संस्करण"; SP = "वर्तनी-भेद"
    D = [
        (r"कम्म रूपी भव" + F + r" \[पाठभेद \(Sī\., Syā\.\): upādānapaccayā kammabhavo\]", r"कम्म रूपी भव\1@",
         f"कम्म रूपी भव ༼{SL} | {TH}༽ उपादान के प्रत्यय से कम्म रूपी भव"),
        (r"कम्म रूपी भव" + F + r" \[पाठभेद \(Syā\.\): upādānapaccayā kammabhavena\]", r"कम्म रूपी भव\1@",
         f"कम्म रूपी भव ༼{TH}༽ उपादान के प्रत्यय से कम्म रूपी भव"),
        (r"यही इसका क्षेत्र है" + F + r" \[पाठभेद \(Syā\.\): dvevīsati\]", r"यही इसका क्षेत्र है\1@",
         f"ये दो; यही इसका क्षेत्र है ༼{TH}༽ बाईस"),
        (r"आलम्बन से रहित" + F + r" \[पाठभेद \(Sī\., Ka\.\): anupādiṇṇehi\]", r"आलम्बन से रहित\1@",
         f"आलम्बन से रहित ༼{SL} | {KA}༽ कम्म से उत्पन्न न होने वाले"),
    ]
else:
    SL, TH, KA = "श्रीलंकन आवृत्ती", "थाई आवृत्ती", "कंबोडियन आवृत्ती"; SP = "लेखनभेद"
    D = [
        (r"कम्माचा भव" + F + r" \[पाठभेद \(Sī\., Syā\.\): upādānapaccayā kammabhavo\]", r"कम्माचा भव\1@",
         f"कम्माचा भव ༼{SL} | {TH}༽ उपादानाच्या प्रत्ययाने होणारा कम्माचा भव"),
        (r"कम्माच्या भवासोबत" + F + r" \[पाठभेद \(Syā\.\): upādānapaccayā kammabhavena\]", r"कम्माच्या भवासोबत\1@",
         f"कम्माच्या भवासोबत ༼{TH}༽ उपादानाच्या प्रत्ययाने होणाऱ्या कम्माच्या भवासोबत"),
        (r"हा विषय" + F + r" \[पाठभेद \(Syā\.\): dvevīsati\]", r"हा विषय\1@",
         f"ही दोन; हा विषय ༼{TH}༽ बावीस"),
        (r"आलम्बन नसलेल्या" + F + r" \[पाठभेद \(Sī\., Ka\.\): anupādiṇṇehi\]", r"आलम्बन नसलेल्या\1@",
         f"आलम्बन नसलेल्या ༼{SL} | {KA}༽ कम्मामुळे निर्माण न झालेल्या"),
    ]
t = src.read_text(encoding="utf-8")
assert "[^d" not in t, "already built"
for i, (find, repl, _) in enumerate(D):
    assert len(re.findall(find, t)) == 1, find
    t = re.sub(find, repl.replace("@", f"[^N{i}]"), t)
n_sp = len(re.findall(r" ?\[" + SP + r"[^\]]*\]", t))
t = re.sub(r" ?\[" + SP + r"[^\]]*\]", "", t)
assert "[पाठभेद" not in t and "[वर्तनी-भेद" not in t and "[लेखनभेद" not in t
order = []
def num(m):
    order.append(m.group(1)); return f"[^d{len(order)}]"
t = re.sub(r"\[\^N(\d+)\]", num, t)
defs = "\n".join(f"[^d{k + 1}]: {D[int(i)][2]}" for k, i in enumerate(order))
t = t.rstrip("\n") + "\n\n" + defs + "\n"   # a blank line between the footnote and durchen definitions (user, 2026-12-02)
dst.write_text(t, encoding="utf-8", newline="")
print(f"{lg}: durchens {len(order)}, spelling notes dropped {n_sp}")
for line in defs.split("\n"):
    print("  ", line)
