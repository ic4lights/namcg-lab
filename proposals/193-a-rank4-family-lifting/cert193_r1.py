# -*- coding: utf-8 -*-
"""Compile certificate for proposal 193 round 1.

Runs the shared payload_kit self-test, then an out-of-repo pdflatex compile of
namcg-book7.tex with chapters/appH-microscopic-proofs.tex replaced by the spliced
POST bytes produced by make193_r1.py.  The scratch tree is created outside the
repository and removed afterwards by the kit.  Probes are chosen hyphen-safe
(no hyphen inside the probe string, so line-break hyphenation removal in the
kit's text flattening cannot break the match).

Run:  python -X utf8 proposals/193-a-rank4-family-lifting/cert193_r1.py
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
POST_SHA1 = 'a2ec45688de816adb1aaa92f9cdd20f8b9a4dd0b'
POST_LEN = 1175140

print('=== payload_kit selftest ===')
pk.selftest()

post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1, 'spliced file sha1 %s != pinned %s' % (pk.sha1(post), POST_SHA1)
assert len(post) == POST_LEN, 'spliced file %d B != pinned %d B' % (len(post), POST_LEN)
print('POST pin verified: %s  %d B' % (POST_SHA1, POST_LEN))

scratch = tempfile.mkdtemp(prefix='namcg193cert-')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch inside repo'
print('scratch (outside repo): %s' % scratch)

probes = (
    # unique to this payload (expected count >= 1 each)
    'The candidate family members induced',
    'Hence the lifted members are exactly',
    'violates the homomorphism equation',
    # shared closer: the integrated item-191/192 payloads carry the same sentence,
    # so the expected count is at least 2; the cert only requires n > 0 per probe
    'and close nothing in Problem A.',
)
ok, lines = pk.compile_cert(scratch, {REL: post}, probes=probes, fail_pt=2.0,
                            tag='cert193r1', keep=False)
print('')
print('RESULT: %s' % ('CERT PASS' if ok else 'CERT FAIL'))
sys.exit(0 if ok else 1)