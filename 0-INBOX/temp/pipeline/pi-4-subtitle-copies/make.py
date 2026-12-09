# Create the English, Burmese and Russian pi-4 subtitle copies from the track copies, the way the Vietnamese
# pi-4 one was made (pali-footnotes/vi_pi4_subtitle.py): frontmatter = the track's with " (subtitles)",
# root_text -> pi-4-subtitle.md, translation_of -> the Pali subtitle copy's text_id, no library ids (not uploaded);
# body = make_subtitle_copy.body(). Dry run by default; --write writes new files only (never overwrites).
import re, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / '0-INBOX/temp/pipeline/pi-2-subtitle-markers'))
import make_subtitle_copy as M
TR = REPO / '3-TRANSFORMATIONS/Translations'
LANGS = [('en-Contemporary-English-Abhidhamma', 'english'), ('my-Contemporary-Burmese-Abhidhamma', 'burmese'),
         ('ru-Contemporary-Russian-Abhidhamma', 'russian')]
ROOT_SUB = '1-SOURCES/Text/pi-4-subtitle.md'
psub = (REPO / ROOT_SUB).read_text(encoding='utf-8').replace('\r\n', '\n')
psub_text_id = re.search(r'^text_id: (\S+)', psub, re.M).group(1)
pali_ids = [i for i, _ in M.pieces(psub.partition('\n---\n')[2])]
for folder, lang in LANGS:
    T = TR / folder
    tr, out = T / f'pi-4-{lang}-plain.md', T / f'pi-4-{lang}-plain-subtitle.md'
    if out.exists():
        print(out.name, 'exists, left alone'); continue
    fm = tr.read_text(encoding='utf-8').replace('\r\n', '\n').partition('\n---\n')[0].split('\n')
    new = []
    for l in fm:
        if l.startswith('title: '): l += ' (subtitles)'
        elif l.startswith('root_text: '): l = f'root_text: {ROOT_SUB}'
        elif re.match(r'(translation_of|text_id|edition_id|toc_id|aligned_to_edition_id): ', l): continue
        new.append(l)
    new.append(f'translation_of: {psub_text_id}')
    lead = (T / f'pi-3-{lang}-plain-subtitle.md').read_text(encoding='utf-8').replace('\r\n', '\n').partition('\n---\n')[2]
    lead = lead[:len(lead) - len(lead.lstrip('\n'))]
    body = M.body(tr, ROOT_SUB)
    ids = [i for i, _ in M.pieces(body)]
    print(f'{out.name}: pieces {len(ids)} (Pali {len(pali_ids)}), same ids in order: {ids == pali_ids};'
          f' footnote defs {len(re.findall(r"(?m)^\[\^f\d+\]: ", body))}, durchen defs {len(re.findall(r"(?m)^\[\^d\d+\]: ", body))}')
    print('   ', ' | '.join(l for l in new if re.match(r'(title|root_text|translation_of): ', l)))
    if '--write' in sys.argv and ids == pali_ids:
        out.write_text('\n'.join(new) + '\n---\n' + lead + body, encoding='utf-8', newline='\n')
        print('    written')
