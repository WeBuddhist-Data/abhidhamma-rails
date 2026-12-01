"""Pāli in Roman (PTS diacritics, as 1-SOURCES/Text/pi-1.md) -> Devanāgarī as the Chaṭṭha Saṅgāyana edition spells it:
nasal + stop as a conjunct (सङ्खार, सञ्ञा, खन्ध, आरम्मण), niggahīta as anusvāra (संयोजन). Used for the first-use brackets."""

V = {"a": "अ", "ā": "आ", "i": "इ", "ī": "ई", "u": "उ", "ū": "ऊ", "e": "ए", "o": "ओ"}
M = {"a": "", "ā": "ा", "i": "ि", "ī": "ी", "u": "ु", "ū": "ू", "e": "े", "o": "ो"}
C = {"kh": "ख", "gh": "घ", "ch": "छ", "jh": "झ", "ṭh": "ठ", "ḍh": "ढ", "th": "थ", "dh": "ध", "ph": "फ", "bh": "भ",
     "k": "क", "g": "ग", "ṅ": "ङ", "c": "च", "j": "ज", "ñ": "ञ", "ṭ": "ट", "ḍ": "ड", "ṇ": "ण", "t": "त", "d": "द",
     "n": "न", "p": "प", "b": "ब", "m": "म", "y": "य", "r": "र", "l": "ल", "ḷ": "ळ", "v": "व", "s": "स", "h": "ह"}
VIRAMA = "्"


def deva(s):
    s = s.lower()
    out, i, prev_cons = [], 0, False
    while i < len(s):
        two, one = s[i:i + 2], s[i]
        if two in C or (one in C and two not in C):
            c = C[two] if two in C else C[one]
            i += 2 if two in C else 1
            if prev_cons:
                out.append(VIRAMA)
            out.append(c); prev_cons = True
            continue
        if one in V:
            out.append(M[one] if prev_cons else V[one]); prev_cons = False; i += 1; continue
        if one == "ṃ":
            if prev_cons:
                prev_cons = False
            out.append("ं"); i += 1; continue
        if prev_cons:
            out.append(VIRAMA); prev_cons = False
        out.append(one); i += 1
    if prev_cons:
        out.append(VIRAMA)
    return "".join(out)


if __name__ == "__main__":
    for w in ["saṅkhāra", "saññā", "khandha", "ārammaṇa", "saṃyojana", "bojjhaṅga", "kiriyā", "sīlabbatupādāna",
              "viññāṇañcāyatana", "ākiñcaññāyatana", "upādā rūpa", "thina", "phoṭṭhabba", "paṭiccasamuppāda"]:
        print(w, deva(w))
