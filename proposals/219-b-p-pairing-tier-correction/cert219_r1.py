"""Item 219 r1 compile certificate: out-of-repo pdflatex of the spliced appH, plus new-wording / old-wording PDF probes.
Run from the repository root:
    python proposals/219-b-p-pairing-tier-correction/cert219_r1.py <scratch-dir-outside-repo>
"""
import hashlib, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

POST_SHA = 'b3f1f3d8f267f0e9820619c6d46afbd43a4f77ee'
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert hashlib.sha1(post).hexdigest() == POST_SHA
scratch = os.path.abspath(sys.argv[1])
NEW = ['is taken here to be the Gaussian integral over that half-space',
       'which pairing gives the conjugate of that state is treated in the paragraph on the conjugate of the half-space state',
       'so its reduced density matrix is taken here to be the integral over',  # page break follows 'over' in the PDF
       'or with the reflection of the chart alone; the comparison for the pairing',
       'of the paragraph on the conjugate of the half-space state is not made here',
       'has the same first-order replica data, by the paragraph on Dirac fields and the reflection of the slice',
       'is the integral over the background for the whole content, and the statements above apply',
       'it is so for the bosonic sectors only, by that paragraph',
       'is taken here to be the reduced density matrix on the wedge']
OLD = ['is the Gaussian integral over that half-space glued',
       'so its reduced density matrix is the integral over the background doubled by',
       'is therefore not the reduced density matrix of the connection sector.',
       'the reduced density matrix is the integral over the background and the statements above apply']
ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post}, probes=NEW, tag='cert219', keep=True)
D = os.path.join(scratch, 'cert219-src')
txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', os.path.join(D, 'namcg-book7.pdf'), '-'],
                     capture_output=True).stdout.decode('utf-8', 'replace')
flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))
absent_ok = True
for pr in OLD:
    n = flat.count(pr)
    print('absent-probe %r: %d' % (pr, n))
    absent_ok = absent_ok and n == 0
ctrl = flat.count('the Gaussian integral over that half-space glued')
print('absent-probe control (shared substring must be present): %d -> %s' % (ctrl, 'FIRED' if ctrl > 0 else 'DEAD'))
absent_ok = absent_ok and ctrl > 0
for d in (D, os.path.join(scratch, 'cert219-git')):
    pk._rm(d)
print('scratch trees removed: %s' % (not os.path.exists(D)))
print('CERT219 ' + ('PASS' if ok and absent_ok else 'FAIL'))
