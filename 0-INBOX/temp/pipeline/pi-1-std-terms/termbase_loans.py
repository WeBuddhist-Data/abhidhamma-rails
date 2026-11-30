"""Finish brief item 3 (2026-11-30): the approved termbase entries that carry the replaced loans get the new words, as
hi/loans.py and mr/loans.py put them in the text (the user authorised the change; re-approval recorded in APPROVED.md).
Each pair (old, new, expected) is a whole-word replacement over the entries' renderings (the Devanāgarī part of each
line); the run stops before writing if a count differs. Reads the approved files as they are, so it runs once:
the second run (2026-11-30, after the adherence check) applies only the pairs added then, with --only-new.
usage: termbase_loans.py [--only-new] [--write]   (then copy each termbase to AI_translation/ and the track folder, step 6)
"""
import re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
L = "ऀ-ॣॱ-ॿ"
W, E = r"(?<![" + L + r"])", r"(?![" + L + r"])"

HI = [
    ("सलाह", "उपदेश", 7),
    ("मदहोशी", "मुग्धता", 1),
    ("सफ़ेद", "श्वेत", 3),
    ("आवाज़ निकालना", "घोष करना", 1),
    ("आवाज़", "घोष", 2),
    ("मुलायम", "मृदु", 1),
    ("बढ़िया चीज़", "बढ़िया वस्तु", 1),
    ("पूरा ज़ोर लगाना", "पूरा बल लगाना", 2),
    ("कंजूसी करना", "मात्सर्य करना", 1),
    ("कंजूस", "मात्सर्ययुक्त", 1),
    ("मौज", "क्रीड़ा", 1),
    ("बाकी सब झूठ", "शेष सब झूठ", 1),
    ("फूली हुई लाश", "फूले हुए शव", 1),
    ("बीच से कटी लाश", "बीच से कटे शव", 1),
    ("खून से सनी लाश", "रक्त से सने शव", 1),
    ("नीली पड़ चुकी लाश", "नीले पड़ चुके शव", 1),
    ("पीप से भरी लाश", "पीप से भरे शव", 1),
    ("जानवरों द्वारा नोची गई लाश", "पशुओं द्वारा नोचे गए शव", 1),
    ("बिखरी हुई लाश", "बिखरे हुए शव", 1),
    ("कीड़ों से भरी लाश", "कीड़ों से भरे शव", 1),
    ("गरमी", "उष्णता", 1),
    ("जोश", "उत्साह", 1),
    ("याद रखना", "स्मरण रखना", 1),
    ("पैदा हुआ", "निष्पन्न हुआ", 2),
    ("जल्दी बदल पाना", "शीघ्र परिवर्तित हो पाना", 1),
    ("जल्दी", "शीघ्र", 1),
    ("बदल चुका", "परिवर्तित हो चुका", 1),
    ("चापलूसी", "चाटुकारिता", 1),
    ("नगाड़े की ध्वनि", "भेरी की ध्वनि", 1),
    ("नगाड़ा", "भेरी", 1),
    ("हर पहलू को पहचानना", "प्रत्येक पक्ष को पहचानना", 1),
    ("हर व्यक्ति का निजी", "प्रत्येक व्यक्ति का निजी", 1),
    ("महल", "प्रासाद", 2),
    ("शहद", "मधु", 1),
    ("शोर", "कोलाहल", 1),
    ("नमी", "आर्द्रता", 1),
    ("नमकीन", "लवणीय", 1),
    ("बराबर", "समान", 1),
    ("पर्दा", "आच्छादन", 1),
    ("किनारा", "तट", 1),
    ("सुना-सीखा", "श्रुत", 1),           # sutā, in appassutā / bahussutā: अल्पश्रुत, बहुश्रुत
]
MR = [
    ("डफाचा आवाज", "ढोलकीचा ध्वनी", 1),
    ("डफ", "ढोलकी", 1),
    ("नगाऱ्याचा आवाज", "भेरीचा ध्वनी", 1),
    ("आवाजा(?=[" + L + "])", "ध्वनी", 2),       # oblique: आवाजाचे आयतन, आवाजाचा धातू
    ("आवाज", "ध्वनी", 16),
    ("सल्ला", "उपदेश", 6),
    ("कंजुषी करणे", "मात्सर्य करणे", 1),
    ("कंजूस", "मात्सर्ययुक्त", 1),
    ("जबाबदारी", "धुरा", 1),
    ("जलद", "शीघ्र", 3),
    ("ताकद", "शक्ती", 1),
    ("हुरूप", "उत्साह", 1),
    ("नुकसान", "अहित", 1),
    ("हलकेपणाने बदलणे", "हलकेपणाने परिवर्तित होणे", 1),
    ("बदलून गेलेला", "परिवर्तित झालेला", 1),
    ("बरोबरीचा", "समान", 1),
    ("मौज", "क्रीडा", 1),
    ("मस्ती", "मद", 1),
    ("हौस", "कामना", 1),
    ("शिल्लक", "शेष", 1),
    ("सुरू करणे", "आरंभ करणे", 1),
    ("लाचारी", "चाटुकारिता", 1),
    ("कसरत", "विकृती", 1),
    ("किरमिजी", "मंजिष्ठ रंगाचे", 1),
    ("आजार", "व्याधी", 1),
    ("बारकाईने", "सूक्ष्मपणे", 2),
    ("नगारा", "भेरी", 1),                # bheri (the compound member of bherisaddo)
    ("शिकलेला", "श्रुत", 1),             # sutā, in appassutā / bahussutā: अल्पश्रुत, बहुश्रुत
]
NEW = {"सुना-सीखा", "नगारा", "शिकलेला"}   # added after the first run; --only-new applies just these
FILES = {"pi-1-pali-hindi-termbase-std.md": HI, "pi-1-pali-marathi-termbase-std.md": MR}


def main():
    errors, out, log = [], {}, []
    for fn, pairs in FILES.items():
        lines = (HERE / fn).read_text(encoding="utf-8").split("\n")
        for old, new, exp in pairs:
            if ('--only-new' in sys.argv) != (old in NEW):
                continue
            rx = re.compile(W + "(?:" + old + ")" + E if not old.endswith(")") else W + old)
            n = 0
            for i, line in enumerate(lines):
                if ": {" not in line:
                    continue
                key, rest = line.split(": {", 1)
                rest2, k = rx.subn(new, rest)
                if k:
                    n += k; lines[i] = key + ": {" + rest2; log.append(f"{fn}\t{key}\t{old}\t{new}\t{k}")
            print(f"{'OK ' if n == exp else 'BAD'} {fn[:28]} {old} → {new}: {n}/{exp}")
            if n != exp:
                errors.append(f"{fn}: {old} {n} != {exp}")
        out[fn] = "\n".join(lines)
    if errors:
        sys.exit("errors, nothing written: " + "; ".join(errors))
    if "--write" in sys.argv:
        for fn, t in out.items():
            (HERE / fn).write_text(t, encoding="utf-8", newline="\n")
        lp = HERE / "termbase-loans-log.tsv"
        if "--only-new" in sys.argv:
            lp.write_text(lp.read_text(encoding="utf-8") + "\n".join(log) + "\n", encoding="utf-8")
        else:
            lp.write_text("file\tentry\told\tnew\tcount\n" + "\n".join(log) + "\n", encoding="utf-8")
        print("written")


if __name__ == "__main__":
    main()
