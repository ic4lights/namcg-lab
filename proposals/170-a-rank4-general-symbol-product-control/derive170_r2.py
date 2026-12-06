# -*- coding: utf-8 -*-
"""Item 170 r2: derive payload_src_r2.tex from payload_src_r1.tex by exactly-once replacements
(review-r1 findings 1-3 verbatim; optional finding 4: rename diag matrix T->R, display K_N,
Schwartz-space remark). r1 source is read-only and hash-pinned. Run from the repo root."""
import hashlib, os
D = 'proposals/170-a-rank4-general-symbol-product-control'
src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == '55a2b8969cdd72dd9bb02a904148cf70277ae676'
H = [
 ('F1', rb'let \(\|h\|_A\) be \((2\pi)^{-4}\) times the \(L^1\) norm of the Fourier transform of \(h\circ x\),',
        rb'let \(\|h\|_A\) be \((2\pi)^{-4}\) times the \(L^1\) norm of the Fourier transform \(a\mapsto\int h(x(y))\,\mathrm e^{-\mathrm ia\cdot y}\,\mathrm d^4y\) of \(h\circ x\),'),
 ('F2a', rb'The derivatives are those of the invariant fields:',
         rb'The derivatives are combinations of the fields \(D_k\):'),
 ('F2b', rb'Hilbert--Schmidt norms of invariant-field derivatives alone.',
         rb'Hilbert--Schmidt norms of derivatives along the fields \(D_k\) alone.'),
 ('F3', rb'the error of the truncation at order \(N\) falls as',
        rb'the bound on the error of the truncation at order \(N\) falls as'),
 ('F4a', rb'put \(T=\operatorname{diag}', rb'put \(R=\operatorname{diag}'),
 ('F4b', rb'\Phi\bigl(T(y-y_*)\bigr)', rb'\Phi\bigl(R(y-y_*)\bigr)'),
 ('F4c', rb'\Psi\bigl(T(y-y_*)\bigr)', rb'\Psi\bigl(R(y-y_*)\bigr)'),
 ('F4d', rb'where \(K_N\) is the right-hand side of the first bound evaluated on the profiles in the Euclidean coordinates of \(\mathbb R^4\), divided by \((2\pi)^{-1}\|\Psi\|_{L^2}\).',
         rb'where, with the norms of the profiles taken in the Euclidean coordinates of \(\mathbb R^4\),' + b'\n' +
         rb'\[' + b'\n' +
         rb"K_N=\frac{1}{2^N}\sum_{|\beta|=N}\frac{1}{\beta!}\,\frac{\|\partial^\beta\Phi\|_A\,\|\partial^{\beta'}\Psi\|_{L^2}}{\|\Psi\|_{L^2}}." + b'\n' +
         rb'\]'),
 ('F4e', rb'so the series stops: \(Q(f)Q(g)=',
         rb'so the series stops and, on the Schwartz space, \(Q(f)Q(g)='),
]
out = src
for tag, old, new in H:
    n = out.count(old)
    assert n == 1, (tag, n)
    out = out.replace(old, new)
    print('HUNK %-4s applied once  (-%d +%d B)' % (tag, len(old), len(new)))
# positive control: a stale anchor must be detected
assert out.count(H[0][1]) == 0, 'CTRL: F1 old text survived'
assert b'invariant field' not in out and b'invariant-field' not in out
assert out.count(rb'\bigl(T(') == 0 and rb'(T=' not in out
ctrl = out + H[1][1]
assert ctrl.count(H[1][1]) == 1, 'control'
print('CTRL-FIRED stale-text detector (injected F2a old text found)')
# backslash survival: every r1 command name present in r2 (no escape eating in the edit)
import re
c1 = set(re.findall(rb'[\\][A-Za-z]+', src)); c2 = set(re.findall(rb'[\\][A-Za-z]+', out))
assert c1 <= c2, c1 - c2
print('command names r1 subset of r2: OK (%d r1, %d r2)' % (len(c1), len(c2)))
open(os.path.join(D, 'payload_src_r2.tex'), 'wb').write(out)
print('payload_src_r2.tex sha1 %s %d B' % (hashlib.sha1(out).hexdigest(), len(out)))
