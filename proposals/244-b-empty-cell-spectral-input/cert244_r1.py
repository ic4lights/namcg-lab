"""Item 244 r1 - out-of-repo compile certificate, with a control that FIRES.

Run from the repository root:
    python -I proposals/244-b-empty-cell-spectral-input/cert244_r1.py
    python -I proposals/244-b-empty-cell-spectral-input/cert244_r1.py --ctrl-only

The certificate splices the payload into a COPY of chapters/appH-microscopic-proofs.tex
in a scratch directory OUTSIDE the repository, runs pdflatex/bibtex/pdflatex/pdflatex,
and scans the log for undefined or multiply-defined references and for Overfull \hbox
wider than 2pt.  The --ctrl variant splices a payload carrying a 200-character
unbreakable \texttt word into the same copy; that MUST produce an Overfull \hbox
above 2pt and therefore a CERT FAIL.  A zero-overfull claim that has never been
exercised is vacuous, so the scan is proved to have teeth here.
"""
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

TARGET = 'chapters/appH-microscopic-proofs.tex'
ANCHOR = b'\\paragraph{Which first law is established (conditional; not closure).}'
PROBE = 'The spectral input on per-ray data with an empty zero cell'


def build(ctrl):
    """Spliced appH bytes: the real payload, or the real payload plus an
    unbreakable 200-character word that must overflow the right margin."""
    pre = pk.read(TARGET)
    payload = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())
    if not payload.endswith(b'\r\n\r\n'):
        payload += b'\r\n\r\n'
    if ctrl:
        payload = payload.rstrip(b'\r\n') + b'\r\n\r\n' + \
            b'\\noindent\\texttt{' + b'X' * 200 + b'}\\par\r\n\r\n'
    assert pre.count(ANCHOR) == 1
    return pk.splice_before(pre, ANCHOR, payload)


def run(tag, ctrl):
    scratch = tempfile.mkdtemp(prefix='cert244-' + tag + '-')
    try:
        ok, lines = pk.compile_cert(scratch, {TARGET: build(ctrl)},
                                    probes=() if ctrl else [PROBE],
                                    fail_pt=2.0, tag='c244' + tag)
        over = [ln for ln in lines if 'verfull' in ln]
        print(f'[{tag}] CERT {"PASS" if ok else "FAIL"}   overfull lines: {len(over)}')
        for ln in over[:12]:
            print('    ' + ln.strip()[:160])
        return ok
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
        print(f'[{tag}] scratch removed: {not os.path.exists(scratch)}')


def main():
    only_ctrl = '--ctrl-only' in sys.argv
    fails = []
    if not only_ctrl:
        ok = run('real', ctrl=False)
        print('  expectation: CERT PASS, no Overfull \\hbox above 2pt')
        if not ok:
            fails.append('real cert did not pass')
    okc = run('ctrl', ctrl=True)
    print('  expectation: CERT FAIL with an Overfull \\hbox above 2pt '
          '(the scan has teeth)')
    if okc:
        fails.append('control cert PASSED - the overfull scan is vacuous')
    print()
    print('CERT-SUMMARY  ' + ('BOTH AS EXPECTED' if not fails else 'PROBLEM: ' + '; '.join(fails)))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())