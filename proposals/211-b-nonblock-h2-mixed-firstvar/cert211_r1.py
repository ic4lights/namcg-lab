# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 211 round 1 (template cert210_r2.py)."""
import contextlib, io, os, re, shutil, stat, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1, POST_LEN = '434721857bd11454da5687fd33833e85ca4d281c', 1273929
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'Problem B remains open and PROGRAMME CONDITIONAL.'
PROBES = ['Mixed-component directions with', 'and no block-diagonal path is used', 'closed or not and with or without',
          'therefore needs mixed components', 'For constant b both extra terms vanish',
          'enters the first-order datum along these directions', 'depend on a direction only through its rotation average',
          'is not established as the reduced density matrix of the connection sector', CLOSER]
NEG = ['Problem B is closed', 'stationarity is derived', 'supplies the required term']
NEW = PROBES[:-1]
scratch = tempfile.mkdtemp(prefix='cert211r1_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0, tag='cert211r1', keep=True)
    except Exception as e:
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert211r1-src', 'namcg-book7.pdf')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace') if os.path.exists(pdf) else ''
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
neg = {p: flat.count(p) for p in NEG}
ctxs = [flat[max(0, m.start() - 70):m.start()] for m in re.finditer(re.escape('Problem B remains open'), flat)]
for c_ in ctxs: print('closer ctx:', c_)
near = [m.start() for m in re.finditer('Problem B remains', flat)] + [m.start() for m in re.finditer('Problem B re- mains', flat)]
print('Problem B remains (any):', len(near))
own = len(re.findall(r'do not derive Assumption [0-9A-Z.]+\. Problem B remains open and PROGRAMME CONDITIONAL', flat))
print('own closer (after the new scoping sentence) in PDF:', own)
ctl = all((flat + ' ' + p + ' ').count(p) == neg[p] + 1 for p in NEG)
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
    print('probe %-60s %d' % (p[:60], probe(p)))
print('negative probes:', neg, '| controls fired:', ctl, '| pdf text bytes:', len(flat))
closer = probe(CLOSER)
print('closer count (PDF):', closer, '| source count:', post.count(b'Problem~B remains open and PROGRAMME CONDITIONAL.'))
print('kit ok ->', ok, '| scratch removed:', not os.path.exists(scratch))
verdict = (ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values()) and closer in (11, 12) and own >= 1
           and all(probe(p) == 1 for p in NEW) and ', > 2.0pt 0,' in box and not os.path.exists(scratch))
print('CERT211-R1', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
