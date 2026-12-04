"""Chapter 6, Paticcasamuppadavibhanga."""
import re

from lex import SYN, table, reader

HEADS = {"2-6-2-1-0": "རྐྱེན་གྱི་བཞི་ཚན།", "2-6-2-2-0": "རྒྱུའི་བཞི་ཚན།", "2-6-2-3-0": "མཚུངས་ལྡན་གྱི་བཞི་ཚན།",
         "2-6-2-4-0": "ཕན་ཚུན་གྱི་བཞི་ཚན།", "2-6-2-6-0": "རྐྱེན་གྱི་བཞི་ཚན།", "2-6-2-7-0": "རྒྱུའི་བཞི་ཚན།",
         "2-6-2-8-0": "མཚུངས་ལྡན་གྱི་བཞི་ཚན།", "2-6-2-9-0": "ཕན་ཚུན་གྱི་བཞི་ཚན།", "2-6-2-10-0": "མི་དགེ་བའི་བསྟན་པ།",
         "2-6-2-11-0": "དགེ་བའི་བསྟན་པ།", "2-6-2-12-0": "ལུང་དུ་མ་བསྟན་པའི་བསྟན་པ།",
         "2-6-2-13-0": "མ་རིག་པའི་རྩ་བ་ཅན་གྱི་དགེ་བའི་བསྟན་པ།", "2-6-2-14-0": "དགེ་བའི་རྩ་བ་ཅན་གྱི་རྣམ་སྨིན་བསྟན་པ།",
         "2-6-2-15-0": "མི་དགེ་བའི་རྩ་བ་ཅན་གྱི་རྣམ་སྨིན་བསྟན་པ།"}
HEADS["2-6-2-5-0"] = "མངོན་པ།"

# stem -> Tibetan
T = {"avijj": "མ་རིག་པ", "saṅkhār": "འདུ་བྱེད", "viññāṇ": "རྣམ་པར་ཤེས་པ", "nāmarūp": "མིང་གཟུགས", "nām": "མིང", "rūp": "གཟུགས",
     "saḷāyatan": "སྐྱེ་མཆེད་དྲུག", "chaṭṭhāyatan": "སྐྱེ་མཆེད་དྲུག་པ", "phass": "རེག་པ", "vedan": "ཚོར་བ", "taṇh": "སྲེད་པ",
     "upādān": "ཉེ་བར་ལེན་པ", "bhav": "སྲིད་པ", "jāti": "སྐྱེ་བ", "jarāmaraṇ": "རྒ་ཤི", "adhimokkh": "མོས་པ", "paṭigh": "ཁོང་ཁྲོ",
     "vicikicch": "ཐེ་ཚོམ", "uddhacc": "རྒོད་པ", "pasād": "དང་བ", "kusalamūl": "དགེ་བའི་རྩ་བ", "akusalamūl": "མི་དགེ་བའི་རྩ་བ"}


def gen(w):
    """w + genitive"""
    last = w.rstrip("་").split("་")[-1]
    end = last[-1]
    vowels = "ིེོུ"
    if end == "འ" or end in vowels or (len(last) == 1) or last[-1] == "ྱ":
        return w + "འི"
    if end in "གང":
        return w + "་གི"
    if end in "དབས":
        return w + "་ཀྱི"
    return w + "་གྱི"


def term(word):
    for stem in sorted(T, key=len, reverse=True):
        if word.startswith(stem) and len(word) - len(stem) <= 3:
            return T[stem]
    return None


def link(s):
    """'<a>paccayā[pi] <b> [<c>hetuk-|<c>sampayutt-] [<d>]' -> Tibetan"""
    w = s.split()
    if not w:
        return None
    m = re.fullmatch(r"(\w+?)paccayā(pi)?", w[0])
    if not m or not term(m[1]):
        return None
    cause = gen(term(m[1])) + "་རྐྱེན་གྱིས" + ("་ཀྱང" if m[2] else "")
    rest = w[1:]
    if not rest:
        return cause
    quoted = ""
    if rest[-1].endswith("ti") and not term(rest[-1]):
        rest[-1] = rest[-1][:-2]
        if rest[-1].endswith("n"):
            rest[-1] = rest[-1][:-1] + "ṃ"
        quoted = "་ཞེས་བྱ་བ"
    head = term(rest[0])
    if rest[0] in ("avijjālaṅgī",) or not head:
        return None
    qual, extra = "", ""
    for x in rest[1:]:
        q = re.fullmatch(r"(\w+?)(hetuk|sampayutt)(o|aṃ|ā)", x)
        if q and term(q[1]):
            qual = (gen(term(q[1])) + "་རྒྱུ་ཅན་གྱི་") if q[2] == "hetuk" else (term(q[1]) + "་དང་མཚུངས་པར་ལྡན་པའི་")
        elif term(x):
            extra = "་དང་" + term(x)
        else:
            return None
    return f"{cause}་{qual}{head}{extra}{quoted}"


