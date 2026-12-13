# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 206 round 1 (verdict uses result[0])."""
import contextlib, io, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1, POST_LEN = 'bef10bad49785b348fa6f4193da05b06b174c7fa', 1232191
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'and close nothing in Problem A.'
PAGES = sys.argv[1] if len(sys.argv) > 1 else '543 pages'  # baseline 541 (baseline206_r1) + 2 measured
PROBES = ['Affine gauge-covariant transformations of the rank', 'two properties that do not refer to the recorded form',
          'excluded by the first property', 'is not gauge covariant, since', 'Hence there are real constant matrices',
          'which is the Jacobi identity', 'That pattern violates the first Bianchi identity', 'have different inertia',
          'The shift is not excluded by the three conditions', 'They do not treat gauge-covariant maps whose automorphism of', CLOSER]
NEG = ['the open step holds', 'proves the open step', 'is therefore the full symmetry group', 'fullness is proved']
NEW = PROBES[:-1]
scratch = tempfile.mkdtemp(prefix='cert206r1_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0,
                                    tag='cert206r1', keep=True)
    except Exception as e:  # report, do not crash
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert206r1-src', 'namcg-book7.pdf')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace') if os.path.exists(pdf) else ''
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
neg = {p: flat.count(p) for p in NEG}
ctls = {p: (flat + ' ' + p + ' ').count(p) == neg[p] + 1 for p in NEG}  # one control per negative probe
ctl = all(ctls.values())
import stat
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
for p in PROBES:
    print('probe %-48s %d' % (p[:48], probe(p)))
print('negative probes:', neg, '| negative-probe controls fired:', ctls, '| pdf text bytes:', len(flat))
closer = probe(CLOSER)
print('closer count (PDF):', closer, '| source count:', post.count(b'and close nothing in Problem~A.'))
print('kit ok ->', ok)
print('scratch removed:', not os.path.exists(scratch))
# pages: baseline 541 (PRE); pin = measured count PAGES; closer 24 (PRE) -> 25
verdict = (ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values())
           and closer == 25 and all(probe(p) == 1 for p in NEW) and (PAGES in pages) and ', > 2.0pt 0,' in box)
verdict = verdict and not os.path.exists(scratch)
print('CERT206-R1', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
