ACCEPT | none | none

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Every r1 finding is closed. The researcher's S1 wording is more accurate than the one I proposed in r1. The mathematics is unchanged and re-checks. Section E of the script now derives the 1+2σ and 1+4σ factors from proper-time integrals, and the jac-doubling mutation now produces 8 FAILs. All pins, both splices and an independent out-of-repo compile cert verify.

## Findings
None blocking, major or minor.

Re-verification of each r1 finding:

1. **Major finding 1 (stale 065 sentence): closed.**
   - Live L519 contains the old 66 B string `it must be retained, and it is not computed anywhere in this book.` once. It also occurs once in all of `chapters/**/*.tex`.
   - **The deviation is correct.** In the live text, the TeX paragraph after L519 is L521–525 ("Two consequences bound what the loop equations can supply ..."). My r1 wording "in the next paragraph" would have pointed there, which is wrong.
   - **The forward reference resolves.** The new sentence says "the paragraph on measure Jacobians in the replica insertion identity below". This matches the prefix of the new title `\paragraph{Measure Jacobians in the replica insertion identity: changes of variables, fibre rotations and Weyl factors ...}` at POST L527.
   - **"Below" disambiguates.** No `\paragraph{` header lies between S1 and the anchor (checked: 0). The 065 header at L514, which also contains "measure Jacobians", sits above the sentence.
   - **"At finite \(N\)" is the correct restriction.** The new paragraph evaluates the field-redefinition case only at finite N: every diffeomorphism of the matrix entries gives \(c_n=0\), and for the dilation both sides equal \(M_n\). Its closing sentence disclaims "regulated Jacobians of changes of variables involving derivatives of the fluctuations" in the Poisson-limit part. The S1 sentence therefore claims no Poisson-limit evaluation.
   - **The retained clauses stay true.** "for Moyal corrections, field redefinitions and the measure of the matrix integral ... it must be retained" is still a correct statement of where the term must be kept. Moyal corrections and the matrix-integral measure are still computed nowhere.
   - **Wording note (non-blocking).** "it is evaluated" means the net contribution is evaluated, which is zero: the Jacobian cancels against the insertion. That is a fair reading.
   - **After the edit.** "not computed anywhere in this book" occurs once in POST and once in the PDF.
2. **Minor finding 2: closed.** The payload now reads "the departure of \(c_n\) from \(nc_1\) near \(n=1\), since \(\partial_\varepsilon S_D=-\partial_n(c_n-nc_1)|_{n=1}\)". This is correct: \((c_1-\partial_nc_n)|_1=-\partial_n(c_n-nc_1)|_1\).
3. **Minor finding 3: closed.** The text now reads ", with the domain used on each cover, is self-adjoint and real".
4. **Minor finding 4: closed.** The text now reads "(Assumption~\ref{ass:emergent-op})". This is verbatim the L293 tier wording. The label is defined once (ch08 L288), and `ch:vierbein-emergence` is no longer used.
5. **Minor finding 5: closed.**
   - The grammar now reads "contributions ... both vanish".
   - The hypothesis "in \(L^2(w_{n,0}\,\mathrm dX)\)" has been added.
6. **Minor finding 6: closed.**
   - **New section E.** It derives the factors through `sp.integrate` over \([\Lambda^{-2},T]\). By hand: \(\tfrac12\int s^{-3}(a_0+sa_1+s^2a_2)\,ds\) gives \(a_1/2\) at \(\Lambda^2\) and \(a_0/4\) at \(\Lambda^4\). The Jacobian \(\sigma\,\mathrm{Tr}\,e^{-s_{\min}\mathcal O}\) adds \(\sigma a_1\) and \(\sigma a_0\). The factors are therefore \(1+2\sigma\) and \(1+4\sigma\), free of \(a_0\), \(a_2\) and \(T\).
   - **Gap.** The sector \(c_A\) and \(c_T\) now pass through the same `lnZ_total`. The modelling assumption that the flat-cone weight is an \(s^{-1}\)-order piece of the same heat trace is stated. I had checked it by hand in r1.
   - **Old script kept.** The r1 script survives as `verify_135_r1_superseded.py`, sha1 `bf208e5c...`, which equals the proposal-r1 pin.
   - **Related observation.** The over-cautious disclaimer has been removed; the noncommutative-cone disclaimer stays. This is consistent with r1.

