# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 212 round 2."""
import contextlib, io, os, re, shutil, stat, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1, POST_LEN = 'fb8ad0be812e1ab782558cd6ccf23f9e1a6cb355', 1282333
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'and close nothing in Problem A.'
PAGES = sys.argv[1] if len(sys.argv) > 1 else ' pages'  # page count recorded, not pinned (PRE baseline not rebuilt here)
PROBES = ['and the uses of the symmetry class', 'are fixed by the background alone',
          'is exactly the set of constant shifts', 'semidirect product of the two',
          'lies in the constant shifts alone', 'Lifts of the flow with a nonzero shift exist',
          'has the same content for both', 'which is the same for every lift',
          'The uses that do see', 'The shift itself stays undetermined',
          'They do not derive compatibility with finite-rank truncation',
          'the flow, whose identification with', 'such as a mass term, where it is defined',
          'by the preceding paragraph, covariance under', CLOSER]
NEG = ['the open step holds', 'proves the open step', 'is therefore the full symmetry group', 'fullness is proved',
       'Problem A is closed', 'is pure gauge', 'is derived from the matrix model',
       'which would compare operators on the Fock space', 'no covariance under conjugations', 'the trace being invariant under them']
NEW = PROBES[:-1]
scratch = tempfile.mkdtemp(prefix='cert212r2_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0,
                                    tag='cert212r2', keep=True)
    except Exception as e:
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert212r2-src', 'namcg-book7.pdf')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True).stdout.decode('utf-8', 'replace') if os.path.exists(pdf) else ''
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
neg = {p: flat.count(p) for p in NEG}
ctls = {p: (flat + ' ' + p + ' ').count(p) == neg[p] + 1 for p in NEG}
ctl = all(ctls.values())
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
verdict = (ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values())
           and closer == 29 and all(probe(p) == 1 for p in NEW) and (PAGES in pages) and ', > 2.0pt 0,' in box)
verdict = verdict and not os.path.exists(scratch)
print('CERT212-R2', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
