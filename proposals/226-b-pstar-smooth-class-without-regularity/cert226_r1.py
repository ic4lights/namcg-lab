"""Item 226 r1 compile certificate: out-of-repo pdflatex of the spliced appH (insert-only
angular-cohomology-residue / replacement-hypothesis payload), with NEW-wording PDF probes,
present-controls, and ABSENT probes for overclaiming phrasings.  Run from the repository
root, scratch dir OUTSIDE the repository:
    python proposals/226-b-pstar-smooth-class-without-regularity/cert226_r1.py <scratch-dir-outside-repo>

Pass/fail: rc for pdflatex/bibtex/pdflatex/pdflatex with the pdflatex passes = 0, 0 undefined
citations/references, 0 multiply-defined, 0 Overfull \\hbox above 2pt, every NEW probe present,
every CTRL present-control present, every ABSENT probe absent, git diff --check clean with the
injected trailing-space control FIRED.  The ABSENT probes' teeth are demonstrated at the payload
level by splice226_r1.py (the three overclaim extra_forbidden guards each FIRE on an injected
overclaim; note 'unconditionally' and 'arbitrary profiles' occur in PRE-EXISTING unrelated text
once and twice respectively in the spliced file, so they are NOT whole-book ABSENT probes here,
exactly as recorded for 'for arbitrary profiles' in cert224_r3.py) and re-checked here against
the spliced-file bytes directly (count 0 + injection +1).

Probe note (r1, verified): pdftotext extracts the 'st' ligature of 'strictly' as 's<sqrt>strictly'
in this build's fonts, so the probe 'strictly weaker than regularity' reads 0 even though the
sentence is in the PDF; the probe below is the same sentence, ligature-free.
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

POST_SHA = '969868f3808857c3351b1ffa0e6d761311bc0b44'
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
assert hashlib.sha1(post).hexdigest() == POST_SHA, 'spliced file pin mismatch'
scratch = os.path.abspath(sys.argv[1])

# NEW probes: distinctive phrases of the inserted paragraph (hyphen-free, math-free; verified
# present in the spliced bytes, count 1 each; pre-existing-hyphen words avoided per the item-224
# note on pdftotext de-hyphenation; the 'st'-ligature word 'strictly' avoided per the note above).
NEW = ['The angular cohomology residue of the',
       'is closed and not exact',
       'loop integral around the axis is',
       'direct sum is false on the class',
       'the metric conditions force',
       'also violate these metric residuals',
       'extends continuously to the axis with value',
       'weaker than regularity at',
       'chart minus the rotation axis',
       'replaced by the limit step']
# present-controls: existing text the insert-only payload must leave intact (the item-223 teeth
# clause L2757, the item-224 conditional smooth analogue L2768, the anchor paragraph L2773, and
# the item-221 scoping clause).
CTRL = ['The regularity hypothesis is essential',
        'There is a smooth analogue',
        'locality of the coupling on the replica cover',
        'the extension of the coupling step beyond these polynomial profiles is not established here']
# ABSENT probes: overclaiming phrasings that must NOT appear anywhere in the compiled book.
ABSENT = ['the researcher',
          'this package',
          'Problem~B is now solved',
          'is now derived',
          'holds for arbitrary smooth profiles',
          'without the regularity hypothesis',
          'direct sum holds',
          'unqualified direct sum',
          'the regularity hypothesis is not needed']

# teeth at the bytes level: every ABSENT probe must be absent from the spliced file, and injecting
# it must make it present (so the probe has teeth, not vacuously satisfied)
bytes_ok = True
for pr in ABSENT:
    b = pr.encode('utf-8')
    n = post.count(b)
    inj = post.replace(b'The failure is exactly one-dimensional',
                       b + b' The failure is exactly one-dimensional', 1)
    teeth = (inj.count(b) == n + 1)
    print('absent-bytes %r: spliced count %d (must be 0), injection-teeth %s' % (pr, n, teeth))
    bytes_ok = bytes_ok and n == 0 and teeth

ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post}, probes=NEW,
                            tag='cert226r1', keep=True)
D = os.path.join(scratch, 'cert226r1-src')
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
for d in (D, os.path.join(scratch, 'cert226r1-git')):
    pk._rm(d)
print('scratch trees removed: %s' % (not os.path.exists(D)))
print('CERT226R1 ' + ('PASS' if (ok and ctrl_ok and abs_ok and bytes_ok) else 'FAIL'))
sys.exit(0 if (ok and ctrl_ok and abs_ok and bytes_ok) else 1)