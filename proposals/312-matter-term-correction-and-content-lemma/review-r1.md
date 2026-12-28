VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
I recommend integrating the package as submitted. The six "bosonic" corrections are true, grammatical and change no chain. The lemma paragraph matches my 311 corrected snippets word for word. I re-derived its new parts (−2c₂T₂, the definiteness of T₂, and the exact result for D = 3, 4, 6) and checked them numerically. The pack, my own splice and the cert all reproduce bit for bit.

## Source reading
**Full scan under rule 3(c), done by carry-forward.**
- I hashed the 30 `chapters/*.tex` files and `bib/namcg.bib` into `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk312-manifest.txt`. The file is identical to `scratch/gk311-manifest.txt`: all 31 entries match.
- Pins: appH `99bd293b…`/1764521, ch02 `57a64d7e…`/23776, bib `6a035774…`/46513.
- Nothing has been integrated since 222, so the 310→311 full scan carries forward unchanged.
- The digest is dirty (expected), so I read every passage directly.

**Read in full:**
- ch02:495–510.
- ch03:148–190, covering eq:Smatrix, S_matter and the opening of def:matrix-coords-ext.
- appH:
  - 14–24 (A ledger label);
  - 66–80 and 6733 (item 222);
  - 3150–3330 (end of item 217, items 219, 220 and 221, and the Missing step);
  - 6018–6068;
  - 7884–7892;
  - 8030–8038;
  - 8190–8198;
  - 9362–9369.
- I grepped "displayed action" in appH, and fermion/spinor mentions in ch04–ch16 (only ch10:39 and ch16:180 turn up, and neither does a computation).
- 311 `review-r1.md` and `sme-consult-r1.md`; ledger tail 215–222.

## Claim under review
**(i) M3 correction.** Five appH clauses and ch02:502–505 assert that eq:Smatrix, or the microscopic theory, is bosonic. That contradicts ch03:155, where `S_matter(Ψ, X̂^μ)` is printed but not specified. Each clause becomes "the matter term of … is not specified". The ch02 tier error ("not needed to obtain G_μν") is replaced.

**(ii) Conditional lemma under Problem A** (constant block, D = 10, IKKT content supplied, common ς > 0, modulus of the Pfaffian, C = 0):
- δ²Γ_ς = ½c₀T₁ − 2c₂T₂, with c₀ = D − 2 − s/2 and c₂ = (s − 16)/8;
- T₂ = −Σ‖R^{1/2} ad δF R^{1/2}‖², so the count-balanced contents D = 3, 4, 6 do not cancel;
- at (10, 16), Γ[X̄+A] − Γ[X̄] = O(A⁴), so the transverse components get no one-loop mass;
- for transverse u and v, the resummed one-loop two-point function is the m = 0 Gaussian one, with a nonnegative rotation form (item 219);
- the clock-and-shift regularisation does not carry the argument.

**Target.** Problem A, route (b), sub-problem 2. Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

The wording edits touch B, D, E and F. None of their label lines changes: all 17 Status/Priority/Completion lines in appH are byte-identical after the splice.

## Checks performed
**Re-derivation (direct).**
- δ²[½ Tr ln H_i] = ½(Tr Rδ²H_i − Tr RδH_iRδH_i), with R common because ad F̄ = 0.
- Terms with one generator vanish because tr Σ = 0. Terms with no generator give ½c₀T₁, with T₁ as displayed.
- Terms with two generators give −½ Σ w tr(Σ^{ab}Σ^{cd}) Tr[RK_{ab}RK_{cd}] = −½ c₂ · 2Σ_{a,b} Tr[RK_{ab}RK_{ab}] = −2c₂T₂, with T₂ summed over a < b.
- Vector: tr(Σ¹²)² = −2. Spinor: Σ¹² = −½Γ¹Γ², so (Σ¹²)² = −¼ and the trace is −s/4. Hence c₂ = −2 + s/8 = (s − 16)/8.
- Weights: ln|Pf| = ¼ Tr ln H_f gives −½; the vector gives 1 and the ghosts −2.
- The vector generator reproduces H_V = −□ − 2 ad F (compare appH:9362).
- Definiteness: δF = [X̄, A] + [A, X̄] is anti-Hermitian, so K = ad δF is anti-Hermitian on Hilbert–Schmidt space. With M = R^{1/2}KR^{1/2}, Tr M² = −‖M‖², which is zero iff K = 0, i.e. iff δF is central.
- Count-balanced values: c₂ = −7/4, −3/2, −1 for D = 3, 4, 6. All nonzero, so the result is exact.
- O(A⁴): Duhamel orders n ≤ 3 vanish by the species identities (count and up to three generators, appH:7888). Each Z is O(A). So the second and third variations vanish, which covers the self-energy (planar and nonplanar together) and the one-loop cubic vertex.

