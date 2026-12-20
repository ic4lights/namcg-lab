r"""Item 242 round r1 -- out-of-repo compile certificate.

Splices the r1 canonical payload before the Problem-B anchor in a copy of
chapters/appH-microscopic-proofs.tex taken OUTSIDE the repository, compiles the
full manuscript with pdflatex; bibtex; pdflatex; pdflatex, and scans the log for
undefined references/citations, multiply-defined labels and Overfull \hbox above
2 pt. Probes the PDF text for the new paragraph head, the two display contents
and the scoped closer. Writes only under a fresh %TEMP% directory; no repository
file is touched.

Run:  python -I cert242_r1.py
"""
import hashlib
import importlib.util
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = b'\r\n'

spec = importlib.util.spec_from_file_location('payload_kit', os.path.join(ROOT, 'scripts', 'payload_kit.py'))
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)

ANCHOR = b"\\paragraph{Which first law is established (conditional; not closure).}"
APP = 'chapters/appH-microscopic-proofs.tex'

PROBES = [
    'The apex radial contribution is form-selected',
    'shifted lattices',
    'no self-adjoint extension at the apex is free',
    'the representation already uses the selected branch',
    'the certified roots are exactly',
    'the twisted lattice',
    'which converges',
    'on the half-integer sector',
    'independent of the truncation to within',
    'occupies the zero cell',
    'is not proved in general',
    'they add no closure to the missing step of Problem',
]


def main():
    pre = kit.read(APP, sha1='817b678badc8904ef0369c732b73d6e44f8590b2', length=1376052)
    payload = open(os.path.join(HERE, 'payload_242_r1.tex'), 'rb').read()
    print('PRE  %s  %d B' % (hashlib.sha1(pre).hexdigest(), len(pre)))
    print('PAY  %s  %d B' % (hashlib.sha1(payload).hexdigest(), len(payload)))
    post = kit.splice_before(pre, ANCHOR, payload)
    print('POST %s  %d B  CRLF=%d' % (hashlib.sha1(post).hexdigest(), len(post), post.count(CRLF)))
    assert len(post) == len(pre) + len(payload)

    d = tempfile.mkdtemp(prefix='cert242r1_')
    print('scratch root: %s' % d)
    ok, lines = kit.compile_cert(d, {APP: post}, probes=PROBES, fail_pt=2.0, tag='cert242r1')
    print('CERT_OK %s' % ok)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())