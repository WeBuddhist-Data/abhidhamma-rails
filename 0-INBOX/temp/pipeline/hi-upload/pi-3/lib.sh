#!/usr/bin/env bash
# usage: lib.sh <log name> <library.py args...>   (runs under the shared lock, from the vault root)
cd /d/Work/OpenPecha/abhidhamma-rails || exit 1
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1
LOG="0-INBOX/temp/pipeline/hi-upload/pi-3/$1"; shift
python 0-INBOX/temp/pipeline/pi-2-upload/locked.py python 4-SYSTEM/Skills/library-upload/scripts/library.py "$@" > "$LOG" 2>&1
rc=$?
echo "exit $rc"
grep -v "waiting for the lock" "$LOG"
