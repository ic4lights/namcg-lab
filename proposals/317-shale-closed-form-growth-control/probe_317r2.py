"""Diagnostic: why did the probe 'exists, as in the identity above' miss in the certificate?

Builds a one-page document carrying the round-2 hypothesis sentence verbatim, compiles it,
runs pdftotext with the same flattening the certificate uses, and reports which probe
variants are found.  Nothing is written inside the repository; the scratch directory is a
fresh tempfile directory and is removed at the end.

Run:  python -I proposals/317-shale-closed-form-growth-control/probe_317r2.py
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

DOC = r"""\documentclass[11pt]{book}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\begin{document}
Let \(\Xi=[T_\kappa,1_R]\) be real antisymmetric and let \(\Delta_\Pi\) be positive definite,
so that \(\Delta_\Pi^{-1/2}\) exists, as in the identity above. The coefficient
of \(\epsilon^2\) in the mean number of the first-order lift equals
\[ C_2 = \tfrac12 \operatorname{Tr}(\Xi^2). \]
admits no cancellation at leading order. does not control the refinement growth.
\end{document}
"""

PROBES = [
    'exists, as in the identity above',
    'as in the identity above',
    'in the identity above',
    'the identity above',
    'identity above',
    'positive definite',
    'admits no cancellation at leading order',
    'does not control the refinement growth',
]

d = sys.stdout.reconfigure(encoding="utf-8", errors="replace")

d = tempfile.mkdtemp(prefix='namcg-317-probe-')
try:
    open(os.path.join(d, 't.tex'), 'w', encoding='utf-8').write(DOC)
    r = subprocess.run(['pdflatex', '-interaction=nonstopmode', 't.tex'], cwd=d,
                       capture_output=True)
    print('pdflatex rc', r.returncode)
    if shutil.which('pdftotext'):
        txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(d, 't.pdf'), '-'],
                             cwd=d, capture_output=True).stdout.decode('utf-8', 'replace')
        print('raw pdftotext: %r' % txt)
        flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
        print('flat: %r' % flat)
        for pr in PROBES:
            print('  %d  %r' % (flat.count(pr), pr))
    else:
        print('pdftotext missing')
finally:
    shutil.rmtree(d, ignore_errors=True)
    print('scratch removed:', not os.path.isdir(d))