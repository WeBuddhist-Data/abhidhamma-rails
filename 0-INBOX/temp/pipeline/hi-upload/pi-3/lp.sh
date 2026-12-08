#!/usr/bin/env bash
# usage: lp.sh <log name> <line_patch.py args...>   (no lock needed, from the vault root)
cd /d/Work/OpenPecha/abhidhamma-rails || exit 1
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1
LOG="0-INBOX/temp/pipeline/hi-upload/pi-3/$1"; shift
python 4-SYSTEM/Skills/library-upload/scripts/line_patch.py "$@" > "$LOG" 2>&1
rc=$?
echo "exit $rc"
cat "$LOG"