**Payload diff r1 → r2.** A sentence-level diff shows exactly the six stated replacements and nothing else.

**Reproduction.**
- **Default run.** It is byte-identical to `verify_135_r2.out`: 61 PASS lines, ALL PASS.
- **Off-default run `gq=0.6 ng=1001 seed=7`.** It is byte-identical to `verify_135_r2_offdefault.out`.
- **My own off-default run `gq=2.3 ng=1201 seed=99`.** ALL PASS.
- **Mutation.** In a scratchpad copy I changed `jac = sigma * HT.subs(s_, smin) ` to `2 * sigma * ...`. The run gave exactly 8 FAILs: both factors (\(4\sigma+1\) and \(8\sigma+1\)), the gap, two off-default values, the \(1/G\) gap, the zero (which moves to \(-1/4\)) and the connection-area check. The built-in teeth (`2σa1` and no-Jacobian) also change the derived gap.

**Script hashes.** All match the proposal table: `verify_135.py` `d62dc889...`, `make_r2.py` `38aca94d...`, `cert-135-r2.txt` `7290c9c2...`.

## Accepted text
**File.** `chapters/appH-microscopic-proofs.tex` (CRLF). No other file changes, and bib is unchanged.

**PRE.** sha1 `598ed1dc841023a71826582385e3ce61ac8a5565`, 906238 B. I re-hashed the live file. `git diff HEAD -- chapters bib` is empty.

**Splice 1 (S1, applied first).** An in-line edit at PRE L519: `MID = PRE.replace(OLD1, NEW1, 1)`.
- OLD1 = `proposals/135-b-jacobian/s1-old-r2.txt`, sha1 `871892b149cd16cef0951fc223987d77c658ffaf`, 66 B. Count is 1 in appH and 1 in `chapters/`.
  `it must be retained, and it is not computed anywhere in this book.`
- NEW1 = `proposals/135-b-jacobian/s1-new-r2.txt`, sha1 `16687838324dac1008e94b60912eab2b5174ab84`, 262 B. Single line, ASCII, no CR/LF, and absent from PRE.
  `it must be retained; for field redefinitions at finite \(N\) it is evaluated in the paragraph on measure Jacobians in the replica insertion identity below, and for Moyal corrections and the measure of the matrix integral it is not computed anywhere in this book.`
- **MID.** sha1 `1ab75d1d9ac570bb3d0362d0e45ec46312007348`, 906434 B.

**Splice 2 (S2, applied second).** The paragraph insert: `POST = MID.replace(ANCHOR2, PAYLOAD + ANCHOR2, 1)`.
- ANCHOR2 = `\paragraph{Nearest published statements and the reduced-action charge mechanism`. Count is 1 in PRE, 1 in MID and 1 in `chapters/`. It is preceded by `\r\n\r\n` and sits at PRE L527, POST L548.
- PAYLOAD = `proposals/135-b-jacobian/insert-r2.tex`, sha1 `4f4de4138cef003185789617eaef24e89304588d`, 5512 B. It has 21 CRLF and 0 bare LF, is ASCII with no BOM, starts `\pa` and ends `L.\r\n\r\n`. The text is exactly POST L527–546 as quoted in proposal-r2.md.
- **POST.** sha1 `d73c83ee4dda3dbb8fb7cb91eb48cd06ec4502f8`, 911946 B. It is byte-equal to `proposals/135-b-jacobian/appH-spliced-135-r2.tex`.
- The splices commute: applying S2 first gives the identical POST.

