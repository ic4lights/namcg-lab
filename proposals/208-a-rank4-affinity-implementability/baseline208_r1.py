# -*- coding: utf-8 -*-
"""Page/overfull baseline of the PRE appH (pinned) for proposal 208 r1, out of repo."""
import contextlib, io, os, shutil, stat, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
REL = 'chapters/appH-microscopic-proofs.tex'
pre = pk.read(REL, sha1='123cd0ceb5acdb54196e6827c73e818386d58520', length=1238980)
scratch = tempfile.mkdtemp(prefix='base208r1_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    ok, lines = pk.compile_cert(scratch, {REL: pre}, probes=['and close nothing in Problem A.'], fail_pt=2.0, tag='base208r1')
def _ro(f, p, e):
    os.chmod(p, stat.S_IWRITE); f(p)
shutil.rmtree(scratch, onerror=_ro)
for l in lines:
    if l.startswith(('Output written', 'Overfull', 'probe', 'sequence', 'undefined')):
        print(l)
print('kit ok ->', ok, '| scratch removed:', not os.path.exists(scratch))
