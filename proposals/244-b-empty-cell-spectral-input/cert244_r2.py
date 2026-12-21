"""Item 244 round 2 -- out-of-repo compile certificate, with a control that FIRES.

Run from the repository root:
    python -I proposals/244-b-empty-cell-spectral-input/cert244_r2.py
    python -I proposals/244-b-empty-cell-spectral-input/cert244_r2.py --real-only
    python -I proposals/244-b-empty-cell-spectral-input/cert244_r2.py --ctrl-only

The certificate splices the PINNED canonical payload into a COPY of
chapters/appH-microscopic-proofs.tex in a scratch directory OUTSIDE the repository,
runs pdflatex; bibtex; pdflatex; pdflatex, and scans the log for undefined or
multiply-defined references and citations, for Overfull \hbox wider than 2pt, and for
the live page count.  Three round-2 changes relative to cert244_r1.py:

  * the payload is read from payload_244_r2_canonical.tex and its sha1/length pinned;
    it is also cross-checked byte-for-byte against kit.to_crlf_payload of the authored
    source, so the canonical file cannot drift from its source;
  * the spliced POST is cross-checked against the sha1 and length that gen244_r2.py
    predicted independently, so the two scripts pin each other;
  * the control is a 300-character unbreakable INLINE-MATH run -- the surface
    correction 1 actually rewrites -- rather than a \texttt word, and its overfull
    width in pt is reported.  A zero-overfull claim that has never been exercised is
    vacuous (item 117, item 243 r1), so the scan is proved to have teeth here.
"""
import os
import re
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

# pins, all recomputed live this round (F1: no number is copied from r1)
PRE_SHA1 = '364b0faf9b23d14f388f11ed2260f54c6f015d30'
PRE_LEN = 1384625
SRC2_SHA1 = '3a676771a39865fdbbea49fe300d106c1d4417ca'
SRC2_LEN = 4802
CANON_SHA1 = 'a9d39b03dbeb4df0433290a2e347fb8b83c9f72f'
CANON_LEN = 4871
POST_SHA1 = 'a88867eebc603ea5aae7cb15f3d041946d1433a6'
POST_LEN = 1389496

BS = bytes((92,))
CTRL = (BS + b'noindent' + BS + b'(' + b'x' * 300 + BS + b')' + BS + b'par' + b'\r\n\r\n')


def rd(p):
    with open(p, 'rb') as f:
        return f.read()


def build(ctrl, pins=True):
    """Spliced appH bytes.  The real run carries exactly the canonical payload; the
    control run carries the canonical payload plus an unbreakable inline-math run."""
    pre = pk.read(TARGET, sha1=PRE_SHA1, length=PRE_LEN) if pins else pk.read(TARGET)
    canon = rd(os.path.join(HERE, 'payload_244_r2_canonical.tex'))
    src2 = rd(os.path.join(HERE, 'payload_src_r2.tex'))
    if pins:
        assert pk.sha1(canon) == CANON_SHA1 and len(canon) == CANON_LEN, 'canonical pin drifted'
        assert pk.sha1(src2) == SRC2_SHA1 and len(src2) == SRC2_LEN, 'authored source pin drifted'
    assert pk.to_crlf_payload(src2) == canon, 'canonical payload != to_crlf_payload(authored src)'
    payload = canon if canon.endswith(b'\r\n\r\n') else canon + b'\r\n\r\n'
    post = pk.splice_before(pre, ANCHOR, payload)
    if pins:
        assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, \
            'POST pin drifted: %s %d' % (pk.sha1(post), len(post))
    print('  PRE %s %d B   payload %s %d B   POST %s %d B' %
          (pk.sha1(pre)[:16], len(pre), pk.sha1(payload)[:16], len(payload),
           pk.sha1(post)[:16], len(post)))
    return post if not ctrl else pk.splice_before(pre, ANCHOR, payload + CTRL)


def run(tag, ctrl):
    scratch = tempfile.mkdtemp(prefix='cert244r2-' + tag + '-')
    try:
        ok, lines = pk.compile_cert(scratch, {TARGET: build(ctrl)},
                                    probes=() if ctrl else [PROBE],
                                    fail_pt=2.0, tag='c244r2' + tag)
        over = [ln for ln in lines if 'verfull' in ln]
        pg = [ln for ln in lines if ln.startswith('Output written')]
        mx = [float(m.group(1)) for m in
              (re.search(r'max ([\d.]+)pt', ln) for ln in over) if m]
        print('[%s] CERT %s   overfull lines: %d   max overfull %s pt' %
              (tag, 'PASS' if ok else 'FAIL', len(over),
               ('%.3f' % mx[0]) if mx else 'n/a'))
        for ln in over[:12]:
            print('    ' + ln.strip()[:160])
        for ln in pg:
            print('    ' + ln.strip()[:160])
        return ok
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
        print('[%s] scratch removed: %s' % (tag, not os.path.exists(scratch)))


def main():
    only_ctrl = '--ctrl-only' in sys.argv
    only_real = '--real-only' in sys.argv
    fails = []
    if not only_ctrl:
        ok = run('real', ctrl=False)
        print('  expectation: CERT PASS, no Overfull \\hbox above 2pt, probe found')
        if not ok:
            fails.append('real cert did not pass')
    if not only_real:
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