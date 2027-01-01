# probe_status_348_r1.py -- derive the current critical-path list from the
# problem-ledger appendix (appH status lines) and the ch17 criterion passage;
# locate the ledger's last Counters line.
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

t = open('chapters/appH-microscopic-proofs.tex', encoding='utf-8', errors='replace').read()
lines = t.split('\n')
print('=== appH: Problem section headers + Status lines ===')
cur = None
for i, l in enumerate(lines):
    m = re.search(r'\\section\{([^}]*)\}', l)
    if m and re.search(r'Problem', m.group(1)):
        cur = m.group(1)
        print('L%d SECTION: %s' % (i + 1, cur))
    m2 = re.search(r'Status:\s*([A-Z]+)', l)
    if m2 and cur:
        print('   L%d %s | %s' % (i + 1, l.strip()[:70], lines[i + 1].strip()[:50] if i + 1 < len(lines) else ''))
print()

t2 = open('chapters/ch17-agenda.tex', encoding='utf-8', errors='replace').read()
lines2 = t2.split('\n')
print('=== ch17: lines naming the required problems / criterion ===')
n = 0
for i, l in enumerate(lines2):
    if re.search(r'\bA, B, C, D1, E, F|G-derived|requires|completion criterion|critical.path', l, re.I):
        print('L%d: %s' % (i + 1, l.strip()[:200]))
        n += 1
        if n >= 20:
            break
print()

t3 = open('reports/ledger.md', encoding='utf-8', errors='replace').read()
lines3 = t3.split('\n')
print('=== ledger: last three Counters lines ===')
idx = [i for i, l in enumerate(lines3) if 'Counters:' in l]
for i in idx[-3:]:
    print('L%d: %s' % (i + 1, lines3[i][:300]))