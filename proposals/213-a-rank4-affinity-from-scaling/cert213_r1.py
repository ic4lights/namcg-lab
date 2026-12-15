# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 213 round 1."""
import contextlib, io, os, re, shutil, stat, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1 = 'd10cee0251cc955ae38193bc305f00ff68dfe036'
POST_LEN = 1291111
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'and close nothing in Problem A.'
PROBES = ['in place of the affinity property at the rank', 'that is not assumed affine',
          'gauge covariance on the configurations,', 'has all three properties and is not affine',
          'without any continuity', 'the off-diagonal blocks carry no trace',
          'are linearly independent modulo the identity', 'removing the scalar part',
          'positively homogeneous of degree one, by the scaling property', 'Conversely each such',
          'hold with the affinity property replaced by the scaling property',
          'Smoothness does not replace the scaling property.', 'lies in the orbit of',
          'They do not derive the scaling property', CLOSER]
NEG = ['affinity property is derived', 'derives the affinity', 'scaling property is derived',
       'derived from the matrix model', 'Problem A is closed', 'is pure gauge', 'smoothness suffices',
       'equivalent to the affinity property', 'the open step holds']
NEW = PROBES[:-1]
scratch = tempfile.mkdtemp(prefix='cert213r1_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0, tag='cert213r1', keep=True)
    except Exception as e:
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert213r1-src', 'namcg-book7.pdf')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace') if os.path.exists(pdf) else ''
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
neg = {p: flat.count(p) for p in NEG}
ctls = {p: (flat + ' ' + p + ' ').count(p) == neg[p] + 1 for p in NEG}
ctl = all(ctls.values())
logp = os.path.join(scratch, 'cert213r1-src', 'namcg-book7.log')
overs = []
if os.path.exists(logp):
    lg = open(logp, 'rb').read().decode('latin-1')
    overs = re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*lines (\d+)--(\d+)', lg)
def _ro(f, p_, e):
    os.chmod(p_, stat.S_IWRITE); f(p_)
shutil.rmtree(scratch, onerror=_ro)
def probe(p):
    m = [l for l in lines if l.startswith('probe %r:' % p)]
    return int(m[0].rsplit(':', 1)[1]) if m else -1
pages = next((l for l in lines if l.startswith('Output written')), 'NO OUTPUT')
box = next((l for l in lines if l.startswith('Overfull hbox')), '?')
for l in lines:
    if not l.startswith('probe') and 'sha1' not in l and 'removed' not in l:
        print(l)
print('overfull boxes in log (pt, lines):', overs)
for p in PROBES:
    print('probe %-48s %d' % (p[:48], probe(p)))
print('negative probes:', neg, '| negative-probe controls fired:', ctls, '| pdf text bytes:', len(flat))
closer = probe(CLOSER)
print('closer count (PDF):', closer, '| source count:', post.count(b'and close nothing in Problem~A.'))
print('kit ok ->', ok)
print('scratch removed:', not os.path.exists(scratch))
verdict = (ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values())
           and closer == 30 and all(probe(p) == 1 for p in NEW) and ', > 2.0pt 0,' in box)
verdict = verdict and not os.path.exists(scratch)
print('CERT213-R1', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
