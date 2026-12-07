import csv,sys
rows=list(csv.DictReader(open(sys.argv[1],encoding="utf-8",newline=""),delimiter="\t",quoting=csv.QUOTE_NONE))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,r in enumerate(rows[a:b],a):
    print(f"=== {i} {r['block']} #{r['idx']} {r['pali_keys']}")
    print("  OLD:",r['pali_old_bracket'])
    print("  DEFS:",r['pali_defs'])
    print("  PB:",r['pali_before'][-90:])
    print("  MYB:",r['my_before'][-120:])
    print("  MY[]:",r['my_bracket'])
    print("  ENai:",r['en_ai_block_notes'][:400])
    print("  ENtr:",r['en_track_block_notes'][:400])
    if len(sys.argv)>4:
        for k in ('my_lemma','my_other','same_in_my','reason','my_footnote'): print("  ",k,":",r[k])
