import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
want = sys.argv[1:]
for ch, i, n, p, v in pairs():
    if i in want: print(i, n, '\n P', p, '\n V', v)
