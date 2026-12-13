# -*- coding: utf-8 -*-
"""Compile certificate for proposal 201 round 1.

Runs the shared payload_kit self-test, then an out-of-repo pdflatex compile of
namcg-book7.tex with chapters/appH-microscopic-proofs.tex replaced by the spliced
POST bytes produced by make201_r1.py.  The scratch tree is created outside the
repository and removed afterwards by the kit.  Probes are chosen hyphen-safe
(no hyphen inside the probe string, so line-break hyphenation removal in the
kit's text flattening cannot break the match) and are matched against the
flattened PDF text, where the non-breaking space in "Problem~A." reads as a
plain space.

Probe uniqueness: every probe except the shared closer occurs nowhere else in
the manuscript (verified by a byte count across all chapters/*.tex before
pinning: each unique probe has tree count 0 and payload count 1, so a failed
splice cannot pass the certificate); the shared closer
"and close nothing in Problem A." occurs in the integrated item-191..200
payloads (source count 20, expected POST count 21), so its expected count is
more than one; the cert only needs n > 0.

Pass criteria (kit): three pdflatex passes rc 0; zero undefined citations; zero
undefined references; zero multiply-defined references; zero Overfull \\hbox
above 2.0pt; PDF output written; git diff --check clean with the trailing-space
control firing; every probe present at least once.

Run:  python -X utf8 proposals/201-a-rank4-matrix-determined-regulator/cert201_r1.py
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
POST_SHA1 = '1ef012cd604c93d2ace131e1ed60128f3cc11e93'
POST_LEN = 1210202

print('=== payload_kit selftest ===')
pk.selftest()

post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1, 'spliced file sha1 %s != pinned %s' % (pk.sha1(post), POST_SHA1)
assert len(post) == POST_LEN, 'spliced file %d B != pinned %d B' % (len(post), POST_LEN)
print('POST pin verified: %s  %d B' % (POST_SHA1, POST_LEN))

scratch = tempfile.mkdtemp(prefix='namcg201cert-')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch inside repo'
print('scratch (outside repo): %s' % scratch)

probes = (
    # unique to this payload (tree count 0, payload count 1 each), hyphen-safe.
    'generate the full multiplication von Neumann algebra',
    'They do not select a candidate',
    'no strict preference for one candidate arises',
    'Apollonius disks',
    'does not derive the selection within the recorded corpus',
    # shared closer: the integrated item-191..200 payloads carry the same
    # sentence (source count 20, expected POST count 21), so the expected count
    # is more than one; the cert only needs n > 0
    'and close nothing in Problem A.',
)
ok, lines = pk.compile_cert(scratch, {REL: post}, probes=probes, fail_pt=2.0,
                            tag='cert201r1', keep=False)
print('')
print('RESULT: %s' % ('CERT PASS' if ok else 'CERT FAIL'))
sys.exit(0 if ok else 1)