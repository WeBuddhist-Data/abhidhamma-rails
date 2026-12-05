# Bengali pi-1..3: Gemini, term-locked, TPS reference context, copy guard

Scratch record of how `3-TRANSFORMATIONS/Translations/bn-Contemporary-Bengali-Abhidhamma/pi-{1,2,3}-bengali-plain*.md` were made (2026-12-05). Not cited from anywhere.

- `scripts/dm_bn.py`: the runner (`run`, `guard`, `locks`, `render`). It expects `work/` next to itself, so copy `work/` into `scripts/` before re-running. Key: macOS keychain item `gemini-api-key`, never printed.
- `scripts/tb_extract.py`, `scripts/tb_merge.py`: termbase extraction from the TPS-aligned blocks and the lock glossary.
- `work/ledger-pi-N.jsonl`: every API call (Pāli chunk, locked terms sent, output, model, tokens). These hold no TPS text.
- `work/prefer-pi-N.json`: blocks taken from the no-TPS re-run (copy guard).
- `work/heading-fix-pi-N.json`: rule fixes applied at render (pi-3 ordinal *naya* headings; same homage line in every book).
- `work/guard-*.json`, `work/locks-*.json`: copy-guard and lock reports.

Model: gemini-4-carbon, thinking low. Chosen after a 35-unit sample against gemini-3.8-flash.
