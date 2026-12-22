VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The central mathematics holds and I re-derived it. That covers Lemma 1 with its imaginary part, the reality step, the three genuine states, R as a symmetry of the matrix algebra and action at the constant block, the transport relations, and the two-mode non-positivity. One stated implication is false as written: with weights that may depend on D, covariant assignments with single-side data exist. A one-clause correction fixes this, together with three minor wording fixes.

## Source reading
I used the digest plus targeted reads; this is not a full scan. `make_digest --check` printed DIGEST CURRENT. Both pins were re-hashed at the stated PRE values: appH a373d096… (1,494,580 B) and bib 4f000883… (44,044 B).

Read in full:
- appH L2196-2262: the Problem B entry, the missing step, and the relative-entropy criterion.
- appH L2705-2830: small balls, and the three readings R1/R2/R3 at L2806-2816.
- appH L2912-2935: Jordan cut and J_μ.
- appH L3015-3125 (item 259) and L3285-3440 (item 262 and the anchor paragraph).
- appH L4224-4245 and L4497-4552: reflection of the slice, the mean on radial blocks, Dirac, conjugate pairing, the no-reflection-from-matrix-algebra statement and the OS input.
- ch03 eq:Smatrix.
- ch06 ass:EE.
- ch17 L650-712.
- Ledger entries ## 259-262.
- Scout 0443 R4.
- MILESTONE.md.

Scan triggers:
- 3(a): not due (ordinal 178).
- 3(b): not triggered (no M-code).
- 3(c): not triggered. This is a pure insertion that changes no definition, assumption, scope or status passage. The existing single-side definitions ("taken here to be", L4235/L4497/L4547) remain definitional and true.

## Claim under review
At first order about the constant block, the claim has four parts:
1. The R3 replica data equal the mean of the two half-space states plus an imaginary part. That part vanishes on the Euclidean section.
2. The mean is the data of the superposition, of the mixture, and (in the scalar sectors) of the c_even state.
3. The rotation R by π in the (x¹,x²) plane about p∈Π is a matrix-algebra symmetry. Every R-covariant fixed-weight assignment has the R3 data, and none has the R1/R2 data.
4. τ_D need not be positive beyond first order.

Target: Problem B. appH L2202: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." The missing step is δS_D=0 for fixed-volume variations from the microscopic dynamics (L2225-2234). ch17 requires ass:EE to be no longer an assumption, the non-conformal tensor block, and no use of ass:dictionary.

## Checks performed
**Reproduction pack.** Everything reproduced exactly:
- `verify_263_lemma.py`: 7 PASS.
- `verify_263_lattice.py`, default and off-default: ALL PASS. The quoted numbers match.
- `payload_kit selftest`: PASS, 23 controls.
- Generator output is byte-identical to `gen_output_r1.txt`.
- Hashes: INS 35b4ba38… (8,640 B, 91 CRLF), appH POST c556e8a0… (1,503,220 B), bib POST 750790b3… (44,451 B).

**My own POST recomputation** (a separate Python slice, not the generator):
- Anchor occurs exactly once (PRE L3386).
- appH POST = c556e8a0… and bib POST = 750790b3…, both equal.
- Payload: 0 bare LF, ASCII only, no BOM, no control characters. The md block equals `payload_src_r1.tex`, and src→CRLF equals the payload.
- Labels used: eq:Smatrix, ass:EE, ass:lorentzian, ass:emergent-op (all exist). No new label.

**Certificate re-run** on both spliced files: CERT PASS. rc=[0,0,0,0], 0 undefined, 0 multiply defined, bibtex 0 warnings, Overfull 0, 619 pages, probe 1, diff-check control FIRED.

**Lemma 1, by hand.**
- dτ = Tr_B(|Ψ̇₋⟩⟨Ψ₀|+|Ψ₀⟩⟨Ψ̇₊|) − (⟨Ψ₀|Ψ̇₋⟩+⟨Ψ̇₊|Ψ₀⟩)ρ₀.
- So ∂ ln Tr τⁿ = ⟨Ψ₀|A_n|Ψ̇₋⟩ + ⟨Ψ̇₊|A_n|Ψ₀⟩. Because A_n is Hermitian, this is the mean plus i(Im⟨Ψ₀|A|Ψ̇₋⟩ − Im⟨Ψ₀|A|Ψ̇₊⟩), as displayed.
- Tr dτ = 0 gives A₁ = −ln ρ₀ − S₀.
- Numerically at d_A=2, d_B=5, complex data, n=2,5 and S: errors ≤ 9e-11.