**Reproduction pack.**
- `verify_312_lemma.py`: 53 PASS, "RESULT: ALL PASS". Output identical to the `.out` file.
- I re-ran it off the default values:
  - (4, Dirac) N = 5, ς = 0.11: rel. err 8.5e−10;
  - (6, Weyl) N = 4, ς = 2.5: 3.6e−8;
  - (3, Dirac) N = 5: 1.3e−9;
  - (8, Weyl): 7.9e−10;
  - (10, Weyl) N = 4, ς = 0.2: num 9.7e−8, i.e. zero to finite-difference accuracy;
  - T₂ = −‖·‖² to all digits in every case.
- The tooth checks for the old normalisation and for a non-central background both fire.

**Tooling.**
- `payload_kit.py selftest`: PASS, 23 controls fired.
- `make_payload_r1.py`: output byte-identical to the pack (150 CTRL-FIRED, 0 DEAD).

**My own splice** (five `replace_once` calls, then the CRLF-converted `payload_src_r1.tex` inserted before the unique anchor `\paragraph{Missing step.}␍␊Either route of the Problem~A item`):
- appH: `8869d13d2e836d4040e0dabbedf4f9289af40ea5` / 1769625. Equal to the pack, byte-identical to `appH-spliced-r1.tex`.
- Inserted block: `3ac0d0c9…` / 4965 B.
- ch02: `283a0183507a4499e87e50d733e7532ba0c537f6` / 23859. Equal to the pack.
- bib: unchanged.
- No LF-only lines, no BOM. The label set is identical before and after; no new or removed label.
- A line diff shows changes only at the 5 E-lines and the 34 inserted lines in appH, and only at lines 502–506 in ch02.

**Cert** (run outside the repo, in the scratchpad):
- rc = [0, 0, 0, 0];
- 0 undefined citations, 0 undefined references, 0 multiply defined;
- Overfull hbox: total 0, > 2.0pt 0;
- 700 pages; both probes found once;
- `git diff --check` rc = 0, control FIRED;
- CERT PASS.

**Citation.**
- `citecheck IKKT1997` returns NO-IDENTIFIER.
- I checked the record by hand on arXiv hep-th/9612115: the title, all four authors and Nucl. Phys. B498 (1997) 467–491 match the bib entry. Verified.
- Support for the claim comes from the SME's full-text reading: (3.17) gives vanishing for c-number f_μν, and (3.51) gives cancellation to third order in F. The attribution sentence is my 311 F10 snippet verbatim, presenting O(A⁴) as a consequence of IKKT, and that matches this reading. No Sakai citation is used.

## Findings
**E1–E6, each checked in its full sentence.**
- **E1 (6065):** "The matter term of Equation~\eqref{eq:Smatrix} is not specified. Add \(n_D\) Dirac fields…" This is true and grammatical. The paragraph adds the Poisson limit of `Tr Ψ̄Γ^μ[X̂_μ,Ψ]` and the transverse Yukawas, and its class at 6019 is the Presentation-A Poisson limit. So eq:Smatrix is the right referent, and the new clause is true under any reading of the old one.
- **E2 (7888), E3 (8035), E4 (8195):** true and grammatical. Each passage already supplies its fermions as an input, so no chain changes. In particular E's (P2) stays "supplied content", and the 311 circularity remark is unaffected.
- **E5 (9367):** "supplied as an input since the matter term of Equation~\eqref{eq:Smatrix} is not specified" is correct; the referent is eq:Smatrix (matrix operators, IKKT content).
- **E6 (ch02):** this is the 311 replacement sentence verbatim, and the smallest accurate text:
  - `app:status` is defined once (appH:2);
  - my grep of ch04–ch16 finds no fermion computation outside the appendix, so "computations in Appendix~\ref{app:status} that need fermions" is accurate;
  - dropping "can be coupled to the emergent vierbein later" removes a plan statement and no mathematics.

**Lemma paragraph.**
- F1, F2, F3 and F10 are applied verbatim from my 311 snippets.
- The D = 3, 4, 6 upgrade is correctly re-derived. D = 3 is stated "at a background with central commutators", not inside def:matrix-coords-ext (D ≥ 4), which is correct.
- The F5 sentence ("the six transverse components receive no one-loop mass there") follows from O(A⁴) and is stated only as a fact; it is correct.
- Nothing presupposes O2. The paragraph says "an input since the matter term … is not specified" and "no matter term of Equation~\eqref{eq:Smatrix} is fixed by it". It drafts no definition.
- **Dropping "not a stationary point": acceptable.** It narrows the claim and removes an assertion about an embedding that item 221 does not define. Tracelessness alone justifies the weaker "does not carry this argument": a central commutator c·1 has trace cN, so c = 0.

**Minor findings (none required; integrate as-is).**
- **m1 (minor, optional).** In the closing disclaimer, "the cubic term" could be misread against "so does the one-loop cubic vertex". It is disambiguated by C_{μνλ} = 0 in the opening sentence and by sibling usage ("the cubic and matter terms of Equation~\eqref{eq:Smatrix}"). No action required.
- **m2 (minor, proposal folder only).** The docstring of `verify_312_lemma.py` gives c₂ = −7/8, −3/4, −1/2. The code, the output and the paragraph correctly give −7/4, −3/2, −1. No manuscript impact.
- **m3 (note).** The paragraph at 6065 still says "No symmetry of the displayed action forces this". This is pre-existing and true under either referent; no action.

