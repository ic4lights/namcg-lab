"""Item 221 r1 compile certificate: out-of-repo pdflatex of the spliced appH, plus new-wording PDF
probes (the inserted solution-space paragraph), present-control probes (the item-220 paragraph and
the rotation-covariant P-uniqueness consequence, which the insert-only edit must leave intact) and
absent-probes (process language that must NOT appear).  Run from the repository root, with a scratch
dir OUTSIDE the repository:
    python proposals/221-b-pstar-linear-solution-space/cert221_r1.py <scratch-dir-outside-repo>
"""
import hashlib, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

POST_SHA = '87f99f94a9e999e3207dff3d25b769873598bcf2'
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert hashlib.sha1(post).hexdigest() == POST_SHA, 'spliced file pin mismatch'
scratch = os.path.abspath(sys.argv[1])

# new-wording probes: distinctive phrases of the inserted paragraph (must appear in the PDF)
NEW = ['The solution space of the linear',
       'null space is the direct sum',
       'constant relative rescalings of the two blocks',
       'the scalar, connection and ghost operators are all',
       'ghost conditions add no independent condition',
       'constant by regularity']
# present-control: existing text the insert-only edit must leave intact (item-220 paragraph, appH L2730)
CTRL = ['do not determine the full solution space',
        'sign-reversed on mixed components']
# teeth: process language that must NOT appear
ABSENT = ['the researcher computes the null space',
          'this package derives the solution space']

ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post}, probes=NEW,
                            tag='cert221', keep=True)
D = os.path.join(scratch, 'cert221-src')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(D, 'namcg-book7.pdf'), '-'],
                     capture_output=True).stdout.decode('utf-8', 'replace')
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
ctrl_ok = True
for pr in CTRL:
    n = flat.count(pr)
    print('present-control %r: %d' % (pr, n))
    ctrl_ok = ctrl_ok and n >= 1
abs_ok = True
for pr in ABSENT:
    n = flat.count(pr)
    print('absent-probe %r: %d' % (pr, n))
    abs_ok = abs_ok and n == 0
for d in (D, os.path.join(scratch, 'cert221-git')):
    pk._rm(d)
print('scratch trees removed: %s' % (not os.path.exists(D)))
print('CERT221 ' + ('PASS' if ok and ctrl_ok and abs_ok else 'FAIL'))