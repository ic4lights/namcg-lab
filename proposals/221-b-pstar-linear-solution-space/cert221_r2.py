"""Item 221 r2 compile certificate: out-of-repo pdflatex of the REVISED spliced appH (the
review-r1 Finding-1 payload), plus new-wording PDF probes.  Same structure as cert221_r1.py (which
is left byte-stable); the differences are the POST pin (appH-spliced-r2.tex, db1ba18b...) and the
probe lists, which now pin the REVISED sentences 4-5 and assert that the r1 unscopec wordings are
GONE from the compiled PDF.  Run from the repository root, with a scratch dir OUTSIDE the repository:
    python proposals/221-b-pstar-linear-solution-space/cert221_r2.py <scratch-dir-outside-repo>

Pass/fail is: rc=[0,0,0,0], 0 undefined citations/references, 0 multiply-defined, 0 Overfull \\hbox
above 2pt, every NEW probe present, every CTRL present-control present, every ABSENT probe absent,
git diff --check clean with the injected trailing-space control FIRED.  The page count is reported,
not gated (r1 read 573; a 572-573 reflow under the same 4-pass sequence is not a failure).
"""
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

POST_SHA = 'db1ba18b8031ce8622c251a033d3270af173cd8c'
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert hashlib.sha1(post).hexdigest() == POST_SHA, 'spliced file pin mismatch'
scratch = os.path.abspath(sys.argv[1])

# new-wording probes: distinctive phrases of the inserted paragraph (must appear in the PDF).
# The first six are the r1 probes; all six survive the Finding-1 revision unchanged.
NEW = ['The solution space of the linear',
       'null space is the direct sum',
       'constant relative rescalings of the two blocks',
       'the scalar, connection and ghost operators are all',
       'ghost conditions add no independent condition',
       'constant by regularity',
       # r2 (Finding 1): the revised, degree-scoped sentences 4-5 must be the ones in the PDF
       'every solution at these degrees has',
       'holds within this polynomial class at the computed degrees',
       'The same conclusion is structural within this class',
       'the extension of the coupling step beyond these polynomial profiles is not established here']
# present-control: existing text the insert-only edit must leave intact (item-220 paragraph, appH
# L2730; and the rotation-covariant P-uniqueness consequence the payload mirrors)
CTRL = ['do not determine the full solution space',
        'sign-reversed on mixed components']
# teeth: process language that must NOT appear, and the r1 UNSCOPEC wordings that the revision
# removed and that therefore must NOT appear anywhere in the compiled book
ABSENT = ['the researcher computes the null space',
          'this package derives the solution space',
          'holds in this class: modulo the closed-gauge modes',
          'The same conclusion is structural: the']
# the payload deliberately mirrors the recorded appH L2706 wording, so this probe must count 2
MIRROR = 'the scalar, connection and ghost operators are all'
MIRROR_N = 2

ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post}, probes=NEW,
                            tag='cert221r2', keep=True)
D = os.path.join(scratch, 'cert221r2-src')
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
mn = flat.count(MIRROR)
print('mirror-probe %r: %d (expected %d)' % (MIRROR, mn, MIRROR_N))
mirror_ok = (mn == MIRROR_N)
for d in (D, os.path.join(scratch, 'cert221r2-git')):
    pk._rm(d)
print('scratch trees removed: %s' % (not os.path.exists(D)))
print('CERT221R2 ' + ('PASS' if (ok and ctrl_ok and abs_ok and mirror_ok) else 'FAIL'))
sys.exit(0 if (ok and ctrl_ok and abs_ok and mirror_ok) else 1)