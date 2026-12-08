"""pi-6 copy (2026-12-07) of ../../pi-5-plain/plain-fix/gswap.py, with the Yamaka tenses added to F2M (थी / थीं, होगी /
होंगी, हुईं, गईं, चुकीं, रहतीं, जाएगी / जाएँगी: uppajjittha, uppajjissati …). That was the pi-5 copy (2026-12-07) of ../../pi-4-std-terms/hi/gswap.py, with one addition (PRE_STOP: a «वाला» possessor before a genitive); that was the pi-4 copy (2026-12-03) of ../../pi-3-std-terms/hi/gswap.py (itself from pi-2 / pi-1), unchanged in logic. Noun swap with gender agreement, generalised from ../../pi-1-hi-practitioners/dhamma.py (copied, not imported).

make(subs, change) -> func(masked_block) -> (text, n_nouns, log), for engine.Family(func=...). subs: list of
(regex, new_singular, new_plural_direct, new_oblique_plural); the regex must have a named group 'f' that is 'pl' for a
plural direct form, 'obl' for an oblique plural form, or empty / None for a singular form. change: 'f2m' or 'm2f'.

Per noun occurrence, as dhamma.py does for परिघटना → धम्म:
- PRE: the words before the noun back to the nearest boundary (। ? ; – : ( ) “ ” , newline, और / या, a finite है / हैं):
  listed adjectives and participles of the old gender become the new gender, and a genitive right before the noun
  (की / का / के) agrees.
- POST: only in the direct case (no postposition after the noun): the predicate up to the boundary or the first है / हैं
  (inclusive): होती है → होता है, कही जाती है → कहा जाता है, … (and the reverse for m2f).
Singular direct: -ा / -ी; plural or oblique masculine: -े; feminine plural: -ी (होती हैं).
"""
import re