Q = r"(?:tattha katam(?:o|ā|aṃ|e))"


def translate(s):
    m = re.fullmatch(Q + r" (.+)", s)
    if m:
        bo = link(m[1])
        if bo:
            return f"དེ་ལ་{bo}་གང་ཞེ་ན"
    m = re.fullmatch(r"(?:idaṃ vuccati|ayaṃ vuccati|ime vuccanti) (.+)", s)
    if m:
        bo = link(m[1])
        if bo:
            return f"འདི་ནི་{bo}་ཞེས་བྱའོ"
    m = re.fullmatch(r"tasmiṃ samaye (.+)", s)
    if m:
        bo = link(m[1])
        if bo:
            return f"དེའི་ཚེ་{bo}"
    m = re.fullmatch(r"ṭhapetvā (\w+)", s)
    if m and term(m[1]):
        return f"{term(m[1])}་མ་གཏོགས་པ"
    return link(s) or _read(s)


X = table("""
evametassa kevalassa dukkhakkhandhassa samudayo hoti|དེ་ལྟར་སྡུག་བསྔལ་གྱི་ཕུང་པོ་འབའ་ཞིག་པོ་འདི་འབྱུང་བར་འགྱུར
evametassa kevalassa dukkhakkhandhassa samudayo hotī|དེ་ལྟར་སྡུག་བསྔལ་གྱི་ཕུང་པོ་འབའ་ཞིག་པོ་འདི་འབྱུང་བར་འགྱུར
evametassa kevalassa dukkhakkhandhassa saṅgati hoti|དེ་ལྟར་སྡུག་བསྔལ་གྱི་ཕུང་པོ་འབའ་ཞིག་པོ་འདི་འཕྲད་པར་འགྱུར
evametesaṃ dhammānaṃ samudayo hoti|དེ་ལྟར་ཆོས་འདི་དག་འབྱུང་བར་འགྱུར
evametesaṃ dhammānaṃ samudayo hotī|དེ་ལྟར་ཆོས་འདི་དག་འབྱུང་བར་འགྱུར
evametesaṃ dhammānaṃ samudayo hotīti|དེ་ལྟར་ཆོས་འདི་དག་འབྱུང་བར་འགྱུར་རོ་ཞེས་བྱའོ
evametesaṃ dhammānaṃ saṅgati hoti|དེ་ལྟར་ཆོས་འདི་དག་འཕྲད་པར་འགྱུར
samāgamo hoti|འདུ་བར་འགྱུར
samodhānaṃ hoti|འཛོམས་པར་འགྱུར
pātubhāvo hoti|འབྱུང་བར་འགྱུར
tena vuccati|དེས་ན
paccayacatukkaṃ|རྐྱེན་གྱི་བཞི་ཚན་ནོ
hetucatukkaṃ|རྒྱུའི་བཞི་ཚན་ནོ
sampayuttacatukkaṃ|མཚུངས་ལྡན་གྱི་བཞི་ཚན་ནོ
aññamaññacatukkaṃ|ཕན་ཚུན་གྱི་བཞི་ཚན་ནོ
akusalaniddeso|མི་དགེ་བའི་བསྟན་པའོ
kusalaniddeso|དགེ་བའི་བསྟན་པའོ
abyākataniddeso|ལུང་དུ་མ་བསྟན་པའི་བསྟན་པའོ
avijjāmūlakakusalaniddeso|མ་རིག་པའི་རྩ་བ་ཅན་གྱི་དགེ་བའི་བསྟན་པའོ
kusalamūlakavipākaniddeso|དགེ་བའི་རྩ་བ་ཅན་གྱི་རྣམ་སྨིན་བསྟན་པའོ
akusalamūlakavipākaniddeso|མི་དགེ་བའི་རྩ་བ་ཅན་གྱི་རྣམ་སྨིན་བསྟན་པའོ
paṭiccasamuppādavibhaṅgo niṭṭhito|རྟེན་ཅིང་འབྲེལ་བར་འབྱུང་བ་རྣམ་པར་དབྱེ་བ་རྫོགས་སོ
puññābhisaṅkhāro|བསོད་ནམས་མངོན་པར་འདུ་བྱེད་པ
apuññābhisaṅkhāro|བསོད་ནམས་མིན་པ་མངོན་པར་འདུ་བྱེད་པ
āneñjābhisaṅkhāro|མི་གཡོ་བ་མངོན་པར་འདུ་བྱེད་པ
kāyasaṅkhāro|ལུས་ཀྱི་འདུ་བྱེད
vacīsaṅkhāro|ངག་གི་འདུ་བྱེད
cittasaṅkhāro|སེམས་ཀྱི་འདུ་བྱེད
tattha katamo puññābhisaṅkhāro|དེ་ལ་བསོད་ནམས་མངོན་པར་འདུ་བྱེད་པ་གང་ཞེ་ན
tattha katamo apuññābhisaṅkhāro|དེ་ལ་བསོད་ནམས་མིན་པ་མངོན་པར་འདུ་བྱེད་པ་གང་ཞེ་ན
tattha katamo āneñjābhisaṅkhāro|དེ་ལ་མི་གཡོ་བ་མངོན་པར་འདུ་བྱེད་པ་གང་ཞེ་ན
tattha katamo kāyasaṅkhāro|དེ་ལ་ལུས་ཀྱི་འདུ་བྱེད་གང་ཞེ་ན
kusalā cetanā kāmāvacarā rūpāvacarā dānamayā sīlamayā bhāvanāmayā|དགེ་བའི་སེམས་པ་འདོད་པ་ན་སྤྱོད་པ་དང་གཟུགས་ན་སྤྱོད་པ། སྦྱིན་པ་ལས་བྱུང་བ། ཚུལ་ཁྲིམས་ལས་བྱུང་བ། བསྒོམ་པ་ལས་བྱུང་བ
akusalā cetanā kāmāvacarā|འདོད་པ་ན་སྤྱོད་པའི་མི་དགེ་བའི་སེམས་པ
kusalā cetanā arūpāvacarā|གཟུགས་མེད་ན་སྤྱོད་པའི་དགེ་བའི་སེམས་པ
kāyasañcetanā kāyasaṅkhāro|ལུས་ཀྱི་སེམས་པ་ལུས་ཀྱི་འདུ་བྱེད
vacīsañcetanā vacīsaṅkhāro|ངག་གི་སེམས་པ་ངག་གི་འདུ་བྱེད
manosañcetanā cittasaṅkhāro|ཡིད་ཀྱི་སེམས་པ་སེམས་ཀྱི་འདུ་བྱེད
atthi nāmaṃ|མིང་ཡང་ཡོད
atthi rūpaṃ|གཟུགས་ཀྱང་ཡོད
cattāro mahābhūtā|འབྱུང་བ་ཆེན་པོ་བཞི
iti idañca nāmaṃ|དེ་ལྟར་འདི་ནི་མིང་དང་
idañca rūpaṃ|འདི་ནི་གཟུགས་སོ
cakkhusamphasso sotasamphasso ghānasamphasso|མིག་གི་འདུས་ཏེ་རེག་པ། རྣ་བའི་འདུས་ཏེ་རེག་པ། སྣའི་འདུས་ཏེ་རེག་པ
jivhāsamphasso kāyasamphasso manosamphasso|ལྕེའི་འདུས་ཏེ་རེག་པ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ། ཡིད་ཀྱི་འདུས་ཏེ་རེག་པ
bhavo duvidhena|སྲིད་པ་ནི་རྣམ་པ་གཉིས་ཏེ
atthi kammabhavo|ལས་ཀྱི་སྲིད་པ་ཡང་ཡོད
atthi upapattibhavo|སྐྱེ་བའི་སྲིད་པ་ཡང་ཡོད
kammabhavo|ལས་ཀྱི་སྲིད་པ
tattha katamo kammabhavo|དེ་ལ་ལས་ཀྱི་སྲིད་པ་གང་ཞེ་ན
sabbampi bhavagāmikammaṃ kammabhavo|སྲིད་པར་འགྲོ་བའི་ལས་ཐམས་ཅད་ཀྱང་ལས་ཀྱི་སྲིད་པའོ
upapattibhavo|སྐྱེ་བའི་སྲིད་པ
tattha katamo upapattibhavo|དེ་ལ་སྐྱེ་བའི་སྲིད་པ་གང་ཞེ་ན
kāmabhavo|འདོད་པའི་སྲིད་པ
rūpabhavo|གཟུགས་ཀྱི་སྲིད་པ
arūpabhavo|གཟུགས་མེད་ཀྱི་སྲིད་པ
saññābhavo|འདུ་ཤེས་ཅན་གྱི་སྲིད་པ
asaññābhavo|འདུ་ཤེས་མེད་པའི་སྲིད་པ
nevasaññānāsaññābhavo|འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་གྱི་སྲིད་པ
ekavokārabhavo|ཕུང་པོ་གཅིག་པའི་སྲིད་པ
catuvokārabhavo|ཕུང་པོ་བཞི་པའི་སྲིད་པ
pañcavokārabhavo|ཕུང་པོ་ལྔ་པའི་སྲིད་པ
iti ayañca kammabhavo|དེ་ལྟར་འདི་ནི་ལས་ཀྱི་སྲིད་པ་དང་
ayañca upapattibhavo|འདི་ནི་སྐྱེ་བའི་སྲིད་པའོ
atthi jarā|རྒ་བ་ཡང་ཡོད
atthi maraṇaṃ|འཆི་བ་ཡང་ཡོད
yā tesaṃ tesaṃ sattānaṃ tamhi tamhi sattanikāye jāti sañjāti okkanti abhinibbatti|སེམས་ཅན་དེ་དང་དེ་དག་གི་སེམས་ཅན་གྱི་རིས་དེ་དང་དེར་སྐྱེ་བ། ཡང་དག་པར་སྐྱེ་བ། འཇུག་པ། མངོན་པར་འགྲུབ་པ
khandhānaṃ pātubhāvo|ཕུང་པོ་རྣམས་འབྱུང་བ
āyatanānaṃ paṭilābho|སྐྱེ་མཆེད་རྣམས་ཐོབ་པ
yā tesaṃ tesaṃ sattānaṃ tamhi tamhi sattanikāye jarā jīraṇatā khaṇḍiccaṃ pāliccaṃ valittacatā āyuno saṃhāni indriyānaṃ paripāko|སེམས་ཅན་དེ་དང་དེ་དག་གི་སེམས་ཅན་གྱི་རིས་དེ་དང་དེར་རྒ་བ། རྒུད་པ་ཉིད། སོ་འགྲུལ་བ། སྐྲ་དཀར་བ། གཉེར་མ་འབྱུང་བ། ཚེ་འགྲིབ་པ། དབང་པོ་རྣམས་རྒས་པ
yā tesaṃ tesaṃ sattānaṃ tamhā tamhā sattanikāyā cuti cavanatā bhedo|སེམས་ཅན་དེ་དང་དེ་དག་སེམས་ཅན་གྱི་རིས་དེ་དང་དེ་ནས་འཆི་འཕོ་བ། འཕོ་བ་ཉིད། འཇིག་པ
antaradhānaṃ maccu maraṇaṃ kālakiriyā khandhānaṃ bhedo kaḷevarassa nikkhepo jīvitindriyassupacchedo|མི་སྣང་བར་འགྱུར་བ། འཆི་བདག འཆི་བ། དུས་བྱེད་པ། ཕུང་པོ་རྣམས་འཇིག་པ། ལུས་དོར་བ། སྲོག་གི་དབང་པོ་ཆད་པ
iti ayañca jarā|དེ་ལྟར་འདི་ནི་རྒ་བ་དང་
idañca maraṇaṃ|འདི་ནི་འཆི་བའོ
aññataraññatarena dukkhadhammena|སྡུག་བསྔལ་གྱི་ཆོས་གང་ཡང་རུང་བས
phuṭṭhassa soko socanā socitattaṃ antosoko antoparisoko cetaso parijjhāyanā domanassaṃ sokasallaṃ|རེག་པའི་མྱ་ངན། མྱ་ངན་བྱེད་པ། མྱ་ངན་དུ་གྱུར་པ་ཉིད། ནང་གི་མྱ་ངན། ནང་གི་ཡོངས་སུ་གདུང་བ། སེམས་ཡོངས་སུ་སྲེག་པ། ཡིད་མི་བདེ་བ། མྱ་ངན་གྱི་ཟུག་རྔུ
ayaṃ vuccati paridevo|འདི་ནི་སྨྲེ་སྔགས་འདོན་པ་ཞེས་བྱའོ
yaṃ cetasikaṃ asātaṃ|སེམས་ཀྱི་མི་སིམ་པ
cetasikaṃ dukkhaṃ|སེམས་ཀྱི་སྡུག་བསྔལ
cetosamphassajaṃ asātaṃ dukkhaṃ vedayitaṃ|སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི་མྱོང་བ
cetosamphassajā asātā dukkhā vedanā|སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི་ཚོར་བ
yaṃ cetasikaṃ asātaṃ cetasikaṃ dukkhaṃ cetosamphassajaṃ asātaṃ dukkhaṃ vedayitaṃ cetosamphassajā asātā dukkhā vedanā|སེམས་ཀྱི་མི་སིམ་པ། སེམས་ཀྱི་སྡུག་བསྔལ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི་མྱོང་བ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི་ཚོར་བ་གང་ཡིན་པ
yaṃ cetasikaṃ neva sātaṃ nāsātaṃ cetosamphassajaṃ adukkhamasukhaṃ vedayitaṃ|སེམས་ཀྱི་སིམ་པ་ཡང་མ་ཡིན་མི་སིམ་པ་ཡང་མ་ཡིན་པ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སྡུག་བསྔལ་ཡང་མིན་བདེ་བ་ཡང་མིན་པའི་མྱོང་བ
yaṃ cetasikaṃ neva sātaṃ nāsātaṃ cetosamphassajaṃ adukkhamasukhaṃ|སེམས་ཀྱི་སིམ་པ་ཡང་མ་ཡིན་མི་སིམ་པ་ཡང་མ་ཡིན་པ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སྡུག་བསྔལ་ཡང་མིན་བདེ་བ་ཡང་མིན་པ
vedayitaṃ cetosamphassajā adukkhamasukhā vedanā|མྱོང་བ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སྡུག་བསྔལ་ཡང་མིན་བདེ་བ་ཡང་མིན་པའི་ཚོར་བ་གང་ཡིན་པ
cetosamphassajā adukkhamasukhā vedanā|སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སྡུག་བསྔལ་ཡང་མིན་བདེ་བ་ཡང་མིན་པའི་ཚོར་བ་གང་ཡིན་པ
yaṃ kāyikaṃ sātaṃ kāyikaṃ sukhaṃ kāyasamphassajaṃ sātaṃ|ལུས་ཀྱི་སིམ་པ། ལུས་ཀྱི་བདེ་བ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སིམ་པ
sukhaṃ vedayitaṃ kāyasamphassajā sātā sukhā vedanā|བདེ་བའི་མྱོང་བ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སིམ་ཞིང་བདེ་བའི་ཚོར་བ་གང་ཡིན་པ
yaṃ kāyikaṃ asātaṃ kāyikaṃ dukkhaṃ|ལུས་ཀྱི་མི་སིམ་པ། ལུས་ཀྱི་སྡུག་བསྔལ
yā cetanā sañcetanā sañcetayitattaṃ|སེམས་པ། ཡང་དག་པར་སེམས་པ། བསམས་པར་གྱུར་པ་ཉིད་གང་ཡིན་པ
yaṃ cittaṃ mano mānasaṃ hadayaṃ paṇḍaraṃ mano manāyatanaṃ manindriyaṃ viññāṇaṃ|སེམས་དང་ཡིད་དང་ཡིད་ཀྱི་རང་བཞིན་དང་སྙིང་དང་དཀར་བ། ཡིད། ཡིད་ཀྱི་སྐྱེ་མཆེད། ཡིད་ཀྱི་དབང་པོ། རྣམ་པར་ཤེས་པ་གང་ཡིན་པ
yaṃ cittaṃ mano mānasaṃ hadayaṃ paṇḍaraṃ mano manāyatanaṃ manindriyaṃ viññāṇaṃ viññāṇakkhandho tajjāmanoviññāṇadhātu|སེམས་དང་ཡིད་དང་ཡིད་ཀྱི་རང་བཞིན་དང་སྙིང་དང་དཀར་བ། ཡིད། ཡིད་ཀྱི་སྐྱེ་མཆེད། ཡིད་ཀྱི་དབང་པོ། རྣམ་པར་ཤེས་པ། རྣམ་པར་ཤེས་པའི་ཕུང་པོ། དེ་དང་འཚམ་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་གང་ཡིན་པ
yaṃ cittaṃ mano mānasaṃ|སེམས་དང་ཡིད་དང་ཡིད་ཀྱི་རང་བཞིན་གང་ཡིན་པ
yo phasso phusanā samphusanā samphusitattaṃ|རེག་པ། རེག་པར་བྱེད་པ། ཀུན་ཏུ་རེག་པར་བྱེད་པ། ཡང་དག་པར་རེག་པར་གྱུར་པ་ཉིད་གང་ཡིན་པ
yā tesaṃ tesaṃ dhammānaṃ jāti sañjāti nibbatti abhinibbatti pātubhāvo|ཆོས་དེ་དང་དེ་དག་གི་སྐྱེ་བ། ཡང་དག་པར་སྐྱེ་བ། འགྲུབ་པ། མངོན་པར་འགྲུབ་པ། འབྱུང་བ་གང་ཡིན་པ
yā tesaṃ tesaṃ dhammānaṃ jāti sañjāti nibbatti abhinibbati pātubhāvo|ཆོས་དེ་དང་དེ་དག་གི་སྐྱེ་བ། ཡང་དག་པར་སྐྱེ་བ། འགྲུབ་པ། མངོན་པར་འགྲུབ་པ། འབྱུང་བ་གང་ཡིན་པ
yā tesaṃ tesaṃ dhammānaṃ jarā jīraṇatā āyuno saṃhāni|ཆོས་དེ་དང་དེ་དག་གི་རྒ་བ། རྒུད་པ་ཉིད། ཚེ་འགྲིབ་པ་གང་ཡིན་པ
yo tesaṃ tesaṃ dhammānaṃ khayo vayo bhedo paribhedo aniccatā antaradhānaṃ|ཆོས་དེ་དང་དེ་དག་གི་ཟད་པ། འཇིག་པ། ཞིག་པ། ཡོངས་སུ་ཞིག་པ། མི་རྟག་པ་ཉིད། མི་སྣང་བར་འགྱུར་བ་གང་ཡིན་པ
cakkhāyatanassa upacayo|མིག་གི་སྐྱེ་མཆེད་ཉེ་བར་སོགས་པ
sotāyatanassa upacayo|རྣ་བའི་སྐྱེ་མཆེད་ཉེ་བར་སོགས་པ
ghānāyatanassa upacayo|སྣའི་སྐྱེ་མཆེད་ཉེ་བར་སོགས་པ
jivhāyatanassa upacayo|ལྕེའི་སྐྱེ་མཆེད་ཉེ་བར་སོགས་པ
kāyāyatanassa upacayo|ལུས་ཀྱི་སྐྱེ་མཆེད་ཉེ་བར་སོགས་པ
yaṃ rūpaṃ nissāya manoviññāṇadhātu vattati|གཟུགས་གང་ལ་བརྟེན་ནས་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་འཇུག་པ
yañca rūpaṃ nissāya manoviññāṇadhātu vattati|གཟུགས་གང་ལ་བརྟེན་ནས་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་འཇུག་པ་དང་
nāmarūpaṃ|མིང་གཟུགས
nāmasampayuttaṃ|མིང་དང་མཚུངས་པར་ལྡན་པ
tattha katamo saṅkhāro|དེ་ལ་འདུ་བྱེད་གང་ཞེ་ན
saṅkhāro|འདུ་བྱེད
kusalamūlā|དགེ་བའི་རྩ་བ་རྣམས
tattha katame kusalamūlā|དེ་ལ་དགེ་བའི་རྩ་བ་རྣམས་གང་ཞེ་ན
yo cittassa adhimokkho adhimuccanā tadadhimuttatā|སེམས་ཀྱི་མོས་པ། རབ་ཏུ་མོས་པ། དེ་ལ་མོས་པ་ཉིད་གང་ཡིན་པ
yo alobho alubbhanā alubbhitattaṃ asārāgo asārajjanā asārajjitattaṃ anabhijjhā alobho kusalamūlaṃ|མ་ཆགས་པ། མི་ཆགས་པ། མ་ཆགས་པ་ཉིད། ཀུན་ཏུ་མ་ཆགས་པ། ཀུན་ཏུ་མི་ཆགས་པ། ཀུན་ཏུ་མ་ཆགས་པ་ཉིད། བརྣབ་སེམས་མེད་པ། མ་ཆགས་པ་དགེ་བའི་རྩ་བ་གང་ཡིན་པ
yā kaṅkhā kaṅkhāyanā kaṅkhāyitattaṃ vimati vicikicchā dveḷhakaṃ dvidhāpatho saṃsayo anekaṃsaggāho āsappanā|སོམ་ཉི། སོམ་ཉི་བྱེད་པ། སོམ་ཉིར་གྱུར་པ་ཉིད། ཡིད་གཉིས། ཐེ་ཚོམ། གཉིས་སུ་འཛིན་པ། ལམ་གྱི་སུམ་མདོ། དོགས་པ། མཐའ་གཅིག་ཏུ་མི་འཛིན་པ། ཀུན་ཏུ་འཐེམ་པ
parisappanā apariyogāhaṇā chambhitattaṃ cittassa manovilekho|ཡོངས་སུ་འཐེམ་པ། གཏིང་དཔོགས་པར་མི་བྱེད་པ། སེམས་རེངས་པ། ཡིད་ལ་བརྐོས་པ་གང་ཡིན་པ
avijjālaṅgī moho akusamūlaṃ|མ་རིག་པའི་སྒོ་གཏན། གཏི་མུག་མི་དགེ་བའི་རྩ་བ
yaṃ yaṃ vā panārabbha|ཡང་ན་གང་དང་གང་ལ་དམིགས་ནས
""")

