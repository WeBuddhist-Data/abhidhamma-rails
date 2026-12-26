# Create the Vietnamese pi-4 subtitle copy from the track copy, the way pi-2/pi-3's were made:
# frontmatter = the track's with " (subtitles)", root_text -> pi-4-subtitle.md, translation_of -> the Pāli
# subtitle copy's text_id, and no library ids (not uploaded); body = make_subtitle_copy.body().
import re, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / '0-INBOX/temp/pipeline/pi-2-subtitle-markers'))
import make_subtitle_copy as M
T = REPO / '3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma'
tr = T / 'pi-4-vietnamese-plain.md'; out = T / 'pi-4-vietnamese-plain-subtitle.md'
assert not out.exists() or '--force' in sys.argv
psub = (REPO / '1-SOURCES/Text/pi-4-subtitle.md').read_text(encoding='utf-8')
psub_text_id = re.search(r'^text_id: (\S+)', psub, re.M).group(1)
fm = tr.read_text(encoding='utf-8').replace('\r\n', '\n').partition('\n---\n')[0].split('\n')
new = []
for l in fm:
    if l.startswith('title: '): l += ' (subtitles)'
    elif l.startswith('root_text: '): l = 'root_text: 1-SOURCES/Text/pi-4-subtitle.md'
    elif re.match(r'(translation_of|text_id|edition_id|toc_id|aligned_to_edition_id): ', l): continue
    new.append(l)
new.append(f'translation_of: {psub_text_id}')
lead = (T / 'pi-3-vietnamese-plain-subtitle.md').read_text(encoding='utf-8').replace('\r\n', '\n').partition('\n---\n')[2]
lead = lead[:len(lead) - len(lead.lstrip('\n'))]
body = M.body(tr, '1-SOURCES/Text/pi-4-subtitle.md')
text = '\n'.join(new) + '\n---\n' + lead + body
if '--write' in sys.argv:
    out.write_text(text, encoding='utf-8', newline='\n'); print('written', out)
mine = M.pieces(body); pali = M.pieces(psub.partition('\n---\n')[2])
ids_m = [i for i, _ in mine]; ids_p = [i for i, _ in pali]
print('pieces: vi', len(mine), 'pali', len(pali), 'same ids in order:', ids_m == ids_p)
print('\n'.join(new[:6]), '...', new[-1])