## Scope of what is established
**Established (exact for finite matrices about commuting backgrounds; formal for operators at the constant block):**
- the second-variation identity, c₀ and c₂;
- within the class (vector + ghosts + one Clifford spinor), only (10, 16) cancels both terms, and the count-balanced D = 3, 4, 6 contents give a nonzero second variation whenever δF is not central;
- at (10, 16), O(A⁴), as a corollary of IKKT1997 §3.2.

**Conditional (PROGRAMME-CONDITIONAL):** the m = 0 Gaussian two-point function and its nonnegative rotation form for transverse u and v. This holds for the supplied content, one loop, fixed ς > 0, the Pfaffian modulus, C = 0 and the constant block.

**Correction (M3):** the false "bosonic" clauses are retracted and the ch02 tier error is fixed. It is low severity, and no dependent chain exists.

**Still OPEN:**
- A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; B, D, E and F are unchanged.
- Not a breakthrough, and no label change.

**Avenues that could still favour the infrared / full-GR derivation, ranked:**
1. A non-formal continuum window at the constant block with a common regulator (trace class per unit volume).
2. A finite-N regularisation with a common regulator and a controlled non-central error.
3. H2, a finite-N gap equation.

The O1/O2 matter-content choice from 311 remains with the author. The transverse masslessness (F5) is now on record as a cost under either option.

## Recommended disposition
**Integrate as-is** (ordinal 223).

**Integrator instructions:**
- Re-verify the PRE pins first: appH `99bd293b43734dbf8b7f8dcf63206918473fe5f7`/1764521 and ch02 `57a64d7e105cf50ea91aa762fb194bd0847c0b22`/23776.
- appH: install `proposals/312-matter-term-correction-and-content-lemma/appH-spliced-r1.tex`, or re-run `make_payload_r1.py`. This is E1–E5 via `replace_once` (PRE lines 6065, 7888, 8035, 8195, 9367), then the 4965-byte CRLF block `3ac0d0c9…` inserted immediately before `\paragraph{Missing step.}␍␊Either route of the Problem~A item` (PRE 3293).
  - POST must be `8869d13d2e836d4040e0dabbedf4f9289af40ea5` / 1769625.
- ch02: install `ch02-spliced-r1.tex`, the E6 replacement at lines 502–505. POST must be `283a0183507a4499e87e50d733e7532ba0c537f6` / 23859.
- bib: no change.
- Then run `python scripts/build_check.py` (0 Overfull >2pt expected) and refresh the digest.

**Ledger wording:**
> ## 223 - 312-matter-term-correction-and-content-lemma (researcher; r1 ACCEPT; M3 correction + Problem A route (b) sub-problem 2; 3(c) full scan by carry-forward from 311)
> M3: five appH clauses (B 6065, D 7888, E 8035/8195, F 9367) and ch02 sec:ch2-omits asserted that eq:Smatrix / the microscopic theory is bosonic, contradicting ch03 S_matter; replaced by "the matter term ... is not specified" (ch02: content supplied as input in app:status and enters the induced coefficients). No chain depended on the clause. New conditional paragraph under Problem A before the Missing step: at the constant block with the IKKT content supplied, delta^2 Gamma = 1/2 c0 T1 - 2 c2 T2, c0 = D-2-s/2, c2 = (s-16)/8, T2 definite (count-balanced D=3,4,6 do not cancel, exact); at (10,16) Gamma[Xbar+A]-Gamma[Xbar] = O(A^4) (IKKT1997 Sec. 3.2), so no one-loop mass for any fluctuation, the six transverse ones included; transverse two-point function = m=0 Gaussian, rotation form nonnegative (item 219); the clock-and-shift regularisation does not carry it. One loop, fixed varsigma>0, Pfaffian modulus, C=0, formal for operators. appH 8869d13d/1769625; ch02 283a0183/23859; bib unchanged. No label change; A OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. O1/O2 matter-content decision remains with the author.

## Corrected snippet
None required. Optional (m1), with no new assumption:
- Old: `higher loops, nonconstant backgrounds, the cubic term, the Lorentzian contraction`
- New: `higher loops, nonconstant backgrounds, the cubic term of Equation~\eqref{eq:Smatrix}, the Lorentzian contraction`

If this change is applied, the pins and the cert must be regenerated, so the recommendation is to integrate the package as it stands.

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\312-matter-term-correction-and-content-lemma\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\312-matter-term-correction-and-content-lemma\appH-spliced-r1.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\312-matter-term-correction-and-content-lemma\ch02-spliced-r1.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\312-matter-term-correction-and-content-lemma\review-journal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk312-manifest.txt`
