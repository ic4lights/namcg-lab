"""Item 224 r3 compile certificate: out-of-repo pdflatex of the spliced appH (insert-only
arbitrary-degree null-space-decomposition payload + the two coherence fixes), with NEW-wording PDF
probes, present-controls, and ABSENT probes for overclaiming phrasings.  Run from the repository
root, scratch dir OUTSIDE the repository:
    python proposals/224-b-pstar-nullspace-decomposition/cert224_r3.py <scratch-dir-outside-repo>

Pass/fail: rc for pdflatex/bibtex/pdflatex/pdflatex with the pdflatex passes = 0, 0 undefined
citations/references, 0 multiply-defined, 0 Overfull \\hbox above 2pt, every NEW probe present,
every CTRL present-control present, every ABSENT probe absent, git diff --check clean with the
injected trailing-space control FIRED.  The ABSENT probes' teeth are demonstrated at the payload
level by splice224_r3.py (the two overclaim extra_forbidden guards each FIRE on an injected
overclaim) and re-checked here against the spliced-file bytes directly (count 0 + injection +1).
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

POST_SHA = 'd39752ea2e28b887f800e1f73129dc4c80562bcf'
post = open(os.path.join(HERE, 'appH-spliced-r3.tex'), 'rb').read()
assert hashlib.sha1(post).hexdigest() == POST_SHA, 'spliced file pin mismatch'
scratch = os.path.abspath(sys.argv[1])

# NEW probes: distinctive phrases of the inserted paragraph and the two coherence fixes (must appear).
# NEW probes avoid pre-existing-hyphen words (e.g. "one-dimensional"): pdftotext de-hyphenation
# would join a line-broken "one-\ndimensional" to "onedimensional" and miss the probe.  All are
# hyphen-free and verified present in the spliced bytes (count 1 each).
NEW = ['The null-space decomposition of the linear',
       'at arbitrary polynomial degree',
       'The converse inclusions are elementary',
       # item-224 r3: corrected line-4 clause; the probe stops before the inline math:
       'satisfies every residual of the',
       'the two families meet only at zero',
       'parametrised by the gauge potential modulo constants',
       'homotopy operator on the star-shaped chart domain',
       'not restated here as new facts',
       'There is a smooth analogue',
       # the two coherence fixes carry the payload's d>=1 hypothesis, so their probes stop before the
       # inline math (pdftotext renders it unpredictably) and are hyphen-free:
       'description of the null space is established for every degree',
       'decomposition of the paragraph on the solution space is established for every degree']
# present-controls: existing text the three edits must leave intact (item-221 L2736 bound clause,
# the item-220 L2730 factor statement, and the item-223 L2758 formal-profile scoping that survives
# the NEW_B replacement).
CTRL = ['the extension of the coupling step beyond these polynomial profiles is not established here',
        'sign-reversed on mixed components',
        'remains scoped to formal profiles']
# ABSENT probes: overclaiming phrasings that must NOT appear anywhere in the compiled book.
# NOTE (r3, F3 refreshed): "for arbitrary profiles" is NOT used as an ABSENT probe because the phrase
# occurs EXACTLY TWICE in pre-existing unrelated text (the rotated-frame/bundle section, "only a
# constant chi solves the equation (exact, for arbitrary profiles)"), at r3-POST byte offsets 767605
# and 767763.  Shift history: 767499/767657 (first generation) -> 767510/767668 (after the r1
# in-round delta change, +11 B) -> 767586/767744 (after the r2 payload-wording correction, +76 B) ->
# 767605/767763 (after the r3 clause fix, +19 B = the payload delta).  A whole-book ABSENT probe would
# fail on these two pre-existing hits; the arbitrary-profiles overclaim is instead guarded at the
# payload level by splice224_r3.py's extra_forbidden guard overclaim-arbitrary-profiles, whose
# injection tooth fires in the splice run.
ABSENT = ['the researcher',
          'this package',
          'Problem~B is now solved',
          'is now derived',
          'holds for arbitrary smooth profiles',
          'without the regularity hypothesis',
          # item-224 r3: the old unanchored-count clause must be absent from the spliced POST:
          r'all \(81\) residuals']

# teeth at the bytes level: every ABSENT probe must be absent from the spliced file, and injecting
# it must make it present (so the probe has teeth, not vacuously satisfied)
bytes_ok = True
for pr in ABSENT:
    b = pr.encode('utf-8')
    n = post.count(b)
    inj = post.replace(b'Keep the setting of the preceding paragraph',
                       b + b' Keep the setting of the preceding paragraph', 1)
    teeth = (inj.count(b) == n + 1)
    print('absent-bytes %r: spliced count %d (must be 0), injection-teeth %s' % (pr, n, teeth))
    bytes_ok = bytes_ok and n == 0 and teeth

ok, lines = pk.compile_cert(scratch, {'chapters/appH-microscopic-proofs.tex': post}, probes=NEW,
                            tag='cert224r3', keep=True)
D = os.path.join(scratch, 'cert224r3-src')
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
for d in (D, os.path.join(scratch, 'cert224r3-git')):
    pk._rm(d)
print('scratch trees removed: %s' % (not os.path.exists(D)))
print('CERT224R3 ' + ('PASS' if (ok and ctrl_ok and abs_ok and bytes_ok) else 'FAIL'))
sys.exit(0 if (ok and ctrl_ok and abs_ok and bytes_ok) else 1)