# arising of resultant and functional consciousness
SENSE = {"cakkhuviññāṇaṃ": "མིག་གི་རྣམ་པར་ཤེས་པ", "sotaviññāṇaṃ": "རྣ་བའི་རྣམ་པར་ཤེས་པ"}
for kamma, kb in [("kāmāvacarassa kusalassa kammassa", "འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་ལས"), ("akusalassa kammassa", "མི་དགེ་བའི་ལས")]:
    head = f"yasmiṃ samaye {kamma} katattā upacitattā"
    bo = f"གང་གི་ཚེ་{kb}་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པའི་"
    for p, b in SENSE.items():
        X[f"{head} vipākaṃ {p} uppannaṃ hoti"] = f"{bo}{b}་སྐྱེས་པ་ཡིན་པ"
    X[f"{head} vipākā manoviññāṇadhātu uppannā"] = f"{bo}ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་སྐྱེས་པ"
F = "manoviññāṇadhātu uppannā hoti kiriyā neva kusalā nākusalā na ca kammavipākā"
FB = "བྱ་བའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་དགེ་བའང་མ་ཡིན་མི་དགེ་བའང་མ་ཡིན་ལས་ཀྱི་རྣམ་སྨིན་ཡང་མ་ཡིན་པ"
X["yasmiṃ samaye arūpāvacaraṃ jhānaṃ bhāveti kiriyaṃ neva kusalaṃ nākusalaṃ na ca kammavipākaṃ"] = "གང་གི་ཚེ་གཟུགས་མེད་ན་སྤྱོད་པའི་བསམ་གཏན་བྱ་བ་དགེ་བའང་མ་ཡིན་མི་དགེ་བའང་མ་ཡིན་ལས་ཀྱི་རྣམ་སྨིན་ཡང་མ་ཡིན་པ་སྒོམ་པ"
X["diṭṭhadhammasukhavihāraṃ sabbaso ākiñcaññāyatanaṃ samatikkamma nevasaññānāsaññāyatanasaññāsahagataṃ sukhassa ca pahānā"] = "མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པ་སྟེ། ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད་ཀུན་ཏུ་ཡང་དག་པར་འདས་ནས་འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད་ཀྱི་འདུ་ཤེས་དང་ལྡན་ཞིང་། བདེ་བ་ཡང་སྤངས་པ"
OBJ = {"rūpārammaṇ": "གཟུགས་ལ་དམིགས་པ", "saddārammaṇ": "སྒྲ་ལ་དམིགས་པ", "gandhārammaṇ": "དྲི་ལ་དམིགས་པ", "rasārammaṇ": "རོ་ལ་དམིགས་པ",
       "phoṭṭhabbārammaṇ": "རེག་བྱ་ལ་དམིགས་པ", "dhammārammaṇ": "ཆོས་ལ་དམིགས་པ"}
