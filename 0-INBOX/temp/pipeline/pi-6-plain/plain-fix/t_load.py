import common
print(common.ORDER[:6], len(common.ORDER))
d = common.load(common.SRC); print("blocks", sum(len(b) for _, b, _ in d))
print("pali", len(common.pali_index()))