**Compile cert, rebuilt independently.**
- **Setup.** Out-of-repo copy in the session scratchpad (gk135r2), with appH replaced by POST (sha1 `d73c83ee...` confirmed). Sequence pdflatex, bibtex, pdflatex, pdflatex, with rc 0/0/0/0.
- **Log.** 456 pages, 0 undefined, 0 multiply defined, 0 rerun/label-changed warnings and 0 bibtex `Warning--`. There is one Overfull \hbox of 1.215pt at lines 3523–3524. That is the repo baseline box (1.215pt at 3502–3503) shifted by +21. No box exceeds 2pt.
- **PDF probes (pdftotext).** The new S1 phrase, the new title, "departure of c" and "is self-adjoint and real" each occur once. "not computed anywhere in this book" occurs once. "formally self-adjoint" occurs 0 times.

**Integrator.** Re-hash the live appH against PRE before splicing, apply S1 and then S2, and byte-compare the result with `appH-spliced-135-r2.tex`.

## Classification of claims
The r1 classification stands; the re-derivations are unchanged. These are the r2-specific entries:

**Established identities.**
- \(\partial_\varepsilon S_D=c_1-\partial_nc_n|_1=-\partial_n(c_n-nc_1)|_1\), independent of how \(\partial_\varepsilon\ln w\) is split between insertion and Jacobian.
- At finite N, every change of variables gives \(c_n=0\). For the dilation, \(\langle\mathcal I_n\rangle=\langle\partial\ln j\rangle=M_n\).
- The Gaussian-class decomposition, which recovers the 065 formula.
- Trace separation of the finite-N and Poisson-limit classes.
- The S1 cross-reference consistency.

**Conditional.**
- The converse, for \(f_n\in L^2(w_{n,0}\,\mathrm dX)\) and centred \(f_n\), under a Poincaré inequality. This hypothesis is not established for eq:Smatrix.
- The vanishing of the fibre-antisymmetric regulated Jacobian. It holds for operators that are self-adjoint (with the domain used on each cover) and real. Its applicability to \(\mathcal O_v\) is conditional on the integrated domain setting.
- The Weyl factor \(1+2\sigma_s\), at \(\LUV^2\) order, one loop and fixed-state replica. It is \(1+4\sigma\) at \(\Lambda^4\).
- The gap \((1+2\sigma_v)\,2\Lambda_v^2/\pi\). Its zero at \(\sigma_v=-1/2\) is degenerate.

**Unresolved.**
- Fixed-volume stationarity of the tensor block from eq:Smatrix.
- The map \(g^{(0)}\to g\).
- Regulated Jacobians of derivative changes of variables at \(N=\infty\).
- The measure of the matrix integral and of a noncommutative cone.

**Package.** A PROGRAMME-CONDITIONAL sub-lemma plus a bounded no-go for the B.jacobian edge inside the two stated classes. It is not DERIVED and not a breakthrough.

**Problem B label.** Quoted verbatim from appH L159–160: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." It is unchanged, and the closer "Problem~B remains open and PROGRAMME CONDITIONAL." follows the B-section convention. No label change.

**Open avenues.** Unchanged from r1, in this order: B.ncone-replica; B.jacobian-derivative-anomaly; large-N factorisation plus the saddle measure; state selection of the edge sector; wider fibre-linear classes (low value).

## Scan statement
Digest plus targeted reads; not a full scan. Ordinal 61 is not a 5th item and there is no milestone. The S1 edit narrows a factual cross-reference sentence; it changes no definition, assumption, scope or status passage. The chapters were clean against HEAD b9811c0.

What I read:
- **appH.** Live L154–160 (B ledger label), and POST L513–548 in full (the 065 paragraph with the edited S1 sentence, the "Two consequences" block, the new paragraph and the anchor).
- **Label definitions.** `ass:EE` (ch06 L71), `eq:Smatrix` (ch03 L143), `ass:emergent-op` (ch08 L288); also the L293 tier wording.
- **Proposal folder.** review-r1.md, proposal-r2.md, the r1→r2 payload diff, and section E of `verify_135.py`.

I did not read `scratch/digest.md` this round. No files were unreadable.
