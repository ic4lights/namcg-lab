r"""Item 241 round r2 -- out-of-repo compile certificate (R6).

Splices the r2 canonical payload before the Problem-B anchor in a copy of
chapters/appH-microscopic-proofs.tex taken OUTSIDE the repository, compiles the
full manuscript with pdflatex; bibtex; pdflatex; pdflatex, and scans the log for
undefined references/citations, multiply-defined labels and Overfull \hbox above
2 pt. Probes the PDF text for the new paragraph head, both corrected regime
sentences and the corrected precision sentence. Writes only under a fresh
%TEMP% directory; no repository file is touched.

Run:  python -I cert241_r2.py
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
    # the new paragraph head
    'The per-ray heat-trace constant is not the Bessel sum over the certified roots',
    # F1 corrected regime sentence 1 (both halves, either side of the apostrophe)
    'When the certified roots carry no channel near the bottom of the spectrum',
    'the three data sets checked have',
    'and positive-root sum equal to the uniform sum minus its',
    # F1 corrected regime sentence 2
    'Where the data do carry a channel close to',
    'the sub-family checked has',
    # F2 corrected precision sentence
    'each to 1.5',
    # E6 / E7 hedges
    'The evidence indicates that the obstruction belongs to the representation',
    'as the missing ingredient, which the trace condition does not capture',
    # F3 bound, unchanged neighbourhood
    'On the sub-family',
]


def main():
    pre = kit.read(APP, sha1='b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8', length=1372301)
    payload = open(os.path.join(HERE, 'payload_241_r2_canonical.tex'), 'rb').read()
    print('PRE  %s  %d B' % (hashlib.sha1(pre).hexdigest(), len(pre)))
    print('PAY  %s  %d B' % (hashlib.sha1(payload).hexdigest(), len(payload)))
    post = kit.splice_before(pre, ANCHOR, payload)
    print('POST %s  %d B  CRLF=%d' % (hashlib.sha1(post).hexdigest(), len(post), post.count(CRLF)))
    assert len(post) == len(pre) + len(payload)

    d = tempfile.mkdtemp(prefix='cert241r2_')
    print('scratch root: %s' % d)
    ok, lines = kit.compile_cert(d, {APP: post}, probes=PROBES, fail_pt=2.0, tag='cert241r2')
    print('CERT_OK %s' % ok)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())