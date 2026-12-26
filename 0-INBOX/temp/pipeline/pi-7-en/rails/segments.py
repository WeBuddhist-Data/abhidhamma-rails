"""segments.py <chapter> ...: every different stretch between the Pali's own marks, Pali | English, once; leaves out counts, what earlier
chapters already have, and stretches that differ only in the name of the state. The quickest way to read a chapter against the Pali."""
import pathlib
import re
import sys

sys.dont_write_bytecode = True
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
args = sys.argv[1:]
sys.argv = ['book.py', 'none']
import frames_en as F  # noqa: E402

P = H.parents[4] / 'AI_translation/pali/pi-7_split_chapters'
CUT = re.compile(r"…[Pp]e…|…| – |\. ?|[()]")
NAMES = (r"\w*(?:het[uū]|saṅkhat|nidassan|paṭigh|rūp[iī]|lokiy|lokuttar|viññeyy|āsav|saññojan|ganth|ogh|yog|nīvaraṇ|parāmās|parāmaṭṭh"
         r"|upādān|upādin|upādā(?!rūp)|kiles|saṃkiliṭṭh|[sn]ārammaṇ[aoāe](?!pacc)|cetasik|cittas(?:aṃs|ahabh|ampay)|cittavi|cittānup|nocitt|ajjhattik|bāhir"
         r"|s?avitakk|avitakk|s?avicār|avicār|sappītik|appītik|(?:na)?pītisahagat|(?:na)?sukhasahagat|(?:na)?upekkhāsahagat|āvacar|pariyāpann|niyyānik|niyat[oaāe]|sauttar|anuttar|\bs?araṇ)\w*")


def lines(f):
    for raw in f.read_text(encoding='utf-8-sig').splitlines():
        if raw.strip() and raw[0] != '#':
            yield re.sub(r" \^\S+$", '', raw.replace('↩️', '').rstrip())


def key(s):
    s = re.sub(r"\w+paccay(ena paccayo|ā)", r"Z\1", s.strip().lower())
    s = re.sub(r"\b(ne?v?a?)?(dassanena|bhāvanāya) (nabhāvanāya )?pahātabb\w*", 'X', s)
    s = re.sub(NAMES, 'X', s)
    return re.sub(r"X(( ceva| n[ao]| ca)* X)+", 'X', s)


def count(s):
    return F.counts(re.sub(r"^(\w+paccayā )+", '', s.strip(' ,').lower()))


seen = set()
for f in P.glob('*.md'):
    if f.stem[0].isdigit() and f.stem[:4] < min(args):
        seen |= {key(s) for x in lines(f) for s in CUT.split(x)}
for a in args:
    f = next(p for p in P.glob('*.md') if p.stem.startswith(a))
    print('=====', f.stem)
    for x in lines(f):
        try:
            e = F.line(x)
        except Exception as k:  # noqa: BLE001
            print('NOT COVERED', k, '|', x[:150])
            continue
        p, q = CUT.split(x), CUT.split(e)
        if len(p) != len(q):
            print('UNEVEN', x, '\n   >>', e)
            continue
        for s, g in zip(p, q):
            if key(s) and key(s) not in seen and not count(s):
                seen.add(key(s))
                print(s.strip(), '|', g.strip())
