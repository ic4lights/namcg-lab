# -*- coding: utf-8 -*-
"""Out-of-repo compile certificate for proposal 204 round 2 (verdict uses result[0])."""
import contextlib, io, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk
with contextlib.redirect_stdout(io.StringIO()):
    pk.selftest()
POST_SHA1, POST_LEN = 'a109bed8cfac5b23981a67d14e9fbca768553c78', 1223839
REL = 'chapters/appH-microscopic-proofs.tex'
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN, 'POST pin mismatch'
CLOSER = 'and close nothing in Problem A.'
PROBES = ['Configuration-dependent symmetries of the rank', 'do not force the recorded form',
          'Neither is of the recorded form.', 'differs from the identity by a gauge direction',
          'the open step can hold at most modulo these', 'without the bracket condition',
          'The third-order term is needed here', 'They do not prove the open step modulo',
          'and the kinetic action force the recorded form',
          'when it fixes the background and preserves the kinetic action.', CLOSER]
NEG = ['the open step holds', 'proves the open step', 'affinity lemma is proved', 'is therefore the full symmetry group',
       'the kinetic action alone forces the recorded form',  # withdrawn wording (review F1)
       'independent of the configuration is of the recorded form.']  # withdrawn unqualified ending (review F2)
NEW = PROBES[:-1]
scratch = tempfile.mkdtemp(prefix='cert204r2_')
assert not os.path.normcase(scratch).startswith(os.path.normcase(ROOT))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        ok, lines = pk.compile_cert(scratch, {REL: post}, probes=PROBES, fail_pt=2.0,
                                    tag='cert204r2', keep=True)
    except Exception as e:  # report, do not crash
        ok, lines = False, ['EXCEPTION %r' % (e,)]
pdf = os.path.join(scratch, 'cert204r2-src', 'namcg-book7.pdf')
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
# pages: baseline 539 -> 541 measured in round 1 for this 36-line insert; round-2 pin = measured count; closer 23 (PRE) -> 24
verdict = (ok is True and len(flat) > 0 and ctl and all(v == 0 for v in neg.values())
           and closer == 24 and all(probe(p) == 1 for p in NEW) and ('541 pages' in pages) and ', > 2.0pt 0,' in box)
verdict = verdict and not os.path.exists(scratch)
print('CERT204-R2', 'PASS' if verdict else 'FAIL')
sys.exit(0 if verdict else 1)
