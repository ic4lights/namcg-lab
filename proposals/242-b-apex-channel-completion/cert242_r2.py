r"""Item 242 round r2 -- out-of-repo compile certificate.

Splices the r2 canonical payload before the Problem-B anchor in a copy of
chapters/appH-microscopic-proofs.tex taken OUTSIDE the repository, compiles the
full manuscript with pdflatex; bibtex; pdflatex; pdflatex, and scans the log for
undefined references/citations, multiply-defined labels and Overfull \hbox above
2 pt. Probes the PDF text for the corrected apex sentence, the MINOR 6 sentence,
the unchanged closer and the unchanged per-ray content. PRE is re-verified live
at run time. Writes only under a fresh %TEMP% directory.

Run:  python -I cert242_r2.py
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
    # MAJOR 1: the corrected apex sentence (three fragments spanning it)
    'In the recorded variables',
    'the doubled-coefficient form is',
    'it is finite for the regular branch',
    'with value',
    'and infinite for the singular branch',
    'at every',
    'and for the logarithmic branch',
    # MINOR 1 tail: the closure phrasing
    'whose form domain is the closure of smooth sections under the form norm',
    # MINOR 6: the honest n=2 wording
    'and checked for the two sectors at',
    # unchanged r1 content that must survive
    'The apex radial contribution is form-selected',
    'the certified roots are exactly',
    'the twisted lattice',
    'integer sector',
    'the constant is finite',
    'occupies the zero cell',
    # the unchanged closer
    'they add no closure to the missing step of Problem',
    # NOTE: the r1 kinetic-only sentence is checked ABSENT at the byte level in
    # verify242_r2.py (W7a); compile_cert requires every probe to be PRESENT, so
    # absence probes cannot live in this list.
]


def main():
    pre = kit.read(APP, sha1='817b678badc8904ef0369c732b73d6e44f8590b2', length=1376052)
    payload = open(os.path.join(HERE, 'payload_242_r2_canonical.tex'), 'rb').read()
    print('PRE  %s  %d B  (re-verified live)' % (hashlib.sha1(pre).hexdigest(), len(pre)))
    print('PAY  %s  %d B' % (hashlib.sha1(payload).hexdigest(), len(payload)))
    post = kit.splice_before(pre, ANCHOR, payload)
    print('POST %s  %d B  CRLF=%d' % (hashlib.sha1(post).hexdigest(), len(post), post.count(CRLF)))
    assert len(post) == len(pre) + len(payload)

    d = tempfile.mkdtemp(prefix='cert242r2_')
    print('scratch root: %s' % d)
    ok, lines = kit.compile_cert(d, {APP: post}, probes=PROBES, fail_pt=2.0, tag='cert242r2')
    print('CERT_OK %s' % ok)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())