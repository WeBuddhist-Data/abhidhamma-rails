"""Tidy pass over the pi-7 Vietnamese senses parts 1-10 (brief: ../vi-senses-tidy-brief.md).

usage (run with python -I -X utf8 -B):
  tidy_senses_vi.py backup               # copy decisions-part1..10.txt to backup-pre-tidy/ (never overwrites)
  tidy_senses_vi.py dump <regex> [tagrx] # decision senses whose headword matches <regex> (case-insensitive;
                                         # optional second regex on the tag), with values and part
  tidy_senses_vi.py tags <regex>         # decision senses whose tag matches <regex>
  tidy_senses_vi.py families             # family wording differences across the ten parts (label stripped)
  tidy_senses_vi.py apply [--write]      # exact tag replacements of the table REPL below; --write writes the
                                         # decisions files (LF) and tidy-log.tsv
  tidy_senses_vi.py samplecheck          # part1-senses.md lines of the 104 sample headwords == sample-senses.md lines
Only decisions-part1..10.txt are edited; the sample headwords of part 1 are never touched.
"""
import os
import re
import shutil
import sys
import unicodedata
from collections import OrderedDict, defaultdict

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import senses_tool_vi as T  # noqa: E402

PARTS = tuple(str(i) for i in range(1, 11))
LABEL = re.compile(r'\s*\(([^()]*)\)\s*$')


def nfc(s):
    return unicodedata.normalize('NFC', s)


def dec_path(k):
    return os.path.join(HERE, f'decisions-part{k}.txt')


def load_all():
    """{part: OrderedDict(hw -> (senses, values))}"""
    out = OrderedDict()
    for k in PARTS:
        rows = T.read_agg(os.path.join(HERE, f'agg-part{k}.tsv'))
        dec = T.read_decisions(dec_path(k))
        d = OrderedDict()
        for hw, (n, senses) in dec.items():
            d[hw] = (senses, rows[hw]['vals'] if hw in rows else {})
        out[k] = d
    return out


def base(tag):
    return LABEL.sub('', tag).strip().rstrip(',')


def label(tag):
    m = LABEL.search(tag)
    return m.group(1) if m else ''


def vals_str(vals, n=4):
    items = list(vals.items())
    s = ' | '.join(f'{v}={c}' for v, c in items[:n])
    return s + (f' | +{len(items) - n}' if len(items) > n else '')


def sense_vals(vs, vals):
    return ' / '.join(vs) if vs else vals_str(vals)


def dump(rx, tagrx=None, by_tag=False):
    r = re.compile(rx, re.I)
    neg = bool(tagrx) and tagrx.startswith('!')
    t = re.compile(tagrx[1:] if neg else tagrx, re.I) if tagrx else None
    data = load_all()
    n = 0
    for k, d in data.items():
        for hw, (senses, vals) in d.items():
            for tag, vs in senses:
                if by_tag:
                    if not r.search(tag):
                        continue
                else:
                    if not r.search(hw) or (t and bool(t.search(tag)) == neg):
                        continue
                n += 1
                print(f'p{k} {hw}: {tag} :: {sense_vals(vs, vals)}')
    print(f'-- {n} senses')


FAMILIES = [
    ('micchatta / sammatta', r'micchatt|sammatt'),
    ('apacaya', r'apacay'),
    ('vitakka', r'vitakk'),
    ('kusala / akusala', r'kusal'),
    ('-ttikam triads', r'ttik'),
    ('saṅkhata', r'saṅkhat'),
    ('abyākata', r'abyākat'),
    ('anuloma', r'anulom'),
    ('paccanīya', r'paccanīy'),
    ('-vāra', r'vār'),
    ('-paccaya', r'paccay'),
    ('-dukaṃ', r'duk'),
    ('-gocchaka', r'gocchak'),
    ('-mūlaka', r'mūlak'),
]


def families():
    data = load_all()
    for name, rx in FAMILIES:
        r = re.compile(rx, re.I)
        groups = defaultdict(list)
        for k, d in data.items():
            for hw, (senses, vals) in d.items():
                if r.search(hw):
                    for t, _ in senses:
                        groups[base(t)].append(f'p{k} {hw} ({label(t)})')
        print(f'\n######## {name}: {len(groups)} distinct base wordings')
        for b, items in sorted(groups.items(), key=lambda x: -len(x[1])):
            print(f'  == {b}  x{len(items)}: ' + ', '.join(items[:6]) + (' ...' if len(items) > 6 else ''))


CONDS = ['root', 'object', 'predominance', 'proximity', 'contiguity', 'co-arising', 'mutuality', 'support',
         'strong-support', 'pre-arising', 'post-arising', 'repetition', 'kamma', 'kamma-result', 'nutriment',
         'faculty', 'jhāna', 'path', 'association', 'dissociation', 'presence', 'absence', 'disappearance',
         'non-disappearance']
ORD = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh',
       'twelfth', 'thirteenth', 'fourteenth', 'fifteenth', 'sixteenth', 'seventeenth', 'eighteenth', 'nineteenth',
       'twentieth', 'twenty-first', 'twenty-second', 'twenty-third', 'last']
CRX = re.compile(r'\b(' + '|'.join(sorted(map(re.escape, CONDS), key=len, reverse=True)) + r')( condition)')
ORX = re.compile(r'\b(' + '|'.join(sorted(map(re.escape, ORD), key=len, reverse=True)) + r')( of the)')


def shape(tag):
    s = CRX.sub(r'X\2', tag)
    s = ORX.sub(r'N\2', s)
    return s


