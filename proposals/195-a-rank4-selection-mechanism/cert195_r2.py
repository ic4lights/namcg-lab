# -*- coding: utf-8 -*-
"""Compile certificate for proposal 195 round 2.

Runs the shared payload_kit self-test, then an out-of-repo pdflatex compile of
namcg-book7.tex with chapters/appH-microscopic-proofs.tex replaced by the spliced
POST bytes produced by make195_r2.py.  The scratch tree is created outside the
repository and removed afterwards by the kit.  Probes are chosen hyphen-safe
(no hyphen inside the probe string, so line-break hyphenation removal in the
kit's text flattening cannot break the match) and are matched against the
flattened PDF text, where the non-breaking space in "Problem~A." reads as a
plain space.

Round-2 note: the four payload-unique round-1 probes and the shared closer are
re-verified (review-r1 confirms the proposed wording preserves them, closer
count 15); an additional probe for the Finding 2 headline restatement
("no longer discriminated by the quadratic data alone") positively confirms the
round-2 edit is present in the compiled PDF, not only in the source.

Run:  python -X utf8 proposals/195-a-rank4-selection-mechanism/cert195_r2.py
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
POST_SHA1 = '9934403e9c7d744b941e291ac07bf7ce81cc4bf1'
POST_LEN = 1184650

print('=== payload_kit selftest ===')
pk.selftest()

post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1, 'spliced file sha1 %s != pinned %s' % (pk.sha1(post), POST_SHA1)
assert len(post) == POST_LEN, 'spliced file %d B != pinned %d B' % (len(post), POST_LEN)
print('POST pin verified: %s  %d B' % (POST_SHA1, POST_LEN))

scratch = tempfile.mkdtemp(prefix='namcg195cert-')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch inside repo'
print('scratch (outside repo): %s' % scratch)

probes = (
    # unique to this payload (expected count >= 1 each), hyphen-safe
    'the trace cancellation',
    'the flow lies in this lifted family',
    'every member is lifted exactly when',
    'supplies a mechanism beyond the recorded quadratic data',
    # round-2 Finding 2 headline restatement (r2-unique), hyphen-safe
    'no longer discriminated by the quadratic data alone',
    # shared closer: the integrated item-191/192/193/194 payloads carry the same
    # sentence, so the expected count is at least 2; the cert only requires n > 0
    'and close nothing in Problem A.',
)
ok, lines = pk.compile_cert(scratch, {REL: post}, probes=probes, fail_pt=2.0,
                            tag='cert195r2', keep=False)
print('')
print('RESULT: %s' % ('CERT PASS' if ok else 'CERT FAIL'))
sys.exit(0 if ok else 1)