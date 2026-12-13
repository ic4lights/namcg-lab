# -*- coding: utf-8 -*-
"""Page-count bisection part 2: three-change combinations of the r1 -> r2 diff.

Usage:  python -X utf8 bisect_pages_r2b.py BCD
        python -X utf8 bisect_pages_r2b.py ABC
Combinations:
  ABC: R-1 + F-1 + F-3 (no R-2)
  ABD: R-1 + F-1 + R-2 (no F-3)
  ACD: R-1 + F-3 + R-2 (no F-1)
  BCD: F-1 + F-3 + R-2 (no R-1)   <- the three text additions, no notation change
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

src1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
BS = bytes([92])
CRLF = bytes([13, 10])

A_old = (b'\\psi(\\mathsf r)=\\lvert\\mathsf r\\rvert^{\\mathrm is}e^{\\mathrm in\\arg\\mathsf r},'
         b'\\qquad \\mathrm s\\in\\mathbb R,\\quad \\mathrm n\\in\\mathbb Z,')
A_new = (b'\\psi(\\mathsf r)=\\lvert\\mathsf r\\rvert^{\\mathrm i\\alpha}e^{\\mathrm in\\arg\\mathsf r},'
         b'\\qquad \\alpha\\in\\mathbb R,\\quad \\mathrm n\\in\\mathbb Z,')
B_old = b'the statement that every non-lifted member breaks the cubic term'
B_new = b'the statement that every member that is not almost-everywhere lifted breaks the cubic term'
C_old = (b'the transported \\(\\psi\\) is then a continuous homomorphism of '
         b'\\(\\mathbb C^{*}\\), hence a character, and \\(\\varphi\\) is lifted')
C_new = (b'the transported \\(\\psi\\) then obeys the homomorphism equation off that locus,'
         b' and the circle and radial factors are each forced to be a character,'
         b' so \\(\\varphi\\) is lifted')
D_old = (b'identify \\(-\\mathrm iK_0\\) with \\(H_D\\) or '
         b'\\(\\mathrm d\\Gamma_{\\mathrm F}(k)\\) with \\(U_{\\mathrm{ent}}\\)')
D_new = (b'identify \\(-\\mathrm iK_0\\) with \\(H_D\\) of Definition~\\ref{def:rhoD} or '
         b'\\(\\mathrm d\\Gamma_{\\mathrm F}(k)\\) with \\(U_{\\mathrm{ent}}\\) of Definition~\\ref{def:Uent}')

def build(letters):
    out = src1
    for L in letters:
        old, new = {'A': (A_old, A_new), 'B': (B_old, B_new),
                    'C': (C_old, C_new), 'D': (D_old, D_new)}[L]
        assert out.count(old) == 1, '%s anchor count %d in combination %s' % (L, out.count(old), letters)
        out = out.replace(old, new, 1)
    return out

pre = pk.read('chapters/appH-microscopic-proofs.tex',
              sha1='9934403e9c7d744b941e291ac07bf7ce81cc4bf1', length=1184650)
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')

for tag in sys.argv[1:]:
    var = build(tag)
    payload = pk.to_crlf_payload(var)
    post = pk.splice_before(pre, ANCHOR, payload)
    scratch = tempfile.mkdtemp(prefix='namcg196bisect2-')
    assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
    ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post},
                                probes=(), fail_pt=2.0, tag='bisect2-' + tag, keep=False)
    pages = [l for l in lines if 'Output written' in l]
    over = [l for l in lines if 'Overfull' in l]
    print('COMBO %s: SRC %d B, POST %d B' % (tag, len(var), len(post)))
    for l in pages + over:
        print('   ', l)