LEX = dict(SYN)
for stem, bo in OBJ.items():
    for e in ("aṃ", "ā"):
        LEX[f"{stem}{e} vā"] = bo + "འམ"
        LEX[f"{stem}{e}"] = bo
for e in ("aṃ", "ā"):
    LEX["somanassasahagat" + e] = "ཡིད་བདེ་བ་དང་ལྷན་ཅིག་འབྱུང་བ"
    LEX["upekkhāsahagat" + e] = "བཏང་སྙོམས་དང་ལྷན་ཅིག་འབྱུང་བ"
    LEX["domanassasahagat" + e] = "ཡིད་མི་བདེ་བ་དང་ལྷན་ཅིག་འབྱུང་བ"
LEX.update({"diṭṭhigatavippayuttaṃ": "ལྟ་བར་གྱུར་པ་དང་མི་ལྡན་པ", "paṭighasampayuttaṃ": "ཁོང་ཁྲོ་དང་མཚུངས་པར་ལྡན་པ",
            "ñāṇasampayuttaṃ": "ཡེ་ཤེས་དང་མཚུངས་པར་ལྡན་པ", "ñāṇavippayuttaṃ": "ཡེ་ཤེས་དང་མི་ལྡན་པ",
            "sasaṅkhārena": "འདུ་བྱེད་དང་བཅས་པས", "vā": "ཡང་ན", "yaṃ yaṃ vā panārabbha": "ཡང་ན་གང་དང་གང་ལ་དམིགས་ནས",
            F: FB, "manodhātu uppannā hoti": "ཡིད་ཀྱི་ཁམས་སྐྱེས་པ་ཡིན་པ", "manoviññāṇadhātu uppannā hoti": "ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་སྐྱེས་པ་ཡིན་པ",
            "hoti": "ཡིན་པ"})
