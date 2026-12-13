# -*- coding: utf-8 -*-
"""Page-count bisection for the r1 -> r2 payload diff (item 196, round 2).

The r1 POST compiles to 531 pages (re-verified live); the r2 POST compiles to
533 pages.  The payload diff is +132 source bytes across four lines (R-1 alpha,
F-1, F-3, R-2 refs).  This script builds the four single-change variants of the
r1 payload and compiles each out-of-repo, reporting the page count of each, to
identify which change (if any) accounts for the two extra pages.

Usage:  python -X utf8 bisect_pages_r2.py A B      (variants A,B)
        python -X utf8 bisect_pages_r2.py C D      (variants C,D)

Variants:
  A: R-1 only (alpha notation in the character display)
  B: F-1 only (a.e.-class equivalence clause)
  C: F-3 only (off-locus equation + forced factors)
  D: R-2 only (closer Definition refs)

Byte literals with backslashes are written doubled (the file is delivered by the
Write tool with literal backslash pairs); no heredoc is involved.
"""
import hashlib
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

def variant(old, new):
    assert src1.count(old) == 1, 'anchor count %d' % src1.count(old)
    return src1.replace(old, new, 1)

# A: R-1 only
old10 = (b'\\psi(\\mathsf r)=\\lvert\\mathsf r\\rvert^{\\mathrm is}e^{\\mathrm in\\arg\\mathsf r},'
         b'\\qquad \\mathrm s\\in\\mathbb R,\\quad \\mathrm n\\in\\mathbb Z,')
new10 = (b'\\psi(\\mathsf r)=\\lvert\\mathsf r\\rvert^{\\mathrm i\\alpha}e^{\\mathrm in\\arg\\mathsf r},'
         b'\\qquad \\alpha\\in\\mathbb R,\\quad \\mathrm n\\in\\mathbb Z,')
# B: F-1 only
old12 = b'the statement that every non-lifted member breaks the cubic term'
new12 = b'the statement that every member that is not almost-everywhere lifted breaks the cubic term'
# C: F-3 only
old13 = (b'the transported \\(\\psi\\) is then a continuous homomorphism of '
         b'\\(\\mathbb C^{*}\\), hence a character, and \\(\\varphi\\) is lifted')
new13 = (b'the transported \\(\\psi\\) then obeys the homomorphism equation off that locus,'
         b' and the circle and radial factors are each forced to be a character,'
         b' so \\(\\varphi\\) is lifted')
# D: R-2 only
old16 = (b'identify \\(-\\mathrm iK_0\\) with \\(H_D\\) or '
         b'\\(\\mathrm d\\Gamma_{\\mathrm F}(k)\\) with \\(U_{\\mathrm{ent}}\\)')
new16 = (b'identify \\(-\\mathrm iK_0\\) with \\(H_D\\) of Definition~\\ref{def:rhoD} or '
         b'\\(\\mathrm d\\Gamma_{\\mathrm F}(k)\\) with \\(U_{\\mathrm{ent}}\\) of Definition~\\ref{def:Uent}')

VARIANTS = {
    'A': variant(old10, new10),
    'B': variant(old12, new12),
    'C': variant(old13, new13),
    'D': variant(old16, new16),
}

pre = pk.read('chapters/appH-microscopic-proofs.tex',
              sha1='9934403e9c7d744b941e291ac07bf7ce81cc4bf1', length=1184650)
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')

for tag in sys.argv[1:]:
    var = VARIANTS[tag]
    payload = pk.to_crlf_payload(var)
    post = pk.splice_before(pre, ANCHOR, payload)
    scratch = tempfile.mkdtemp(prefix='namcg196bisect-')
    assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
    ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post},
                                probes=(), fail_pt=2.0, tag='bisect-' + tag, keep=False)
    pages = [l for l in lines if 'Output written' in l]
    over = [l for l in lines if 'Overfull' in l]
    undef = [l for l in lines if 'undefined' in l]
    print('VARIANT %s: SRC %d B, POST %d B (sha1 %s)' % (tag, len(var), len(post), pk.sha1(post)[:12]))
    for l in pages + over + undef:
        print('   ', l)