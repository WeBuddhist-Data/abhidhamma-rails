"""read-only: the definitions variants.tsv gives (all, then the track copy's kept ones renumbered)"""
import csv, pathlib
H = pathlib.Path(__file__).resolve().parent
ED = {'sī.': 'шри-ланкийское издание', 'syā.': 'тайское издание', 'ka.': 'камбоджийское издание', 'kaṃ.': 'камбоджийское издание', 'pī.': 'издание PTS',
      'bahūsu': 'многие издания', 'sabbattha': 'все издания', '?': 'предложение редактора', 'saddanībhi': 'Saddanībhi', 'aṭṭhakathā': 'комментарий'}
rows = [r for r in csv.DictReader(open(H / 'variants.tsv', encoding='utf-8'), delimiter='\t') if r['K']]
d = lambda r, n: f'[^d{n}]: {r["ru_lemma"]} ' + ' '.join(f'༼{" | ".join(ED[s] for s in g.split(" | "))}༽ {v}' for g, v in zip(r['sigla'].split(' ; '), r['ru_other'].split(' ; ')))
for r in rows: print(d(r, r['K']), f'  | ^{r["block"]}', '' if r['same_in_ru'] == 'yes' else '  KEPT')
print()
for i, r in enumerate([r for r in rows if r['same_in_ru'] == 'no']): print(d(r, i + 1), f'  | ^{r["block"]} (Pāli d{r["K"]})')
