"""Chapter 12: absorption (jhana)."""
from lex import table

HEADS = {"2-12-1-1-0": "མངོན་པ།", "2-12-2-1-0": "གཟུགས་ན་སྤྱོད་པའི་དགེ་བ།", "2-12-2-2-0": "གཟུགས་མེད་ན་སྤྱོད་པའི་དགེ་བ།",
         "2-12-2-3-0": "འཇིག་རྟེན་ལས་འདས་པའི་དགེ་བ།", "2-12-2-4-0": "གཟུགས་ན་སྤྱོད་པའི་རྣམ་སྨིན།",
         "2-12-2-5-0": "གཟུགས་མེད་ན་སྤྱོད་པའི་རྣམ་སྨིན།", "2-12-2-6-0": "འཇིག་རྟེན་ལས་འདས་པའི་རྣམ་སྨིན།",
         "2-12-2-7-0": "གཟུགས་དང་གཟུགས་མེད་ན་སྤྱོད་པའི་བྱ་བ།"}
GONE = "ཞི་བ། ཉེ་བར་ཞི་བ། རྣམ་པར་ཞི་བ། ནུབ་པ"
GONE2 = "རབ་ཏུ་ནུབ་པ། བཅོམ་པ། རྣམ་པར་བཅོམ་པ། བསྐམས་པ། རྣམ་པར་བསྐམས་པ། མཐར་བྱས་པ"
GOT = "རྙེད་པ། སོ་སོར་རྙེད་པ། ཐོབ་པ། ཡང་དག་པར་ཐོབ་པ། རེག་པ། མངོན་སུམ་དུ་བྱ་བ། བསྒྲུབ་པ་གང་ཡིན་པ"
CLEAN = "སྦྱོང་། རྣམ་པར་སྦྱོང་། ཡོངས་སུ་སྦྱོང་། འགྲོལ། རྣམ་པར་འགྲོལ། ཡོངས་སུ་འགྲོལ་བར་བྱེད"
FREQ = "བཏང་བ། བསྐྱུགས་པ། གྲོལ་བ། སྤངས་པའི་ཕྱིར"
X = {}
X["ti santā honti samitā vūpasantā atthaṅgatā abbhatthaṅgatā"] = GONE
X["santā honti samitā vūpasantā atthaṅgatā abbhatthaṅgatā"] = GONE + "། རབ་ཏུ་ནུབ་པ"
X["santā hoti samitā vūpasantā atthaṅgatā abbhatthaṅgatā appitā byappitā sositā visositā byantīkatā"] = GONE + "། " + GONE2 + "་ཡིན"

ACT = [("abhikkante paṭikkante", "སོང་བ་དང་ལོག་པ་ལ"), ("ālokite vilokite", "མདུན་དུ་བལྟས་པ་དང་ཟུར་དུ་བལྟས་པ་ལ"),
       ("samiñjite pasārite", "བསྐུམ་པ་དང་བརྐྱང་བ་ལ"), ("saṅghāṭipattacīvaradhāraṇe", "སྣམ་སྦྱར་དང་ལྷུང་བཟེད་དང་ཆོས་གོས་འཆང་བ་ལ"),
       ("asite pīte khāyite sāyite", "ཟོས་པ་དང་འཐུངས་པ་དང་བཅའ་བ་དང་མྱངས་པ་ལ"), ("uccārapassāvakamme", "བཤང་གཅི་བྱེད་པ་ལ"),
       ("gate ṭhite nisinne sutte jāgarite bhāsite tuṇhībhāve", "འགྲོ་བ་དང་འགྲེང་བ་དང་འདུག་པ་དང་ཉལ་བ་དང་སད་པ་དང་སྨྲ་བ་དང་མི་སྨྲ་བ་ལ")]
for p, b in ACT:
    X[f"{p} sampajānakārī hoti"] = b + "་ཤེས་བཞིན་དུ་བྱེད་པ་ཡིན"
    X[f"{p} sato sampajānakārī hoti"] = b + "་དྲན་པ་དང་ཤེས་བཞིན་དུ་བྱེད་པ་ཡིན"
X["so abhikkante paṭikkante sampajānakārī hoti"] = "དེ་སོང་བ་དང་ལོག་པ་ལ་ཤེས་བཞིན་དུ་བྱེད་པ་ཡིན"
X["gate ṭhite nisinne sutte jāgarite bhāsite tuṇhībhāve sato sampajānakārī hotīti"] = ACT[-1][1] + "་དྲན་པ་དང་ཤེས་བཞིན་དུ་བྱེད་པ་ཡིན་ཞེས་བྱ་བ་ནི"
for v, b in [("abhikkamati", "འགྲོ"), ("paṭikkamati", "ལྡོག"), ("āloketi", "མདུན་དུ་ལྟ"), ("viloketi", "ཟུར་དུ་ལྟ"),
             ("samiñjeti", "བསྐུམ"), ("pasāreti", "བརྐྱང")]:
    X[f"sato sampajāno {v}"] = f"དྲན་པ་དང་ཤེས་བཞིན་དུ་{b}"
    X[f"idha bhikkhu sato sampajāno {v}"] = f"འདི་ན་དགེ་སློང་དྲན་པ་དང་ཤེས་བཞིན་དུ་{b}"
    X[f"evaṃ bhikkhu sato sampajāno {v}"] = f"དེ་ལྟར་དགེ་སློང་དྲན་པ་དང་ཤེས་བཞིན་དུ་{b}"
X["sato sampajānakārī hoti"] = "དྲན་པ་དང་ཤེས་བཞིན་དུ་བྱེད་པ་ཡིན"

for p, b in [("mañcopi", "ཁྲི"), ("pīṭhampi", "སྟེགས་བུ"), ("bhisipi", "སྟན་འབོལ"), ("bibbohanampi", "སྔས"), ("vihāropi", "གཙུག་ལག་ཁང་"),
             ("aḍḍhayogopi", "ཁང་བཟང་ཕྱེད་པ"), ("pāsādopi", "ཁང་བཟང་"), ("aṭṭopi", "མཁར་ཁང་"), ("māḷopi", "ཁང་ཟླུམ"), ("leṇampi", "ཕུག་པ"),
             ("guhāpi", "རི་ཕུག"), ("rukkhamūlampi", "ཤིང་དྲུང་"), ("veḷugumbopi", "སྨྱུག་ཚལ")]:
    X[f"{p} senāsanaṃ"] = f"{b}་ཡང་གནས་མལ་ཡིན"
for p, b in [("pabbatoyeva pabbato", "རི་ཉིད་རིའོ"), ("kandarāyeva kandarā", "རི་སུལ་ཉིད་རི་སུལ་ལོ"), ("giriguhāyeva giriguhā", "རི་ཕུག་ཉིད་རི་ཕུག་གོ"),
             ("susānaṃyeva susānaṃ", "དུར་ཁྲོད་ཉིད་དུར་ཁྲོད་དོ"), ("abbhokāsoyeva abbhokāso", "བླ་གབ་མེད་པ་ཉིད་བླ་གབ་མེད་པའོ"),
             ("palālapuñjoyeva palālapuñjo", "སོག་ཕུང་ཉིད་སོག་ཕུང་ངོ")]:
    X[p] = b
for p, b in [("dūrānametaṃ", "ཐག་རིང་པོའི"), ("vanasaṇḍānametaṃ", "ནགས་ཚལ་ཆེན་པོའི"), ("bhīsanakānametaṃ", "འཇིགས་སུ་རུང་བའི"),
             ("salomahaṃsānametaṃ", "བ་སྤུ་ལྡང་བའི"), ("pariyantānametaṃ", "མཐའི"), ("na manussūpacārānametaṃ", "མི་རྒྱུ་བ་མེད་པའི"),
             ("durabhisambhavānametaṃ", "གནས་དཀའ་བའི")]:
    X[f"nti {p} senāsanānaṃ adhivacanaṃ"] = f"ཞེས་བྱ་བ་ནི་{b}་གནས་མལ་འདི་དག་གི་ཚིག་བླ་དྭགས་སོ"
W = {"appasaddaṃ": "སྒྲ་ཉུང་བ", "appanigghosaṃ": "ཅ་ཅོ་ཉུང་བ", "vijanavātaṃ": "སྐྱེ་བོའི་རླངས་པ་དང་བྲལ་བ",
     "manussarāhasseyyakaṃ": "མི་རྣམས་ཀྱི་དབེན་གནས་སུ་རུང་བ", "paṭisallānasāruppaṃ": "ནང་དུ་ཡང་དག་འཇོག་ལ་འཚམ་པ"}
keys = list(W)
for a, b in zip(keys, keys[1:]):
    X[f"yadeva taṃ {a} tadeva taṃ {b}"] = f"{W[a]}་དེ་གང་ཡིན་པ་དེ་ཉིད་{W[b]}་དེའོ"
for p, b in [("sekkho", "སློབ་པ"), ("asekkho", "མི་སློབ་པ"), ("nevasekkhanāsekkho", "སློབ་པའང་མིན་མི་སློབ་པའང་མིན་པ"), ("aggo", "མཆོག"),
             ("bhadro", "བཟང་པོ"), ("maṇḍo", "སྙིང་ཁུ"), ("sāro", "སྙིང་པོ")]:
    X[f"{p} bhikkhu"] = f"{b}་ནི་དགེ་སློང་ངོ"

# absorption / formless attainments
for n, num, b in [("paṭhama", "paṭhamaṃ", "དང་པོ"), ("dutiya", "dutiyaṃ", "གཉིས་པ"), ("tatiya", "tatiyaṃ", "གསུམ་པ"), ("catuttha", "catutthaṃ", "བཞི་པ")]:
    X[n] = b + "་ཞེས་བྱ་བ"
    X[f"nti gaṇanānupubbatā {num}"] = f"ནི་གྲངས་ཀྱི་གོ་རིམ་གྱིས་{b}འོ"
    X[f"idaṃ {num} samāpajjatīti {num}"] = f"འདི་{b}ར་སྙོམས་པར་འཇུག་པས་{b}འོ"
    gen = n + "ssa"
    X[f"ti yo {gen} jhānassa lābho paṭilābho patti sampatti phusanā sacchikiriyā upasampadā"] = f"ཞེས་བྱ་བ་ནི་བསམ་གཏན་{b}་{GOT}"
    X[f"tattha katamaṃ {num} jhānaṃ"] = f"དེ་ལ་བསམ་གཏན་{b}་གང་ཞེ་ན"
