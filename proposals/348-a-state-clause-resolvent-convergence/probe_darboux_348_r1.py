# probe_darboux_348_r1.py -- locate the recorded definition/scope of the
# Darboux tuple / Darboux class and any non-degeneracy statement about theta_0.
import re

P = 'chapters/appH-microscopic-proofs.tex'
txt = open(P, encoding='utf-8').read()
lines = txt.split('\n')

print('=== "Darboux tuple" / "Darboux class" definition contexts (first 8 each) ===')
for pat in [r'Darboux tuple', r'Darboux class']:
    print('--- %s ---' % pat)
    n = 0
    for m in re.finditer(pat, txt):
        ln = txt[:m.start()].count('\n') + 1
        s = max(0, m.start() - 100)
        e = min(len(txt), m.end() + 140)
        ctx = txt[s:e].replace('\r', '').replace('\n', ' | ')
        print('  L%d: ...%s...' % (ln, ctx))
        n += 1
        if n >= 8:
            break
    print()

print('=== non-degeneracy of theta_0 (symplectic / invertible / Pf / det) ===')
for pat in [r'theta_0\\?^{?\\mathrm T}?\\theta_0', r'\\operatorname\{Pf\}\\theta_0', r'\\theta_0\\? is (invertible|nondegenerate|non-degenerate)', r'symplectic', r'\\det\\theta_0', r'\\theta_0\\?^{-1}']:
    print('--- %s ---' % pat)
    n = 0
    for m in re.finditer(pat, txt):
        ln = txt[:m.start()].count('\n') + 1
        s = max(0, m.start() - 90)
        e = min(len(txt), m.end() + 110)
        ctx = txt[s:e].replace('\r', '').replace('\n', ' | ')
        print('  L%d: ...%s...' % (ln, ctx))
        n += 1
        if n >= 5:
            break
    if n == 0:
        print('  (none)')
    print()