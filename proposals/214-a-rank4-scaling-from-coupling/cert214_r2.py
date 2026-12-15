# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 214 round 2.
Probe texts follow the pdftotext rendering ('U ,' spacing and a page break inside the F2 sentence were
observed in a scratchpad debug run, so the probes end before those points)."""
import contextlib, io, os, re, shutil, stat, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1 = '36c529d76d2961804a2dba2e95457b0da177fa66'
POST_LEN = 1299457
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'and close nothing in Problem A.'
PROBES = ['Uniformity in the coupling in place of the scaling property', 'changes the coupling from',
          'which depends on the coupling', 'uniform in the coupling when all its members act by one map',
          'whose members are gauge covariant, with one unitary or antiunitary', 'for some u, it is not affine modulo constant shifts', 'That independence alone is no condition', 'for every real r, and then', 'is any function, with',
          'which does not use homogeneity', 'hold with the scaling property replaced by uniformity in the coupling',
          'together with that independence is the scaling', 'uniformity alone is strictly weaker',
          'of no family uniform in the coupling', 'Without that continuity the shift need not vanish',
          'They do not derive uniformity in the coupling', CLOSER]
NEG = ['scaling property is derived', 'uniformity is derived', 'uniformity in the coupling is derived',
       'derived from the matrix model', 'Problem A is closed', 'the scaling property follows',
       'removes the scaling property as an input', 'the open step holds', 'equivalent to the affinity property', 'So uniformity in the coupling together', 'gauge covariant on an open interval']
NEW = PROBES[:-1]
scratch = tempfile.mkdtemp(prefix='cert214r2_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0, tag='cert214r2', keep=True)
    except Exception as e:
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert214r2-src', 'namcg-book7.pdf')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace') if os.path.exists(pdf) else ''
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
neg = {p: flat.count(p) for p in NEG}
ctls = {p: (flat + ' ' + p + ' ').count(p) == neg[p] + 1 for p in NEG}
ctl = all(ctls.values())
logp = os.path.join(scratch, 'cert214r2-src', 'namcg-book7.log')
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
           and closer == 31 and all(probe(p) == 1 for p in NEW) and ', > 2.0pt 0,' in box)
verdict = verdict and not os.path.exists(scratch)
print('CERT214-R2', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