for p, b in [("ākāsānañcāyatan", "ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད"), ("viññāṇañcāyatan", "རྣམ་ཤེས་མཐའ་ཡས་སྐྱེ་མཆེད"),
             ("ākiñcaññāyatan", "ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད"), ("nevasaññānāsaññāyatan", "འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད")]:
    full = f"ནི་{b}་ལ་སྙོམས་པར་ཞུགས་པའམ། དེར་སྐྱེས་པའམ། མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་རྣམས་སོ"
    X[p + "a"] = b + "་ཅེས་བྱ་བ"
    X[f"nti {p}aṃ samāpannassa vā upapannassa vā diṭṭhadhammasukhavihārissa vā cittacetasikā dhammā"] = full
    X[f"nti {p}aṃ samāpannassa vā"] = f"ནི་{b}་ལ་སྙོམས་པར་ཞུགས་པའམ"
    X[f"ti yo {p}assa lābho paṭilābho patti sampatti phusanā sacchikiriyā upasampadā"] = f"ཞེས་བྱ་བ་ནི་{b}་{GOT}"
    X[f"sabbaso {p}aṃ samatikkammā"] = f"རྣམ་པ་ཐམས་ཅད་དུ་{b}་ལས་ཡང་དག་པར་འདས་ཏེ"
    X[f"ti imaṃ {p}aṃ atikkanto hoti vītikkanto samatikkanto"] = f"ཞེས་བྱ་བ་ནི་{b}་འདི་ལས་འདས། རྣམ་པར་འདས། ཡང་དག་པར་འདས་པ་ཡིན"

LOK = "འདི་ན་དགེ་སློང་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བ་དང་ས་དང་པོ་ཐོབ་པའི་ཕྱིར་སྒོམ་པ་ན"
RUP = "འདི་ན་དགེ་སློང་གང་གི་ཚེ་གཟུགས་སུ་སྐྱེ་བའི་ལམ་སྒོམ་པ་ན་"
LK = "idha bhikkhu yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya paṭhamāya bhūmiyā pattiyā "
RK = "idha bhikkhu yasmiṃ samaye rūpūpapattiyā maggaṃ bhāveti "
X[LK + "pītiyā ca"] = LOK + "་དགའ་བའི་ཡང་"
X[LK + "sukhassa"] = LOK + "་བདེ་བའང་"
X["virāgā"] = "འདོད་ཆགས་དང་བྲལ་བའི་ཕྱིར"
X["ca pahānā"] = "སྤངས་པའི་ཕྱིར"
for p, b in [("vivicceva kāmehi", "འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད"), ("vivicceva kāmehi vivicca akusalehi", "འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད། མི་དགེ་བ་ལས་དབེན་པ"),
             ("vitakkavicārānaṃ vūpasamā", "རྟོག་པ་དང་དཔྱོད་པ་ཉེ་བར་ཞི་བའི་ཕྱིར"), ("pītiyā ca virāgā", "དགའ་བའི་འདོད་ཆགས་དང་ཡང་བྲལ་བའི་ཕྱིར"),
             ("sukhassa ca pahānā", "བདེ་བའང་སྤངས་པ")]:
    X[RK + p] = RUP + b
X["idha bhikkhu yasmiṃ samaye arūpūpapattiyā maggaṃ bhāveti sabbaso ākiñcaññāyatanaṃ samatikkamma"] = \
    "འདི་ན་དགེ་སློང་གང་གི་ཚེ་གཟུགས་མེད་དུ་སྐྱེ་བའི་ལམ་སྒོམ་པ་ན་རྣམ་པ་ཐམས་ཅད་དུ་ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད་ལས་ཡང་དག་པར་འདས་ཏེ"
for p, b in [("rūpāvacaraṃ", "གཟུགས"), ("arūpāvacaraṃ", "གཟུགས་མེད")]:
    X[f"idha bhikkhu yasmiṃ samaye {p} jhānaṃ bhāveti kiriyaṃ neva kusalaṃ nākusalaṃ na ca"] = \
        f"འདི་ན་དགེ་སློང་གང་གི་ཚེ་{b}་ན་སྤྱོད་པའི་བསམ་གཏན་བྱ་བ། དགེ་བའང་མིན་མི་དགེ་བའང་མིན་པ"

