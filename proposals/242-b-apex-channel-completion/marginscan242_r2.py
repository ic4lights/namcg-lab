r"""Item 242 round r2 -- right-margin scan of the canonical payload.

The r2 edit made the apex sentence LONGER (+210 B), so line lengths changed and
the margin discipline must be re-measured. Builds a minimal document with the
manuscript's line-breaking parameters (7in x 10in geometry, lmodern, microtype,
amsmath/amssymb/amsthm/mathtools, setspace 1.12, emergencystretch=2em -- the
preamble built for item 241 r1 and reused read-only here), wraps each payload
in \begin{document}...\end{document}, compiles twice with pdflatex and scans the
log for Overfull/Underfull \hbox. Threshold: 2 pt.

Also scans the r1 payload for comparison, so the delta attributable to the r2
edit is visible. Writes only under a fresh %TEMP% directory.

Attempt 1 of this script (preserved as marginscan242_r2_attempt1_FAIL.py) had a
defect: scan() re-wrote <tag>.tex with the bare payload, clobbering the assembled
document that main() had just written, so pdflatex saw a file with no
\documentclass and died on the first \paragraph. Fixed by passing the assembled
document bytes to scan() and never re-writing them.

Run:  python -I marginscan242_r2.py
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PREAMBLE_SRC = os.path.join(os.environ.get('TEMP', '/tmp'), 'margin241r1', 'margin241.tex')
THRESH_PT = 2.0
PAYLOADS = [('r1', os.path.join(HERE, 'payload_242_r1.tex'),
             '1606883f943a316e71d06d5d755a5a904e9c1e03', 3205),
            ('r2', os.path.join(HERE, 'payload_242_r2_canonical.tex'),
             '918acc9a77857d4805090adc4e286ef8f680a193', 3441)]


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def scan(d, tag, doc, payload):
    """Compile the assembled document `doc` (bytes) in directory d; scan its log."""
    tex_path = os.path.join(d, tag + '.tex')
    with open(tex_path, 'wb') as fh:
        fh.write(doc)
    # guard: what is on disk must be the assembled document, not the bare payload
    back = open(tex_path, 'rb').read()
    assert back == doc, 'assembled document clobbered on disk for %s' % tag
    assert back.lstrip().startswith(b'\\documentclass'), 'no \\documentclass for %s' % tag
    assert b'\\begin{document}' in back and b'\\end{document}' in back, 'no body for %s' % tag
    rcs = []
    for _ in range(2):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', tag + '.tex'],
                           cwd=d, capture_output=True, text=True, errors='replace', timeout=600)
        rcs.append(r.returncode)
    assert rcs == [0, 0], 'pdflatex failed for %s: %s' % (tag, rcs)
    log = open(os.path.join(d, tag + '.log'), 'rb').read().decode('latin-1')
    over = [float(m.group(1)) for m in re.finditer(r'Overfull \\hbox \(([\d.]+)pt too wide\)', log)]
    under = [float(m.group(1)) for m in re.finditer(r'Underfull \\hbox \(([\d.]+)pt (?:too wide|badness)\)', log)]
    print('  %-3s Overfull: total %d, > %.1f pt: %d, max %.3f pt | Underfull: %d, max %.3f pt'
          % (tag, len(over), THRESH_PT, len([x for x in over if x > THRESH_PT]),
             max(over) if over else 0.0, len(under), max(under) if under else 0.0))
    for m in re.finditer(r'Overfull \\hbox \([^)]*\)', log):
        print('      ', m.group(1))
    # positive control: the scanner must be able to see a bad box at all.
    # A deliberately over-long unbreakable inline math line must register.
    ctl_path = os.path.join(d, 'ctl_%s.tex' % tag)
    bad = doc.replace(b'\\end{document}',
                      b'$\\int_0^1\\!\\mathrm dr\\,\\Bigl[|g\'\\Bigr]^2+\\mu^2|g|^2$'
                      b'\\hspace*{3cm}\\mbox{' + b'X' * 60 + b'}\\end{document}')
    assert bad != doc, 'positive-control injection did not change the document'
    with open(ctl_path, 'wb') as fh:
        fh.write(bad)
    rc = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error',
                         os.path.basename(ctl_path)], cwd=d, capture_output=True,
                        text=True, errors='replace', timeout=600).returncode
    ctl_log = open(os.path.join(d, 'ctl_%s.log' % tag), 'rb').read().decode('latin-1')
    ctl_over = [float(m.group(1)) for m in re.finditer(r'Overfull \\hbox \(([\d.]+)pt too wide\)', ctl_log)]
    fired = len(ctl_over) > 0
    print('      CTRL-%s scanner sees an injected overfull box: %s (%d box(es), max %.3f pt, rc=%d)'
          % (tag, 'FIRED' if fired else 'NOT FIRED', len(ctl_over),
             max(ctl_over) if ctl_over else 0.0, rc))
    assert fired, 'positive control did not fire for %s: scanner is vacuous' % tag
    return over


def main():
    assert os.path.exists(PREAMBLE_SRC), 'preamble not found at %s' % PREAMBLE_SRC
    pre = open(PREAMBLE_SRC, 'rb').read()
    cut = pre.index(b'\\begin{document}')
    preamble = pre[:cut]
    assert preamble.count(b'\\documentclass') == 1, 'preamble slice lost \\documentclass'
    assert b'\\emergencystretch' in preamble and b'\\setstretch' in preamble, 'line-breaking params missing'
    print('preamble from %s (%d B, up to \\begin{document}; \\emergencystretch and '
          '\\setstretch present)' % (PREAMBLE_SRC, len(preamble)))

    d = tempfile.mkdtemp(prefix='margin242r2_')
    print('scratch directory: %s' % d)
    worst = 0.0
    for tag, path, want_sha, want_len in PAYLOADS:
        payload = open(path, 'rb').read()
        assert sha1(payload) == want_sha, 'payload pin mismatch for %s' % tag
        assert len(payload) == want_len, 'payload size mismatch for %s' % tag
        print('%s payload  sha1 %s  %d B  CRLF=%d' % (tag, sha1(payload), len(payload),
                                                      payload.count(b'\r\n')))
        if not payload.endswith(b'\r\n'):
            payload = payload + b'\r\n'
        doc = preamble + b'\\begin{document}\r\n' + payload + b'\\end{document}\r\n'
        worst = max(worst, max(scan(d, tag, doc, payload) or [0.0]))
    bad = worst > THRESH_PT
    print('MARGIN SCAN %s (no Overfull \\hbox above %.1f pt; worst observed %.3f pt)'
          % ('PASS' if not bad else 'FAIL', THRESH_PT, worst))
    print('SCRATCH %s' % d)
    shutil.rmtree(d, ignore_errors=True)
    print('scratch tree removed: %s -> exists %s' % (d, os.path.exists(d)))
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())