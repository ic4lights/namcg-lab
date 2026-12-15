# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 218 round 2 (built from proposals/217-b-dirac-sectors-6-2/cert217_r2.py)."""
import contextlib, glob, io, os, re, shutil, stat, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1, POST_LEN = '6d3f5fcc7065e53bec982651106bb991ba56c1a0', 1334514
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'Problem B remains open and PROGRAMME CONDITIONAL.'
PROBES = ['The conjugate of the half-space state and the matrix gauge transformations',
          'No reflection of the slice from the matrix algebra', 'so this obstruction is four-dimensional',
          'The gauge transformations select the pairing', 'which is not antisymmetric',
          'the reflection of the emergent cotangent frame', 'does not extend to its gauge-invariant part',
          'is the spinor form of the same condition', 'Reflected two-point forms about constant',
          'one positive eigenvalue twice, so the form is positive semidefinite',
          'exact at one rational point', 'fixes the choice left open there',
          'concern a different object', 'The reconstruction is an input here',
          'in the sense of the doubled integral with the fields identified across the slice',
          'its edge modes and the measure of the matrix integral are not treated',
          'it is not inherited from a reflection of the matrix integral',
          'Euclidean Gaussian measure of the background', CLOSER]
NEG = ['Problem B is closed', 'stationarity is derived', 'derived rather than chosen', 'selects the replica',
       'conjugate is derived from the matrix', 'Lorentzian signature is derived here']
NEW = PROBES[:-1]
_live = ' '.join(re.sub(r'\s+', ' ', open(f, encoding='utf-8', errors='replace').read()) for f in sorted(set(glob.glob(os.path.join(ROOT, 'chapters', '**', '*.tex'), recursive=True) + glob.glob(os.path.join(ROOT, '*.tex')))))
for p in NEW:
    assert _live.count(p) == 0, ('probe not new vs the whole live book (chapters/**/*.tex and top-level .tex)', p)
assert _live.count('Problem~B remains open and PROGRAMME CONDITIONAL.') == 15
assert all(_live.count(p) == 0 for p in NEG), 'negative probe already in the live book'
print('GUARD  %d new probes absent from the whole live book source; NEG probes live counts %s' % (len(NEW), [_live.count(p) for p in NEG]))
scratch = tempfile.mkdtemp(prefix='cert218r2_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0, tag='cert218r2', keep=True)
    except Exception as e:
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert218r2-src', 'namcg-book7.pdf')
_logp = os.path.join(scratch, 'cert218r2-src', 'namcg-book7.log')
_log = open(_logp, 'rb').read().decode('latin-1') if os.path.exists(_logp) else ''
_box = re.findall(r'Overfull .hbox .([0-9.]+)pt too wide. (?:in paragraph|detected) at lines? ([0-9-]+)', _log)
print('overfull boxes (pt, source lines):', _box)
print('overfull boxes in the payload lines 2943-2959 of POST appH:', [b_ for b_ in _box if any(2943 <= int(x) <= 2959 for x in b_[1].split('--') if x)])
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace') if os.path.exists(pdf) else ''
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
neg = {p: flat.count(p) for p in NEG}
cites_os = len(re.findall(r'Osterwalder', _log))
ctl = all((flat + ' ' + p + ' ').count(p) == neg[p] + 1 for p in NEG)
def _ro(f, p_, e):
    os.chmod(p_, stat.S_IWRITE); f(p_)
shutil.rmtree(scratch, onerror=_ro)
def probe(p):
    m = [l for l in lines if l.startswith('probe %r:' % p)]
    return int(m[0].rsplit(':', 1)[1]) if m else -1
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
verdict = (ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values()) and closer == 16
           and all(probe(p) == 1 for p in NEW) and ', > 2.0pt 0,' in box and not os.path.exists(scratch))
print('CERT218-R2', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
