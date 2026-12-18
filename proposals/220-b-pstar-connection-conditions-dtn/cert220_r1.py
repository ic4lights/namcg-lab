"""Item 220 r1 compile certificate: out-of-repo pdflatex of the spliced appH, plus new-wording PDF
probes (the inserted P_* paragraph) and a present-control probe (existing text unchanged).
Run from the repository root, with a scratch dir OUTSIDE the repository:
    python proposals/220-b-pstar-connection-conditions-dtn/cert220_r1.py <scratch-dir-outside-repo>
"""
import hashlib, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

POST_SHA = '3f7c099ffbae130675450651a73239d2b54e95ff'
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert hashlib.sha1(post).hexdigest() == POST_SHA, 'spliced file pin mismatch'
scratch = os.path.abspath(sys.argv[1])

# new-wording probes: distinctive phrases of the inserted paragraph (must appear in the PDF)
NEW = ['These computations take as hypothesis the selection',
       'the chart Jacobian',
       'acts on the derivative slot',
       'sign-reversed on mixed components',
       'carries no fluctuation index and transforms by the chart reflection alone',
       'Osterwalder-Schrader reconstruction',
       'do not determine the full solution space']
# present-control: existing text from appH L2715 that the insert-only edit must leave intact
CTRL = ['the comparison for the pairing']

ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post}, probes=NEW,
                            tag='cert220', keep=True)
D = os.path.join(scratch, 'cert220-src')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(D, 'namcg-book7.pdf'), '-'],
                     capture_output=True).stdout.decode('utf-8', 'replace')
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
ctrl_ok = True
for pr in CTRL:
    n = flat.count(pr)
    print('present-control %r: %d' % (pr, n))
    ctrl_ok = ctrl_ok and n >= 1
# teeth: a phrase that must NOT appear (from a rejected alternative wording) stays absent
ABSENT = ['the researcher recomputes', 'this package derives']
abs_ok = True
for pr in ABSENT:
    n = flat.count(pr)
    print('absent-probe %r: %d' % (pr, n))
    abs_ok = abs_ok and n == 0
for d in (D, os.path.join(scratch, 'cert220-git')):
    pk._rm(d)
print('scratch trees removed: %s' % (not os.path.exists(D)))
print('CERT220 ' + ('PASS' if ok and ctrl_ok and abs_ok else 'FAIL'))