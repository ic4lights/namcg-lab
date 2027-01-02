#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diagnostic for proposal 357: determine whether the out-of-repo build failure
is environmental (baseline) or payload-induced. Runs the kit's compile
certificate on the UNMODIFIED sources with the scratch tree preserved, then
prints the first LaTeX error and the output line from the preserved log.

Usage (from the repository root):
    python -I -B proposals/357-problem-a-slice-algebra-identification/diag_357_cert.py
"""
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

scratch = os.path.join(tempfile.gettempdir(), 'namcg357diag')
# empty replacements -> baseline build of the unmodified sources; keep the tree
ok, lines = pk.compile_cert(scratch, {}, keep=True, tag='diag357')
D = os.path.join(scratch, 'diag357-src')
log_path = os.path.join(D, 'namcg-book7.log')
print('baseline CERT', 'PASS' if ok else 'FAIL')
if os.path.exists(log_path):
    log = open(log_path, 'rb').read().decode('latin-1')
    errs = re.findall(r'^! (.*)$', log, re.M)
    print('first errors in log:')
    for e in errs[:6]:
        print('  !', e[:200])
    m = re.search(r'Output written on .*?\((\d+) pages', log)
    print('output line:', m.group(0) if m else 'NONE')
    # show context around the first error
    if errs:
        i = log.find('! ' + errs[0])
        print('--- context ---')
        print(log[max(0, i - 300):i + 400])
else:
    print('no log at', log_path)