**Mollabashi2021, body read** (the PDF text was extracted):
- Eq. (12) is the first-law-like relation S(ρ_{1|2}) − S(ρ⁰) ≈ ⟨ψ₂|H_A|ψ₁⟩/⟨ψ₂|ψ₁⟩, with H_A = −log ρ⁰ − S(ρ⁰). That matches A₁.
- "both signs are possible even in a two qubit example" appears verbatim, together with the quadratic-order statement.
- The attributions in the payload are supported.
- citecheck on the spliced copy: VERIFIED (doi ok; arxiv ok). The key is unique (absent from the live bib) and the format matches the CasiniMazzitelliTeste2015 conventions.

**Symmetry R.**
- M = diag(−1,−1,1,1) with M Θ̄ Mᵀ = Θ̄ and det M = 1. It is an affine automorphism of the Weyl algebra, implemented as an index rotation plus a translation in eq:Smatrix.
- The cubic term needs care. Only its ε·v part enters, and appH L2729-2733 shows the constant block solves the tree-level equation only if that part vanishes. The bosonic action is therefore the SO(D)-invariant Yang-Mills term (plus transverse scalars, untouched by R), and R preserves it.
- It is also consistent with L4537: R is orientation-preserving and is not a reflection of the slice.
- R maps J₁ → 2p¹ − J₁ and fixes J₃ and J₄, so 1_D → 1_{RD}.
- It commutes with P (diag(1,−1,1,1)), with P_* (diag(−1,1,1,1)) and with the chart reflection.

**Transport and Ω algebra.**
- F_{r,−} + F_{r,+} = 2F_τ follows because the difference data are r-odd and smooth, and at the constant block all three pairings are symmetries of the α=1 operator (L4547).
- Ω[Rc,RD] = −Ω[c,D]. This is verified.

