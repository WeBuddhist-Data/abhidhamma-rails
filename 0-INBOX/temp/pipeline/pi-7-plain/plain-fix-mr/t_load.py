import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common
print(common.ORDER[:4], common.ORDER[-2:], len(common.ORDER))
d = common.load(common.SRC); print("blocks", sum(len(b) for _, b, _ in d))
print("pali", len(common.pali_index()))
