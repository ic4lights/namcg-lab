# probe_cites2_348_r1.py -- full text of 324 review-r1 L75, head of 311
# proposal-r1, ch17 agenda status lines, and the ledger 347 record counters.
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

L = open('proposals/324-a-matrix-to-modular-map/review-r1.md', encoding='utf-8', errors='replace').read().split('\n')
print('=== 324 review-r1 L75 (full) ===')
print(L[74])
print()

L = open('proposals/311-core-smatter-field-content/proposal-r1.md', encoding='utf-8', errors='replace').read().split('\n')
print('=== 311 proposal-r1 L1-14 ===')
for i in range(0, 14):
    print(i + 1, L[i][:230])
print()

# ch17 agenda: status lines for each problem
t = open('chapters/ch17-agenda.tex', encoding='utf-8', errors='replace').read()
lines = t.split('\n')
print('=== ch17 agenda: Status/Priority/Completion lines ===')
cur = None
for i, l in enumerate(lines):
    m = re.search(r'\\section\*?\{(Problem [A-Z][^}]*)\}', l)
    if m:
        cur = m.group(1)
    if re.search(r'Status:\s*(OPEN|CLOSED|DERIVED)', l):
        st = l.strip()
        pr = lines[i + 1].strip() if i + 1 < len(lines) else ''
        co = lines[i + 2].strip() if i + 2 < len(lines) else ''
        print('%-28s | %s %s | %s' % (cur, st[:60], pr[:40], co[:40]))
print()

# ledger: find the 347 record and counters
t = open('reports/ledger.md', encoding='utf-8', errors='replace').read()
lines = t.split('\n')
print('=== ledger: lines mentioning ordinal 244 / 347 / next free ===')
n = 0
for i, l in enumerate(lines):
    if re.search(r'ordinal 244|next free ledger ordinal|next proposal ID|accepted=14', l):
        print(i + 1, l[:240])
        n += 1
        if n >= 12:
            break