X.update(table("""
idha bhikkhu pātimokkhasaṃvarasaṃvuto viharati|འདི་ན་དགེ་སློང་སོ་སོར་ཐར་པའི་སྡོམ་པས་བསྡམས་ཏེ་གནས
ācāragocarasampanno|ཆོ་ག་དང་སྤྱོད་ཡུལ་ཕུན་སུམ་ཚོགས་པ
aṇumattesu vajjesu bhayadassāvī|ཁ་ན་མ་ཐོ་བ་ཕྲ་མོ་རྣམས་ལ་འཇིགས་པར་ལྟ་བ
samādāya sikkhati sikkhāpadesu indriyesu guttadvāro bhojane mattaññū pubbarattāpararattaṃ|བསླབ་པའི་གཞི་རྣམས་ཡང་དག་པར་བླངས་ཏེ་སློབ། དབང་པོའི་སྒོ་བསྲུངས་པ། ཟས་ཀྱི་ཚོད་རིག་པ། ནམ་གྱི་སྟོད་དང་སྨད་ལ
jāgariyānuyogamanuyutto sātaccaṃ nepakkaṃ bodhipakkhikānaṃ dhammānaṃ bhāvanānuyogamanuyutto|མི་ཉལ་བའི་རྣལ་འབྱོར་ལ་བརྩོན་པ། རྒྱུན་མི་ཆད་ཅིང་རྟོག་པ་གྲུང་བས་བྱང་ཆུབ་ཀྱི་ཕྱོགས་ཀྱི་ཆོས་རྣམས་བསྒོམ་པའི་རྣལ་འབྱོར་ལ་བརྩོན་པ
so vivittaṃ senāsanaṃ bhajati araññaṃ rukkhamūlaṃ pabbataṃ kandaraṃ giriguhaṃ susānaṃ vanapatthaṃ|དེས་དབེན་པའི་གནས་མལ་བསྟེན་ཏེ། དགོན་པ། ཤིང་དྲུང་། རི། རི་སུལ། རི་ཕུག དུར་ཁྲོད། ནགས་ཁྲོད
abbhokāsaṃ palālapuñjaṃ appasaddaṃ appanigghosaṃ vijanavātaṃ manussarāhasseyyakaṃ paṭisallānasāruppaṃ|བླ་གབ་མེད་པ། སོག་ཕུང་། སྒྲ་ཉུང་བ། ཅ་ཅོ་ཉུང་བ། སྐྱེ་བོའི་རླངས་པ་དང་བྲལ་བ། མི་རྣམས་ཀྱི་དབེན་གནས་སུ་རུང་བ། ནང་དུ་ཡང་དག་འཇོག་ལ་འཚམ་པའོ
so araññagato vā rukkhamūlagato vā suññāgāragato vā nisīdati pallaṅkaṃ ābhujitvā ujuṃ kāyaṃ paṇidhāya parimukhaṃ satiṃ upaṭṭhapetvā|དེ་དགོན་པར་སོང་བའམ། ཤིང་དྲུང་དུ་སོང་བའམ། ཁང་སྟོང་དུ་སོང་སྟེ་སྐྱིལ་མོ་ཀྲུང་བཅས། ལུས་དྲང་པོར་བསྲང་། དྲན་པ་མངོན་དུ་ཉེ་བར་བཞག་ནས་འདུག
so abhijjhaṃ loke pahāya vigatābhijjhena cetasā viharati|དེ་འཇིག་རྟེན་ལ་བརྣབ་སེམས་སྤངས་ཏེ་བརྣབ་སེམས་དང་བྲལ་བའི་སེམས་ཀྱིས་གནས
abhijjhāya cittaṃ parisodheti|བརྣབ་སེམས་ལས་སེམས་ཡོངས་སུ་སྦྱོང
byāpādapadosaṃ pahāya abyāpannacitto viharati sabbapāṇabhūtahitānukampī|གནོད་སེམས་དང་སྡང་བ་སྤངས་ཏེ་གནོད་སེམས་མེད་པའི་སེམས་དང་ལྡན་ཞིང་སྲོག་ཆགས་འབྱུང་པོ་ཐམས་ཅད་ལ་ཕན་པ་དང་སྙིང་བརྩེ་བས་གནས
byāpādapadosā cittaṃ parisodheti|གནོད་སེམས་དང་སྡང་བ་ལས་སེམས་ཡོངས་སུ་སྦྱོང
thinamiddhaṃ pahāya vigatathinamiddho viharati ālokasaññī sato sampajāno|རྨུགས་པ་དང་གཉིད་སྤངས་ཏེ་རྨུགས་པ་དང་གཉིད་དང་བྲལ་བ། སྣང་བའི་འདུ་ཤེས་དང་ལྡན་པ། དྲན་པ་དང་ཤེས་བཞིན་དང་ལྡན་པར་གནས
thinamiddhā cittaṃ parisodheti|རྨུགས་པ་དང་གཉིད་ལས་སེམས་ཡོངས་སུ་སྦྱོང
uddhaccakukkuccaṃ pahāya anuddhato viharati ajjhattaṃ vūpasantacitto|རྒོད་པ་དང་འགྱོད་པ་སྤངས་ཏེ་མི་རྒོད་པར་ནང་དུ་སེམས་རབ་ཏུ་ཞི་བར་གནས
uddhaccakukkuccā cittaṃ parisodheti|རྒོད་པ་དང་འགྱོད་པ་ལས་སེམས་ཡོངས་སུ་སྦྱོང
vicikicchaṃ pahāya tiṇṇavicikiccho viharati akathaṃkathī kusalesu dhammesu|ཐེ་ཚོམ་སྤངས་ཏེ་ཐེ་ཚོམ་ལས་བརྒལ་བ། དགེ་བའི་ཆོས་རྣམས་ལ་ཅི་ཡིན་སྙམ་པ་མེད་པར་གནས
vicikicchāya cittaṃ parisodheti|ཐེ་ཚོམ་ལས་སེམས་ཡོངས་སུ་སྦྱོང
so ime pañca nīvaraṇe pahāya cetaso upakkilese paññāya dubbalīkaraṇe vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṃ|དེ་སེམས་ཀྱི་ཉེ་བའི་ཉོན་མོངས་པ་དང་ཤེས་རབ་སྟོབས་ཆུང་དུ་བྱེད་པའི་སྒྲིབ་པ་ལྔ་པོ་འདི་དག་སྤངས་ཏེ་འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད། མི་དགེ་བའི་ཆོས་རྣམས་ལས་དབེན་པ། རྟོག་པ་དང་བཅས་པ
vitakkavicārānaṃ vūpasamā ajjhattaṃ|རྟོག་པ་དང་དཔྱོད་པ་ཉེ་བར་ཞི་བའི་ཕྱིར་ནང་
sampasādanaṃ cetaso ekodibhāvaṃ avitakkaṃ avicāraṃ samādhijaṃ pītisukhaṃ dutiyaṃ jhānaṃ upasampajja viharati|རབ་ཏུ་དང་བ། སེམས་རྒྱུན་གཅིག་ཏུ་གྱུར་པ། རྟོག་པ་མེད་པ། དཔྱོད་པ་མེད་པ། ཏིང་ངེ་འཛིན་ལས་སྐྱེས་པའི་དགའ་བ་དང་བདེ་བ་ཅན་གྱི་བསམ་གཏན་གཉིས་པ་ཉེ་བར་བསྒྲུབས་ཏེ་གནས
sukhassa ca pahānā dukkhassa ca|བདེ་བའང་སྤངས་པ་དང་སྡུག་བསྔལ་ཡང་
pahānā pubbeva somanassadomanassānaṃ atthaṅgamā adukkhamasukhaṃ upekkhāsatipārisuddhiṃ catutthaṃ jhānaṃ upasampajja viharati|སྤངས་པ། ཡིད་བདེ་བ་དང་ཡིད་མི་བདེ་བ་སྔར་ཉིད་ནུབ་པའི་ཕྱིར་སྡུག་མིན་བདེ་མིན། བཏང་སྙོམས་དང་དྲན་པ་ཡོངས་སུ་དག་པའི་བསམ་གཏན་བཞི་པ་ཉེ་བར་བསྒྲུབས་ཏེ་གནས
ananto ākāso|ནམ་མཁའ་མཐའ་ཡས་སོ
ti ākāsānañcāyatanaṃ|སྙམ་ནས་ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད
anantaṃ viññāṇa|རྣམ་ཤེས་མཐའ་ཡས
nti viññāṇañcāyatanaṃ upasampajja viharati|སོ་སྙམ་ནས་རྣམ་ཤེས་མཐའ་ཡས་སྐྱེ་མཆེད་ཉེ་བར་བསྒྲུབས་ཏེ་གནས
natthi kiñcī|ཅི་ཡང་མེད་དོ
ti ākiñcāyatanaṃ upasampajja viharati|སྙམ་ནས་ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད་ཉེ་བར་བསྒྲུབས་ཏེ་གནས
sabbaso ākiñcaññāyatanaṃ samatikkamma nevasaññānāsaññāyatanaṃ upasampajja viharati|རྣམ་པ་ཐམས་ཅད་དུ་ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད་ལས་ཡང་དག་པར་འདས་ཏེ་འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད་ཉེ་བར་བསྒྲུབས་ཏེ་གནས
idhā|འདི་ན
ti imissā diṭṭhiyā|ཞེས་བྱ་བ་ནི་ལྟ་བ་འདི་ལ
imissā khantiyā|བཟོད་པ་འདི་ལ
imissā ruciyā|འདོད་པ་འདི་ལ
imasmiṃ ādāye|འཛིན་པ་འདི་ལ
imasmiṃ dhamme|ཆོས་འདི་ལ
imasmiṃ vinaye|འདུལ་བ་འདི་ལ
imasmiṃ dhammavinaye|ཆོས་འདུལ་བ་འདི་ལ
imasmiṃ pāvacane|གསུང་རབ་འདི་ལ
imasmiṃ brahmacariye|ཚངས་པར་སྤྱོད་པ་འདི་ལ
imasmiṃ satthusāsane|སྟོན་པའི་བསྟན་པ་འདི་ལ
bhikkhū|དགེ་སློང་
ti samaññāya bhikkhu|ཞེས་བྱ་བ་ནི་མིང་གིས་དགེ་སློང་ངོ
paṭiññāya bhikkhu|ཁས་འཆེས་པས་དགེ་སློང་ངོ
bhikkhatīti bhikkhu|སློང་བས་དགེ་སློང་ངོ
bhikkhakoti bhikkhu|སློང་བ་པོས་དགེ་སློང་ངོ
bhikkhācariyaṃ ajjhupagatoti bhikkhu|བསོད་སྙོམས་སློང་བའི་སྤྱོད་པ་ཁས་བླངས་པས་དགེ་སློང་ངོ
bhinnapaṭadharoti bhikkhu|རས་དུམ་བུ་འཆང་བས་དགེ་སློང་ངོ
bhindati pāpake akusale dhammeti bhikkhu|སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་འཇོམས་པས་དགེ་སློང་ངོ
bhinnattā pāpakānaṃ akusalānaṃ dhammānaṃ bhikkhu|སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་བཅོམ་པས་དགེ་སློང་ངོ
odhiso kilesānaṃ pahānā bhikkhu|ཉོན་མོངས་པ་ཕྱོགས་རེ་སྤངས་པས་དགེ་སློང་ངོ
anodhiso kilesānaṃ pahānā bhikkhu|ཉོན་མོངས་པ་མ་ལུས་པ་སྤངས་པས་དགེ་སློང་ངོ
samaggena saṅghena ñatticatutthena kammena akuppena ṭhānārahena upasampanno bhikkhu|དགེ་འདུན་མཐུན་པས་གསོལ་བཞིའི་ལས་མི་འཁྲུགས་ཤིང་གནས་སུ་འོས་པས་བསྙེན་པར་རྫོགས་པ་ནི་དགེ་སློང་ངོ
pātimokkha|སོ་སོར་ཐར་པ་ཞེས་བྱ་བ
nti sīlaṃ patiṭṭhā ādi caraṇaṃ saṃyamo saṃvaro mokkhaṃ pāmokkhaṃ kusalānaṃ dhammānaṃ samāpattiyā|ནི་ཚུལ་ཁྲིམས། རྟེན། ཐོག་མ། སྤྱོད་པ། ཡང་དག་སྡོམ་པ། སྡོམ་པ། ཐར་པའི་སྒོ། དགེ་བའི་ཆོས་རྣམས་འཐོབ་པའི་གཙོ་བོའོ
saṃvaroti|སྡོམ་པ་ཞེས་བྱ་བ་ནི
kāyiko avītikkamo|ལུས་ཀྱིས་མི་འདའ་བ
saṃvutoti|བསྡམས་པ་ཞེས་བྱ་བ་ནི
iminā pātimokkhasaṃvarena upeto hoti|སོ་སོར་ཐར་པའི་སྡོམ་པ་འདིས་ཉེ་བར་ལྡན
samupeto upāgato samupāgato upapanno sampanno samannāgato|ཡང་དག་པར་ལྡན། ཉེ་བར་འོངས། ཡང་དག་པར་འོངས། ཐོབ། ཕུན་སུམ་ཚོགས། ལྡན་པར་གྱུར་པ་ཡིན
pātimokkhasaṃvarasaṃvuto|སོ་སོར་ཐར་པའི་སྡོམ་པས་བསྡམས་པ་ཞེས་བྱའོ
ti iriyati vattati pāleti yapeti yāpeti carati viharati|ཞེས་བྱ་བ་ནི་འཇུག རྒྱུན་འཇུག སྐྱོང་། འཚོ། འཚོ་བར་བྱེད། སྤྱོད། གནས
ti atthi ācāro|ཞེས་བྱ་བ་ལ་ཆོ་ག་ཡང་ཡོད
atthi anācāro|ཆོ་ག་མིན་པ་ཡང་ཡོད
tattha katamo anācāro|དེ་ལ་ཆོ་ག་མིན་པ་གང་ཞེ་ན
kāyiko vītikkamo|ལུས་ཀྱིས་འདའ་བ
anācāro|ཆོ་ག་མིན་པ
sabbampi dussīlyaṃ anācāro|ཚུལ་ཁྲིམས་འཆལ་བ་ཐམས་ཅད་ཀྱང་ཆོ་ག་མིན་པའོ
idhekacco veḷudānena vā pattadānena vā pupphadānena vā phaladānena vā sinānadānena vā dantakaṭṭhadānena vā cāṭukamyatāya vā|འདི་ན་ལ་ལ་སྨྱུག་མ་བྱིན་པའམ། ལོ་མ་བྱིན་པའམ། མེ་ཏོག་བྱིན་པའམ། འབྲས་བུ་བྱིན་པའམ། ཁྲུས་རྫས་བྱིན་པའམ། སོ་ཤིང་བྱིན་པའམ། ཁ་གསག་གི་འདོད་པའམ
muggasūpyatāya vā pāribhaṭayatāya vā jaṅghapesanikena vā aññataraññatarena vā buddhapaṭikuṭṭhena micchāājīvena jīvikaṃ kappeti|བདེན་རྫུན་འདྲེས་པའི་གཏམ་མམ། བྱིས་པ་གསོ་བའམ། ཕོ་ཉར་རྒྱུག་པའམ། སངས་རྒྱས་ཀྱིས་སྨད་པའི་ལོག་པའི་འཚོ་བ་གཞན་གང་རུང་གིས་འཚོ་བ་སྐྱོང
tattha katamo ācāro|དེ་ལ་ཆོ་ག་གང་ཞེ་ན
ācāro|ཆོ་ག
sabbopi sīlasaṃvaro ācāro|ཚུལ་ཁྲིམས་ཀྱི་སྡོམ་པ་ཐམས་ཅད་ཀྱང་ཆོ་གའོ
idhekacco na veḷudānena na pattadānena na pupphadānena na phaladānena na|འདི་ན་ལ་ལ་སྨྱུག་མ་བྱིན་པས་མིན། ལོ་མ་བྱིན་པས་མིན། མེ་ཏོག་བྱིན་པས་མིན། འབྲས་བུ་བྱིན་པས་མིན
sinānadānena na dantakaṭṭhadānena na cāṭukamyatāya na muggasūpyatāya na pāribhaṭayatāya na jaṅghapesanikena|ཁྲུས་རྫས་བྱིན་པས་མིན། སོ་ཤིང་བྱིན་པས་མིན། ཁ་གསག་གི་འདོད་པས་མིན། བདེན་རྫུན་འདྲེས་པའི་གཏམ་གྱིས་མིན། བྱིས་པ་གསོ་བས་མིན། ཕོ་ཉར་རྒྱུག་པས་མིན
na aññataraññatarena buddhapaṭikuṭṭhena micchāājīvena jīvikaṃ kappeti|སངས་རྒྱས་ཀྱིས་སྨད་པའི་ལོག་པའི་འཚོ་བ་གཞན་གང་རུང་གིས་འཚོ་བ་མི་སྐྱོང
gocaro|སྤྱོད་ཡུལ
ti atthi gocaro|ཞེས་བྱ་བ་ལ་སྤྱོད་ཡུལ་ཡང་ཡོད
atthi agocaro|སྤྱོད་ཡུལ་མིན་པ་ཡང་ཡོད
tattha katamo agocaro|དེ་ལ་སྤྱོད་ཡུལ་མིན་པ་གང་ཞེ་ན
idhekacco vesiyāgocaro vā|འདི་ན་ལ་ལ་སྨད་འཚོང་མའི་སྤྱོད་ཡུལ་ཅན་ནམ
hoti vidhavāgocaro vā thullakumārigocaro vā paṇḍakagocaro vā bhikkhunigocaro vā pānāgāragocaro vā|ཡུགས་མོའི་སྤྱོད་ཡུལ་ཅན་ནམ། བུ་མོ་རྒན་མོའི་སྤྱོད་ཡུལ་ཅན་ནམ། མ་ནིང་གི་སྤྱོད་ཡུལ་ཅན་ནམ། དགེ་སློང་མའི་སྤྱོད་ཡུལ་ཅན་ནམ། ཆང་ཁང་གི་སྤྱོད་ཡུལ་ཅན་ཡིན
saṃsaṭṭho viharati rājūhi rājamahāmattehi titthiyehi titthiyasāvakehi ananulomikena saṃsaggena|རྒྱལ་པོ་དང་རྒྱལ་བློན་དང་མུ་སྟེགས་ཅན་དང་མུ་སྟེགས་ཅན་གྱི་ཉན་ཐོས་རྣམས་དང་མི་མཐུན་པའི་འདྲེས་པས་འདྲེས་ཏེ་གནས
yāni vā pana tāni kulāni assaddhāni appasannāni anopānabhūtāni akkosakaparibhāsakāni anatthakāmāni|ཡང་ན་ཁྱིམ་རྒྱུད་གང་དག་དད་པ་མེད་པ། མི་དང་བ། ཁྲོན་པ་ལྟ་བུར་མ་གྱུར་པ། གཤེ་ཞིང་སྨོད་པ། དོན་མི་འདོད་པ
ahitakāmāni aphāsukakāmāni ayogakkhemakāmāni bhikkhūnaṃ bhikkhunīnaṃ upāsakānaṃ upāsikānaṃ|དགེ་སློང་དང་དགེ་སློང་མ་དང་དགེ་བསྙེན་དང་དགེ་བསྙེན་མ་རྣམས་ལ་མི་ཕན་པ་འདོད་པ། མི་བདེ་བ་འདོད་པ། གྲུབ་བདེ་མི་འདོད་པ
tathārūpāni kulāni sevati bhajati payirupāsati|དེ་ལྟ་བུའི་ཁྱིམ་རྒྱུད་རྣམས་སྟེན། བརྟེན། བསྙེན་བཀུར་བྱེད
agocaro|སྤྱོད་ཡུལ་མིན་པ
tattha katamo gocaro|དེ་ལ་སྤྱོད་ཡུལ་གང་ཞེ་ན
idhekacco na vesiyāgocaro hoti na vidhavāgocaro na thullakumārigocaro na paṇḍakagocaro na bhikkhunigocaro na pānāgāragocaro|འདི་ན་ལ་ལ་སྨད་འཚོང་མའི་སྤྱོད་ཡུལ་ཅན་མིན། ཡུགས་མོའི་སྤྱོད་ཡུལ་ཅན་མིན། བུ་མོ་རྒན་མོའི་སྤྱོད་ཡུལ་ཅན་མིན། མ་ནིང་གི་སྤྱོད་ཡུལ་ཅན་མིན། དགེ་སློང་མའི་སྤྱོད་ཡུལ་ཅན་མིན། ཆང་ཁང་གི་སྤྱོད་ཡུལ་ཅན་མིན
asaṃsaṭṭho viharati rājūhi rājamahāmattehi titthiyehi titthiyasāvakehi ananulomikena saṃsaggena|རྒྱལ་པོ་དང་རྒྱལ་བློན་དང་མུ་སྟེགས་ཅན་དང་མུ་སྟེགས་ཅན་གྱི་ཉན་ཐོས་རྣམས་དང་མི་མཐུན་པའི་འདྲེས་པས་མ་འདྲེས་པར་གནས
yāni vā pana tāni kulāni saddhāni pasannāni opānabhūtāni kāsāvapajjotāni isivātapaṭivātāni atthakāmāni hitakāmāni phāsukakāmāni|ཡང་ན་ཁྱིམ་རྒྱུད་གང་དག་དད་པ་དང་ལྡན་པ། དང་བ། ཁྲོན་པ་ལྟ་བུར་གྱུར་པ། ངུར་སྨྲིག་གི་འོད་ཀྱིས་གསལ་བ། དྲང་སྲོང་གི་རླུང་རྒྱུ་བ། དོན་འདོད་པ། ཕན་པ་འདོད་པ། བདེ་བ་འདོད་པ
yogakkhemakāmāni bhikkhūnaṃ bhikkhunīnaṃ upāsakānaṃ upāsikānaṃ|དགེ་སློང་དང་དགེ་སློང་མ་དང་དགེ་བསྙེན་དང་དགེ་བསྙེན་མ་རྣམས་ལ་གྲུབ་བདེ་འདོད་པ
iti iminā ca ācārena iminā ca gocarena upeto hoti|དེ་ལྟར་ཆོ་ག་འདི་དང་སྤྱོད་ཡུལ་འདིས་ཉེ་བར་ལྡན
ti tattha katame aṇumattā vajjā|ཞེས་བྱ་བ་ལ་དེ་ལ་ཁ་ན་མ་ཐོ་བ་ཕྲ་མོ་གང་ཞེ་ན
yāni tāni vajjāni appamattakāni oramattakāni lahusāni|ཁ་ན་མ་ཐོ་བ་གང་དག་ཆུང་ངུ་ཙམ། དམན་པ་ཙམ། ཡང་བ
lahusammatāni saṃyamakaraṇīyāni saṃvarakaraṇīyāni cittuppādakaraṇīyāni manasikārapaṭibaddhāni|ཡང་བར་སེམས་པ། བསྡམ་པར་བྱ་བ། སྡོམ་པར་བྱ་བ། སེམས་བསྐྱེད་པས་བྱ་བ། ཡིད་ལ་བྱེད་པ་ལ་རག་ལས་པ
aṇumattā vajjā|ཁ་ན་མ་ཐོ་བ་ཕྲ་མོ་ཞེས་བྱའོ
iti imesu aṇumattesu vajjesu vajjadassāvī ca hoti bhayadassāvī ca|དེ་ལྟར་ཁ་ན་མ་ཐོ་བ་ཕྲ་མོ་འདི་དག་ལ་ཉེས་པར་ལྟ་བ་དང་འཇིགས་པར་ལྟ་བ་ཡིན
ādīnavadassāvī ca nissaraṇadassāvī ca|ཉེས་དམིགས་སུ་ལྟ་བ་དང་ངེས་འབྱུང་དུ་ལྟ་བའང་ཡིན
samādāya sikkhati sikkhāpadesū|བསླབ་པའི་གཞི་རྣམས་ཡང་དག་པར་བླངས་ཏེ་སློབ
ti tattha katamā sikkhā|ཞེས་བྱ་བ་ལ་དེ་ལ་བསླབ་པ་གང་ཞེ་ན
catasso sikkhā|བསླབ་པ་བཞི་སྟེ
bhikkhūnaṃ bhikkhusikkhā|དགེ་སློང་རྣམས་ཀྱི་དགེ་སློང་གི་བསླབ་པ
bhikkhunīnaṃ bhikkhunisikkhā|དགེ་སློང་མ་རྣམས་ཀྱི་དགེ་སློང་མའི་བསླབ་པ
upāsakānaṃ upāsakasikkhā|དགེ་བསྙེན་རྣམས་ཀྱི་དགེ་བསྙེན་གྱི་བསླབ་པ
upāsikānaṃ upāsikasikkhā|དགེ་བསྙེན་མ་རྣམས་ཀྱི་དགེ་བསྙེན་མའི་བསླབ་པ
imā vuccanti|འདི་དག་ནི
sikkhāyo|བསླབ་པ་རྣམས་ཞེས་བྱའོ
iti imāsu sikkhāsu sabbena sabbaṃ sabbathā sabbaṃ asesaṃ nissesaṃ samādāya vattati|དེ་ལྟར་བསླབ་པ་འདི་དག་ལ་ཐམས་ཅད་ཀྱིས་ཐམས་ཅད། རྣམ་པ་ཐམས་ཅད་དུ་ཐམས་ཅད། ལྷག་མ་མེད་པར། མ་ལུས་པར་ཡང་དག་པར་བླངས་ཏེ་འཇུག
indriyesu guttadvāro|དབང་པོའི་སྒོ་བསྲུངས་པ
ti atthi indriyesu guttadvāratā|ཞེས་བྱ་བ་ལ་དབང་པོའི་སྒོ་བསྲུངས་པ་ཉིད་ཀྱང་ཡོད
atthi aguttadvāratā|སྒོ་མ་བསྲུངས་པ་ཉིད་ཀྱང་ཡོད
idhekacco cakkhunā rūpaṃ disvā na nimittaggāhī hoti nānubyañjanaggāhī|འདི་ན་ལ་ལ་མིག་གིས་གཟུགས་མཐོང་ནས་མཚན་མར་འཛིན་པ་མིན། མངོན་རྟགས་སུ་འཛིན་པ་མིན
ñatvādhikaraṇamenaṃ manindriyaṃ asaṃvutaṃ viharantaṃ abhijjhādomanassā pāpakā akusalā dhammā anvāssaveyyuṃ|གང་གི་གཞི་ལས་ཡིད་ཀྱི་དབང་པོ་མ་བསྡམས་པར་གནས་ན་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བའི་སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་རྗེས་སུ་འཛག་པར་འགྱུར་བ
imāya indriyesu guttadvāratāya upeto hoti samupeto|དབང་པོའི་སྒོ་བསྲུངས་པ་ཉིད་འདིས་ཉེ་བར་ལྡན། ཡང་དག་པར་ལྡན
bhojane mattaññū|ཟས་ཀྱི་ཚོད་རིག་པ
ti atthi bhojane mattaññutā|ཞེས་བྱ་བ་ལ་ཟས་ཀྱི་ཚོད་རིག་པ་ཉིད་ཀྱང་ཡོད
atthi bhojane amattaññutā|ཟས་ཀྱི་ཚོད་མི་རིག་པ་ཉིད་ཀྱང་ཡོད
neva davāya na madāya na maṇḍanāya na vibhūsanāya|རྩེད་མོའི་ཕྱིར་མིན། རྒྱགས་པའི་ཕྱིར་མིན། རྒྱན་པའི་ཕྱིར་མིན། མཛེས་པའི་ཕྱིར་མིན་གྱི
yāvadeva imassa kāyassa ṭhitiyā yāpanāya vihiṃsūparatiyā brahmacariyānuggahāya|ལུས་འདི་གནས་པ་དང་འཚོ་བ་དང་གནོད་པ་ཞི་བ་དང་ཚངས་པར་སྤྱོད་པ་ལ་ཕན་འདོགས་པའི་ཕྱིར་ཙམ་མོ
iti purāṇañca vedanaṃ paṭihaṅkhāmi navañca vedanaṃ na uppādessāmi yātrā ca me bhavissati anavajjatā ca phāsu vihāro cā|དེ་ལྟར་ཚོར་བ་རྙིང་པ་སེལ་ཞིང་ཚོར་བ་གསར་པ་མི་བསྐྱེད་དོ། བདག་འཚོ་བར་འགྱུར་ཞིང་ཁ་ན་མ་ཐོ་བ་མེད་པ་དང་བདེ་བར་གནས་པར་ཡང་འགྱུར་རོ་སྙམ་པའོ
imāya bhojane mattaññutāya upeto hoti|ཟས་ཀྱི་ཚོད་རིག་པ་ཉིད་འདིས་ཉེ་བར་ལྡན
kathañca bhikkhu pubbarattāpararattaṃ jāgariyānuyogamanuyutto hoti|དགེ་སློང་ཇི་ལྟར་ནམ་གྱི་སྟོད་དང་སྨད་ལ་མི་ཉལ་བའི་རྣལ་འབྱོར་ལ་བརྩོན་པ་ཡིན་ཞེ་ན
idha bhikkhu divasaṃ caṅkamena nisajjāya āvaraṇīyehi dhammehi|འདི་ན་དགེ་སློང་ཉིན་མོ་འཆག་པ་དང་འདུག་པས་སྒྲིབ་པར་བྱེད་པའི་ཆོས་རྣམས་ལས
cittaṃ parisodheti|སེམས་ཡོངས་སུ་སྦྱོང
rattiyā paṭhamayāmaṃ caṅkamena nisajjāya āvaraṇīyehi dhammehi cittaṃ parisodheti|མཚན་མོའི་ཐུན་དང་པོ་ལ་འཆག་པ་དང་འདུག་པས་སྒྲིབ་པར་བྱེད་པའི་ཆོས་རྣམས་ལས་སེམས་ཡོངས་སུ་སྦྱོང
rattiyā majjhimayāmaṃ dakkhiṇena passena sīhaseyyaṃ kappeti pāde pādaṃ accādhāya sato sampajāno uṭṭhānasaññaṃ manasikaritvā|མཚན་མོའི་ཐུན་བར་མ་ལ་གློ་གཡས་པ་འོག་ཏུ་བྱས། རྐང་པའི་སྟེང་དུ་རྐང་པ་བཞག དྲན་པ་དང་ཤེས་བཞིན་དང་ལྡན་པ། ལྡང་བའི་འདུ་ཤེས་ཡིད་ལ་བྱས་ཏེ་སེང་གེའི་ཉལ་སྟབས་སུ་ཉལ
"""))
X.update(table(f"""
ti tattha katamaṃ sampajaññaṃ|ཞེས་བྱ་བ་ལ་དེ་ལ་ཤེས་བཞིན་གང་ཞེ་ན
paṇḍiccaṃ kosallaṃ nepuññaṃ vebhabyā cintā upaparikkhā bhūrīmedhā pariṇāyikā vipassanā sampajaññaṃ patodo paññā paññindriyaṃ|མཁས་པ། བྱང་བ། གྲུང་བ། རྣམ་པར་འབྱེད་པ། སེམས་པ། ཉེ་བར་རྟོག་པ། ས་ལྟ་བུའི་ཤེས་རབ། ཡོངས་སུ་འདྲེན་པ། ལྷག་མཐོང་། ཤེས་བཞིན། ལྕགས་ཀྱུ་ལྟ་བུ། ཤེས་རབ། ཤེས་རབ་ཀྱི་དབང་པོ
iti imāya ca satiyā iminā ca sampajaññena upeto hoti|དེ་ལྟར་དྲན་པ་འདི་དང་ཤེས་བཞིན་འདིས་ཉེ་བར་ལྡན
vivitta|དབེན་པ་ཞེས་བྱ་བ
nti santike cepi senāsanaṃ hoti|ནི་གནས་མལ་ཉེ་བར་ཡོད་ཀྱང་
tañca anākiṇṇaṃ gahaṭṭhehi pabbajitehi|དེ་ཁྱིམ་པ་དང་རབ་ཏུ་བྱུང་བ་རྣམས་ཀྱིས་མི་འདུ་ན
tena taṃ vivittaṃ|དེས་ན་དེ་དབེན་པའོ
dūre cepi senāsanaṃ hoti|གནས་མལ་ཐག་རིང་པོར་ཡོད་ཀྱང་
senāsana|གནས་མལ་ཞེས་བྱ་བ
nti mañcopi senāsanaṃ|ལ་ཁྲི་ཡང་གནས་མལ་ཡིན
yattha vā pana bhikkhū paṭikkamanti sabbametaṃ senāsanaṃ|ཡང་ན་གང་དུ་དགེ་སློང་རྣམས་འདུ་བ་དེ་ཐམས་ཅད་ཀྱང་གནས་མལ་ཡིན
vivittaṃ senāsanaṃ bhajatī|དབེན་པའི་གནས་མལ་བསྟེན
ti imaṃ vivittaṃ senāsanaṃ bhajati sambhajati sevati nisevati saṃsevati|ཅེས་བྱ་བ་ནི་དབེན་པའི་གནས་མལ་འདི་སྟེན། ཡང་དག་པར་སྟེན། བརྟེན། ངེས་པར་བརྟེན། ཀུན་ཏུ་བརྟེན
arañña|དགོན་པ་ཞེས་བྱ་བ
nti nikkhamitvā bahi indakhīlā sabbametaṃ araññaṃ|ནི་སྒོ་ཐེམ་ལས་ཕྱི་རོལ་དུ་ཕྱུང་བ་འདི་ཐམས་ཅད་དགོན་པའོ
rukkhamūla|ཤིང་དྲུང་ཞེས་བྱ་བ
nti rukkhamūlaṃyeva rukkhamūlaṃ|ནི་ཤིང་དྲུང་ཉིད་ཤིང་དྲུང་ངོ
vanapattha|ནགས་ཁྲོད་ཅེས་བྱ་བ
appasadda|སྒྲ་ཉུང་བ་ཞེས་བྱ་བ
tena taṃ appasaddaṃ|དེས་ན་དེ་སྒྲ་ཉུང་བའོ
appanigghosa|ཅ་ཅོ་ཉུང་བ་ཞེས་བྱ་བ
nti yadeva taṃ appasaddaṃ tadeva taṃ appanigghosaṃ|ནི་སྒྲ་ཉུང་བ་དེ་གང་ཡིན་པ་དེ་ཉིད་ཅ་ཅོ་ཉུང་བ་དེའོ
araññagato vā rukkhamūlagato vā suññāgāragato vā|དགོན་པར་སོང་བའམ། ཤིང་དྲུང་དུ་སོང་བའམ། ཁང་སྟོང་དུ་སོང་བ
ti araññagato vā hoti rukkhamūlagato vā suññāgāragato vā|ཞེས་བྱ་བ་ནི་དགོན་པར་སོང་བའམ། ཤིང་དྲུང་དུ་སོང་བའམ། ཁང་སྟོང་དུ་སོང་བ་ཡིན
nisīdati pallaṅkaṃ ābhujitvā|སྐྱིལ་མོ་ཀྲུང་བཅས་ནས་འདུག
ti nisinno hoti pallaṅkaṃ ābhujitvā|ཅེས་བྱ་བ་ནི་སྐྱིལ་མོ་ཀྲུང་བཅས་ཏེ་འདུག་པ་ཡིན
ujuṃ kāyaṃ paṇidhāyā|ལུས་དྲང་པོར་བསྲང་སྟེ
ti ujuko hoti kāyo ṭhito paṇihito|ཞེས་བྱ་བ་ནི་ལུས་དྲང་བ། གནས་པ། བསྲང་བ་ཡིན
parimukhaṃ satiṃ upaṭṭhapetvā|དྲན་པ་མངོན་དུ་ཉེ་བར་བཞག་སྟེ
ti tattha katamā sati|ཞེས་བྱ་བ་ལ་དེ་ལ་དྲན་པ་གང་ཞེ་ན
ayaṃ sati upaṭṭhitā hoti supaṭṭhitā nāsikagge vā mukhanimitte vā|དྲན་པ་འདི་སྣའི་རྩེའམ་ཁའི་མཚན་མར་ཉེ་བར་གནས་པ། ལེགས་པར་ཉེ་བར་གནས་པ་ཡིན
abhijjhaṃ loke pahāyā|འཇིག་རྟེན་ལ་བརྣབ་སེམས་སྤངས་ཏེ
ti tattha katamā abhijjhā|ཞེས་བྱ་བ་ལ་དེ་ལ་བརྣབ་སེམས་གང་ཞེ་ན
pañcupādānakkhandhā loko|ཉེ་བར་ལེན་པའི་ཕུང་པོ་ལྔ་ནི་འཇིག་རྟེན་ནོ
ayaṃ abhijjhā imamhi loke santā hoti samitā vūpasantā|བརྣབ་སེམས་འདི་འཇིག་རྟེན་འདིར་ཞི་བ། ཉེ་བར་ཞི་བ། རྣམ་པར་ཞི་བ་ཡིན
atthaṅgatā abbhatthaṅgatā appitā byappitā sositā visositā byantīkatā|ནུབ་པ། {GONE2}་ཡིན
appitā byappitā sositā visositā byantīkatā|བཅོམ་པ། རྣམ་པར་བཅོམ་པ། བསྐམས་པ། རྣམ་པར་བསྐམས་པ། མཐར་བྱས་པ་ཡིན
vigatābhijjhena cetasā|བརྣབ་སེམས་དང་བྲལ་བའི་སེམས་ཀྱིས
ti tattha katamaṃ cittaṃ|ཞེས་བྱ་བ་ལ་དེ་ལ་སེམས་གང་ཞེ་ན
idaṃ cittaṃ vigatābhijjhaṃ hoti|སེམས་འདི་བརྣབ་སེམས་དང་བྲལ་བར་འགྱུར
abhijjhāya cittaṃ parisodhetī|བརྣབ་སེམས་ལས་སེམས་ཡོངས་སུ་སྦྱོང་
idaṃ cittaṃ imāya abhijjhāya sodheti visodheti parisodheti moceti vimoceti parimoceti|སེམས་འདི་བརྣབ་སེམས་འདི་ལས་{CLEAN}
byāpādapadosaṃ pahāyā|གནོད་སེམས་དང་སྡང་བ་སྤངས་ཏེ
ti atthi byāpādo|ཞེས་བྱ་བ་ལ་གནོད་སེམས་ཀྱང་ཡོད
atthi padoso|སྡང་བ་ཡང་ཡོད
tattha katamo byāpādo|དེ་ལ་གནོད་སེམས་གང་ཞེ་ན
tattha katamo padoso|དེ་ལ་སྡང་བ་གང་ཞེ་ན
yo byāpādo so padoso|གནོད་སེམས་གང་ཡིན་པ་དེ་སྡང་བའོ
yo padoso so byāpādo|སྡང་བ་གང་ཡིན་པ་དེ་གནོད་སེམས་སོ
iti ayañca byāpādo ayañca padoso santā honti samitā vūpasantā|དེ་ལྟར་གནོད་སེམས་འདི་དང་སྡང་བ་འདི་ཞི་བ། ཉེ་བར་ཞི་བ། རྣམ་པར་ཞི་བ་ཡིན
abyāpannacitto|གནོད་སེམས་མེད་པའི་སེམས་ཅན
idaṃ cittaṃ abyāpannaṃ hoti|སེམས་འདི་གནོད་སེམས་མེད་པར་འགྱུར
byāpādapadosā cittaṃ parisodhetī|གནོད་སེམས་དང་སྡང་བ་ལས་སེམས་ཡོངས་སུ་སྦྱོང་
atthi byāpādo atthi padoso|གནོད་སེམས་ཀྱང་ཡོད། སྡང་བ་ཡང་ཡོད
idaṃ cittaṃ imamhā byāpādapadosā|སེམས་འདི་གནོད་སེམས་དང་སྡང་བ་འདི་ལས
sodheti visodheti parisodheti moceti vimoceti parimoceti|{CLEAN}
thinamiddhaṃ pahāyā|རྨུགས་པ་དང་གཉིད་སྤངས་ཏེ
ti atthi thinaṃ|ཞེས་བྱ་བ་ལ་རྨུགས་པ་ཡང་ཡོད
yā cittassa akalyatā akammaññatā olīyanā sallīyanā līnaṃ|སེམས་ཀྱི་མི་རུང་བ་ཉིད། ལས་སུ་མི་རུང་བ་ཉིད། ཞུམ་པ། ཀུན་ཏུ་ཞུམ་པ། ཞུམ་པ་ཉིད་གང་ཡིན་པ
yā kāyassa akalyatā akammaññatā onāho pariyonāho antosamorodho middhaṃ suppaṃ pacalāyikā suppaṃ suppanā suppitattaṃ|ལུས་ཀྱི་མི་རུང་བ་ཉིད། ལས་སུ་མི་རུང་བ་ཉིད། གཡོགས་པ། ཀུན་ཏུ་གཡོགས་པ། ནང་དུ་འགག་པ། གཉིད། ཉལ་བ། མགོ་གཡུར་བ། ཉལ་བ། གཉིད་ལོག་པ། གཉིད་ལོག་པ་ཉིད་གང་ཡིན་པ
iti idañca thinaṃ idañca middhaṃ santā honti samitā vūpasantā atthaṅgatā|དེ་ལྟར་རྨུགས་པ་འདི་དང་གཉིད་འདི་{GONE}་ཡིན
vigatathinamiddho|རྨུགས་པ་དང་གཉིད་དང་བྲལ་བ
tassa thinamiddhassa cattattā vantattā muttattā pahīnattā|རྨུགས་པ་དང་གཉིད་དེ་{FREQ}
paṭinissaṭṭhattā pahīnapaṭinissaṭṭhattā|ངེས་པར་སྤངས་པ་དང་སྤངས་ཤིང་ངེས་པར་བཏང་བའི་ཕྱིར
ālokasaññī|སྣང་བའི་འདུ་ཤེས་དང་ལྡན་པ
tattha katamā saññā|དེ་ལ་འདུ་ཤེས་གང་ཞེ་ན
yā saññā sañjānanā sañjānitattaṃ|འདུ་ཤེས། ཀུན་ཏུ་ཤེས་པ། ཀུན་ཤེས་པ་ཉིད་གང་ཡིན་པ
ayaṃ saññā ālokā hoti vivaṭā parisuddhā pariyodātā|འདུ་ཤེས་འདི་སྣང་བ། ཕྱེ་བ། ཡོངས་སུ་དག་པ། ཡོངས་སུ་བྱང་བ་ཡིན
sato sampajāno|དྲན་པ་དང་ཤེས་བཞིན་དང་ལྡན་པ
thinamiddhā cittaṃ parisodhetī|རྨུགས་པ་དང་གཉིད་ལས་སེམས་ཡོངས་སུ་སྦྱོང་
idaṃ cittaṃ imamhā thinamiddhā|སེམས་འདི་རྨུགས་པ་དང་གཉིད་འདི་ལས
uddhaccakukkuccaṃ pahāyā|རྒོད་པ་དང་འགྱོད་པ་སྤངས་ཏེ
ti atthi uddhaccaṃ|ཞེས་བྱ་བ་ལ་རྒོད་པ་ཡང་ཡོད
yaṃ evarūpaṃ kukkuccaṃ kukkuccāyanā kukkuccāyitattaṃ cetaso vippaṭisāro manovilekhā|འགྱོད་པ། འགྱོད་པར་བྱེད་པ། འགྱོད་པར་གྱུར་པ་ཉིད། སེམས་ཀྱི་རྣམ་པར་འགྱོད་པ། ཡིད་ཀྱི་གཅགས་པ་འདི་ལྟ་བུ་གང་ཡིན་པ
iti idañca uddhaccaṃ idañca kukkuccaṃ santā honti samitā vūpasantā atthaṅgatā|དེ་ལྟར་རྒོད་པ་འདི་དང་འགྱོད་པ་འདི་{GONE}་ཡིན
anuddhato|མི་རྒོད་པ
ti tassa uddhaccakukkuccassa cattattā vantattā muttattā pahīnattā|ཞེས་བྱ་བ་ནི་རྒོད་པ་དང་འགྱོད་པ་དེ་{FREQ}
vūpasantacitto|སེམས་རབ་ཏུ་ཞི་བ
idaṃ cittaṃ ajjhattaṃ santaṃ hoti samitaṃ vūpasantaṃ|སེམས་འདི་ནང་དུ་ཞི་བ། ཉེ་བར་ཞི་བ། རྣམ་པར་ཞི་བ་ཡིན
ajjhattaṃ vūpasantacitto|ནང་དུ་སེམས་རབ་ཏུ་ཞི་བ
uddhaccakukkuccā cittaṃ parisodhetī|རྒོད་པ་དང་འགྱོད་པ་ལས་སེམས་ཡོངས་སུ་སྦྱོང་
idaṃ cittaṃ imamhā|སེམས་འདི་འདི་ལས
uddhaccakukkuccā sodheti visodheti parisodheti moceti vimoceti parimoceti|རྒོད་པ་དང་འགྱོད་པ་ལས་{CLEAN}
vicikicchaṃ pahāyā|ཐེ་ཚོམ་སྤངས་ཏེ
yā kaṅkhā kaṅkhāyanā kaṅkhāyitattaṃ vimati vicikicchā dveḷhakaṃ dvidhāpatho saṃsayo|ནེམ་ནུར། ནེམ་ནུར་བྱེད་པ། ནེམ་ནུར་གྱུར་པ་ཉིད། ཡིད་གཉིས། ཐེ་ཚོམ། བློ་གཉིས། ལམ་གཉིས། སོམ་ཉི
anekaṃsaggāho āsappanā parisappanā apariyogāhaṇā chambhitattaṃ cittassa manovilekho|ཕྱོགས་གཅིག་མི་འཛིན་པ། ཀུན་ཏུ་གཡོ་བ། ཡོངས་སུ་གཡོ་བ། གཏིང་མི་དཔོགས་པ། སེམས་ཀྱི་རེངས་པ། ཡིད་ཀྱི་གཅགས་པ
ayaṃ vicikicchā|འདི་ནི་ཐེ་ཚོམ་མོ
santā hoti samitā vūpasantā atthaṅgatā abbhatthaṅgatā appitā byappitā sositā visositā byantīkatā|{GONE}། {GONE2}་ཡིན
tiṇṇavicikiccho|ཐེ་ཚོམ་ལས་བརྒལ་བ
imaṃ vicikicchaṃ tiṇṇo hoti uttiṇṇo nittiṇṇo pāraṅgato pāramanuppatto|ཐེ་ཚོམ་འདི་ལས་བརྒལ། རབ་ཏུ་བརྒལ། ངེས་པར་བརྒལ། ཕ་རོལ་ཏུ་སོང་། ཕ་རོལ་ཏུ་ཕྱིན་པ་ཡིན
akathaṃkathī kusalesu dhammesū|དགེ་བའི་ཆོས་རྣམས་ལ་ཅི་ཡིན་སྙམ་པ་མེད་པ
ti imāya vicikicchāya kusalesu dhammesu na kaṅkhati na vicikicchati|ཞེས་བྱ་བ་ནི་ཐེ་ཚོམ་འདིས་དགེ་བའི་ཆོས་རྣམས་ལ་ནེམ་ནུར་མི་བྱེད། ཐེ་ཚོམ་མི་ཟ
akathaṃkathī hoti nikkathaṃkathī vikathaṃkatho|ཅི་ཡིན་སྙམ་པ་མེད། ངེས་པར་མེད། རྣམ་པར་བྲལ་བ་ཡིན
vicikicchāya cittaṃ parisodhetī|ཐེ་ཚོམ་ལས་སེམས་ཡོངས་སུ་སྦྱོང་
yā kaṅkhā kaṅkhāyanā kaṅkhāyitattaṃ chambhitattaṃ cittassa manovilekho|ནེམ་ནུར། ནེམ་ནུར་བྱེད་པ། ནེམ་ནུར་གྱུར་པ་ཉིད། སེམས་ཀྱི་རེངས་པ། ཡིད་ཀྱི་གཅགས་པ་གང་ཡིན་པ
idaṃ cittaṃ imāya vicikicchāya sodheti|སེམས་འདི་ཐེ་ཚོམ་འདི་ལས་སྦྱོང་
visodheti parisodheti moceti vimoceti parimoceti|རྣམ་པར་སྦྱོང་། ཡོངས་སུ་སྦྱོང་། འགྲོལ། རྣམ་པར་འགྲོལ། ཡོངས་སུ་འགྲོལ་བར་བྱེད
ime pañca nīvaraṇe pahāyā|སྒྲིབ་པ་ལྔ་པོ་འདི་དག་སྤངས་ཏེ
ti ime pañca nīvaraṇā santā honti samitā vūpasantā atthaṅgatā abbhatthaṅgatā|ཞེས་བྱ་བ་ནི་སྒྲིབ་པ་ལྔ་པོ་འདི་དག་{GONE}། རབ་ཏུ་ནུབ་པ
cetaso upakkilese|སེམས་ཀྱི་ཉེ་བའི་ཉོན་མོངས་པ
ti ime pañca nīvaraṇā cittassa upakkilesā|ཞེས་བྱ་བ་ནི་སྒྲིབ་པ་ལྔ་པོ་འདི་དག་སེམས་ཀྱི་ཉེ་བའི་ཉོན་མོངས་པའོ
paññāya dubbalīkaraṇe|ཤེས་རབ་སྟོབས་ཆུང་དུ་བྱེད་པ
ti imehi pañcahi nīvaraṇehi anuppannā ceva paññā na uppajjati uppannā ca|ཞེས་བྱ་བ་ནི་སྒྲིབ་པ་ལྔ་པོ་འདི་དག་གིས་མ་སྐྱེས་པའི་ཤེས་རབ་ཀྱང་མི་སྐྱེ་ལ་སྐྱེས་པའི
paññā nirujjhati|ཤེས་རབ་ཀྱང་འགག
vivicceva kāmehi vivicca akusalehi dhammehī|འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད། མི་དགེ་བའི་ཆོས་རྣམས་ལས་དབེན་པ
ti tattha katame kāmā|ཞེས་བྱ་བ་ལ་དེ་ལ་འདོད་པ་རྣམས་གང་ཞེ་ན
chando kāmo|འདུན་པ་འདོད་པའོ
rāgo kāmo|འདོད་ཆགས་འདོད་པའོ
chandarāgo kāmo|འདུན་པའི་འདོད་ཆགས་འདོད་པའོ
saṅkappo kāmo|ཀུན་རྟོག་འདོད་པའོ
saṅkapparāgo kāmo|ཀུན་རྟོག་གི་འདོད་ཆགས་འདོད་པའོ
kāmā|འདོད་པ་རྣམས
tattha katame akusalā dhammā|དེ་ལ་མི་དགེ་བའི་ཆོས་རྣམས་གང་ཞེ་ན
akusalā dhammā|མི་དགེ་བའི་ཆོས་རྣམས
iti imehi ca kāmehi imehi ca akusalehi dhammehi vivitto hoti|དེ་ལྟར་འདོད་པ་འདི་དག་དང་མི་དགེ་བའི་ཆོས་འདི་དག་ལས་དབེན་པ་ཡིན
savitakkaṃ savicāra|རྟོག་པ་དང་བཅས་པ་དཔྱོད་པ་དང་བཅས་པ་ཞེས་བྱ་བ
nti atthi vitakko|ལ་རྟོག་པ་ཡང་ཡོད
atthi vicāro|དཔྱོད་པ་ཡང་ཡོད
atthi vitakko|རྟོག་པ་ཡང་ཡོད
tattha katamo vitakko|དེ་ལ་རྟོག་པ་གང་ཞེ་ན
yo takko vitakko saṅkappo appanā byappanā cetaso abhiniropanā sammāsaṅkappo|རྟོག་གེ། རྣམ་པར་རྟོག་པ། ཀུན་ཏུ་རྟོག་པ། གཏོད་པ། རབ་ཏུ་གཏོད་པ། སེམས་མངོན་པར་འགོད་པ། ཡང་དག་པའི་རྟོག་པ་གང་ཡིན་པ
tattha katamo vicāro|དེ་ལ་དཔྱོད་པ་གང་ཞེ་ན
yo cāro vicāro anuvicāro upavicāro cittassa anusandhanatā anupekkhanatā|དཔྱོད་པ། རྣམ་པར་དཔྱོད་པ། རྗེས་སུ་དཔྱོད་པ། ཉེ་བར་དཔྱོད་པ། སེམས་རྗེས་སུ་མཚམས་སྦྱོར་བ་ཉིད། རྗེས་སུ་ལྟ་བ་ཉིད་གང་ཡིན་པ
yo cāro anucāro vicāro anuvicāro upavicāro cittassa anusandhanatā anupekkhanatā|དཔྱོད་པ། རྗེས་སུ་སྤྱོད་པ། རྣམ་པར་དཔྱོད་པ། རྗེས་སུ་དཔྱོད་པ། ཉེ་བར་དཔྱོད་པ། སེམས་རྗེས་སུ་མཚམས་སྦྱོར་བ་ཉིད། རྗེས་སུ་ལྟ་བ་ཉིད་གང་ཡིན་པ
ayaṃ vuccati vicāro|འདི་ནི་དཔྱོད་པ་ཞེས་བྱའོ
iti iminā ca vitakkena iminā ca vicārena upeto hoti|དེ་ལྟར་རྟོག་པ་འདི་དང་དཔྱོད་པ་འདིས་ཉེ་བར་ལྡན
vivekaja|དབེན་པ་ལས་སྐྱེས་པ་ཞེས་བྱ་བ
nti vitakko|ལ་རྟོག་པ
te imasmiṃ viveke jātā honti sañjātā nibbattā abhinibbattā pātubhūtā|དེ་དག་དབེན་པ་འདི་ལ་སྐྱེས། ཡང་དག་པར་སྐྱེས། གྲུབ། མངོན་པར་གྲུབ། བྱུང་བར་གྱུར་པ་ཡིན
pītisukha|དགའ་བ་དང་བདེ་བ་ཞེས་བྱ་བ
nti atthi pīti|ལ་དགའ་བ་ཡང་ཡོད
tattha katamā pīti|དེ་ལ་དགའ་བ་གང་ཞེ་ན
yā pīti pāmojjaṃ āmodanā pamodanā hāso pahāso vitti odagyaṃ attamanatā cittassa|དགའ་བ། རབ་ཏུ་དགའ་བ། ཀུན་དགའ། རབ་དགའ། རངས་པ། རབ་ཏུ་རངས་པ། སིམ་པ། སྤྲོ་བ། སེམས་ཚིམ་པ་ཉིད་གང་ཡིན་པ
tattha katamaṃ sukhaṃ|དེ་ལ་བདེ་བ་གང་ཞེ་ན
idaṃ sukhaṃ imāya pītiyā sahagataṃ hoti sahajātaṃ saṃsaṭṭhaṃ sampayuttaṃ|བདེ་བ་འདི་དགའ་བ་འདི་དང་ལྡན། ལྷན་ཅིག་སྐྱེས། འགྲོགས། མཚུངས་པར་ལྡན་པ་ཡིན
jhāna|བསམ་གཏན་ཞེས་བྱ་བ
upasampajjā|ཉེ་བར་བསྒྲུབས་ཏེ
iti ayañca vitakko ayañca vicāro santā honti samitā vūpasantā atthaṅgatā|དེ་ལྟར་རྟོག་པ་འདི་དང་དཔྱོད་པ་འདི་{GONE}་ཡིན
iti ayañca vitakko ayañca vicāro santā hoti samitā vūpasantā atthaṅgatā|དེ་ལྟར་རྟོག་པ་འདི་དང་དཔྱོད་པ་འདི་{GONE}་ཡིན
nti yaṃ ajjhattaṃ paccattaṃ|ནི་ནང་སོ་སོ་རང་གི་གང་ཡིན་པ
sampasādana|རབ་ཏུ་དང་བ་ཞེས་བྱ་བ
nti yā saddhā saddahanā okappanā abhippasādo|ནི་དད་པ། ཡིད་ཆེས་པ། མོས་པ། མངོན་པར་དང་བ་གང་ཡིན་པ
cetaso ekodibhāva|སེམས་རྒྱུན་གཅིག་ཏུ་གྱུར་པ་ཞེས་བྱ་བ
nti yā cittassa ṭhiti|ནི་སེམས་ཀྱི་གནས་པ་གང་ཡིན་པ
avitakkaṃ avicāra|རྟོག་པ་མེད་པ་དཔྱོད་པ་མེད་པ་ཞེས་བྱ་བ
samādhija|ཏིང་ངེ་འཛིན་ལས་སྐྱེས་པ་ཞེས་བྱ་བ
nti sampasādo pītisukhaṃ|ལ་རབ་ཏུ་དང་བ་དང་དགའ་བ་དང་བདེ་བ
te imasmiṃ samādhimhi jātā honti|དེ་དག་ཏིང་ངེ་འཛིན་འདི་ལ་སྐྱེས་པ་ཡིན
sañjātā nibbattā abhinibbattā pātubhūtā|ཡང་དག་པར་སྐྱེས། གྲུབ། མངོན་པར་གྲུབ། བྱུང་བར་གྱུར་པའོ
nti sampasādo|ལ་རབ་ཏུ་དང་བ
ti tattha katamā pīti|ཞེས་བྱ་བ་ལ་དེ་ལ་དགའ་བ་གང་ཞེ་ན
ayaṃ pīti santā hoti samitā vūpasantā atthaṅgatā abbhatthaṅgatā|དགའ་བ་འདི་{GONE}། རབ་ཏུ་ནུབ་པ་ཡིན
upekkhako|བཏང་སྙོམས་པ
ti tattha katamā upekkhā|ཞེས་བྱ་བ་ལ་དེ་ལ་བཏང་སྙོམས་གང་ཞེ་ན
tattha katamā upekkhā|དེ་ལ་བཏང་སྙོམས་གང་ཞེ་ན
yā upekkhā upekkhanā ajjhupekkhanā majjhattatā cittassa|བཏང་སྙོམས། བཏང་སྙོམས་བྱེད་པ། ལྷག་པར་བཏང་སྙོམས་བྱེད་པ། སེམས་དབུས་སུ་གནས་པ་ཉིད་གང་ཡིན་པ
imāya upekkhāya upeto hoti|བཏང་སྙོམས་འདིས་ཉེ་བར་ལྡན
sukhañca kāyena paṭisaṃvedetī|ལུས་ཀྱིས་བདེ་བའང་སོ་སོར་མྱོང
ti tattha katamaṃ sukhaṃ|ཞེས་བྱ་བ་ལ་དེ་ལ་བདེ་བ་གང་ཞེ་ན
yaṃ cetasikaṃ sātaṃ cetasikaṃ sukhaṃ cetosamphassajaṃ sātaṃ sukhaṃ vedayitaṃ|སེམས་ཀྱི་སིམ་པ། སེམས་ཀྱི་བདེ་བ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སིམ་པ་དང་བདེ་བར་མྱོང་བ་གང་ཡིན་པ
cetosamphassajā sātā sukhā vedanā|སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སིམ་ཞིང་བདེ་བའི་ཚོར་བ
tattha katamo kāyo|དེ་ལ་ལུས་གང་ཞེ་ན
kāyo|ལུས
idaṃ sukhaṃ iminā kāyena paṭisaṃvedeti|བདེ་བ་འདི་ལུས་འདིས་སོ་སོར་མྱོང
yaṃ taṃ ariyā ācikkhantī|གང་དེ་འཕགས་པ་རྣམས་ཀྱིས་འཆད
ti tattha katame ariyā|ཅེས་བྱ་བ་ལ་དེ་ལ་འཕགས་པ་རྣམས་གང་ཞེ་ན
ariyā vuccanti buddhā ca buddhasāvakā ca|སངས་རྒྱས་རྣམས་དང་སངས་རྒྱས་ཀྱི་ཉན་ཐོས་རྣམས་ལ་འཕགས་པ་རྣམས་ཞེས་བྱའོ
te imaṃ ācikkhanti desenti paññapenti|དེ་དག་གིས་འདི་འཆད། སྟོན། གདགས
paṭṭhapenti vivaranti vibhajanti uttāniṃ karonti pakāsenti|རབ་ཏུ་འཇོག འགྲོལ། རྣམ་པར་འབྱེད། གསལ་བར་བྱེད། རབ་ཏུ་སྟོན
iti imāya ca upekkhāya imāya ca satiyā iminā ca sukhena samannāgato iriyati|དེ་ལྟར་བཏང་སྙོམས་འདི་དང་དྲན་པ་འདི་དང་བདེ་བ་འདི་དང་ལྡན་པས་འཇུག
vattati pāleti yapeti yāpeti carati viharati|རྒྱུན་འཇུག སྐྱོང་། འཚོ། འཚོ་བར་བྱེད། སྤྱོད། གནས
nti upekkhā|ལ་བཏང་སྙོམས
yaṃ kāyikaṃ asātaṃ kāyikaṃ dukkhaṃ kāyasamphassajaṃ asātaṃ dukkhaṃ vedayitaṃ kāyasamphassajā asātā dukkhā|ལུས་ཀྱི་མི་སིམ་པ། ལུས་ཀྱི་སྡུག་བསྔལ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་པ་དང་སྡུག་བསྔལ་བར་མྱོང་བ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི
iti idañca sukhaṃ idañca dukkhaṃ santā honti samitā vūpasantā atthaṅgatā|དེ་ལྟར་བདེ་བ་འདི་དང་སྡུག་བསྔལ་འདི་{GONE}་ཡིན
ti atthi somanassaṃ|ཞེས་བྱ་བ་ལ་ཡིད་བདེ་བ་ཡང་ཡོད
atthi domanassaṃ|ཡིད་མི་བདེ་བ་ཡང་ཡོད
tattha katamaṃ somanassaṃ|དེ་ལ་ཡིད་བདེ་བ་གང་ཞེ་ན
somanassaṃ|ཡིད་བདེ་བ
yaṃ cetasikaṃ asātaṃ cetasikaṃ dukkhaṃ|སེམས་ཀྱི་མི་སིམ་པ། སེམས་ཀྱི་སྡུག་བསྔལ་གང་ཡིན་པ
iti idañca somanassaṃ idañca domanassaṃ pubbeva santā honti samitā vūpasantā atthaṅgatā abbhatthaṅgatā|དེ་ལྟར་ཡིད་བདེ་བ་འདི་དང་ཡིད་མི་བདེ་བ་འདི་སྔར་ཉིད་{GONE}། རབ་ཏུ་ནུབ་པ་ཡིན
adukkhamasukha|སྡུག་མིན་བདེ་མིན་ཞེས་བྱ་བ
nti yaṃ cetasikaṃ neva sātaṃ nāsātaṃ cetosamphassajaṃ adukkhamasukhaṃ|ནི་སེམས་ཀྱི་སིམ་པའང་མིན་མི་སིམ་པའང་མིན་པ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སྡུག་མིན་བདེ་མིན་གང་ཡིན་པ
upekkhāsatipārisuddhi|བཏང་སྙོམས་དང་དྲན་པ་ཡོངས་སུ་དག་པ
ayaṃ sati imāya upekkhāya vivaṭā hoti parisuddhā pariyodātā|དྲན་པ་འདི་བཏང་སྙོམས་འདིས་ཕྱེ་བ། ཡོངས་སུ་དག་པ། ཡོངས་སུ་བྱང་བ་ཡིན
ti tattha katamā rūpasaññā|ཞེས་བྱ་བ་ལ་དེ་ལ་གཟུགས་ཀྱི་འདུ་ཤེས་གང་ཞེ་ན
rūpāvacarasamāpattiṃ samāpannassa vā|གཟུགས་ན་སྤྱོད་པའི་སྙོམས་འཇུག་ལ་སྙོམས་པར་ཞུགས་པའམ
upapannassa vā diṭṭhadhammasukhavihārissa vā saññā sañjānanā sañjānitattaṃ|དེར་སྐྱེས་པའམ། མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པའི་འདུ་ཤེས། ཀུན་ཏུ་ཤེས་པ། ཀུན་ཤེས་པ་ཉིད
rūpasaññāyo|གཟུགས་ཀྱི་འདུ་ཤེས་རྣམས
imā rūpasaññāyo atikkanto hoti vītikkanto samatikkanto|གཟུགས་ཀྱི་འདུ་ཤེས་འདི་དག་ལས་འདས། རྣམ་པར་འདས། ཡང་དག་པར་འདས་པ་ཡིན
ti tattha katamā paṭighasaññā|ཞེས་བྱ་བ་ལ་དེ་ལ་ཐོགས་པའི་འདུ་ཤེས་གང་ཞེ་ན
rūpasaññā saddasaññā|གཟུགས་ཀྱི་འདུ་ཤེས། སྒྲའི་འདུ་ཤེས
phoṭṭhabbasaññā|རེག་བྱའི་འདུ་ཤེས
imā vuccanti paṭighasaññāyo|འདི་དག་ནི་ཐོགས་པའི་འདུ་ཤེས་རྣམས་ཞེས་བྱའོ
imā paṭighasaññāyo santā honti samitā vūpasantā atthaṅgatā abbhatthaṅgatā|ཐོགས་པའི་འདུ་ཤེས་འདི་དག་{GONE}། རབ་ཏུ་ནུབ་པ་ཡིན
ti tattha katamā nānattasaññā|ཞེས་བྱ་བ་ལ་དེ་ལ་ཐ་དད་པའི་འདུ་ཤེས་གང་ཞེ་ན
asamāpannassa manodhātu samaṅgissa vā|སྙོམས་པར་མ་ཞུགས་པའི་ཡིད་ཀྱི་ཁམས་དང་ལྡན་པའམ
manoviññāṇadhātu samaṅgissa vā saññā sañjānanā sañjānitattaṃ|ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་དང་ལྡན་པའི་འདུ་ཤེས། ཀུན་ཏུ་ཤེས་པ། ཀུན་ཤེས་པ་ཉིད
nānattasaññāyo|ཐ་དད་པའི་འདུ་ཤེས་རྣམས
imā nānattasaññāyo na manasi karoti|ཐ་དད་པའི་འདུ་ཤེས་འདི་དག་ཡིད་ལ་མི་བྱེད
tattha katamo ākāso|དེ་ལ་ནམ་མཁའ་གང་ཞེ་ན
yo ākāso ākāsagataṃ aghaṃ aghagataṃ vivaro vivaragataṃ asamphuṭṭhaṃ catūhi mahābhūtehi|ནམ་མཁའ། ནམ་མཁར་གྱུར་པ། སྟོང་པ། སྟོང་པར་གྱུར་པ། བུ་ག བུ་གར་གྱུར་པ། འབྱུང་བ་ཆེན་པོ་བཞིས་མ་རེག་པ་གང་ཡིན་པ
ākāso|ནམ་མཁའ
tasmiṃ ākāse cittaṃ ṭhapeti saṇṭhapeti anantaṃ pharati|ནམ་མཁའ་དེ་ལ་སེམས་འཇོག ཡང་དག་པར་འཇོག མཐའ་ཡས་པར་ཁྱབ་པར་བྱེད
nti taṃyeva ākāsaṃ viññāṇena phuṭṭhaṃ manasi karoti anantaṃ pharati|སོ་སྙམ་ནས་རྣམ་ཤེས་ཀྱིས་རེག་པའི་ནམ་མཁའ་དེ་ཉིད་ཡིད་ལ་བྱེད། མཐའ་ཡས་པར་ཁྱབ་པར་བྱེད
ti taṃyeva viññāṇaṃ bhāveti vibhāveti antarabhāveti|སྙམ་ནས་རྣམ་ཤེས་དེ་ཉིད་མེད་པར་སྒོམ། རྣམ་པར་མེད་པར་བྱེད། ནུབ་པར་བྱེད
ti passati|ཅེས་མཐོང་
nevasaññīnāsaññī|འདུ་ཤེས་ཅན་ཡང་མིན་འདུ་ཤེས་མེད་པའང་མིན་པ
ti taṃyeva ākiñcaññāyatanaṃ santato manasi karoti saṅkhārāvasesasamāpattiṃ bhāveti|ཞེས་བྱ་བ་ནི་ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད་དེ་ཉིད་ཞི་བར་ཡིད་ལ་བྱེད། འདུ་བྱེད་ཀྱི་ལྷག་མ་དང་བཅས་པའི་སྙོམས་འཇུག་སྒོམ
ti [ayaṃ pāṭho mātikāyaṃ natthi|ཞེས་བྱའོ། [ཚིག་འདི་མངོན་པའི་སྡོམ་ལ་མེད་ཀྱང་
niddese pana sabbapotthakesu dissati]|བསྟན་པ་ལ་དཔེ་ཐམས་ཅད་དུ་སྣང་ངོ་]
cattāri jhānāni|བསམ་གཏན་བཞི་ནི
avasesā dhammā jhānasampayuttā|ཆོས་ལྷག་མ་རྣམས་ནི་བསམ་གཏན་དང་མཚུངས་པར་ལྡན་པའོ
avasesā dhammā jhānasampayuttāti|ཆོས་ལྷག་མ་རྣམས་ནི་བསམ་གཏན་དང་མཚུངས་པར་ལྡན་པའོ
tasmiṃ samaye tivaṅgikaṃ jhānaṃ hoti|དེའི་ཚེ་ཡན་ལག་གསུམ་པའི་བསམ་གཏན་ཡིན
tasmiṃ samaye duvaṅgikaṃ jhānaṃ hoti|དེའི་ཚེ་ཡན་ལག་གཉིས་པའི་བསམ་གཏན་ཡིན
tasmiṃ samaye caturaṅgikaṃ jhānaṃ hoti vicāro pīti sukhaṃ cittassekaggatā|དེའི་ཚེ་དཔྱོད་པ། དགའ་བ། བདེ་བ། སེམས་རྩེ་གཅིག་པ་སྟེ་ཡན་ལག་བཞི་པའི་བསམ་གཏན་ཡིན
tasseva arūpāvacarassa kusalassa kammassa katattā upacitattā vipākaṃ sabbaso ākiñcaññāyatanaṃ|གཟུགས་མེད་ན་སྤྱོད་པའི་དགེ་བའི་ལས་དེ་ཉིད་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་རྣམ་པ་ཐམས་ཅད་དུ་ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད
samatikkamma nevasaññānāsaññāyatanasaññāsahagataṃ sukhassa ca pahānā|ལས་ཡང་དག་པར་འདས་ཏེ་འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད་ཀྱི་འདུ་ཤེས་དང་ལྡན་པ། བདེ་བའང་སྤངས་པ
idha bhikkhu vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṃ savicāraṃ vivekajaṃ|འདི་ན་དགེ་སློང་འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད། མི་དགེ་བའི་ཆོས་རྣམས་ལས་དབེན་པ། རྟོག་པ་དང་བཅས་པ། དཔྱོད་པ་དང་བཅས་པ། དབེན་པ་ལས་སྐྱེས་པ
maggahetukantipi maggādhipatītipi|ལམ་གྱི་རྒྱུ་ཅན་ཞེས་ཀྱང་། ལམ་གྱི་བདག་པོ་ཅན་ཞེས་ཀྱང་
pi|ཡང་
"""))

