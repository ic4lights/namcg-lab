"""Diagnostic for the one certificate probe that missed: 'exists, as in the identity above'.

Recomputes POST, runs the out-of-repo compile with keep=True, then prints the pdftotext
context around every occurrence of 'exists' and of 'identity' in the compiled PDF, so the
reason for the miss is observed rather than guessed.  The scratch tree is removed at the end.

Run:  python -I proposals/317-shale-closed-form-growth-control/certdbg_317r2.py
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as kit  # noqa: E402

TARGET = 'chapters/appH-microscopic-proofs.tex'
ANCHOR_LINE = 3124
CRLF = b'\r\n'

pre = open(os.path.join(ROOT, TARGET), 'rb').read()
payload = open(os.path.join(HERE, 'payload_317r2.tex'), 'rb').read()
anchor = pre.split(CRLF)[ANCHOR_LINE - 1]
i = pre.index(anchor)
post = pre[:i] + payload + pre[i:]

scratch = os.path.join(tempfile.gettempdir(), 'namcg-317-certdbg-r2')
ok, _ = kit.compile_cert(scratch, {TARGET: post}, probes=[], fail_pt=2.0, tag='317r2dbg', keep=True)
pdf = os.path.join(scratch, '317r2dbg-src', 'namcg-book7.pdf')
print('kept pdf exists:', os.path.isfile(pdf))
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True
                     ).stdout.decode('utf-8', 'replace')
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
for w in ['exists', 'identity', 'positive definite, so that', 'admits no cancellation',
          'in the identity above', 'as in the identity above', 'The coefficient of']:
    for m in re.finditer(re.escape(w), flat):
        a, b = max(0, m.start() - 90), m.end() + 90
        print('%-20r ... %s ...' % (w, flat[a:b]))
    print('--- count %r: %d' % (w, flat.count(w)))
print('scratch kept for inspection:', scratch)
print('pdf kept:', os.path.isfile(pdf))