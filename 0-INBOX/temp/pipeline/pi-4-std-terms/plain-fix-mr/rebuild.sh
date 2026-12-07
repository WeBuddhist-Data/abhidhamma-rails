#!/bin/zsh
# Marathi Phase A chain end to end (out-pi1 -> fn -> notes -> checks -> termbase -> titles -> samples); run from anywhere
F=${0:A:h}; cd $F
py(){ /opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8 "$@"; }
py rerun_mr.py --log --write | tail -2
rm -rf out-pi1-fn out-pi1-final chk-final
(cd fn && py list_mr.py | head -1 && py apply_mr.py --write | head -1)
py fix2/notes_mr.py --write | tail -2
zsh checks.sh out-pi1-final mr
py ../plain-fix/check2.py out-pi1-final mr | tail -1
py titles_check_mr.py $F/out-pi1-final > titles-check.txt 2>&1; tail -1 titles-check.txt
py termfix_mr.py --write > termfix-dry.txt 2>&1; grep -E '^entries' termfix-dry.txt
py ../plain-fix/termdiff.py mr
py fam_mr.py | head -1
py ../plain-fix/samples.py mr out-pi1-final 4-M-1 4-1 4-26 4-40 4-62 4-132 4-184 4-203
