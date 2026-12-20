r"""Item 241 round r2 -- right-margin scan of the canonical payload.

Builds a minimal document with the manuscript's line-breaking parameters (7in x 10in
geometry, lmodern, microtype, amsmath/amssymb/amsthm/mathtools, setspace 1.12,
emergencystretch=2em), sets it to the r2 canonical payload, compiles twice with
pdflatex and scans the log for Overfull/Underfull \hbox. Threshold: 2 pt (no box
wider than 2 pt may be added). Writes only under a fresh %TEMP% directory.

Run:  python -I marginscan241_r2.py
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAY = os.path.join(HERE, 'payload_241_r2_canonical.tex')
PREAMBLE_SRC = os.path.join(os.environ.get('TEMP', '/tmp'), 'margin241r1', 'margin241.tex')
THRESH_PT = 2.0


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def main():
    payload = open(PAY, 'rb').read()
    print('payload %s  sha1 %s  %d B' % (os.path.basename(PAY), sha1(payload), len(payload)))
    pre = open(PREAMBLE_SRC, 'rb').read()
    i = pre.index(b'\\begin{document}')
    preamble = pre[:i]
    print('preamble from %s (%d B, up to \\begin{document})' % (PREAMBLE_SRC, len(preamble)))

    d = tempfile.mkdtemp(prefix='margin241r2_')
    tex = preamble + b'\\begin{document}\r\n' + payload + b'\\end{document}\r\n'
    open(os.path.join(d, 'margin241r2.tex'), 'wb').write(tex)
    print('scratch directory: %s' % d)

    rcs = []
    for _ in range(2):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'margin241r2.tex'],
                           cwd=d, capture_output=True, text=True, errors='replace', timeout=600)
        rcs.append(r.returncode)
    print('pdflatex rc = %s' % rcs)
    assert rcs == [0, 0], 'pdflatex failed'

    log = open(os.path.join(d, 'margin241r2.log'), 'rb').read().decode('latin-1')
    over = [float(m.group(1)) for m in re.finditer(r'Overfull \\hbox \(([\d.]+)pt too wide\)', log)]
    under = [float(m.group(1)) for m in re.finditer(r'Underfull \\hbox \(([\d.]+)pt (?:too wide|badness)\)', log)]
    print('Overfull \\hbox: %d, max %.3f pt, > %.1f pt: %d'
          % (len(over), max(over) if over else 0.0, THRESH_PT, len([x for x in over if x > THRESH_PT])))
    print('Underfull \\hbox: %d, max %.3f pt' % (len(under), max(under) if under else 0.0))
    for m in re.finditer(r'(Overfull \\hbox \([^)]*\)|Underfull \\hbox \([^)]*\))', log):
        print('   ', m.group(1))
    print('undefined references: %d' % len(re.findall(r"Reference `.*' undefined", log)))
    print('SCRATCH %s  (left in place for author cleanup)' % d)
    bad = [x for x in over if x > THRESH_PT]
    print('MARGIN SCAN %s (no Overfull \\hbox above %.1f pt)' % ('PASS' if not bad else 'FAIL', THRESH_PT))
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())