def shapes(rx, tagrx=None):
    """group senses whose headword matches rx (and tag matches tagrx) by tag shape (condition name -> X)"""
    r = re.compile(rx, re.I)
    t = re.compile(tagrx, re.I) if tagrx else None
    groups = defaultdict(list)
    for k, d in load_all().items():
        for hw, (senses, vals) in d.items():
            if not r.search(hw):
                continue
            for tag, vs in senses:
                if t and not t.search(tag):
                    continue
                groups[shape(tag)].append(f'p{k} {hw}')
    for s, items in sorted(groups.items(), key=lambda x: -len(x[1])):
        print(f'== x{len(items)} {s}\n      ' + ', '.join(items[:8]) + (' ...' if len(items) > 8 else ''))


def ordcheck():
    """'the X condition, Nth of the twenty-four': N must be X's number (senses-conventions.md §4.1)"""
    rx = re.compile(r'\b(' + '|'.join(sorted(map(re.escape, CONDS), key=len, reverse=True)) +
                    r') condition, (' + '|'.join(sorted(map(re.escape, ORD), key=len, reverse=True)) +
                    r') of the twenty-four')
    bad = 0
    for k, d in load_all().items():
        for hw, (senses, vals) in d.items():
            for tag, vs in senses:
                for m in rx.finditer(tag):
                    if CONDS.index(m.group(1)) != ORD.index(m.group(2)):
                        bad += 1
                        print(f'p{k} {hw}: {tag}')
    print(f'-- {bad} wrong ordinals')


ENDINGS = sorted(['ṃ', 'o', 'ā', 'e', 'ī', 'u', 'a', 'i', 'aṃ', 'assa', 'ānaṃ', 'āni', 'ena', 'āya', 'ñca', 'ñceva',
                  'ṃyeva', 'mpi', 'pi', 'ssa', 'naṃ', 'nañca', 'ti', 'ūnaṃ', 'ussa', 'iyā', 'ehi', 'esu', 'yā',
                  'ānañca', 'ānañceva', 'eva', 'yeva'], key=len, reverse=True)


def stem(hw):
    s = hw.lower()
    changed = True
    while changed and len(s) > 5:
        changed = False
        for e in ENDINGS:
            if s.endswith(e) and len(s) - len(e) >= 5:
                s = s[:-len(e)]
                changed = True
                break
    return s


def stems():
    """headwords sharing a stem (case endings stripped) whose base wordings differ across parts"""
    groups = defaultdict(lambda: defaultdict(list))
    for k, d in load_all().items():
        for hw, (senses, vals) in d.items():
            if len(senses) != 1:
                continue
            b = base(senses[0][0])
            b = re.sub(r", (first member of a combined heading|also the negated .*|the negated .*|"
                       r"said of (the aggregates|the great elements|phenomena).*|in '.*|as in '.*|the term in .*|"
                       r"often standing for .*|with the .* term.*)$", '', b)
            groups[stem(hw)][b].append(f'p{k} {hw}')
    n = 0
    for st, bases in sorted(groups.items()):
        parts = {it.split()[0] for items in bases.values() for it in items}
        if len(bases) > 1 and len(parts) > 1:
            n += 1
            print(f'== {st}')
            for b, items in bases.items():
                print(f'     {b}  <- ' + ', '.join(items))
    print(f'-- {n} stems with differing wording across parts')


def backup():
    bdir = os.path.join(HERE, 'backup-pre-tidy')
    os.makedirs(bdir, exist_ok=True)
    for k in PARTS:
        dst = os.path.join(bdir, f'decisions-part{k}.txt')
        if os.path.exists(dst):
            print(f'exists, not overwritten: {dst}')
            continue
        shutil.copyfile(dec_path(k), dst)
        print(f'copied -> {dst}')


# ---------------------------------------------------------------------------------------------------------------
# Replacement table: (part, headword, old tag, new tag, reason). Each old tag must occur exactly once in that
# headword's decision line; the replacement is exact. Filled in by the tidy pass (see tidy-notes.md).
# ---------------------------------------------------------------------------------------------------------------
MIC = 'micchatta / sammatta: pi-2 / pi-5 micchattaniyato wording "fixed in wrongness, certain to lead to a wrong destiny" (pi-5 "destined by" forms were terse, unlabelled)'
APA = 'apacaya: pi-2 apacayagami wording "leading to the dismantling of the round of rebirth" (part 4 had "dispersal")'
VIT = 'vitakka: pi-1 / pi-2 / pi-5 vitakko and every adjective "directed thought" (headings had "applied thought")'
KUS = 'kusala / akusala: conventions 4.6 "wholesome / unwholesome, said of phenomena" (pi-4 / pi-5 "skilful / unskilful", "of unwholesome")'
TRI = 'triad ordinal: pi-7 headings 7-4-2-1-20-0 "1-3. Hetuduka-vipakattikam" and 7-4-3-1-11-0 "3-1. Vipakattika-hetudukam" (part 5 wording)'
ABY = 'abyakata: conventions 4.6 abyakato "ethically indeterminate, neither wholesome nor unwholesome" for every form; vipakabyakata conventions wording'
SAN = 'sankhata / sappaccaya: pi-1 / pi-2 / pi-5 sankhatam, sappaccayam wording (terse pi-5 "made", "having supporting conditions")'
ANU = 'anuloma: sample Anulomam wording "direct order, the positive half of a section" (pi-5 terse "direct order")'
HET = 'sahetuka: pi-6 Sahetukam wording "having roots, with a root condition, said of phenomena" (pi-2 "accompanied by root conditions")'
LIA = ('X-sasava / -ganthaniya / -nivaraniya / -samkilesika: pi-1 / pi-2 / pi-5 adjective wording "liable to"; headings and negated '
       'forms had "subject to" (fetters and clinging keep their "subject to")')
