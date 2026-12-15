# -*- coding: utf-8 -*-
"""Derives test_pins_r2.py and cert218_r2.py from the r1 scripts by exactly-once byte replacements (r1 files untouched).
EOL of each source file is preserved. No TeX backslashes are introduced (asserted)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])


def derive(src_name, dst_name, R):
    raw = open(os.path.join(HERE, src_name), 'rb').read()
    crlf = b'\r\n' in raw
    s = raw.replace(b'\r\n', b'\n')
    n_bs = s.count(BS)
    for o, n in R:
        o, n = o.encode('ascii'), n.encode('ascii')
        assert s.count(o) == 1, (src_name, o[:70], s.count(o))
        s = s.replace(o, n)
    assert s.count(BS) == n_bs, 'backslash count changed'
    left = [l for l in s.split(b'\n') if b'_r1' in l or b'-r1' in l or b'R1' in l or b'r1_' in l]
    assert not left, left
    out = s.replace(b'\n', b'\r\n') if crlf else s
    open(os.path.join(HERE, dst_name), 'wb').write(out)
    print('%s -> %s: %d replacements, %d B, EOL %s, backslashes %d unchanged'
          % (src_name, dst_name, len(R), len(out), 'CRLF' if crlf else 'LF', n_bs))


derive('test_pins_r1.py', 'test_pins_r2.py', [
    ('Pin test for proposal 218 round 1:', 'Pin test for proposal 218 round 2:'),
    ("'SRC': (os.path.join(HERE, 'payload_src_r1.tex'), '3238addefc1b4069ce12d9ab6dce6b6d2a2a58cc', 8895),",
     "'SRC': (os.path.join(HERE, 'payload_src_r2.tex'), '07124c93c583a8b30d8a1840e99f63839bce9cf3', 9311),"),
    ("'POST': (os.path.join(HERE, 'appH-spliced-r1.tex'), 'b88485a5ce66ad554c06a8b445611ac9fd109fb3', 1334098),",
     "'POST': (os.path.join(HERE, 'appH-spliced-r2.tex'), '6d3f5fcc7065e53bec982651106bb991ba56c1a0', 1334514),"),
    ("INS_SHA1, INS_LEN, INS_CRLF = '41b01e1e6c725c3ab500bf9e2098c17b7521d18c', 8913, 17",
     "INS_SHA1, INS_LEN, INS_CRLF = '22d438df9de1dcc710ce96a66146269a38d6652c', 9329, 17"),
])

derive('cert218_r1.py', 'cert218_r2.py', [
    ('Out-of-repo compile certificate for proposal 218 round 1', 'Out-of-repo compile certificate for proposal 218 round 2'),
    ("POST_SHA1, POST_LEN = 'b88485a5ce66ad554c06a8b445611ac9fd109fb3', 1334098",
     "POST_SHA1, POST_LEN = '6d3f5fcc7065e53bec982651106bb991ba56c1a0', 1334514"),
    ("post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()",
     "post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()"),
    ("'concern a different object', 'The reconstruction is an input here', CLOSER]",
     "'concern a different object', 'The reconstruction is an input here',\n"
     "          'in the sense of the doubled integral with the fields identified across the slice',\n"
     "          'its edge modes and the measure of the matrix integral are not treated',\n"
     "          'it is not inherited from a reflection of the matrix integral',\n"
     "          'Euclidean Gaussian measure of the background', CLOSER]"),
    ("tempfile.mkdtemp(prefix='cert218r1_')", "tempfile.mkdtemp(prefix='cert218r2_')"),
    ("tag='cert218r1', keep=True)", "tag='cert218r2', keep=True)"),
    ("pdf = os.path.join(scratch, 'cert218r1-src', 'namcg-book7.pdf')", "pdf = os.path.join(scratch, 'cert218r2-src', 'namcg-book7.pdf')"),
    ("_logp = os.path.join(scratch, 'cert218r1-src', 'namcg-book7.log')", "_logp = os.path.join(scratch, 'cert218r2-src', 'namcg-book7.log')"),
    ("print('CERT218-R1', 'PASS' if verdict else 'FAIL')", "print('CERT218-R2', 'PASS' if verdict else 'FAIL')"),
])
