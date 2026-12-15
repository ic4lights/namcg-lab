"""Item 219 r2 compile certificate: out-of-repo pdflatex of the spliced appH, plus new-wording (exactly once) and
old-wording (absent) PDF probes, each family with a positive control.
Run from the repository root:
    python proposals/219-b-p-pairing-tier-correction/cert219_r2.py <scratch-dir-outside-repo>
"""
import hashlib, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

POST_SHA = 'c3c1be54ee170af1ac6170a4666a02143a440f48'
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert hashlib.sha1(post).hexdigest() == POST_SHA
scratch = os.path.abspath(sys.argv[1])
assert not scratch.lower().startswith(ROOT.lower()), 'scratch must be outside the repository'
NEW = ['is taken here to be the Gaussian integral over that half-space',
       'which pairing gives the conjugate of that state is treated in the paragraph on the conjugate of the half-space state',
       'so its reduced density matrix is taken here to be the integral over',  # page break follows 'over' in the PDF (r1)
       'or with the reflection of the chart alone; the comparison for the pairing',
       'of the paragraph on the conjugate of the half-space state is not made here',
       'defined with the reflection P of the preceding paragraph',
       'which has the same first-order replica data by the paragraph on Dirac fields and the reflection of the slice. Along these directions',
       'is the integral over the background for the whole content, and the statements above apply',
       'it is so for the bosonic sectors only, by that paragraph',
       'is taken here to be the reduced density matrix on the wedge',
       'with the recorded gluings is not examined here; for']
OLD = ['is the Gaussian integral over that half-space glued',
       'so its reduced density matrix is the integral over the background doubled by',
       'is therefore not the reduced density matrix of the connection sector.',
       'the reduced density matrix is the integral over the background and the statements above apply',
       'breaks these statements). Along these directions',
       'with the recorded gluings is not examined; for',
       'has the same first-order replica data, by the paragraph']  # r1 placement of the transfer sentence
ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post}, probes=NEW, tag='cert219r2', keep=True)
D = os.path.join(scratch, 'cert219r2-src')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(D, 'namcg-book7.pdf'), '-'],
                     capture_output=True).stdout.decode('utf-8', 'replace')
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
once_ok = True
for pr in NEW:
    n = flat.count(pr)
    print('exactly-once probe %r: %d' % (pr, n))
    once_ok = once_ok and n == 1
c1 = flat.count('the reduced density matrix')
print('exactly-once control (common phrase must count > 1): %d -> %s' % (c1, 'FIRED' if c1 > 1 else 'DEAD'))
once_ok = once_ok and c1 > 1
absent_ok = True
for pr in OLD:
    n = flat.count(pr)
    print('absent-probe %r: %d' % (pr, n))
    absent_ok = absent_ok and n == 0
ctrl = flat.count('the Gaussian integral over that half-space glued')
print('absent-probe control (shared substring must be present): %d -> %s' % (ctrl, 'FIRED' if ctrl > 0 else 'DEAD'))
absent_ok = absent_ok and ctrl > 0
for d in (D, os.path.join(scratch, 'cert219r2-git')):
    pk._rm(d)
print('scratch trees removed: %s' % (not os.path.exists(D)))
print('CERT219 r2 ' + ('PASS' if ok and once_ok and absent_ok else 'FAIL'))