SAM = ('sampayutta: "associated (with)", as the pair headings, the association condition and the fetter / hindrance / '
       'misapprehension forms; in pi-7 "conjoined" is the samsattha tag («hòa lẫn», Samsatthavara)')
CLU = 'cluster nouns: pi-1 … pi-5 member wording for every form (nivarana, ogha, yoga, upadana, cetasika)'
NOX = 'no-X pair members with a «không phải loại» value: the polarity wording "…, also the negated X of the negative chapters" (as Nooggham, Nokilesam)'
PAT = 'appatigha / anidassana: the family wording of the other forms (pi-2 anidassanasappatigho)'
UPE = 'upekkha: pi-1 … pi-6 upekkha wording "equanimity, neutral feeling or mental balance"'
SEK = 'asekkha: pi-2 asekkho wording, the majority; vipakadhamma: the adjective wording'
PAR = 'pariyapanna: pi-2 apariyapanno wording "included in the rounds of existence"'
MAH = 'mahantaraduka: part 4 / 5 heading wording'
VIP = 'vipassati: one wording with vipassanti (part 3) "see clearly, with insight", label added'
VIG = 'condition named in a note: the wording of asevanam, anantaram, Upanissayam, arammanam'
AV = 'directed and sustained thought'

REPL = [
    # ---- micchatta / sammatta ----
    (6, 'Micchattaniyataṃ', 'destined by wrongness',
     'fixed in wrongness, certain to lead to a wrong destiny (neuter sg.)', MIC),
    (6, 'micchattaniyatā', 'destined by wrongness',
     'fixed in wrongness, certain to lead to a wrong destiny (nominative pl.)', MIC),
    (6, 'Sammattaniyataṃ', 'destined by rightness',
     'fixed in rightness, certain to lead to a right destiny (neuter sg.)', MIC),
    (6, 'sammattaniyatā', 'destined by rightness',
     'fixed in rightness, certain to lead to a right destiny (nominative pl.)', MIC),
    # ---- apacaya ----
    (6, 'Apacayagāmiṃ', 'leading to dismantling, to the decrease of the round (accusative sg.)',
     'leading to the dismantling of the round of rebirth (accusative sg.)', APA),
    (4, 'Apacayagāmipadaṃ', 'the term leading to dispersal, the part that starts from it (heading)',
     'the term leading to dismantling, the part that starts from it (heading)', APA),
    (4, 'Nevācayagāmināpacayagāmipadaṃ',
     'the term leading neither to accumulation nor to dispersal, the part that starts from it (heading)',
     'the term leading neither to accumulation nor to dismantling, the part that starts from it (heading)', APA),
    # ---- vitakka ----
    (2, 'Vitakkattikaṃ', 'the applied-thought triad, sixth triad of the matrix (heading)',
     'the directed-thought triad, sixth triad of the matrix (heading)', VIT),
    (5, 'Vitakkattika',
     'the applied-thought triad, sixth triad of the matrix, first member of a combined heading (heading fragment)',
     'the directed-thought triad, sixth triad of the matrix, first member of a combined heading (heading fragment)', VIT),
    (4, 'Savitakkadukaṃ', 'the pair of what has applied thought, a pair of the matrix (heading)',
     'the pair of what has directed thought, a pair of the matrix (heading)', VIT),
    (5, 'Savitakkaduka',
     'the pair of what has applied thought, a pair of the matrix, first member of a combined heading (heading fragment)',
     'the pair of what has directed thought, a pair of the matrix, first member of a combined heading (heading fragment)',
     VIT),
    (9, 'savitakkaduke', 'the pair of what has applied thought, a pair of the matrix (locative sg., note)',
     'the pair of what has directed thought, a pair of the matrix (locative sg., note)', VIT),
    (9, 'savitakkadukassa', 'the pair of what has applied thought, a pair of the matrix (genitive sg., note)',
     'the pair of what has directed thought, a pair of the matrix (genitive sg., note)', VIT),
    (4, 'Savitakkasavicārapadaṃ', 'the term with applied and sustained thought, the part that starts from it (heading)',
     f'the term with {AV}, the part that starts from it (heading)', VIT),
    (4, 'Avitakkavicāramattapadaṃ',
     'the term without applied thought but with sustained thought only, the part that starts from it (heading)',
     'the term without directed thought, with sustained thought only, the part that starts from it (heading)', VIT),
    (4, 'Avitakkaavicārapadaṃ', 'the term without applied or sustained thought, the part that starts from it (heading)',
     f'the term without {AV}, the part that starts from it (heading)', VIT),
    # ---- kusala / akusala ----
    (1, 'akusalānaṃ', 'of unwholesome (genitive pl.)', 'unwholesome, said of phenomena (genitive pl.)', KUS),
    (2, 'akusale', "unskilful (accusative pl., also locative in 'akusale niruddhe')",
     "unwholesome, said of phenomena (accusative pl., also locative in 'akusale niruddhe')", KUS),
    (5, 'kusalākusale', 'skilful and unskilful',
     "wholesome and unwholesome, the wholesome or unwholesome mind, in 'kusalākusale niruddhe' (locative sg.)", KUS),
    (10, 'Akusalena', "by unskilful, with the unwholesome term, in 'Akusalena tīṇiyeva' (instrumental sg., note)",
     "unwholesome, with the unwholesome term, in 'Akusalena tīṇiyeva' (instrumental sg., note)", KUS),
    # ---- triad ordinal ----
    (1, 'Vipākattikaṃ', 'the triad of results, a matrix triad (heading)',
     'the triad of results, third triad of the matrix (heading)', TRI),
    # ---- abyākata ----
    (2, 'abyākataṃ', 'ethically indeterminate (neuter sg.)',
     'ethically indeterminate, neither wholesome nor unwholesome (neuter sg.)', ABY),
    (2, 'abyākatañca', "ethically indeterminate (neuter sg., with ca 'and')",
     "ethically indeterminate, neither wholesome nor unwholesome (neuter sg., with ca 'and')", ABY),
    (2, 'abyākatassa', 'ethically indeterminate, said of phenomena (genitive/dative sg.)',
     'ethically indeterminate, neither wholesome nor unwholesome (genitive/dative sg.)', ABY),
    (1, 'abyākatānaṃ', 'ethically indeterminate, said of phenomena (genitive/dative pl.)',
     'ethically indeterminate, neither wholesome nor unwholesome (genitive/dative pl.)', ABY),
    (9, 'abyākate', 'in the undetermined',
     "ethically indeterminate, the term in a count note, in 'abyākate tīṇi' (locative sg., note)", ABY),
    (2, 'vipākābyākate', 'in the resultant undetermined',
     "ethically indeterminate as the result of kamma, said of the aggregates in 'vipākābyākate kiriyābyākate khandhe' "
     "(accusative pl.)", ABY),
    (2, 'vipākābyākatā', 'resultant and undetermined',
     'ethically indeterminate as the result of kamma (nominative pl.)', ABY),
    # ---- saṅkhata / sappaccaya ----
    (9, 'saṅkhato', 'made', 'conditioned, made by conditions (masculine nominative sg.)', SAN),
    (7, 'Sappaccayo', 'having supporting conditions', 'having conditions, conditioned (masculine nominative sg.)', SAN),
    # ---- anuloma ----
    (9, 'anuloma', 'direct order',
     "direct order, the positive half of a section, written short in 'anuloma paccanīyaṃ' (note)", ANU),
    # ---- sahetuka ----
    (7, 'sahetuko', 'with roots, accompanied by root conditions (masculine nominative sg.)',
     'having roots, with a root condition, said of phenomena (masculine nominative sg.)', HET),
    (10, 'sahetukā', 'with roots, accompanied by root conditions (nominative pl.)',
     'having roots, with a root condition, said of phenomena (nominative pl.)', HET),
    # ---- liable to ----
    (4, 'Sāsavadukaṃ', 'the pair of what is subject to the taints, a pair of the matrix (heading)',
     'the pair of what is liable to the taints, a pair of the matrix (heading)', LIA),
    (4, 'Sāsavaduka',
     'the pair of what is subject to the taints, a pair of the matrix, first member of a combined heading (heading fragment)',
     'the pair of what is liable to the taints, a pair of the matrix, first member of a combined heading (heading fragment)',
     LIA),
    (4, 'Āsavasāsavadukaṃ', 'the pair of what is both a taint and subject to the taints, a pair of the matrix (heading)',
     'the pair of what is both a taint and liable to the taints, a pair of the matrix (heading)', LIA),
    (4, 'Āsavasāsavaduka',
     'the pair of what is both a taint and subject to the taints, a pair of the matrix, first member of a combined heading '
     '(heading fragment)',
     'the pair of what is both a taint and liable to the taints, a pair of the matrix, first member of a combined heading '
     '(heading fragment)', LIA),
    (4, 'Āsavavippayuttasāsavadukaṃ',
     'the pair of what is dissociated from the taints but subject to the taints, a pair of the matrix (heading)',
     'the pair of what is dissociated from the taints but liable to the taints, a pair of the matrix (heading)', LIA),
    (4, 'Āsavavippayuttasāsavaduka',
     'the pair of what is dissociated from the taints but subject to the taints, a pair of the matrix, first member of a '
     'combined heading (heading fragment)',
     'the pair of what is dissociated from the taints but liable to the taints, a pair of the matrix, first member of a '
     'combined heading (heading fragment)', LIA),
    (4, 'Ganthaniyadukaṃ', 'the pair of what is subject to the ties, a pair of the matrix (heading)',
     'the pair of what is liable to the ties, a pair of the matrix (heading)', LIA),
    (4, 'Ganthaniyaduka',
     'the pair of what is subject to the ties, a pair of the matrix, first member of a combined heading (heading fragment)',
     'the pair of what is liable to the ties, a pair of the matrix, first member of a combined heading (heading fragment)',
     LIA),
    (4, 'Ganthaganthaniyadukaṃ', 'the pair of what is both a tie and subject to the ties, a pair of the matrix (heading)',
     'the pair of what is both a tie and liable to the ties, a pair of the matrix (heading)', LIA),
    (4, 'Ganthaganthaniyaduka',
     'the pair of what is both a tie and subject to the ties, a pair of the matrix, first member of a combined heading '
     '(heading fragment)',
     'the pair of what is both a tie and liable to the ties, a pair of the matrix, first member of a combined heading '
     '(heading fragment)', LIA),
    (4, 'Ganthavippayuttaganthaniyadukaṃ',
     'the pair of what is dissociated from the ties but subject to the ties, a pair of the matrix (heading)',
     'the pair of what is dissociated from the ties but liable to the ties, a pair of the matrix (heading)', LIA),
    (4, 'Ganthavippayuttaganthaniyaduka',
     'the pair of what is dissociated from the ties but subject to the ties, a pair of the matrix, first member of a '
     'combined heading (heading fragment)',
     'the pair of what is dissociated from the ties but liable to the ties, a pair of the matrix, first member of a '
     'combined heading (heading fragment)', LIA),
    (4, 'Nīvaraṇiyadukaṃ', 'the pair of what is subject to the hindrances, a pair of the matrix (heading)',
     'the pair of what is liable to the hindrances, a pair of the matrix (heading)', LIA),
    (4, 'Nīvaraṇanīvaraṇiyadukaṃ',
     'the pair of what is both a hindrance and subject to the hindrances, a pair of the matrix (heading)',
     'the pair of what is both a hindrance and liable to the hindrances, a pair of the matrix (heading)', LIA),
    (4, 'Nīvaraṇanīvaraṇiyaduka',
     'the pair of what is both a hindrance and subject to the hindrances, a pair of the matrix, first member of a combined '
     'heading (heading fragment)',
     'the pair of what is both a hindrance and liable to the hindrances, a pair of the matrix, first member of a combined '
     'heading (heading fragment)', LIA),
    (4, 'Nīvaraṇavippayuttanīvaraṇiyadukaṃ',
     'the pair of what is dissociated from the hindrances but subject to the hindrances, a pair of the matrix (heading)',
     'the pair of what is dissociated from the hindrances but liable to the hindrances, a pair of the matrix (heading)',
     LIA),
    (4, 'Nīvaraṇavippayuttanīvaraṇiyaduka',
     'the pair of what is dissociated from the hindrances but subject to the hindrances, a pair of the matrix, first '
     'member of a combined heading (heading fragment)',
     'the pair of what is dissociated from the hindrances but liable to the hindrances, a pair of the matrix, first '
     'member of a combined heading (heading fragment)', LIA),
    (4, 'Saṃkilesikadukaṃ', 'the pair of what is subject to defilement, a pair of the matrix (heading)',
     'the pair of what is liable to defilement, a pair of the matrix (heading)', LIA),
    (5, 'Saṃkilesikaduka',
     'the pair of what is subject to defilement, a pair of the matrix, first member of a combined heading (heading '
     'fragment)',
     'the pair of what is liable to defilement, a pair of the matrix, first member of a combined heading (heading '
     'fragment)', LIA),
    (4, 'Kilesasaṃkilesikadukaṃ',
     'the pair of what is both a defilement and subject to defilement, a pair of the matrix (heading)',
     'the pair of what is both a defilement and liable to defilement, a pair of the matrix (heading)', LIA),
    (4, 'Kilesavippayuttasaṃkilesikadukaṃ',
     'the pair of what is dissociated from the defilements but subject to defilement, a pair of the matrix (heading)',
     'the pair of what is dissociated from the defilements but liable to defilement, a pair of the matrix (heading)', LIA),
    (5, 'Kilesavippayuttasaṃkilesikaduka',
     'the pair of what is dissociated from the defilements but subject to defilement, a pair of the matrix, first member '
     'of a combined heading (heading fragment)',
     'the pair of what is dissociated from the defilements but liable to defilement, a pair of the matrix, first member '
     'of a combined heading (heading fragment)', LIA),
    (4, 'Saṃkiliṭṭhasaṃkilesikapadaṃ', 'the term defiled and subject to defilement, the part that starts from it (heading)',
     'the term defiled and liable to defilement, the part that starts from it (heading)', LIA),
    (4, 'Asaṃkiliṭṭhasaṃkilesikapadaṃ',
     'the term undefiled but subject to defilement, the part that starts from it (heading)',
     'the term undefiled but liable to defilement, the part that starts from it (heading)', LIA),
    (4, 'Asaṃkiliṭṭhaasaṃkilesikapadaṃ',
     'the term neither defiled nor subject to defilement, the part that starts from it (heading)',
     'the term undefiled and not liable to defilement, the part that starts from it (heading)', LIA),
    (5, 'Anāsavapadaṃ', 'the taint-free term, what is not subject to the taints, the part that starts from it (heading)',
     'the taint-free term, not an object of the taints, the part that starts from it (heading)', LIA),
    (10, 'Nasaṃkilesikañca',
     "not of the kind subject to defilement, the negated member of the negative chapters (neuter sg., with ca 'and')",
     "not of the kind liable to defilement, the negated member of the negative chapters (neuter sg., with ca 'and')", LIA),
    (10, 'naaganthaniyo',
     'not of the kind not subject to the ties, the negated member of the negative chapters (masculine nominative sg.)',
     'not of the kind not liable to the ties, the negated member of the negative chapters (masculine nominative sg.)', LIA),
    (10, 'naaganthaniyañca',
     "not of the kind not subject to the ties, the negated member of the negative chapters (neuter sg., with ca 'and')",
     "not of the kind not liable to the ties, the negated member of the negative chapters (neuter sg., with ca 'and')", LIA),
    # ---- sampayutta ----
    (7, 'Āsavasampayuttaṃ', 'conjoined with the taints (neuter sg. participle)',
     'associated with the taints (neuter sg. participle)', SAM),
    (7, 'āsavasampayuttassa', 'conjoined with the taints (genitive/dative sg. participle)',
     'associated with the taints (genitive/dative sg. participle)', SAM),
    (7, 'Āsavasampayutto', 'conjoined with the taints (masculine nominative sg. participle)',
     'associated with the taints (masculine nominative sg. participle)', SAM),
    (10, 'āsavasampayuttañca', "conjoined with the taints (neuter sg. participle, with ca 'and')",
     "associated with the taints (neuter sg. participle, with ca 'and')", SAM),
    (8, 'Ganthasampayuttaṃ', 'conjoined with the ties (neuter sg. participle)',
     'associated with the ties (neuter sg. participle)', SAM),
    (8, 'ganthasampayutto', 'conjoined with the ties (masculine nominative sg. participle)',
     'associated with the ties (masculine nominative sg. participle)', SAM),
    (8, 'ganthasampayuttakā', 'conjoined with the ties (nominative pl.)', 'associated with the ties (nominative pl.)', SAM),
    (8, 'ganthasampayuttassa', 'conjoined with the ties (genitive/dative sg. participle)',
     'associated with the ties (genitive/dative sg. participle)', SAM),
    (8, 'ganthasampayuttañca', "conjoined with the ties (neuter sg. participle, with ca 'and')",
     "associated with the ties (neuter sg. participle, with ca 'and')", SAM),
    (9, 'Kilesasampayuttaṃ', 'conjoined with the defilements (neuter sg. participle)',
     'associated with the defilements (neuter sg. participle)', SAM),
    (9, 'kilesasampayutto', 'conjoined with the defilements (masculine nominative sg. participle)',
     'associated with the defilements (masculine nominative sg. participle)', SAM),
    (9, 'Upādānasampayutto', 'conjoined with clinging (masculine nominative sg. participle)',
     'associated with clinging (masculine nominative sg. participle)', SAM),
    (10, 'cittasampayuttakā', 'conjoined with the mind (nominative pl. adjective)',
     'associated with the mind (nominative pl. adjective)', SAM),
    (4, 'sampayuttaṃ', 'conjoined as co-arising mental states (neuter sg. participle)',
     'associated as co-arising mental states (neuter sg. participle)', SAM),
    (4, 'sampayutto', 'conjoined as co-arising mental states (masculine sg. participle)',
     'associated as co-arising mental states (masculine sg. participle)', SAM),
    (6, 'sampayuttakā', 'conjoined, associated with it (nominative pl.)',
     'associated, the states associated with it (nominative pl.)', SAM),
    (4, 'sampayuttādhipati', 'the associated dominant factor, a predominance conjoined with that feeling (nominative sg.)',
     'the associated dominant factor, a predominance associated with that feeling (nominative sg.)', SAM),
    # ---- cluster nouns and no-X members ----
    (8, 'nīvaraṇānaṃ', 'of the obstructions', 'hindrance, obstruction of the mind (genitive/dative pl.)', CLU),
    (8, 'Oghaṃ', 'the torrent', 'flood, sweeping one away (accusative sg.)', CLU),
    (8, 'Yogaṃ', 'bond, a yoke binding to existence (accusative sg.)', 'yoke, binding to existence (accusative sg.)', CLU),
    (4, 'Oghayogagocchakaṃ',
     'the flood and bond clusters, the groups of pairs on the floods and on the bonds (heading)',
     'the flood and yoke clusters, the groups of pairs on the floods and on the yokes (heading)', CLU),
    (9, 'Upādānañceva', 'both clinging, with ceva (nominative sg.)',
     "clinging, a grasping (nominative sg., with ca eva 'both')", CLU),
    (8, 'cetasiko', 'belonging to mind, a concomitant',
     'a mental concomitant, member of the mental-concomitant pair (masculine nominative sg.)', CLU),
    (4, 'Cetasikadukaṃ', 'the mental-factor pair, what accompanies the mind, a pair of the matrix (heading)',
     'the mental-concomitant pair, what accompanies the mind, a pair of the matrix (heading)', CLU),
    (4, 'Cetasikaduka',
     'the mental-factor pair, what accompanies the mind, a pair of the matrix, first member of a combined heading '
     '(heading fragment)',
     'the mental-concomitant pair, what accompanies the mind, a pair of the matrix, first member of a combined heading '
     '(heading fragment)', CLU),
    (10, 'noyogaṃ', 'not a bond, not of the bond kind, also the negated bond of the negative chapters (accusative sg.)',
     'not a yoke, not of the yoke kind, also the negated yoke of the negative chapters (accusative sg.)', CLU),
    (10, 'noyogo',
     'not a bond, not of the bond kind, the negative member of the bond pair (masculine nominative sg.)',
     'not a yoke, not of the yoke kind, also the negated yoke of the negative chapters (masculine nominative sg.)', NOX),
    (10, 'noogho',
     'not a flood, not of the flood kind, the negative member of the flood pair (masculine nominative sg.)',
     'not a flood, not of the flood kind, also the negated flood of the negative chapters (masculine nominative sg.)', NOX),
    (10, 'noupādānaṃ',
     'not a clinging, not of the clinging kind, the negative member of the clinging pair (neuter sg.)',
     'not a clinging, not of the clinging kind, also the negated clinging of the negative chapters (neuter sg.)', NOX),
    (10, 'Nocittānuparivattiṃ',
     'not following upon the mind, not of that kind, the negative member of that pair (accusative sg.)',
     'not following upon the mind, also the negated following-the-mind of the negative chapters (accusative sg.)', NOX),
    (10, 'nocittasaṃsaṭṭhasamuṭṭhānasahabhū',
     'not conjoined with, originating from and coexisting with the mind, the negative member of that pair '
     '(nominative sg., fused compound)',
     'not conjoined with, originating from and coexisting with the mind, also the negated member of the negative '
     'chapters (nominative sg., fused compound)', NOX),
    # ---- appaṭigha / anidassana ----
    (7, 'appaṭighassa', 'of what lacks resistance',
     'non-impinging, not capable of striking against (genitive/dative sg.)', PAT),
    (7, 'Anidassanasappaṭighaṃ', 'invisible and impinging, written as one compound (neuter sg.)',
     'invisible but impinging (neuter sg.)', PAT),
    # ---- upekkhā ----
    (9, 'upekkhaṃ', 'equanimity (accusative sg.)', 'equanimity, neutral feeling or mental balance (accusative sg.)', UPE),
    (9, 'upekkhāya', 'of even-mindedness', 'equanimity, neutral feeling or mental balance (genitive/dative sg.)', UPE),
    # ---- sekkha / vipākadhamma ----
    (6, 'Asekkhaṃ', 'beyond training, of one who has completed the training (neuter sg.)',
     'beyond training, belonging to those who have completed it (neuter sg.)', SEK),
    (9, 'asekkhañca', "beyond training, of one who has completed the training (neuter sg., with ca 'and')",
     "beyond training, belonging to those who have completed it (neuter sg., with ca 'and')", SEK),
    (4, 'Vipākadhammapadaṃ', 'the term productive of results, the part that starts from it (heading)',
     'the term having the nature of yielding results, the part that starts from it (heading)', SEK),
    # ---- pariyāpanna ----
    (4, 'Pariyāpannadukaṃ', 'the pair of what is included in the planes of existence, a pair of the matrix (heading)',
     'the pair of what is included in the rounds of existence, a pair of the matrix (heading)', PAR),
    (5, 'Pariyāpannaduka',
     'the pair of what is included in the planes of existence, a pair of the matrix, first member of a combined heading '
     '(heading fragment)',
     'the pair of what is included in the rounds of existence, a pair of the matrix, first member of a combined heading '
     '(heading fragment)', PAR),
    (10, 'apariyāpannañca', "unincluded, not included in the round of existence (neuter sg., with ca 'and')",
     "not included in the rounds of existence (neuter sg., with ca 'and')", PAR),
    (10, 'Naapariyāpannaṃ',
     'not of the kind not included in the round of existence, the negated member of the negative chapters (neuter sg.)',
     'not of the kind not included in the rounds of existence, the negated member of the negative chapters (neuter sg.)',
     PAR),
    # ---- other ----
    (9, 'mahantaraduke', 'the great intermediate pairs, a group of pairs of the matrix (locative sg., note)',
     'the major intermediate pairs, the long group set between the clusters (locative sg., note)', MAH),
    (3, 'vipassati', 'sees clearly', 'sees clearly, with insight (3rd sg. verb)', VIP),
    (5, 'vigataṃ',
     'disappearance, the disappearance condition, twenty-third of the twenty-four, named in a note (nominative sg.)',
     'the disappearance condition, named in a note (nominative sg.)', VIG),
    (5, 'avigataṃ',
     'non-disappearance, the non-disappearance condition, last of the twenty-four, named in a note (nominative sg.)',
     'the non-disappearance condition, named in a note (nominative sg.)', VIG),
    # ---- found by the stem comparison ----
    (2, 'kiriyābyākate', 'in the functional indeterminate (locative sg.)',
     'merely functional and undetermined (locative sg.)', 'kiriyabyakata: the sample kiriyabyakata wording (pi-5)'),
    (1, 'arūpīnaṃ', 'of the immaterial (genitive pl.)', 'without material form, immaterial (genitive pl.)',
     'arupi: the arupi wording (part 7, conventions 4.6 rupi pattern)'),
    (5, 'ahetuke', "without roots, rootless, said of the aggregates in 'ahetuke vipāke khandhe' (accusative pl. adjective)",
     "without roots, with no root condition, said of the aggregates in 'ahetuke vipāke khandhe' (accusative pl. adjective)",
     'ahetuka: pi-6 Ahetukam wording (first in the source order)'),
    (6, 'ahetukā', 'without roots, rootless (nominative pl.)',
     'without roots, with no root condition, said of phenomena (nominative pl.)', 'ahetuka: pi-6 Ahetukam wording'),
    (7, 'ahetuko', 'without roots, rootless (masculine nominative sg.)',
     'without roots, with no root condition, said of phenomena (masculine nominative sg.)', 'ahetuka: pi-6 Ahetukam wording'),
    (7, 'ahetukassa', 'without roots, rootless (genitive/dative sg.)',
     'without roots, with no root condition, said of phenomena (genitive/dative sg.)', 'ahetuka: pi-6 Ahetukam wording'),
    (1, 'vipākānaṃ', 'resultant, of the results of kamma (genitive/dative pl.)',
     'resultant, result of action (genitive/dative pl.)', 'vipaka: conventions 4.6 pi-1 vipaka wording'),
    (3, 'vipāko', 'resultant, a result of kamma, said of phenomena (masculine nominative sg.)',
     'resultant, result of action, said of phenomena (masculine nominative sg.)', 'vipaka: conventions 4.6 pi-1 vipaka wording'),
    (3, 'vipākassa', 'resultant, a result of kamma, said of phenomena (genitive/dative sg.)',
     'resultant, result of action, said of phenomena (genitive/dative sg.)', 'vipaka: conventions 4.6 pi-1 vipaka wording'),
    (5, 'Vipākañca', "resultant, a result of kamma, said of phenomena (neuter sg. adjective, with ca 'and')",
     "resultant, result of action, said of phenomena (neuter sg. adjective, with ca 'and')",
     'vipaka: conventions 4.6 pi-1 vipaka wording'),
    (2, 'vipākaṃ', 'resultant, a result of kamma, said of phenomena (neuter sg. adjective)',
     'resultant, result of action, said of phenomena (neuter sg. adjective)', 'vipaka: conventions 4.6 pi-1 vipaka wording'),
    (3, 'vipāke', "resultant, a result of kamma, said of the aggregates in 'vipāke khandhe' (accusative pl. adjective)",
     "resultant, result of action, said of the aggregates in 'vipāke khandhe' (accusative pl. adjective)",
     'vipaka: conventions 4.6 pi-1 vipaka wording'),
    (7, 'vipākanti', "resultant, a result of kamma, in 'vipākanti niyāmetabbaṃ' (with the quotation particle -ti)",
     "resultant, result of action, in 'vipākanti niyāmetabbaṃ' (with the quotation particle -ti)",
     'vipaka: conventions 4.6 pi-1 vipaka wording'),
    (1, 'arūpino', 'without material form (nominative pl.)', 'without material form, immaterial (nominative pl.)',
     'arupi: the arupi wording (part 7, conventions 4.6 rupi pattern)'),
    (6, 'saṅghabhedakammaṃ', 'the deed of splitting the Sangha (nominative/accusative sg.)',
     'the deed of splitting the Order (nominative/accusative sg.)', 'sanghabhedakamma: part 3 wording'),
    (9, 'pañcaviññāṇā', 'the five sense-awarenesses',
     'the five kinds of sense consciousness taken together (nominative pl.)',
     'pancavinnana: part 5 Pancavinnanam wording (pi-5 terse tag)'),
    (10, 'naupekkhāsahagataṃ',
     'not of the kind accompanied by equanimity, the negated member of the negative chapters (neuter sg. participle)',
     'not accompanied by equanimity, also the negated accompanied-by-equanimity of the negative chapters '
     '(neuter sg. participle)', 'na-upekkhasahagata: the part 9 wording of the same family'),
    (6, 'sukhassa', 'of pleasure, of the pleasant (genitive sg.)', 'pleasant feeling, mental or bodily (genitive sg.)',
     'sukha «sự dễ chịu»: the sukham wording of the same sense'),
]


