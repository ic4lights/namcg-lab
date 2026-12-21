r"""Item 243 r2 -- out-of-repo compile certificate for the canonical payload.

Builds the spliced appH OUTSIDE the repository (pure byte-string insertion of
payload_243_r2_canonical.tex immediately before the unique anchor), then runs
scripts/payload_kit.py compile_cert on it: pdflatex/bibtex/pdflatex/pdflatex,
undefined- and multiply-defined-reference scans, the Overfull \hbox > 2pt scan
(right-margin discipline, author directive 2026-11-26), PDF-text probes and a
throwaway-repository git diff --check with an injected trailing-space control.
The Overfull \hbox scan is otherwise unexercised by a clean build (r1 reported
total 0), so --ctrl runs a SECOND compile with a 300-character unbreakable
inline-math run spliced in ahead of the payload and asserts the scan FIRES
(CERT FAIL with an overfull box above the 2pt threshold).  That is the
positive control proving the right-margin scan is real rather than vacuous.

Nothing is written inside the repository.  The scratch tree is removed at the end.
Run:  python -I cert243_r2.py           real certificate
      python -I cert243_r2.py --ctrl    overfull positive control (must FAIL)
"""
import importlib.util
import os
import re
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
PAYLOAD = os.path.join(HERE, 'payload_243_r2_canonical.tex')
PRE_SHA1 = 'f0d6b98e7e0618f5b42179f0f29d88ea112405c5'
PRE_LEN = 1379493

# r2 probes: the five corrected passages, plus one unchanged r1 phrase as a
# control on the probe machinery.  No probe contains a hyphenated word that
# LaTeX could break at (the kit's flattener deletes hyphen-at-line-break).
PROBES = [
    'coefficient is negative for positive',
    'cannot fall below',
    'the bottom channel can still be missing',
    'the certified set is the free lattice',
    'transmission data together with the recorded gluings',
    'is therefore a theorem in both directions',
]

OV = re.compile(r'Overfull hbox: total (\d+), > 2\.0pt (\d+), max ([\d.]+)pt')


def main():
    ctrl = '--ctrl' in sys.argv
    pre = open(os.path.join(ROOT, APP_REL), 'rb').read()
    assert kit.sha1(pre) == PRE_SHA1, 'appH pin moved: %s' % kit.sha1(pre)
    assert len(pre) == PRE_LEN, 'appH length pin moved'
    pay = open(PAYLOAD, 'rb').read()
    assert pay.count(ANCHOR) == 0, 'payload contains the anchor'
    assert pre.count(ANCHOR) == 1, 'anchor not unique'
    i = pre.index(ANCHOR)
    if ctrl:
        # positive control: an unbreakable 300-char inline-math run spliced in
        # AHEAD of the payload.  It must push an Overfull \hbox past 2pt and
        # make the certificate FAIL; a PASS here would mean the scan is dead.
        pay = b'\\noindent\\(' + b'x' * 300 + b'\\)' + CRLF * 2 + pay
        tag = 'cert243r2ctrl'
        print('CONTROL: overfull positive control (300-char unbreakable inline math)')
    else:
        tag = 'cert243r2'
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
        ok, lines = kit.compile_cert(scratch, {APP_REL: post},
                                     probes=[] if ctrl else PROBES, tag=tag)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
        print('scratch removed: %s' % (not os.path.exists(scratch)))
    if ctrl:
        m = OV.search('\n'.join(lines))
        assert m, 'no Overfull line reported: %r' % lines
        tot, big, mx = int(m.group(1)), int(m.group(2)), float(m.group(3))
        fired = (not ok) and tot >= 1 and big >= 1 and mx > 2.0
        print('overfull scan: total %d, >2pt %d, max %.3fpt -> CERT %s'
              % (tot, big, mx, 'PASS' if ok else 'FAIL'))
        print('CTRL-overfull-scan: %s' % ('FIRED' if fired else 'DEAD'))
        return 0 if fired else 1
    print('CERT %s' % ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())