L = "ऀ-ॣॱ-ॿ"
POSTP = re.compile(r"^ (?:का|के|की|से|में|को|पर|तक|द्वारा|रूपी|वाला|वाले|वाली|सहित|रहित)(?![%s])" % L)   # «X वाला»: वाला agrees with the head, not X
BOUND = r"[।?;–:()“”,\n…]|(?<![%s])(?:और|या|तथा)(?![%s])" % (L, L)
FINITE = re.compile(r"(?<![%s])(?:है|हैं)(?![%s])" % (L, L))
# PRE also stops at a clause-level word: an object or agent marker, a pronoun subject (the noun phrase cannot reach back past it)
PRE_STOP = r"(?<![%s])(?:को|ने|वह|वे|उसे|उन्हें|करता|करती|करते|रहता|रहती|रहते|होता|होती|होते)(?![%s])" % (L, L)
# pi-5 addition: a «…ने वाला / वाले / वाली» possessor before a genitive («इरादा करने वाले के इरादे» -> «… वाले की चेतना»)
# belongs to the possessor, not to the noun: stop after it
PRE_STOP += r"|(?<![%s])(?:वाला|वाले|वाली)(?= (?:का|के|की) )" % L
# pi-6 addition: a locative («… वाले अस्तित्व में», «… जन्म लेने वाले पुरुषों में», «… क्षण में») or «पर» closes another noun
# phrase: the Yamaka puts the place / person before the noun («पाँच समूहों वाले भव में उपेक्षा-इन्द्रिय …»), stop after it
PRE_STOP += r"|(?<![%s])(?:में|पर)(?![%s])" % (L, L)
# feminine form -> (masculine plural / oblique, masculine singular direct)
F2M = {
    "वाली": ("वाले", "वाला"), "जुड़ी": ("जुड़े", "जुड़ा"), "जानी": ("जाने", "जाना"), "छोड़ी": ("छोड़े", "छोड़ा"),
    "चुकी": ("चुके", "चुका"), "घुली-मिली": ("घुले-मिले", "घुला-मिला"), "बुरी": ("बुरे", "बुरा"),
    "कौन-सी": ("कौन-से", "कौन-सा"), "देखी": ("देखे", "देखा"), "समझी": ("समझे", "समझा"), "जैसी": ("जैसे", "जैसा"),
    "ऐसी": ("ऐसे", "ऐसा"), "सारी": ("सारे", "सारा"), "हुई": ("हुए", "हुआ"), "गई": ("गए", "गया"), "बँधी": ("बँधे", "बँधा"),
    "जन्मी": ("जन्मे", "जन्मा"), "उठी": ("उठे", "उठा"), "समाई": ("समाए", "समाया"), "होती": ("होते", "होता"),
    "होतीं": ("होते", "होते"), "जाती": ("जाते", "जाता"), "कही": ("कहे", "कहा"), "सकती": ("सकते", "सकता"),
    "मानी": ("माने", "माना"), "बताई": ("बताए", "बताया"), "पाई": ("पाए", "पाया"), "रहती": ("रहते", "रहता"),
    "अपनी": ("अपने", "अपना"), "भरी": ("भरे", "भरा"), "बनी": ("बने", "बना"), "रही": ("रहे", "रहा"),
    "पहुँची": ("पहुँचे", "पहुँचा"), "दबी": ("दबे", "दबा"), "पड़ी": ("पड़े", "पड़ा"), "लगी": ("लगे", "लगा"),
    "बढ़ी": ("बढ़े", "बढ़ा"), "टिकी": ("टिके", "टिका"), "सधी": ("सधे", "सधा"), "रुकी": ("रुके", "रुका"),
    "सोई": ("सोए", "सोया"), "आई": ("आए", "आया"), "की": ("किए", "किया"),
    # pi-6: the Yamaka tenses (uppajjittha «उत्पन्न हुई थी», uppajjissati «उत्पन्न होगी» …)
    "थी": ("थे", "था"), "थीं": ("थे", "थे"), "होगी": ("होंगे", "होगा"), "होंगी": ("होंगे", "होंगे"), "हुईं": ("हुए", "हुए"),
    "गईं": ("गए", "गए"), "चुकीं": ("चुके", "चुके"), "रहतीं": ("रहते", "रहते"), "जाएगी": ("जाएँगे", "जाएगा"),
    "जाएँगी": ("जाएँगे", "जाएँगे"),
}
# masculine form -> (feminine plural, feminine singular): the feminine has one form, except होतीं (not used)
M2F = {}
for f, (mp, ms) in F2M.items():
    if f in ("होतीं", "की", "थीं", "होंगी", "हुईं", "गईं", "चुकीं", "रहतीं", "जाएँगी"):
        continue
    M2F.setdefault(mp, f); M2F.setdefault(ms, f)
M2F.update({"किया": "की", "किए": "की"})
GEN_F2M = {"की": ("के", "का")}
GEN_M2F = {"का": "की", "के": "की"}


def _rx(forms):
    return re.compile(r"(?<![%s-])(%s)(?![%s-])" % (L, "|".join(sorted(map(re.escape, forms), key=len, reverse=True)), L))


RX_F2M, RX_M2F = _rx([k for k in F2M if k != "की"]), _rx(M2F)
# «की» as a participle (… प्राप्त की गई …) only before a following participle; the genitive की is handled apart
RX_KI = re.compile(r"(?<![%s])की(?= (?:गई|जा|जाती|हुई)(?![%s]))" % (L, L))


def _fix(seg, change, pl_obl, log, side):
    def rep(m):
        w = m.group(1)
        log[f"{side} {w}"] = log.get(f"{side} {w}", 0) + 1
        if change == "f2m":
            return F2M[w][0 if pl_obl else 1]
        return M2F[w]
    seg = (RX_F2M if change == "f2m" else RX_M2F).sub(rep, seg)
    if change == "f2m":
        seg = RX_KI.sub(lambda m: (log.__setitem__(side + " की(ptc)", log.get(side + " की(ptc)", 0) + 1), "किए" if pl_obl else "किया")[1], seg)
    return seg


