"""Old (0-INBOX pi-2-subtitle-markers/align_check.py) vs new (skill) content checker: flagged units per file."""
import sys, importlib.util
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, '4-SYSTEM/Skills/subtitle-markers/scripts'); import align_check as NEW
T = '3-TRANSFORMATIONS/Translations/'
for n in (1, 2):
    for f in (T+f'hi-Contemporary-Hindi-Abhidhamma/pi-{n}-hindi-plain.md', T+f'mr-Contemporary-Marathi-Abhidhamma/pi-{n}-marathi-plain.md',
              T+f'en-Contemporary-English-Abhidhamma/pi-{n}-english-plain.md', f'1-SOURCES/Translations/Thai/th-{n}-thai_tipitaka.md'):
        spec = importlib.util.spec_from_file_location('old', '0-INBOX/temp/pipeline/pi-2-subtitle-markers/align_check.py'); OLD = importlib.util.module_from_spec(spec)
        sys.argv = ['x', '--pali', f'1-SOURCES/Text/pi-{n}.md']; spec.loader.exec_module(OLD)
        o = {u for _, u, _, _ in OLD.check(f)[0]}; nw = {u for _, u, _, _ in NEW.check(f)[0]}
        print(f'{Path(f).name:28} old {len(o):3}  new {len(nw):3}  only old {sorted(o - nw)[:5]}  only new {sorted(nw - o)[:5]}')
