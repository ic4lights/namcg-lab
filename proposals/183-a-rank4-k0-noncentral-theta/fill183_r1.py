r"""Fill the certificate block and the part-3 row of proposal-r1.md (exact-once replacements)."""
P = 'proposals/183-a-rank4-k0-noncentral-theta/proposal-r1.md'
s = open(P, encoding='utf-8').read()
R = [
    ("python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/183-a-rank4-k0-noncentral-theta/appH-spliced-r1.tex bib/namcg.bib=bib/namcg.bib --probe … --probe \"selects no charge of its own\"",
     "python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/183-a-rank4-k0-noncentral-theta/appH-spliced-r1.tex bib/namcg.bib=bib/namcg.bib --probe \"The charge K0 at the operator bivector\" --probe \"selects no charge of its own\""),
    ("CERT_PLACEHOLDER",
     "```\n"
     "03d4123aebc0a2152329edb717fb5492a2e68f2c chapters/appH-microscopic-proofs.tex (1133820 B)\n"
     "998b517f4569af2a6923c067ed5ec48f603ab4f3 bib/namcg.bib (42597 B)\n"
     "sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]\n"
     "undefined citations: 0, undefined references: 0, multiply defined: 0, \"There were undefined\": 0\n"
     "bibtex Warning--: 0\n"
     "Overfull hbox: total 0, > 2.0pt 0, max 0.000pt\n"
     "Output written: 517 pages, 3755673 bytes\n"
     "probe 'The charge K0 at the operator bivector': 1\n"
     "probe 'selects no charge of its own': 1\n"
     "throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines\n"
     "control (trailing space injected): git diff --check rc=2 -> FIRED\n"
     "scratch trees removed: True\n"
     "CERT PASS\n"
     "```\n"
     "Overfull-box scan: 0 boxes in the whole build (none above 2pt). The build has 517 pages, against 515 for item 182's POST.\n\n"
     "**Script hashes (sha1).**\n"
     "- `s183_lib.py`: f5aacd3c\n"
     "- `s183_sym.py`: bc9ecd06\n"
     "- `s183_sym2.py`: 9eafdf98\n"
     "- `s183_sym3.py`: 6a6d9b98\n"
     "- `s183_num.py`: b9dae2c9\n"
     "- `make183.py`: d6c0139f\n"
     "- `edit183_r1.py`: 021c55fb\n"
     "- `fix_make183_r1.py`: 5600ce01\n"
     "- `fix_sym183b_r1.py`: e2507401\n\n"
     "**Superseded files.**\n"
     "- `fix_sym183_r1.py` (cdaf6b2f) patched an earlier, single-file `s183_sym.py`, which was replaced wholesale by the library split. It is kept for audit.\n"
     "- `s183_sym_v0.py.txt` is that earlier file.\n"
     "- `s183_sym3_v0.py.txt` used an abstract real function. It FAILed its two adjoint checks only because sympy leaves `conjugate(Derivative(f))` unevaluated. Without the function the identity holds exactly. The current part 3 uses the concrete real coefficient ζ₁/|ζ|².\n"),
    ("| see cert section below (filled after the run) |",
     "| `SUMMARY: 8 PASS, 0 FAIL` / `ALL PASS` |"),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(P, 'w', encoding='utf-8', newline='\n').write(s)
print('filled')