def make(subs, change):
    comp = [(re.compile(a), sg, pl, ob) for a, sg, pl, ob in subs]

    def func(t):
        log = {}; n = 0
        for rx, sg, pl, ob in comp:
            t2 = t
            for m in reversed(list(rx.finditer(t))):
                n += 1
                form = m.groupdict().get("f") or ""
                after = t2[m.end():]
                obl_sg = form == "" and POSTP.match(after) is not None
                pl_obl = form in ("pl", "obl") or obl_sg
                direct = form == "pl" or (form == "" and not obl_sg)
                new = {"pl": pl, "obl": ob}.get(form, sg)
                if callable(new):
                    new = new(m)
                # POST: the predicate, direct case only
                if direct:
                    b = re.search(BOUND, after); lim = b.start() if b else len(after)
                    f = FINITE.search(after[:lim]); lim = f.end() if f else lim
                    seg = after[:lim]
                    seg2 = _fix(seg, change, form == "pl", log, "post")
                    if change == "m2f" and form == "pl":
                        seg2 = re.sub(r"(?<![%s])होती है(?![%s])" % (L, L), "होती हैं", seg2)
                    t2 = t2[:m.end()] + seg2 + t2[m.end() + lim:]
                # PRE: the noun phrase back to the boundary
                before = t2[:m.start()]
                cut = 0
                for bx in (BOUND, FINITE.pattern, PRE_STOP):
                    last = None
                    for x in re.finditer(bx, before):
                        last = x
                    if last and last.end() > cut:
                        cut = last.end()
                seg = before[cut:]
                seg2 = _fix(seg, change, pl_obl, log, "pre")
                # the genitive right before the noun
                if change == "f2m":
                    seg2, k = re.subn(r"(?<![%s])की(?= $)" % L, "के" if pl_obl else "का", seg2)
                else:
                    seg2, k = re.subn(r"(?<![%s])(?:का|के)(?= $)" % L, "की", seg2)
                if k:
                    log["pre genitive"] = log.get("pre genitive", 0) + k
                t2 = before[:cut] + seg2 + new + t2[m.end():]
            t = t2
        return t, n, log
    return func


def from_subs(subs, change):
    """func for a Family whose subs [(compiled rx, replacement)] change the noun's gender: the number / case of each
    match is read from the old wording's ending (-ों oblique plural; -एँ / -ें / -याँ plural direct; else singular)."""
    def mk(rx, rep):
        def new(m):
            return rep(m) if callable(rep) else m.expand(rep)
        return rx, new

    comp = [mk(rx, rep) for rx, rep in subs]

    def func(t):
        log = {}; n = 0
        for rx, newf in comp:
            t2 = t
            ms = list(rx.finditer(t))
            for j in range(len(ms) - 1, -1, -1):
                m = ms[j]
                n += 1
                prev_end = ms[j - 1].end() if j else 0
                next_gap = (ms[j + 1].start() - m.end()) if j + 1 < len(ms) else None
                old = m.group(0)
                form = "obl" if old.endswith("ों") else "pl" if old.endswith(("एँ", "ें", "याँ")) else ""
                after = t2[m.end():]
                obl_sg = form == "" and POSTP.match(after) is not None
                pl_obl = form in ("pl", "obl") or obl_sg
                direct = form == "pl" or (form == "" and not obl_sg)
                new = newf(m)
                if direct:
                    b = re.search(BOUND, after); lim = b.start() if b else len(after)
                    if next_gap is not None: lim = min(lim, next_gap)
                    f = FINITE.search(after[:lim]); lim = f.end() if f else lim
                    seg = after[:lim]
                    seg2 = _fix(seg, change, form == "pl", log, "post")
                    t2 = t2[:m.end()] + seg2 + t2[m.end() + lim:]
                before = t2[:m.start()]
                cut = prev_end
                for bx in (BOUND, FINITE.pattern, PRE_STOP):
                    last = None
                    for x in re.finditer(bx, before):
                        last = x
                    if last and last.end() > cut:
                        cut = last.end()
                seg = before[cut:]
                seg2 = _fix(seg, change, pl_obl, log, "pre")
                if change == "f2m":
                    seg2, k = re.subn(r"(?<![%s])की(?= $)" % L, "के" if pl_obl else "का", seg2)
                else:
                    seg2, k = re.subn(r"(?<![%s])(?:का|के)(?= $)" % L, "की", seg2)
                if k:
                    log["pre genitive"] = log.get("pre genitive", 0) + k
                t2 = before[:cut] + seg2 + new + t2[m.end():]
            t = t2
        return t, n, log
    return func
