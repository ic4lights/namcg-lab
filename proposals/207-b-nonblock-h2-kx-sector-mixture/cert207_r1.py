# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 207 round 1.
Usage (repo root): python -B proposals/207-b-nonblock-h2-kx-sector-mixture/cert207_r1.py [post|pre]
'pre' compiles the unmodified PRE (baseline pages/boxes); 'post' compiles appH-spliced-r1.tex."""
import contextlib, io, os, re, shutil, stat, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
MODE = sys.argv[1] if len(sys.argv) > 1 else 'post'
REL = 'chapters/appH-microscopic-proofs.tex'
PINS = {'pre': ('4ece007146c23cf94897b305ad01dff865b43d6b', 1232462),
        'post': ('b3644a02936281f291a0c3fc5f34def93d48c5f8', 1238680)}
data = open(os.path.join(ROOT, REL) if MODE == 'pre' else os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert (pk.sha1(data), len(data)) == PINS[MODE], 'pin mismatch for %s' % MODE
CLOSER = 'Problem B remains open and PROGRAMME CONDITIONAL.'
PROBES = ['Sector mixtures of the first-order', 'differ by the fibre trace', 'enters the first-order datum of no combination',
          'vanishes for no content', 'selects no other combination', 'the contribution of the direction that is not Poisson',
          'they say nothing about stationarity of', 'These data depend on', CLOSER] if MODE == 'post' else [CLOSER]
NEG = ['stationarity is derived', 'Problem B is closed', 'establishes stationarity']
scratch = tempfile.mkdtemp(prefix='cert207r1_%s_' % MODE)
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: data}, probes=PROBES, fail_pt=2.0, tag='cert207', keep=True)
    except Exception as e:
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert207-src', 'namcg-book7.pdf')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace') if os.path.exists(pdf) else ''
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
neg = {p: flat.count(p) for p in NEG}
ctl = all((flat + ' ' + p + ' ').count(p) == neg[p] + 1 for p in NEG)
closer_pdf = flat.count(CLOSER)
def _ro(f, p_, e):
    os.chmod(p_, stat.S_IWRITE); f(p_)
shutil.rmtree(scratch, onerror=_ro)
for l in lines:
    if 'sha1' not in l and 'removed' not in l:
        print(l)
print('negative probes:', neg, '| controls fired:', ctl, '| pdf text bytes:', len(flat))
print('closer count (PDF text):', closer_pdf, '| source count:', data.count(b'Problem~B remains open and PROGRAMME CONDITIONAL.'))
print('scratch removed:', not os.path.exists(scratch))
verdict = ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values())
print('CERT207 %s %s' % (MODE, 'PASS' if verdict else 'FAIL'))
