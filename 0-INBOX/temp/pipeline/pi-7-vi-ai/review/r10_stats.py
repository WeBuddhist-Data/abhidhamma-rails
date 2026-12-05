import os, glob
B = r'D:\Work\OpenPecha\abhidhamma-rails\AI_translation'
P = os.path.join(B, 'pali', 'pi-7_split_chapters')
V = os.path.join(B, 'vietnamese', 'pi-7-vietnamese-plain-rails_split_chapters')
for f in sorted(os.listdir(P)):
    if f.startswith(('4-1', '4-2', '5-01', '5-02')):
        p = [l.rstrip('\n') for l in open(os.path.join(P, f), encoding='utf-8') if l.strip()]
        vp = os.path.join(V, f)
        v = [l.rstrip('\n') for l in open(vp, encoding='utf-8') if l.strip()] if os.path.exists(vp) else []
        print(f, len(p), len(v), sum(map(len, p)), sum(map(len, v)))
