# -*- coding: utf-8 -*-
"""Compile certificate for proposal 196 round 1.

Runs the shared payload_kit self-test, then an out-of-repo pdflatex compile of
namcg-book7.tex with chapters/appH-microscopic-proofs.tex replaced by the spliced
POST bytes produced by make196_r1.py.  The scratch tree is created outside the
repository and removed afterwards by the kit.  Probes are chosen hyphen-safe
(no hyphen inside the probe string, so line-break hyphenation removal in the
kit's text flattening cannot break the match) and are matched against the
flattened PDF text, where the non-breaking space in "Problem~A." reads as a
plain space.

The heading probe drops the capitalised initial "The": the paragraph heading
renders with its original case (no titlesec/small-caps redefinition in the
preamble), which pdftotext preserves, so the case-sensitive match uses the
lowercase substring "family defect as character rigidity".  A lowercase probe
beginning "the family defect ..." would miss the capitalised heading initial.

Pass criteria (kit): three pdflatex passes rc 0; zero undefined citations; zero
undefined references; zero multiply-defined references; zero Overfull \\hbox
above 2.0pt; PDF output written; git diff --check clean with the trailing-space
control firing; every probe present at least once.

Run:  python -X utf8 proposals/196-a-rank4-general-breaking/cert196_r1.py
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
POST_SHA1 = '3d3f6621247d583bb81e3b1db3db4fdabbd281bd'
POST_LEN = 1187934

print('=== payload_kit selftest ===')
pk.selftest()

post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1, 'spliced file sha1 %s != pinned %s' % (pk.sha1(post), POST_SHA1)
assert len(post) == POST_LEN, 'spliced file %d B != pinned %d B' % (len(post), POST_LEN)
print('POST pin verified: %s  %d B' % (POST_SHA1, POST_LEN))

scratch = tempfile.mkdtemp(prefix='namcg196cert-')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch inside repo'
print('scratch (outside repo): %s' % scratch)

probes = (
    # unique to this payload (expected count >= 1 each), hyphen-safe.
    # heading probe: case-safe substring (the rendered heading keeps its
    # capitalised initial "The", which pdftotext preserves)
    'family defect as character rigidity',
    'carries the composition law to the product',
    'the lifted family becomes the continuous characters',
    'this rigidity is not established',
    # shared closer: the integrated item-191..195 payloads carry the same
    # sentence, so the expected count is more than one; the cert only needs n > 0
    'and close nothing in Problem A.',
)
ok, lines = pk.compile_cert(scratch, {REL: post}, probes=probes, fail_pt=2.0,
                            tag='cert196r1', keep=False)
print('')
print('RESULT: %s' % ('CERT PASS' if ok else 'CERT FAIL'))
sys.exit(0 if ok else 1)