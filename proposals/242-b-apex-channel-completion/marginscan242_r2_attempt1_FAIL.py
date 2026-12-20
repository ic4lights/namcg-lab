r"""Item 242 round r2 -- right-margin scan of the canonical payload.

The r2 edit made the apex sentence LONGER (+210 B), so line lengths changed and
the margin discipline must be re-measured. Builds a minimal document with the
manuscript's line-breaking parameters (7in x 10in geometry, lmodern, microtype,
amsmath/amssymb/amsthm/mathtools, setspace 1.12, emergencystretch=2em -- the
preamble built for item 241 r1 and reused read-only here), sets it to the r2
canonical payload, compiles twice with pdflatex and scans the log for
Overfull/Underfull \hbox. Threshold: 2 pt (no box wider than 2 pt may be added).

Also scans the r1 payload for comparison, so the delta attributable to the r2
edit is visible. Writes only under a fresh %TEMP% directory.

Run:  python -I marginscan242_r2.py
"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PREAMBLE_SRC = os.path.join(os.environ.get('TEMP', '/tmp'), 'margin241r1', 'margin241.tex')
THRESH_PT = 2.0
PAYLOADS = [('r1', os.path.join(HERE, 'payload_242_r1.tex')),
            ('r2', os.path.join(HERE, 'payload_242_r2_canonical.tex'))]


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def scan(d, tag, payload):
    tex_path = os.path.join(d, tag + '.tex')
    open(tex_path, 'wb').write(payload)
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
    return over


def main():
    assert os.path.exists(PREAMBLE_SRC), 'preamble not found at %s' % PREAMBLE_SRC
    pre = open(PREAMBLE_SRC, 'rb').read()
    preamble = pre[:pre.index(b'\\begin{document}')]
    print('preamble from %s (%d B, up to \\begin{document})' % (PREAMBLE_SRC, len(preamble)))

    d = tempfile.mkdtemp(prefix='margin242r2_')
    print('scratch directory: %s' % d)
    worst = 0.0
    for tag, path in PAYLOADS:
        payload = open(path, 'rb').read()
        print('%s payload  sha1 %s  %d B  CRLF=%d' % (tag, sha1(payload), len(payload), payload.count(b'\r\n')))
        tex = preamble + b'\\begin{document}\r\n' + payload + b'\\end{document}\r\n'
        open(os.path.join(d, tag + '.tex'), 'wb').write(tex)
        worst = max(worst, max(scan(d, tag, payload) or [0.0]))
    bad = worst > THRESH_PT
    print('MARGIN SCAN %s (no Overfull \\hbox above %.1f pt; worst observed %.3f pt)'
          % ('PASS' if not bad else 'FAIL', THRESH_PT, worst))
    print('SCRATCH %s  (left in place for author cleanup)' % d)
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())