# -*- coding: utf-8 -*-
"""Compile certificate for proposal 191 round 2.

Runs the shared payload_kit self-test, then an out-of-repo pdflatex compile of
namcg-book7.tex with chapters/appH-microscopic-proofs.tex replaced by the spliced
POST bytes produced by make191_r2.py.  The scratch tree is created outside the
repository and removed afterwards by the kit.

Identical in structure to cert191_r1.py; the only differences are the pinned
r2 POST bytes and the two probes that check the F1/F2 corrections reached the
typeset text (the r1 payload's "so it selects none." tail and its unqualified
"matrix-integral weight on the fluctuation space" subject must be ABSENT from
the r2 source; the certificate checks their replacements are present).

Probes avoid hyphenated compounds: TeX may break a line at a hyphen and the
kit's flattening then joins the halves without the hyphen, which would make a
probe containing a hyphenated word report 0 for a purely typographic reason.

Run:  python -X utf8 proposals/191-a-rank4-fluct-weight-selects-j/cert191_r2.py
Expected final line:  CERT PASS
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

REL = 'chapters/appH-microscopic-proofs.tex'
POST_SHA1 = '068856a96b40b2618e7d4c11cbcccf3605100635'
POST_LEN = 1167023

print('=== payload_kit selftest ===')
pk.selftest()

post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1, 'spliced file sha1 %s != pinned %s' % (pk.sha1(post), POST_SHA1)
assert len(post) == POST_LEN, 'spliced file %d B != pinned %d B' % (len(post), POST_LEN)
print('POST pin verified: %s  %d B' % (POST_SHA1, POST_LEN))

# the two flagged fragments must not survive into the spliced file
assert post.count(b'so it selects none.') == 0, 'F1/F2: r1 tail still in the spliced file'
assert post.count(b'A matrix-integral weight on the fluctuation space') == 0, \
    'F1/F2: r1 subject still in the spliced file'
print('flagged r1 fragments absent from the spliced file')

scratch = tempfile.mkdtemp(prefix='namcg191cert-')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch inside repo'
print('scratch (outside repo): %s' % scratch)

probes = (
    'The recorded matrix data supplies no selection weight for the complex structure.',
    'The two act on different factors of',
    'so the charge on that side selects no member.',
    'built from traces of transferred operators',
    'and close nothing in Problem A.',
)
ok, lines = pk.compile_cert(scratch, {REL: post}, probes=probes, fail_pt=2.0,
                            tag='cert191r2', keep=False)
print('')
print('RESULT: %s' % ('CERT PASS' if ok else 'CERT FAIL'))
sys.exit(0 if ok else 1)