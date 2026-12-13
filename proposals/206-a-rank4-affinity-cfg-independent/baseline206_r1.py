# -*- coding: utf-8 -*-
"""Page/overfull baseline of the PRE appH (pinned) for proposal 206 r1, out of repo."""
import contextlib, io, os, shutil, stat, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
REL = 'chapters/appH-microscopic-proofs.tex'
pre = pk.read(REL, sha1='4d65cdfa1000ea3c888b2863c7e5e9cd53739d12', length=1224169)
scratch = tempfile.mkdtemp(prefix='base206r1_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    ok, lines = pk.compile_cert(scratch, {REL: pre}, probes=['and close nothing in Problem A.'], fail_pt=2.0, tag='base206r1')
def _ro(f, p, e):
    os.chmod(p, stat.S_IWRITE); f(p)
shutil.rmtree(scratch, onerror=_ro)
for l in lines:
    if l.startswith(('Output written', 'Overfull', 'probe', 'sequence', 'undefined')):
        print(l)
print('kit ok ->', ok, '| scratch removed:', not os.path.exists(scratch))
