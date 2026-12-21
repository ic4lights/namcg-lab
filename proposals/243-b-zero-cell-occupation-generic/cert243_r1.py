r"""Item 243 r1 -- out-of-repo compile certificate for the canonical payload.

Builds the spliced appH OUTSIDE the repository (pure byte-string insertion of
payload_243_r1_canonical.tex immediately before the unique anchor), then runs
scripts/payload_kit.py compile_cert on it: pdflatex/bibtex/pdflatex/pdflatex,
undefined- and multiply-defined-reference scans, the Overfull \hbox > 2pt scan
(right-margin discipline, author directive 2026-11-26), PDF-text probes and a
throwaway-repository git diff --check with an injected trailing-space control.

Nothing is written inside the repository.  The scratch tree is removed at the end.
Run:  python -I cert243_r1.py
"""
import importlib.util
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = b'\r\n'

spec = importlib.util.spec_from_file_location('payload_kit', os.path.join(ROOT, 'scripts', 'payload_kit.py'))
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)

APP_REL = 'chapters/appH-microscopic-proofs.tex'
ANCHOR = b"\\paragraph{Which first law is established (conditional; not closure).}"
PAYLOAD = os.path.join(HERE, 'payload_243_r1_canonical.tex')
PRE_SHA1 = 'f0d6b98e7e0618f5b42179f0f29d88ea112405c5'
PRE_LEN = 1379493

PROBES = [
    'apex monodromy trace on the vanishing-jump class',
    'is therefore a theorem in both directions',
    'a measurement on a class and not a criterion',
    'identifies as missing is present',
]


def main():
    pre = open(os.path.join(ROOT, APP_REL), 'rb').read()
    assert kit.sha1(pre) == PRE_SHA1, 'appH pin moved: %s' % kit.sha1(pre)
    assert len(pre) == PRE_LEN, 'appH length pin moved'
    pay = open(PAYLOAD, 'rb').read()
    assert pay.count(ANCHOR) == 0, 'payload contains the anchor'
    assert pre.count(ANCHOR) == 1, 'anchor not unique'
    i = pre.index(ANCHOR)
    post = pre[:i] + pay + pre[i:]
    assert len(post) == len(pre) + len(pay)
    print('PRE  %s  %d B  CRLF=%d' % (kit.sha1(pre), len(pre), pre.count(CRLF)))
    print('PAY  %s  %d B  CRLF=%d' % (kit.sha1(pay), len(pay), pay.count(CRLF)))
    print('POST %s  %d B  CRLF=%d  (pure insertion, %+d B, %+d lines)'
          % (kit.sha1(post), len(post), post.count(CRLF), len(pay), pay.count(CRLF)))

    scratch = tempfile.mkdtemp(prefix='namcg243cert-')
    assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT)), 'scratch inside repo'
    print('scratch (outside repo): %s' % scratch)
    try:
        ok, lines = kit.compile_cert(scratch, {APP_REL: post}, probes=PROBES, tag='cert243r1')
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
        print('scratch removed: %s' % (not os.path.exists(scratch)))
    print('CERT %s' % ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())