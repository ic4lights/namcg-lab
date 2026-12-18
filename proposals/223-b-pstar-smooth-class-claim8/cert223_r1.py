"""Item 223 r1 compile certificate: out-of-repo pdflatex of the spliced appH (insert-only payload +
the item-222 coherence fix), with NEW-wording PDF probes, present-controls, and ABSENT probes for
overclaiming phrasings (G222-3: uniqueness-adjacent statement => custom cert with absent probes, as
item-221's cert221_r2.py did).  Run from the repository root, scratch dir OUTSIDE the repository:
    python proposals/223-b-pstar-smooth-class-claim8/cert223_r1.py <scratch-dir-outside-repo>

Pass/fail: rc=[0,0,0,0], 0 undefined citations/references, 0 multiply-defined, 0 Overfull \\hbox
above 2pt, every NEW probe present, every CTRL present-control present, every ABSENT probe absent,
git diff --check clean with the injected trailing-space control FIRED.  The ABSENT probes' teeth are
demonstrated at the payload level by splice223_r1.py (the three overclaim extra_forbidden guards
each FIRE on an injected overclaim) and re-checked here against the spliced-file bytes directly.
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

POST_SHA = '1851ca8cbc1c96be79f3a033964c0fc5c5a8a167'
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert hashlib.sha1(post).hexdigest() == POST_SHA, 'spliced file pin mismatch'
scratch = os.path.abspath(sys.argv[1])

# NEW probes: distinctive phrases of the inserted paragraph and the coherence fix (must appear).
NEW = ['The coupling step for general smooth profiles',
       'pointwise vanishing of these',
       'monomial-coefficient hypothesis of the preceding paragraph',
       'regularity step replaces the formal constant-coefficient step',
       'the conclusion fails without regularity',
       'differs from the constant relative rescaling of the two blocks by a closed-gauge mode',
       'remains a statement at the computed degrees of polynomial profiles',
       'remains scoped to formal profiles',
       'is established in the following paragraph']
# present-controls: existing text the two edits must leave intact (item-221 L2736 clause and the
# item-220 L2730 factor statement)
CTRL = ['the extension of the coupling step beyond these polynomial profiles is not established here',
        'sign-reversed on mixed components']
# ABSENT probes: overclaiming phrasings that must NOT appear anywhere in the compiled book
ABSENT = ['the researcher',
          'this package',
          'Problem~B is now solved',
          'is now derived',
          'holds for arbitrary smooth profiles',
          'without the regularity hypothesis',
          'at every degree']

# teeth at the bytes level: every ABSENT probe must be absent from the spliced file, and injecting
# it must make it present (so the probe has teeth, not vacuously satisfied)
bytes_ok = True
for pr in ABSENT:
    b = pr.encode('utf-8')
    n = post.count(b)
    inj = post.replace(b'Keep the setting of the preceding paragraph', b + b' Keep the setting of the preceding paragraph', 1)
    teeth = (inj.count(b) == n + 1)
    print('absent-bytes %r: spliced count %d (must be 0), injection-teeth %s' % (pr, n, teeth))
    bytes_ok = bytes_ok and n == 0 and teeth

ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post}, probes=NEW,
                            tag='cert223r1', keep=True)
D = os.path.join(scratch, 'cert223r1-src')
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
for d in (D, os.path.join(scratch, 'cert223r1-git')):
    pk._rm(d)
print('scratch trees removed: %s' % (not os.path.exists(D)))
print('CERT223R1 ' + ('PASS' if (ok and ctrl_ok and abs_ok and bytes_ok) else 'FAIL'))
sys.exit(0 if (ok and ctrl_ok and abs_ok and bytes_ok) else 1)