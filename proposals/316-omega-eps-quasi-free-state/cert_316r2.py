"""Out-of-repo compile certificate for the round-2 payload of package 316.

Run from the repository root:
    python proposals/316-omega-eps-quasi-free-state/cert_316r2.py

Copies namcg-book7.tex, chapters/, bib/, figs/, frontmatter/ and the graphics into a
scratch directory outside the repository, overwrites chapters/appH-microscopic-proofs.tex
with the spliced POST bytes, runs pdflatex; bibtex; pdflatex; pdflatex, scans the log for
undefined / multiply-defined references and Overfull \\hbox above 2pt, probes the PDF text
for two strings that occur only in the payload, and runs git diff --check in a throwaway
repository with an injected trailing-space control that must fire.  The scratch trees are
removed afterwards.  No repository file is written.
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import payload_kit as kit  # noqa: E402

POST = os.path.join(ROOT, 'scratch', 'appH_316r2_post.tex')
post = open(POST, 'rb').read()
assert b'within half a lattice spacing' in post

probes = [
    'within half a lattice spacing',
    'the mean of the number operator',
]

scratch = os.path.join(tempfile.gettempdir(), 'namcg-316-cert')
ok, lines = kit.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post}, probes=probes)
print('CERT_RESULT ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)