# review6: is each footnote marker at the first body occurrence of its term in the chapter? Lists, per chapter and term,
# the first occurrence and the marker position when they differ, and terms that occur without any marker.
# usage: fnfirst.py
import re, glob, csv, os, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from blk import S
D = r'ऀ-ॿ'
PAT = {'अव्याकृत': 'अव्याकृत', 'उपादाय रूप': 'उपादाय', 'ग्रन्थ (कायग्रन्थ)': 'ग्रन्थ', 'परामर्श': f'(?<![{D}])परामर्श',
       'योग': f'(?<![{D}])योग(?!्य)', 'लौकिक': 'लौकिक', 'विज्ञप्ती': 'विज्ञप्ती', 'शैक्ष / अशैक्ष': f'(?<![{D}])शैक्ष',
       'हेतू': f'(?<![{D}])हेतू', 'क्रिया': f'(?<![{D}])क्रिया(?![{D}])', 'औद्धत्य': 'औद्धत्य', 'मात्सर्य': 'मात्सर्य',
       'शीलव्रतपरामर्श': 'शीलव्रतपरामर्श', 'शीलव्रतोपादान': 'शीलव्रतोपादान', 'अनुशय': 'अनुशय',
       'प्रतिसम्भिदा': 'प्रतिसम्भिदा', 'प्रतिपदा': 'प्रतिपद', 'प्रत्यय': f'(?<![{D}])प्रत्यय',
       'काम': f'(?<![{D}])काम(?=ां|ा |ाच|ावि|ात|ाप|ाम|\\[| )', 'विभव': 'विभव'}
fn = {}
for row in csv.DictReader(open(f'{S}/in/footnotes-mr.tsv', encoding='utf-8'), delimiter='\t'):
    t = row['term'].split(' (')[0] if row['term'].startswith('प्रतिसम्भिदा') else row['term']
    fn[row['footnote']] = t
    if row['footnote_alt']: fn[row['footnote_alt']] = t
for f in sorted(glob.glob(f'{S}/now/*.md')):
    c = os.path.basename(f).split('-')[0]
    t = open(f, encoding='utf-8').read()
    defs = {m.group(1): fn.get(m.group(2), '?') for m in re.finditer(r'^\[\^(\d+)\]: (.*)$', t, re.M)}
    body = '\n'.join(l for l in t.split('\n') if not l.startswith('#') and not re.match(r'\[\^\d+\]:', l))
    marks = {}
    for m in re.finditer(r'\[\^(\d+)\]', body): marks.setdefault(defs[m.group(1)], m.start())
    for term, pat in PAT.items():
        occ = [m.start() for m in re.finditer(pat, body)]
        if not occ: continue
        mk = marks.get(term)
        first = occ[0]
        if mk is None:
            print(f'{c}\t{term}\tNO NOTE\tfirst: …{body[max(0,first-50):first+25]}…'.replace('\n', ' '))
        else:
            marked = max([o for o in occ if o <= mk] or [mk]); before = [o for o in occ if o < marked]
            if before:
                o = before[0]
                print(f'{c}\t{term}\tLATE ({len(before)} before)\tfirst: …{body[max(0,o-50):o+25]}… | marker: …{body[max(0,mk-40):mk+8]}'.replace('\n', ' '))
