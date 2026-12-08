"""Run 4-SYSTEM's linter read-only: its output goes to lint-out/ here, nothing is written in 4-SYSTEM.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-3-hi-mr-variants/lint_scratch.py <file.md> ..."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(H.parents[3] / "4-SYSTEM/scripts/linter-root-text"))
import build  # noqa: E402
build.OUTPUT_DIR = H / "lint-out"
import lint_text_input  # noqa: E402
sys.argv = ["lint_text_input.py"] + sys.argv[1:]
lint_text_input.main()
