"""One-off: insert the certificate result into proposal-r1.md (run from the proposal folder)."""
s = open('proposal-r1.md', 'rb').read().decode()
s = s.replace('--probe "Presentation-A carrier" --probe "IKKT-type commutator-squared term" --probe "An exception is the class"',
              '--probe "the origin in the matrix model" --probe "IKKT-type commutator-squared term" '
              '--probe "An exception is the class" --probe "diamond antecedent of the lemma" '
              '--probe "see below). Nor is the statement"')
cert = '''Obtained (`cert-r1.log`):
```
ab76fe24103005ab13ad05f3ff5245a7d792f54d chapters/appH-microscopic-proofs.tex (1737327 B)
cc0ae669c8eff6814c459e37e9053ca336fec04f chapters/ch03-matrix-action.tex (38951 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 690 pages, 4813291 bytes
probe x5: 1 each
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines; control FIRED
CERT PASS
```
A first certificate run (`cert-r1-probefail.log`, kept for audit) had identical compile results (0 undefined, 0 Overfull, 690 pages) and failed only on the probe string "Presentation-A carrier". That text was hyphenated across a line break in the PDF, and the kit's de-hyphenation turns "Presentation-A" there into "PresentationA". The probe was replaced by "the origin in the matrix model" from the same clause. The spliced files were byte-identical across the two runs.'''
assert s.count('CERT_RESULT_PLACEHOLDER') == 1
s = s.replace('CERT_RESULT_PLACEHOLDER', cert)
open('proposal-r1.md', 'wb').write(s.encode())
print('filled')