X.update(table("""
rattiyā pacchimayāmaṃ paccuṭṭhāya caṅkamena nisajjāya āvaraṇīyehi dhammehi cittaṃ parisodheti|མཚན་མོའི་ཐུན་ཐ་མ་ལ་ལངས་ཏེ་འཆག་པ་དང་འདུག་པས་སྒྲིབ་པར་བྱེད་པའི་ཆོས་རྣམས་ལས་སེམས་ཡོངས་སུ་སྦྱོང
evaṃ bhikkhu pubbarattāpararattaṃ jāgariyānuyogamanuyutto|དེ་ལྟར་དགེ་སློང་ནམ་གྱི་སྟོད་དང་སྨད་ལ་མི་ཉལ་བའི་རྣལ་འབྱོར་ལ་བརྩོན་པ
sātacca|རྒྱུན་མི་ཆད་པ་ཞེས་བྱ་བ
nepakka|རྟོག་པ་གྲུང་བ་ཞེས་བྱ་བ
bodhipakkhikānaṃ dhammānaṃ bhāvanānuyogamanuyutto|བྱང་ཆུབ་ཀྱི་ཕྱོགས་ཀྱི་ཆོས་རྣམས་བསྒོམ་པའི་རྣལ་འབྱོར་ལ་བརྩོན་པ
tattha katame bodhipakkhikā dhammā|དེ་ལ་བྱང་ཆུབ་ཀྱི་ཕྱོགས་ཀྱི་ཆོས་རྣམས་གང་ཞེ་ན
bodhipakkhikā dhammā|བྱང་ཆུབ་ཀྱི་ཕྱོགས་ཀྱི་ཆོས་རྣམས
iti te bodhipakkhike dhamme āsevati bhāveti bahulīkaroti|དེ་ལྟར་བྱང་ཆུབ་ཀྱི་ཕྱོགས་ཀྱི་ཆོས་དེ་དག་བསྟེན། བསྒོམ། མང་དུ་བྱེད
kathañca bhikkhu abhikkante paṭikkante sampajānakārī hoti|དགེ་སློང་ཇི་ལྟར་སོང་བ་དང་ལོག་པ་ལ་ཤེས་བཞིན་དུ་བྱེད་པ་ཡིན་ཞེ་ན
"""))
