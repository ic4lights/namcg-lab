# -*- coding: utf-8 -*-
"""Baseline page count: compile the unmodified PRE appH (HEAD) out of repo with the same kit."""
import contextlib, io, os, shutil, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
REL = 'chapters/appH-microscopic-proofs.tex'
pre = pk.read(REL, sha1='1ef012cd604c93d2ace131e1ed60128f3cc11e93', length=1210202)
scratch = tempfile.mkdtemp(prefix='base202r2_')
with contextlib.redirect_stdout(io.StringIO()):
    ok, lines = pk.compile_cert(scratch, {REL: pre}, probes=['and close nothing in Problem A.'],
                                fail_pt=2.0, tag='base202r2')
for l in lines:
    if 'sha1' not in l:
        print(l)
shutil.rmtree(scratch, ignore_errors=True)
print('BASELINE', 'PASS' if ok else 'FAIL')
