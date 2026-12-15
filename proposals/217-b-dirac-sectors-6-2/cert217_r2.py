# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 217 round 2 (built from proposals/216-b-connection-rdm-pbreaking/cert216_r2.py)."""
import contextlib, io, os, re, shutil, stat, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1, POST_LEN = '30fc1acf7da877a93f1a4fdc0c39f9015a86a272', 1325185
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'Problem B remains open and PROGRAMME CONDITIONAL.'
PROBES = ['Dirac fields and the reflection of the slice', 'is not the integral over the background', 'plane of the matrix index alone', 'The doubled kernel data are therefore independent of the lift', 'exchanges the two chiralities', 'is therefore derived along these directions for every', 'fixed-state replica built on the doubled data', 'would break this count', 'They do not decide which replica is', 'is not derived here; defining', 'assumes that this conjugation is a symmetry of the background', 'the two definitions give the same first-order replica data', 'In the four-dimensional Clifford algebra a Dirac mass', 'in each of the three recorded replicas', CLOSER]
NEG = ['Problem B is closed', 'stationarity is derived', 'supplies the required term', 'selects the replica', 'the Dirac part of the replicas built with P is the integral', 'derived rather than chosen', 'with each of the three recorded gluings']
NEW = PROBES[:-1]
import glob
_live = ' '.join(re.sub(r'\s+', ' ', open(f, encoding='utf-8', errors='replace').read()) for f in sorted(set(glob.glob(os.path.join(ROOT, 'chapters', '**', '*.tex'), recursive=True) + glob.glob(os.path.join(ROOT, '*.tex')))))
for p in NEW:
    assert _live.count(p) == 0, ('probe not new vs the whole live book (chapters/**/*.tex and top-level .tex)', p)
assert _live.count('Problem~B remains open and PROGRAMME CONDITIONAL.') == 14
print('GUARD  %d new probes absent from the whole live book source; NEG probes live counts %s' % (len(NEW), [_live.count(p) for p in NEG]))
scratch = tempfile.mkdtemp(prefix='cert217r2_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0, tag='cert217r2', keep=True)
    except Exception as e:
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert217r2-src', 'namcg-book7.pdf')
_log = open(os.path.join(scratch, 'cert217r2-src', 'namcg-book7.log'), 'rb').read().decode('latin-1')
_box = re.findall(r'Overfull .hbox .([0-9.]+)pt too wide. (?:in paragraph|detected) at lines? ([0-9-]+)', _log)
_appH = [m.start() for m in re.finditer(r'.chapters/appH-microscopic-proofs', _log)]
print('overfull boxes (pt, source lines):', _box)
print('overfull boxes in the payload lines 2928-2942 of POST appH:', [b_ for b_ in _box if any(2928 <= int(x) <= 2942 for x in b_[1].split('--') if x)])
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
verdict = (ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values()) and closer == 15 and own >= 4
           and all(probe(p) == 1 for p in NEW) and ', > 2.0pt 0,' in box and not os.path.exists(scratch))
print('CERT217-R2', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
