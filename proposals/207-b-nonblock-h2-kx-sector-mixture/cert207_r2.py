# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 207 round 2.
Usage (repo root): python -B proposals/207-b-nonblock-h2-kx-sector-mixture/cert207_r2.py [post|pre]
'pre' compiles the unmodified PRE (baseline); 'post' compiles appH-spliced-r2.tex. Page counts are pinned."""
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
        'post': ('123cd0ceb5acdb54196e6827c73e818386d58520', 1238980)}
PAGES = {'pre': 543, 'post': 545}
data = open(os.path.join(ROOT, REL) if MODE == 'pre' else os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert (pk.sha1(data), len(data)) == PINS[MODE], 'pin mismatch for %s' % MODE
CLOSER = 'Problem B remains open and PROGRAMME CONDITIONAL.'
PROBES = ['Sector mixtures of the first-order', 'where this split is recorded as', 'differ by the fibre trace',
          'enters the first-order datum of no combination', 'vanishes for no content', 'no dependence on the endomorphisms',
          'selects no combination', 'This follows from the Weitzen', 'the contribution of the direction that is not Poisson',
          'they say nothing about stationarity of', 'These data depend on', CLOSER] if MODE == 'post' else [CLOSER]
NEG = ['This is the Weitzen', 'selects no other combination', 'The value Nw', 'stationarity is derived',
       'Problem B is closed', 'establishes stationarity']
SRC_NEG = [b'N_w', bytes([92]) + b'(N_w=0' + bytes([92]) + b') occurs at', b'The value ' + bytes([92]) + b'(N_w=0',
           b'This is the Weitzenb', b'selects no other combination',
           b'holds for each sector separately, with vanishing contact terms, so it is linear in the weights and selects no other combination.']
src_neg = {t: data.count(t) for t in SRC_NEG}
src_ctl = all((data + t).count(t) == src_neg[t] + 1 for t in SRC_NEG)
scratch = tempfile.mkdtemp(prefix='cert207r2_%s_' % MODE)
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
k = flat.find('requires N')
ctx = flat[k:k + 90] if k >= 0 else '(requires N not found)'
def _ro(f, p_, e):
    os.chmod(p_, stat.S_IWRITE); f(p_)
shutil.rmtree(scratch, onerror=_ro)
pages = [int(m.group(1)) for l in lines for m in [re.search(r'Output written: (\d+) pages', l)] if m]
for l in lines:
    if 'sha1' not in l and 'removed' not in l:
        print(l)
print('PDF negative probes:', neg, '| controls fired:', ctl, '| pdf text bytes:', len(flat))
print('source negative probes:', {t.decode(): v for t, v in src_neg.items()}, '| controls fired:', src_ctl)
print('m1 line rendered:', ascii(ctx))
print('closer count (PDF text):', closer_pdf, '| source count:', data.count(b'Problem~B remains open and PROGRAMME CONDITIONAL.'))
print('pages measured:', pages, '| pinned:', PAGES[MODE])
print('scratch removed:', not os.path.exists(scratch))
verdict = (ok is True and len(flat) > 0 and ctl and src_ctl and all(v == 0 for v in neg.values())
           and all(v == 0 for v in src_neg.values()) and pages == [PAGES[MODE]])
print('CERT207 %s %s' % (MODE, 'PASS' if verdict else 'FAIL'))