**Independent check, different method.** I computed full n-sheeted lattice covers directly via log det of the whole cover operator, with no Schur kernels and no μ-roots, at off-default settings (L=6, T=3, m²=0.11, seed 99, D={0,1}; and L=7, T=2, m²=0.5, D={2,3,4}) for n=2,3,4:
- F_τ = mean = F[c_even] to ≤1e-8.
- Transport holds at finite ε to 1e-14.
- F₋ − F₊ ≠ 0.
- Script: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk263\cover_check.py`.

**Two-mode example.** τ(x,x′) = exp(−½(a − β²/2d)(x²+x′²) − (β²/2d)xx′). So b = β²/2d > 0 in the "−bxx′" convention, which is a parity-twisted positive kernel and has negative eigenvalues. The JOURNAL's "b<0" is the script's "+Bxx′" convention, so the pack is internally consistent.

**Not independently verified:** the scout leads 2106.03118, 2209.07308 and 2210.09457 (not cited).

## Findings
**F1 (major). Location: payload, "with weights that do not depend on \(c\) and sum to \(1\)" and the Ω=0 conclusion.**
- Finding: weights that depend on D are allowed by the text, and then Ω=0 is false.
- Counterexample: take H₋ for D and H₊ for RD, with RD ≠ D. This assignment is R-covariant: F₊[Rc,RD] = F₋[c,D], confirmed in my run (−0.095643 on both sides, against F_τ = −0.097997).
- An R-odd, translation-invariant shape functional of D gives such a rule that is covariant under every R_p.
- The single-side conclusion survives, because it uses balls about p, where RD = D.
- Required action: restrict the weights to depend on neither c nor D, and add the RD = D remark (snippet below).

**F2 (minor). Location: "this holds for every assignment that uses no datum beyond the configuration and the region".**
- Finding: this is imprecise. Covariance holds for rules that are invariant under R, not for any rule that uses only the configuration and region.
- Required action: reword (snippet below).

**F3 (minor). Location: "contains the order-\(\LUV\) term recorded above".**
- Finding: that term is defined in item 259 with constant proper-time limits, but the keep-list of this paragraph omits them.
- Required action: add the qualifier (snippet below).

**F4 (minor). Location: "\(\tau_D\) need not be a positive operator. For two Gaussian modes…"**
- Finding: the toy shows that a transition matrix of this kind need not be positive. It does not show that the field-theory τ_D fails positivity.
- Finding: the symbol `s` in the kernel clashes with proper time `s`.
- Required action: reword and rename (snippet below).

**F5 (record only).**
- The ghost sector has no Hilbert-space density matrix. There, the first-order data equality rests on the cover isometry, not on Lemma 1. The existing wording is acceptable.
- The JOURNAL's b<0 versus the proposal's b>0 is a convention difference, not an inconsistency.

**Milestone judgement.**
- M1: no. Covariance is a stated condition, and stationarity is not derived.
- M2: no. The exclusion of R1/R2 is conditional on an underived covariance condition and the fixed-weight class. It concerns readings that item 259's M2 already closed for small-ball stationarity at order Λ_UV. It narrows that class; it does not rule out an open route outright.
- M3: no. Item 259's integrated text (L3101-3111) stays true, and is cited and consistent. L4235, L4497 and L4547 stay definitional and true.
- BREAKTHROUGH: no.

## Scope of what is established
**Established identities:**
- Lemma 1 (finite-dimensional, exact at first order, including the imaginary part).
- The superposition and the mixture carry the mean.
- Two-mode non-positivity.

**Derived within the class (PROGRAMME CONDITIONAL):**
- The reality step on the Euclidean section.
- The c_even identification in the scalar sectors.
- R as an automorphism and as a symmetry of the bosonic constant-block action.
- The transport relations.
- The selection Ω=0 for covariant assignments with c- and D-independent fixed weights.
- Non-covariance of the single-side data on balls about p, given item 259's term with constant limits.

**Inputs and conditions:**
- Covariance (a condition, not derived).
- Connection-sector density-matrix status (the L4547 OS input).
- ass:emergent-op and ass:lorentzian for the region and slice readings.

**Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** No label change.

**Open relaxations, ranked:**
1. Derive covariance, or uniqueness, of the vacuum assignment from the matrix measure. This is positive and ungated; the Euclidean cut of the full measure already gives R3.
2. Transfer the selection to radial block backgrounds and the wedge, using R_π about Σ at L4499. This is short.
3. Find which covariant genuine state (superposition or c_even) is the ass:EE state at second order. This is needed only for positivity arguments.
4. Allow c- or D-dependent weights (F1): classify covariant rules on non-symmetric D. This is low priority, since balls are R-symmetric.
5. The Lorentzian past-prepared reading. This is E-gated (h3, scout R4 caution).

**Bottom:** single-side order-Λ_UV terms in wider classes. This would be the same no-go in a different class.

## Recommended disposition
Revise. r2 is to apply the snippets below verbatim (or equivalent), then re-run the generator, POST and cert. Change nothing else.

## Corrected snippet
No new physics and no extra assumptions.

F1 + F2, replacing from "Call an assignment" through "sum to \(1\)." The Ω sentence is kept as is, and one sentence is added after "the data are those of \(\tau_D\).":
```latex
Call an assignment \((c,D)\mapsto\rho_D[c]\) covariant if the state for \((Rc,RD)\) is the image under \(R\) of the
state for \((c,D)\); this holds for every assignment defined by a rule invariant under \(R\), and fails for a fixed
choice of one half-space. Let a covariant assignment have first-order replica data
\(\sum_r(w_{r,-}F_{r,-}+w_{r,+}F_{r,+})\), with weights that depend neither on \(c\) nor on \(D\) and sum to \(1\).
```
Sentence to add after "the data are those of \(\tau_D\).":
```latex
For weights that depend on \(D\) the same argument applies to regions with \(RD=D\), such as balls about \(p\).
```

F3: replace "which on a ball about \(p\) contains the order-\(\LUV\) term recorded above" with:
```latex
which on a ball about \(p\), with the constant proper-time limits used there, contains the order-\(\LUV\) term recorded above
```

F4: replace the first two sentences of "\emph{Beyond first order.}" through "and a non-real pseudo-entropy." with:
```latex
\emph{Beyond first order.} \(\tau_D\) is not shown to be a positive operator, and a transition matrix of this kind
need not be one. For two Gaussian modes, one in \(D\) and one outside, with \(\Psi_+\) obtained from \(\Psi_-\) by
reversing the sign of the outer mode, the kernel of the transition matrix is
\(\exp\bigl(-\tfrac12q(x^2+x'^2)-bxx'\bigr)\) with \(b>0\) of second order in the coupling of the two modes, so it
has negative eigenvalues and a non-real pseudo-entropy.
```

There are no integrator instructions at this round. r2 must re-ship the payload, the bib insert (unchanged, 7f62faa3…), the generator and cert outputs, and the recomputed appH POST. The bib POST should remain 750790b3….
