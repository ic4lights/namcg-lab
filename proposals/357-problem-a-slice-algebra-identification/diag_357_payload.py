#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diagnostic for proposal 357: build the OUT-OF-REPO copy with the spliced
payload (appH-spliced-357-r1.tex) preserved, then print the first LaTeX error
and its context from the preserved log, so a semantic TeX error that the
structural payload guards do not catch can be located.

Usage (from the repository root):
    python -I -B proposals/357-problem-a-slice-algebra-identification/diag_357_payload.py
"""
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

APP = 'chapters/appH-microscopic-proofs.tex'
SPLICED = os.path.join(HERE, 'appH-spliced-357-r1.tex')
post = open(SPLICED, 'rb').read()

scratch = os.path.join(tempfile.gettempdir(), 'namcg357paydiag')
ok, lines = pk.compile_cert(scratch, {APP: post}, keep=True, tag='paydiag357')
D = os.path.join(scratch, 'paydiag357-src')
log_path = os.path.join(D, 'namcg-book7.log')
print('payload CERT', 'PASS' if ok else 'FAIL')
if os.path.exists(log_path):
    log = open(log_path, 'rb').read().decode('latin-1')
    errs = re.findall(r'^! (.*)$', log, re.M)
    print('errors in log: %d' % len(errs))
    for e in errs[:8]:
        print('  !', e[:220])
    m = re.search(r'Output written on .*?\((\d+) pages', log)
    print('output line:', m.group(0) if m else 'NONE')
    if errs:
        i = log.find('! ' + errs[0])
        print('--- context around first error ---')
        print(log[max(0, i - 200):i + 500])
else:
    print('no log at', log_path)