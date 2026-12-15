# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 216 round 2 (built from proposals/215-b-mixed-logorder-sigma-functional/cert215_r1.py)."""
import contextlib, io, os, re, shutil, stat, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1, POST_LEN = 'a3865d5627f1a11570622a5d6f652ca6f6ad0bd4', 1317914
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'Problem B remains open and PROGRAMME CONDITIONAL.'
PROBES = ['these include directions that break the reflection', 'with the second, which is unchanged',
          'this is a locality assumption analogous to the second hypothesis', 'is therefore derived for the bosonic sectors', 'and of their bosonic part for', 'replicas built on the doubled data of', 'from the constant block', 'therefore has no term of order',
          'the Dirac part of the functionals keeps the first hypothesis', 'the first identity fails when the background breaks',
          'They do not treat the reflection of the chart alone', CLOSER]
NEG = ['of the same kind as the second hypothesis', 'itself along a rotation-invariant direction', 'to radial block backgrounds and to every order', 'The difference therefore has no term', 'Problem B is closed', 'stationarity is derived', 'supplies the required term', 'selects the replica', 'is the reduced density matrix of the connection sector']
NEW = PROBES[:-1]
import glob
_live = ' '.join(re.sub(r'\s+', ' ', open(f, encoding='utf-8', errors='replace').read()) for f in glob.glob(os.path.join(ROOT, 'chapters', '*.tex')))
for p in NEW:
    assert _live.count(p) == 0, ('probe not new vs live chapters', p)
assert _live.count('Problem~B remains open and PROGRAMME CONDITIONAL.') == 13
print('GUARD  %d new probes absent from live chapters; NEG probes live counts %s' % (len(NEW), [_live.count(p) for p in NEG]))
scratch = tempfile.mkdtemp(prefix='cert216r2_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0, tag='cert216r2', keep=True)
    except Exception as e:
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert216r2-src', 'namcg-book7.pdf')
_log = open(os.path.join(scratch, 'cert216r2-src', 'namcg-book7.log'), 'rb').read().decode('latin-1')
_box = re.findall(r'Overfull .hbox .([0-9.]+)pt too wide. (?:in paragraph|detected) at lines? ([0-9-]+)', _log)
_appH = [m.start() for m in re.finditer(r'.chapters/appH-microscopic-proofs', _log)]
print('overfull boxes (pt, source lines):', _box)
print('overfull boxes in the payload lines 2906-2927 of POST appH:', [b_ for b_ in _box if any(2906 <= int(x) <= 2927 for x in b_[1].split('--') if x)])
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace') if os.path.exists(pdf) else ''
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
neg = {p: flat.count(p) for p in NEG}
ctxs = [flat[max(0, m.start() - 70):m.start()] for m in re.finditer(re.escape('Problem B remains open'), flat)]
for c_ in ctxs: print('closer ctx:', c_)
near = [m.start() for m in re.finditer('Problem B remains', flat)] + [m.start() for m in re.finditer('Problem B re- mains', flat)]
print('Problem B remains (any):', len(near))
own = len(re.findall(r'stationarity of the tensor block or derive Assumption [0-9A-Z.]+\. Problem B remains open and PROGRAMME CONDITIONAL', flat))
print('closers after "stationarity of the tensor block or derive Assumption" in PDF (rotation-covariant, 215 and new paragraphs):', own)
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
verdict = (ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values()) and closer == 14 and own >= 3
           and all(probe(p) == 1 for p in NEW) and ', > 2.0pt 0,' in box and not os.path.exists(scratch))
print('CERT216-R2', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
