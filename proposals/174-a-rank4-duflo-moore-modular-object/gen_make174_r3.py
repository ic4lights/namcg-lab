# -*- coding: utf-8 -*-
"""Item 174 r3: derive make174_r3.py from the pinned make174_r2.py by exactly-once byte replacements.
r3 differences: pins SRC_PIN_r3 / payload_src_r3.tex, backslash count 699, a stale-L50 forbidden guard with control,
the corrected L50 as a required token with control, the bib POST checked against the pinned bib-spliced-r2.bib
(not rewritten), and r3 output names.  Run from the repo root:
    python proposals/174-a-rank4-duflo-moore-modular-object/gen_make174_r3.py"""
import os, hashlib

D = 'proposals/174-a-rank4-duflo-moore-modular-object'
m = open(os.path.join(D, 'make174_r2.py'), 'rb').read()
assert hashlib.sha1(m).hexdigest() == 'b1cd51ea8f007bc17d6b26227ef28ffad7b27e8d' and len(m) == 16822, 'make174_r2 pin'
print('make174_r2.py pin OK: sha1 %s %d B' % (hashlib.sha1(m).hexdigest(), len(m)))
NL = b'\n'

R = [
    (rb'"""Item 174 r2 payload generator (r1 generator make174.py is kept unchanged).',
     rb'"""Item 174 r3 payload generator (derived from make174_r2.py by gen_make174_r3.py; r3 changes payload L50 only).'),
    (rb'payload_src_r2.tex (SRC_PIN_r2.txt, written' + NL + rb'by edit174_r2.py)',
     rb'payload_src_r3.tex (SRC_PIN_r3.txt, written' + NL + rb'by edit174_r3.py)'),
    (rb'Writes payload-r2.bin, appH-spliced-r2.tex and bib-spliced-r2.bib.  Run from the repo root:' + NL
     + rb'    python proposals/174-a-rank4-duflo-moore-modular-object/make174_r2.py',
     rb'Writes payload-r3.bin and appH-spliced-r3.tex; checks the bib POST against bib-spliced-r2.bib.  Run from the repo root:' + NL
     + rb'    python proposals/174-a-rank4-duflo-moore-modular-object/make174_r3.py'),
    (rb"SRC_PIN = open(os.path.join(D, 'SRC_PIN_r2.txt')).read().split()",
     rb"SRC_PIN = open(os.path.join(D, 'SRC_PIN_r3.txt')).read().split()"),
    (rb"assert SRC_SHA1 == '36949149245fc9f89d2523f567a5b08b613ac2e8' and SRC_LEN == 9230, 'SRC_PIN_r2 drifted'",
     rb"assert SRC_SHA1 == '74fe110c2d5967cf57d4381ad22245acd264e736' and SRC_LEN == 9253, 'SRC_PIN_r3 drifted'"),
    (rb"src = open(os.path.join(D, 'payload_src_r2.tex'), 'rb').read()",
     rb"src = open(os.path.join(D, 'payload_src_r3.tex'), 'rb').read()"),
    (rb"print('payload_src_r2.tex pin OK: sha1 %s %d B' % (SRC_SHA1, SRC_LEN))",
     rb"print('payload_src_r3.tex pin OK: sha1 %s %d B' % (SRC_SHA1, SRC_LEN))"),
    (rb"    ('forbid-Cformal', rb'\\mathcal C\\\) is the (formal degree|Duflo--Moore operator)'),",
     rb"    ('forbid-Cformal', rb'\\mathcal C\\\) is the (formal degree|Duflo--Moore operator)'),"
     + NL + rb"    ('forbid-stale-L50', rb'Plancherel modular Hamiltonian\.'),"),
    (rb"                  ('forbid-Cformal', rb' so \(\mathcal C\) is the Duflo--Moore operator of \(\pi\) ')):",
     rb"                  ('forbid-Cformal', rb' so \(\mathcal C\) is the Duflo--Moore operator of \(\pi\) '),"
     + NL + rb"                  ('forbid-stale-L50', b' conjugate to the Plancherel modular Hamiltonian. ')):"),
    (rb"assert payload.count(b'\\') == src.count(b'\\') == 695",
     rb"assert payload.count(b'\\') == src.count(b'\\') == 699"),
    (rb"       rb'\([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\)',",
     rb"       rb'\([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian \(-\ln h_{\mathrm P}\).',"),
    (rb"               (rb'for \(k=0,1\)', rb'for \(k=0\)')):",
     rb"               (rb'for \(k=0,1\)', rb'for \(k=0\)'), (rb'Hamiltonian \(-\ln h', rb'Hamiltonian \(\ln h')):"),
    (rb"open(os.path.join(D, 'payload-r2.bin'), 'wb').write(payload)" + NL
     + rb"open(os.path.join(D, 'appH-spliced-r2.tex'), 'wb').write(post)" + NL
     + rb"open(os.path.join(D, 'bib-spliced-r2.bib'), 'wb').write(bib_post)" + NL
     + rb"print('wrote payload-r2.bin, appH-spliced-r2.tex and bib-spliced-r2.bib')",
     rb"assert bib_post == open(os.path.join(D, 'bib-spliced-r2.bib'), 'rb').read()" + NL
     + rb"assert hashlib.sha1(bib_post).hexdigest() == '1acf6e41562218d5eaf3053f09689bea3a2ccc37' and len(bib_post) == 41590" + NL
     + rb"print('bib POST equals the pinned bib-spliced-r2.bib (sha1 1acf6e41..., 41590 B); reused unchanged')" + NL
     + rb"open(os.path.join(D, 'payload-r3.bin'), 'wb').write(payload)" + NL
     + rb"open(os.path.join(D, 'appH-spliced-r3.tex'), 'wb').write(post)" + NL
     + rb"print('wrote payload-r3.bin and appH-spliced-r3.tex')"),
]
for old, new in R:
    assert m.count(old) == 1, 'anchor count %d: %r' % (m.count(old), old[:80])
    m = m.replace(old, new, 1)
for t in (b'payload_src_r2', b'SRC_PIN_r2', b'payload-r2.bin', b'appH-spliced-r2', b"== 695"):
    assert t not in m, t
open(os.path.join(D, 'make174_r3.py'), 'wb').write(m)
print('wrote make174_r3.py sha1 %s %d B (%d replacements, each exactly once)' % (hashlib.sha1(m).hexdigest(), len(m), len(R)))
