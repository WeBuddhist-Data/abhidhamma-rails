"""Phase B (pi-5; copied from ../../../pi-4-std-terms/plain-fix/phaseB/run_lint.py): the linter or the parser (4-SYSTEM/scripts/{linter,parser}-root-text), OFFLINE, outputs into
plain-out/4-SYSTEM/scripts/<tool>/output/. Nothing in 4-SYSTEM is changed: the language list is the cached languages.py
(load_languages() replaced before the first run, so no GET /v2/languages and no rewrite of languages.py), VAULT_API_BASE
is http://127.0.0.1:9, every socket connection is refused and counted, and no bytecode is written.
usage (from the repo root): run_lint.py lint <file.md>...   |   run_lint.py parse <file.md> <file.lint.json>"""
import os, sys, socket
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[5]
OUT = HERE.parents[1] / "plain-out/4-SYSTEM/scripts"
os.environ["VAULT_API_BASE"] = "http://127.0.0.1:9"
CALLS = []
def refuse(*a, **k):
    CALLS.append(a[:2]); raise ConnectionRefusedError("offline run: no network")
socket.create_connection = refuse
socket.socket.connect = lambda self, addr: refuse(addr)
socket.socket.connect_ex = lambda self, addr: refuse(addr)
socket.getaddrinfo = refuse
mode, args = sys.argv[1], sys.argv[2:]
tool = {"lint": "linter-root-text", "parse": "parser-root-text"}[mode]
sys.path.insert(0, str(REPO / "4-SYSTEM/scripts" / tool))
code = 0
try:
    if mode == "lint":
        import constants
        constants.load_languages = lambda: False
        import lint_text_input as L, build
        L.load_languages = lambda: False
        build.OUTPUT_DIR = OUT / tool / "output"
        L.main(args)
    else:
        import parser as P
        P.OUTPUT_DIR = OUT / tool / "output"
        P.main(args)
except SystemExit as e:
    code = e.code or 0
print(f"[offline] network attempts: {len(CALLS)}", CALLS[:3])
sys.exit(code)