def sample_headwords():
    return set(T.read_decisions(os.path.join(HERE, 'decisions-sample.txt')))


def apply(write):
    protected = sample_headwords()
    # always replayed from the pre-tidy backup, so the table and tidy-log.tsv stay complete and the run is repeatable
    texts = {k: open(os.path.join(HERE, 'backup-pre-tidy', f'decisions-part{k}.txt'), encoding='utf-8').read()
             for k in PARTS}
    for k in PARTS:
        if '\r' in texts[k]:
            sys.exit(f'part {k}: CR in decisions file')
    lines = {k: texts[k].split('\n') for k in PARTS}
    errs, log, changed = [], [], defaultdict(set)
    seen = set()
    for part, hw, old, new, why in REPL:
        part, hw, old, new = str(part), nfc(hw), nfc(old), nfc(new)
        if (part, hw, old) in seen:
            errs.append(f'duplicate table row: p{part} {hw} {old!r}')
            continue
        seen.add((part, hw, old))
        if part == '1' and hw in protected:
            errs.append(f'p1 {hw}: sample headword, must not be changed')
            continue
        if ': ' in new or '; ' in new or chr(0x2013) in new or chr(0x2014) in new:
            errs.append(f'p{part} {hw}: new tag has a forbidden sequence: {new!r}')
            continue
        idx = [i for i, l in enumerate(lines[part]) if nfc(l).startswith(hw + ': {')]
        if len(idx) != 1:
            errs.append(f'p{part} {hw}: {len(idx)} decision lines')
            continue
        i = idx[0]
        line = nfc(lines[part][i])
        body = line[len(hw) + 3:-1]
        # a whole tag: preceded by line start or "; ", followed by end or ": " (values follow)
        pat = re.compile(r'(^|; )' + re.escape(old) + r'(?=$|: )')
        hits = pat.findall(body)
        if len(hits) != 1:
            errs.append(f'p{part} {hw}: old tag found {len(hits)} times: {old!r}')
            continue
        if old == new:
            errs.append(f'p{part} {hw}: old == new')
            continue
        newbody = pat.sub(lambda m: m.group(1) + new, body, count=1)
        lines[part][i] = hw + ': {' + newbody + '}'
        changed[part].add(hw)
        log.append((part, hw, old, new, why))
    if errs:
        print(f'APPLY FAILED ({len(errs)}):')
        for e in errs:
            print('  ' + e)
        return 1
    for k in PARTS:
        print(f'part {k}: {len(changed[k])} lines changed')
    print(f'total replacements: {len(log)}')
    if write:
        for k in PARTS:
            with open(dec_path(k), 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(lines[k]))
        with open(os.path.join(HERE, 'tidy-log.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('part\theadword\told tag\tnew tag\treason\n')
            for row in log:
                f.write('\t'.join(row) + '\n')
        print('written: decisions-part1..10.txt, tidy-log.tsv')
    else:
        for row in log:
            print('  p{} {}: {!r} -> {!r}'.format(*row[:4]))
    return 0


def samplecheck():
    sample = [l for l in open(os.path.join(HERE, 'sample-senses.md'), encoding='utf-8').read().splitlines() if l]
    part1 = {T.parse_out_line(l)[0]: l
             for l in open(os.path.join(HERE, 'part1-senses.md'), encoding='utf-8').read().splitlines() if l}
    bad = [l for l in sample if part1.get(T.parse_out_line(l)[0]) != l]
    print(f'sample lines: {len(sample)} | identical in part1-senses.md: {len(sample) - len(bad)}')
    for l in bad:
        print('  DIFFERS: ' + l)
    return 1 if bad else 0


if __name__ == '__main__':
    a = [nfc(x) for x in sys.argv[1:]]
    if a[:1] == ['families']:
        families()
    elif a[:1] == ['dump'] and len(a) in (2, 3):
        dump(a[1], a[2] if len(a) == 3 else None)
    elif a[:1] == ['shapes'] and len(a) in (2, 3):
        shapes(a[1], a[2] if len(a) == 3 else None)
    elif a[:1] == ['stems']:
        stems()
    elif a[:1] == ['ordcheck']:
        ordcheck()
    elif a[:1] == ['tags'] and len(a) == 2:
        dump(a[1], by_tag=True)
    elif a[:1] == ['backup']:
        backup()
    elif a[:1] == ['apply']:
        sys.exit(apply('--write' in a))
    elif a[:1] == ['samplecheck']:
        sys.exit(samplecheck())
    else:
        sys.exit(__doc__)