_read = reader(LEX)

X["yo rāgo sārāgo anunayo anurodho nandī nandirāgo cittassa sārāgo"] = "འདོད་ཆགས། ཀུན་ཏུ་ཆགས་པ། རྗེས་སུ་ཆགས་པ། རྗེས་སུ་འཐུན་པ། དགའ་བ། དགའ་བའི་འདོད་ཆགས། སེམས་ཀྱི་ཀུན་ཏུ་ཆགས་པ་གང་ཡིན་པ"
X["saṅkhārapaccayā viññāṇaṃ saṅkhārahetukaṃ viññāṇapaccayā nāmarūpaṃ"] = "འདུ་བྱེད་ཀྱི་རྐྱེན་གྱིས་འདུ་བྱེད་ཀྱི་རྒྱུ་ཅན་གྱི་རྣམ་པར་ཤེས་པ། རྣམ་པར་ཤེས་པའི་རྐྱེན་གྱིས་མིང་གཟུགས"
X["viññāṇahetukaṃ"] = "རྣམ་པར་ཤེས་པའི་རྒྱུ་ཅན"
X["ayaṃ vuccati saṅkhāro"] = "འདི་ནི་འདུ་བྱེད་ཅེས་བྱའོ"
X["ayaṃ vuccati jarā"] = "འདི་ནི་རྒ་བ་ཞེས་བྱའོ"
X["tena vuccati evametassa kevalassa dukkhakkhandhassa samudayo hotī"] = "དེས་ན་དེ་ལྟར་སྡུག་བསྔལ་གྱི་ཕུང་པོ་འབའ་ཞིག་པོ་འདི་འབྱུང་བར་འགྱུར་རོ་ཞེས་བྱའོ"
for t, b in [("somanassasahagatā", "ཡིད་བདེ་བ"), ("upekkhāsahagatā", "བཏང་སྙོམས")]:
    X[f"manoviññāṇadhātu uppannā hoti kiriyā neva kusalā nākusalā na ca kammavipākā {t} rūpārammaṇā vā"] = f"{FB}་{b}་དང་ལྷན་ཅིག་འབྱུང་བ། གཟུགས་ལ་དམིགས་པའམ་སྐྱེས་པ་ཡིན་པ"
