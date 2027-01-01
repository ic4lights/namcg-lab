# probe_notation_348_r1.py -- read-only notation probe for the 348 payload.
# Checks corpus notation conventions inside the 346/347 paragraph range and
# locates the Rayleigh precedent. Prints counts and line numbers only.
import re

P = 'chapters/appH-microscopic-proofs.tex'
txt = open(P, encoding='utf-8').read()
lines = txt.split('\n')
seg = '\n'.join(lines[4125:4399])  # L4126-4399: the 346 state paragraph, the 347 paragraph, Missing step, Supply verdicts

pats = [
    ('transpose \\mathrm T', r'\^\{?\\mathrm T'),
    ('transpose ^T', r'\^T\b'),
    ('transpose ^{T}', r'\^\{T\}'),
    ('operatorname{diag}', r'\\operatorname\{diag\}'),
    ('mathrm{i}', r'\\mathrm i\b'),
    ('hat\\phi', r'\\hat\\phi'),
    ('hat\\Phi', r'\\hat\\Phi'),
    ('plane wave exp', r'e\^\{?\\mathrm i k'),
    ('lambda_{min}', r'\\lambda_\{\\min\}'),
    ('operatorname{ad}', r'\\operatorname\{ad\}'),
    ('mathrm{ad}', r'\\mathrm\{ad\}'),
    ('Rayleigh', r'Rayleigh'),
    ('nu symbol', r'\\nu\b'),
    ('pi_i', r'\\pi_'),
    ('S_i', r'\bS_i'),
    ('r^*', r'r\^\*'),
    ('star brace', r'\\star\}'),
    ('K_w', r'\bK_w\b'),
    ('L(k)', r'\bL\(k\)'),
    ('mathbf{1}', r'\\mathbf\{1\}'),
    ('mathrm{grad}', r'\\mathrm\{grad\}'),
    ('bare grad word', r'\bgrad\b'),
    ('Neumann', r'Neumann'),
    ('Q_X', r'Q_X'),
    ('P_X', r'P_X'),
    ('c^{lk}', r'c\^\{lk\}'),
    ('z^{lk}', r'z\^\{lk\}'),
    ('theta_0^{T} style', r'\\theta_0\^\{?\\mathrm T'),
    ('w \\theta_0', r'w\\theta_0'),
    ('sub-star comm', r'\]_\\star'),
    ('[\\hat X,\\Phi]', r'\\hat X'),
    ('rho_\\epsilon', r'\\rho_\\epsilon'),
    ('Hilbert-Schmidt', r'Hilbert--Schmidt'),
    ('Darboux tuple', r'Darboux tuple'),
    ('Darboux class', r'Darboux class'),
]
for name, p in pats:
    print('%-26s seg=%3d  all=%4d' % (name, len(re.findall(p, seg)), len(re.findall(p, txt))))

print()
for m in re.finditer(r'Rayleigh', txt):
    ln = txt[:m.start()].count('\n') + 1
    print('Rayleigh at line', ln)
for m in re.finditer(r'\\lambda_\{\\min\}', txt):
    ln = txt[:m.start()].count('\n') + 1
    print('lambda_min at line', ln)