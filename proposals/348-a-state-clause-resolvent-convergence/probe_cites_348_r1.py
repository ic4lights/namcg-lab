# probe_cites_348_r1.py -- print citation pins for the 348 proposal:
# 302 review-r3 around L157 (R2 = delta_IJ contraction),
# 319 proposal-r1 around L233 (R2 label collision / option beta),
# 324 review-r1 around L75 (sub-problem 1 upstream quote),
# 311 folder listing + S_matter O1/O2 content-gate lines.
import io, sys, os, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def show(f, lo, hi, w=210):
    L = open(f, encoding='utf-8', errors='replace').read().split('\n')
    print('=== %s L%d-%d ===' % (f, lo, hi))
    for i in range(lo - 1, min(hi, len(L))):
        print(i + 1, L[i][:w])
    print()

show('proposals/302-a-route-a-dictionary-scoping/review-r3.md', 150, 166)
show('proposals/319-route-a-assumption-dictionary/proposal-r1.md', 225, 242)
show('proposals/324-a-matrix-to-modular-map/review-r1.md', 68, 84)

d = 'proposals/311-core-smatter-field-content'
print('=== %s ===' % d)
print(sorted(os.listdir(d)))
print()
# find O1/O2 content-gate lines in 311 files
for fn in sorted(os.listdir(d)):
    if not fn.endswith('.md'):
        continue
    p = os.path.join(d, fn)
    t = open(p, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'O1|O2|content gate|content-gate', t):
        ln = t[:m.start()].count('\n') + 1
        s = max(0, m.start() - 80)
        e = min(len(t), m.end() + 120)
        ctx = t[s:e].replace('\n', ' | ')
        print('%s L%d: ...%s...' % (fn, ln, ctx[:260]))
        break  # first hit per file is enough for orientation