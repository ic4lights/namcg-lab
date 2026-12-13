# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 202 round 2 (F-3: verdict uses result[0])."""
import contextlib, io, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1, POST_LEN = '6a4d48aff7348091e7a65ffe78fa9bcea3193837', 1212364
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'and close nothing in Problem A.'
PROBES = ['Lie-theoretic structure', 'is not simple', 'every derivation is inner',
          'an outlined program, not a theorem proved here', 'remains class-relative',
          'with the fullness argument left open', CLOSER]
NEG = ['is full: the continuous', 'bounded fullness theorem']  # r1 overclaims: must be 0
scratch = tempfile.mkdtemp(prefix='cert202r2_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0,
                                    tag='cert202r2', keep=True)
    except Exception as e:  # report, do not crash
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert202r2-src', 'namcg-book7.pdf')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace') if os.path.exists(pdf) else ''
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
neg = {p: flat.count(p) for p in NEG}
ctl = (flat + ' is full: the continuous').count(NEG[0]) == neg[NEG[0]] + 1  # negative-probe control
shutil.rmtree(scratch, ignore_errors=True)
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
print('negative probes:', neg, '| negative-probe control fired:', ctl, '| pdf text bytes:', len(flat))
closer = probe(CLOSER)
print('closer count (PDF):', closer, '| source count:', post.count(b'and close nothing in Problem~A.'))
print("F-3 control: r1 test 'CERT PASS' in (ok, lines) ->", 'CERT PASS' in (ok, lines), '| r2 test ok ->', ok)
print('scratch removed:', not os.path.exists(scratch))
# pages: baseline 537 (baseline202_r2); +2 = overflow page + openright blank (pagediag202_r2)
verdict = (ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values())
           and closer == 22 and '539 pages' in pages and ', > 2.0pt 0,' in box)
print('CERT202-R2', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
