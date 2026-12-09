# pi-4 upload brief (2026-12-09)

The person approved: pi-4 main text + subtitle copy, **testing first, then prod**, for this language ("same as pi-3").
Repo root: `D:\Work\OpenPecha\abhidhamma-rails`. Shell: Git Bash. Always set `PYTHONIOENCODING=utf-8 PYTHONUTF8=1`.

## Tools
- `L=0-INBOX/temp/pipeline/pi-2-upload/locked.py` — wrap EVERY library.py / line_patch.py call: `python $L python <script> ...`
  (other agents run at the same time; the ledger file is loaded and saved whole).
- `S=4-SYSTEM/Skills/library-upload/scripts/library.py`
  - `python $L python $S translation status <notes> --env testing|prod`
  - `python $L python $S translation update <notes> --env X --only details|toc|durchens|footnotes|content|alignment` (dry run; add `--yes` to send; on prod also `--confirm prod`)
  - `python $L python $S translation push <notes> --env X` (dry run; `--yes` sends; prod also `--confirm prod`) — for the subtitle copy, which is new
- `P=4-SYSTEM/Skills/library-upload/scripts/line_patch.py`
  - `python $L python $P <note> --kind translation --env X` (dry run) / `--send` (prod also `--confirm prod`)
  - whole-line replaces that keep every segment id (about 2 s a line). Use it when status says
    "resegment-needed ... whole-line replaces would keep every segment".

## Order, per environment (testing, then prod)
1. status (main + subtitle) -> log.
2. Main text content: `update --only content` if status says content-patchable; line_patch if it says whole-line
   replaces keep every segment. Dry run first, then send.
3. status again; then whatever it still lists for the main text (details, toc, durchens, footnotes, alignment):
   dry run, then send, each step.
4. Subtitle copy: `push` (dry run, then `--yes`).
5. status of both -> must be `ok`. Only then go to prod and repeat 1-5 there.

## Rules
- Dry run before every send. Log every command's output to `0-INBOX/temp/pipeline/<lang>-upload/pi-4/`,
  numbered `testing-NN-<step>.txt` / `prod-NN-<step>.txt`.
- line_patch timeout ("read operation timed out" etc.): do NOT resend at once. Dry-run until clean; send again only
  when two dry runs about a minute apart agree (an unclean replay means a timed-out request is still landing).
- Any 504 / timeout on another step: re-check status before retrying; never retry blindly.
- Never re-segment or `replace` an edition. If status says only `replace` would do (no line-patch route), STOP and report.
- Never hand-edit ledgers, frontmatter or ids. The tool writes the new toc_id into the frontmatter on prod; that is expected.
- No commits, no pushes to git. No Studio calls (line_patch keeps segment ids; the subtitle copy is new).
- If the permission system refuses an action, do not retry it another way: stop and report exactly what was refused.
- Edit no note text. If a note looks wrong, stop and report.

## Report (short)
Per environment: status before, what was sent (lines patched, timeouts, toc old -> new, durchens/footnotes counts,
subtitle text/edition/toc ids), status after. Anything refused or left undone.
