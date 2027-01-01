# probe_notation2_348_r1.py -- exact-context probe: prints the actual matched
# substrings with line numbers inside the 346/347 segment and a few file-wide
# terms (spectral radius, Fourier, Hilbert-Schmidt, hat X, Phi).
import re

P = 'chapters/appH-microscopic-proofs.tex'
txt = open(P, encoding='utf-8').read()
lines = txt.split('\n')

def show(name, pat, lo=4125, hi=4399, limit=12):
    seg = '\n'.join(lines[lo:hi])
    print('=== %s (segment L%d-L%d) ===' % (name, lo + 1, hi))
    n = 0
    for m in re.finditer(pat, seg):
        ln = seg[:m.start()].count('\n') + lo + 1
        s = max(0, m.start() - 60)
        e = min(len(seg), m.end() + 60)
        ctx = seg[s:e].replace('\r', '').replace('\n', ' | ')
        print('  L%d: ...%s...' % (ln, ctx))
        n += 1
        if n >= limit:
            break
    if n == 0:
        print('  (none)')
    print()

show('transpose', r'\^\{T\}|\^\{\\mathrm T\}|\^T\b')
show('mathrm ad', r'\\mathrm\{ad\}')
show('plane wave', r'e\^\{\\mathrm i k')
show('Missing-step hat X', r'\\hat X', limit=4)
show('Phi bare or hat', r'\\Phi', limit=6)
show('rho_epsilon', r'\\rho_\\epsilon', limit=4)

print('=== file-wide: spectral radius ===')
for m in re.finditer(r'spectral radius', txt):
    ln = txt[:m.start()].count('\n') + 1
    print('  L%d' % ln)
print()
print('=== file-wide: Hilbert-Schmidt in L4340-L4400 ===')
seg2 = '\n'.join(lines[4339:4400])
for m in re.finditer(r'Hilbert', seg2):
    ln = seg2[:m.start()].count('\n') + 4340
    s = max(0, m.start() - 70)
    e = min(len(seg2), m.end() + 70)
    print('  L%d: ...%s...' % (ln, seg2[s:e].replace('\r', '').replace('\n', ' | ')))
print()
print('=== segment: Fourier mentions ===')
seg = '\n'.join(lines[4125:4399])
for m in re.finditer(r'Fourier', seg):
    ln = seg[:m.start()].count('\n') + 4126
    s = max(0, m.start() - 70)
    e = min(len(seg), m.end() + 70)
    print('  L%d: ...%s...' % (ln, seg[s:e].replace('\r', '').replace('\n', ' | ')))