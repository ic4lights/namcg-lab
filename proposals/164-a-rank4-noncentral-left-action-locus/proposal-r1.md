# Proposal 164-a-rank4-noncentral-left-action-locus, round 1

## Result

For the noncentral rank-4 stationary point of the matrix action recorded in the
problem-ledger appendix (the paragraph "A noncentral rank-4 stationary point of the
matrix action", live appH lines 146-218), the incompatibility locus of the printed
dictionary left action is derived, stated without adopting either reading of
Θ^{μν}: with C_k := Θ_{kl}A^l (the A-linear part of the printed symbol of
Equation eq:dict-again),

1. **Exact contradiction (established identity on the recorded structures).** The
   recorded exact commutator identity [X_k, Q_{α,n}(f)] = iQ_{α,n}(Θ_{kl}∂_l f), whose
   corrections vanish identically at every order in ℓ (live appH L210-218), pins the
   commutator-action symbol to iD_k, D_k = Θ_{kl}∂_l, with zero remainder. The printed
   Equation eq:dict-again additionally applies left multiplication by C_k. On fields
   with ∂_kΦ = 0 the printed identity asserts [X_k,Φ] ↔ C_kΦ while the matrix
   commutator vanishes: the two disagree at every point of Ω where C_kΦ ≠ 0.
2. **Derivation obstruction (established).** Every commutator is a derivation, and the
   matching requirement of Assumption ass:dictionary is product-level (Equation
   eq:Smicro contains V(Φ†Φ); Equation eq:gauge-eom contains Φ(iD_μΦ)†-type products).
   The A-linear left multiplier L_k : Φ ↦ C_kΦ therefore has to be a derivation; its
   defect cocycle is
   L_k(Φ₁Φ₂) − L_k(Φ₁)Φ₂ − Φ₁L_k(Φ₂) = −Φ₁C_kΦ₂,
   vanishing for all Φ₁,Φ₂ if and only if C_k = 0 (unit test L_k(𝕀) = C_k). This
   recovers the right-action mismatch −Θ^{μν}ΦA_ν recorded in Section sec:status-D for
   constant Θ (live appH L2416) without the embedding ansatz, now at variable Θ.
3. **The locus (established conditional-realization theorem).** PfΘ = ℓ²r² ≠ 0 at
   every point of Ω, so Θ^♯_x is invertible on Ω and C = 0 forces A(x) = 0: the
   compatibility locus of the printed left action with a nonzero connection is EMPTY —
   the printed identity can hold at x ∈ Ω only if A(x) = 0. The failure is not
   semiclassically suppressed: the recorded identity Θ(v)ᵀΘ(v) = ℓ²(v₂²+v₃²)𝟙 (live
   appH L196) gives the tensorial collapse Σ_k C_k†C_k = ℓ²r² Σ_l A^{l†}A^l, so with
   𝒜 = Σ_l tr(A^{l†}A^l) the Hilbert-Schmidt defect of the frame mode φ𝕀 is the
   integral of (2π)⁻²|φ|²𝒜 against d⁴x at every ℓ, independent of r (the density
   ρ = |PfΘ|⁻¹ = ℓ⁻²r⁻² cancels the ℓ²r²): the failure survives r ≫ ℓ.
4. **Central worst case (established).** In the u(1) sector A^l = a^l𝕀 (recorded in
   Section sec:status-D as invisible to commutators) the commutator side vanishes
   identically while the printed term is φ Θ_{kl}a^l𝕀, nonzero generically on Ω.
5. **Rank-driven, not a formal artifact (established computation on a stated model).**
   For a rank-2 Kirillov-Kostant-Souriau (fuzzy-sphere type) bivector embedded in four
   coordinates, kerΘ^♯ is two-dimensional at nonzero orbit points and kernel-valued
   connections have zero defect: the empty locus at rank 4 is a nondegeneracy statement.

This is the edge's missing input: the incompatibility locus itself, for the noncentral
Θ of A_{4,12}, stated without adopting R1 (c-number) or R2 (noncentral). No reading is
adopted: under the c-number default of Definition def:matrix-coords this background
lies outside the hypothesis class of Assumption ass:dictionary (recorded at live appH
L162), so R1 carries no claim on it; both readings share the symbol
Θ_{kl}(x) = ℓ c_{kl}{}^m x_m in Equation eq:dict-again. The author O1 decision is
untouched. Nothing is closed: Problem A stays exactly as labelled.

## Target and status

- Problem A (Section sec:status-A, chapters/appH-microscopic-proofs.tex). Live status
  re-read from the live problem-ledger appendix (appH sha1 610b8f2531..., 1,028,906 B):
  "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
  PROGRAMME CONDITIONAL." Dependencies: the Chapter 17 gating rule — a derivation of
  B or F that still invokes ass:dictionary is DERIVED only after Problem A is.
- Frontier edge `A.map.rank4-noncentral-left-action-locus` (chain 4, rank 3,
  untried). Missing input (verbatim): "the incompatibility locus itself: for which
  noncentral Theta the left action fails, stated independently of the author O1
  decision". Requiring symbols: the L1951 left-action structure and its compatibility
  condition with the A_{4,12} action data; noncentral Θ on A_{4,12} stated without
  adopting either reading.
- Classification: this package's locus statements are **PROGRAMME-CONDITIONAL**
  derivations (conditional on the printed Equation eq:dict-again, the recorded exact
  identity, and unital product-preserving realizations). Problem A remains OPEN; this
  edge input is delivered, the problem's missing step is not.
- Not touched: the VOIDED edge `A.map.rank4-matrix-label-refinement` sigma-consumption
  class (item 162, ordinal 87) — nothing here consumes sigma. Spacetime stays emergent:
  all objects are matrix-derived; no fundamental metric appears.

## Source reading

digest + targeted live-byte reads (dispatch marked the digest STALE; live bytes
trusted). Read in full: chapters/appH-microscopic-proofs.tex L140-219 (rank-4
stationary point: brackets, X_k = iℓE_k, Θ_{kl} = ℓc_{kl}{}^mx_m, Ω = {r² = x₂²+x₃² > 0},
S = ℓ²diag(½,−½,0,0), chart x = (−ℓζ·p, ℓ(ζ₁p₂−ζ₂p₁), −ℓζ₁, −ℓζ₂), jacdet
−ℓ⁴|ζ|² = −PfΘ, Tr Q(f) = (2π)⁻²∫_Ω ρf d⁴x, the exact identity and its vanishing
corrections, "Hamiltonian vector fields V_k ... span the tangent space of the
connected set Ω", Θ(v)ᵀΘ(v) = ℓ²(v₂²+v₃²)𝟙), L630-643 (Problem A ledger incl. the
"Missing step." anchor), L2413-2423 (commutator-lift paragraph: constant-Θ mismatch
−Θ^{μν}ΦA_ν, u(1) invisibility, frame-mode blindness); the Problem A status passage and
ch17 gating passage; scripts/payload_kit.py guards/GuardConfig/cert; the frontier edge
block (windowed read, frontier.yaml never read whole); proposals/147 review-r1 L31
(naming source of this avenue). Grep re-verification of quoted passages against live
bytes performed for: the V_k/tangent-space sentence, the PfΘ/determinant identity
(L382), the Θ(v) identity (L196), the mismatch term (L2416). No unreadable files.
Discrepancies: none found between TARGET.md and live status.

## Research and reasoning

Setup (all data from the live rank-4 paragraph). E₀..E₃ with [E₀,E₂]=E₂, [E₀,E₃]=E₃,
[E₁,E₂]=E₃, [E₁,E₃]=−E₂ (antisymmetry; all others zero); X_k = iℓE_k;
Θ_{kl} = ℓ c_{kl}{}^m x_m; Ω = {r² = x₂²+x₃² > 0}. Symbol matrix
M = (Θ_{kl}) (verified equal to the recorded matrix, check C1):

    M = [[0, 0, ℓx₂, ℓx₃], [0, 0, ℓx₃, −ℓx₂], [−ℓx₂, −ℓx₃, 0, 0], [−ℓx₃, ℓx₂, 0, 0]]

- C1: PfΘ = M_{01}M_{23} − M_{02}M_{13} + M_{03}M_{12} = ℓ²r² (appH L150); det M =
  (PfΘ)²; corrupted-sign detector confirms the Pfaffian formula has teeth.
- C2: ker M = {0} at every generic point (solve and nullspace agree); at r = 0 (not in
  Ω) the kernel jumps to 4 — Ω is exactly the invertibility region; the chart jacdet
  −ℓ⁴|ζ|² = −PfΘ (appH L158, L382; C4) shows the chart parametrizes Ω\{r=0}.
- C3: G = MᵀM = ℓ²r²𝟙 (the recorded identity Θ(v)ᵀΘ(v) = ℓ²(v₂²+v₃²)𝟙 at v = x);
  ρ = (ℓ²r²)⁻¹ gives ρG = 𝟙 exactly (off-default ℓ = 17/10, irrational point checked).

(i) Contradiction. The recorded identity (exact, all ℓ-orders corrections zero) makes
the commutator act as iD_k. The printed equation eq:dict-again with matrix-label
D_μΦ = ∂_μΦ − iA_μΦ carries the extra A-linear left term C_kΦ. Taking ∂_kΦ = 0:
commutator side 0 vs asserted C_kΦ. Independent of any symbol-map convention.

(ii) Product-level obstruction. Even without naming a symbol map: any unital
realization of eq:dictionary by commutators forces the A-linear part L_k to be a
derivation of the product of matrix-valued fields. Direct computation of the defect
cocycle (C5: 6 random Ω points × 4 values of k, random integer internal 2×2 matrices):
L_k(Φ₁Φ₂) − L_k(Φ₁)Φ₂ − Φ₁L_k(Φ₂) = −Φ₁C_kΦ₂ exactly; L_k(𝕀) = C_k; defect ≡ 0 ⟺
C_k = 0. Counterexample teeth: nonzero C always gave nonzero defect; the zero
multiplier passes the same detector (positive control). The kinetic part alone,
D_k = Θ_{kl}∂_l as a vector field, IS a derivation (C6, non-polynomial test functions,
all k) — the failure is localized in the connection term, not the bivector calculus.

(iii) Locus and collapse. On Ω, Θ^♯ invertible ⇒ Σ_k C_k†C_k = M†(Σ_l A^{l†}A^l-type)
— exactly, as a tensorial identity for generic internal matrices,
Σ_k C_k†C_k = ℓ²r² Σ_l A^{l†}A^l (C8). With 𝒜 = Σ_l tr(A^{l†}A^l) and the trace density
Tr Q(f) = (2π)⁻²∫_Ω ρf d⁴x, ρ = ℓ⁻²r⁻², the frame-mode Σ_k HS-norm of the defect
becomes ∫_Ω (2π)⁻²|φ|²𝒜 d⁴x, free of ℓ and r: no semiclassical suppression. Numeric
end-to-end at ℓ = 0.3, irrational point (C10), exact.

(iv) u(1): A^l = a^l𝕀 ⇒ commutator side zero identically (central), printed term
φ Θ_{kl}a^l𝕀 ≠ 0 generically (C9: Θa = 0 ⟺ a = 0 on Ω).

(v) Rank contrast. Standard KKS block Θ_{ij} = ε_{ijk}y_k, i,j = 1..3 (coordinate 0
central): rank 2, kerΘ^♯ = span{∂₀, radial} (C7); kernel-valued A has zero defect,
generic A nonzero. The empty compatibility locus is therefore driven by nondegeneracy
(rank 4 on a 4-manifold), not by a formal artifact of the presentation.

Comparison with original target: the edge asked "for which noncentral Theta the left
action fails, stated independently of the author O1 decision". Answer derived: at the
recorded noncentral rank-4 background, failure occurs at EVERY point of Ω for EVERY
connection with A(x) ≠ 0, i.e. the compatibility locus with A ≠ 0 is empty; the
mechanism is nondegeneracy of Θ^♯, with the rank-2 contrast showing the statement is
rank-driven. The reading-independence is by hypothesis framing (both readings share the
same printed symbol; R1 excludes the background from ass:dictionary's hypothesis class).

Literature: no citations added or relied on (also honors the scout NEGATIVE SPACE
binding: Malkin-Mukhanov, Longo-Witten 1999, Ciolan-Conti are not cited anywhere). The
SME route-3 lead attached to the edge (Morinelli-Neeb) routes to modular data, not to
this locus; not used; not independently verified for this purpose.

No-go fork analysis. The locus result is a bounded negative for the PRINTED structure
on this background; hypotheses: (a) printed eq:dict-again symbol, (b) the recorded
exact identity, (c) unitality + product preservation of the realization. Avenues that
could relax each and what was checked here: relaxing (c) at the product level forfeits
eq:Smicro's V(Φ†Φ) matching (stated in the payload); dropping the connection to zero
(A = 0) removes the conflict trivially but forfeits the gauge sector eq:gauge-eom;
changing the reading (R1/R2) does not move the symbol (checked: eq:dict-again carries
Θ_{kl}(x) = ℓc_{kl}{}^mx_m under either); changing sector: u(1) is worse (iv); rank:
rank 2 opens a nonempty locus (v) — within this background rank is fixed; loop/tree or
other truncations: the exact identity holds at every ℓ order, so no order-by-order
rescue exists inside (b); other backgrounds/fluctuations: outside this package (stated).
Ranked open avenues (derivation-first): (1) use the defect cocycle as the selection
rule the missing step needs (identify the algebraic inclusion by demanding derivation
and product matching — feeds the Problem A missing step directly); (2) extend the locus
statement to the fluctuated background (perturbative Θ around the stationary point);
(3) transport the rank-2 contrast into the fuzzy-sphere chain as a positive
compatibility example.

## Claim classification

- Θ matrix, PfΘ = ℓ²r², det = Pf², G = ℓ²r²𝟙, ρG = 𝟙, jacdet = −Pf: established
  identities (recomputed symbolically; match recorded appH data).
- (i) contradiction, (ii) defect cocycle ⟺ C_k = 0, (iii) empty locus + exact HS
  collapse, (iv) u(1) case: established derivations from the recorded structures and
  the printed equation (conditional-realization theorems; tier of the underlying
  recorded identity: it is itself recorded in the manuscript as exact).
- Product-level necessity of the matching (eq:Smicro, eq:gauge-eom): conditional on
  the recorded equations being retained in the emergent description (they are the
  current printed dynamics).
- (v) rank-2 contrast: established computation on a stated toy (Kirillov-Kostant
  block); illustrative contrast, no manuscript claim.
- Reading-independence framing: conditional on Definition def:matrix-coords' c-number
  hypothesis class and eq:dict-again as printed (both live text); the O1 decision
  itself: not addressed, untouched.
- Semiclassical persistence ("survives r ≫ ℓ"): established from the exact
  ℓ- and r-independence of the collapsed defect integral.

## Proposed changes

One file: chapters/appH-microscopic-proofs.tex, Section sec:status-A, one INSERT
(before the "Missing step." paragraph). Nothing is kept-changed: no existing sentence
is modified, moved or deleted; every other byte of the file is byte-identical
(verified: POST minus payload == PRE, check V5).

Anchor (exists exactly once, verified in PRE at byte offset 78914, line 638,
preceded by a blank line):

    \paragraph{Missing step.}
    An error-controlled identification of the algebraic inclusion generated

Payload = the block below followed by one blank line (CRLFCRLF), spliced immediately
before the anchor. Canonical bytes: `insert-r1.tex` (block with the @@BLOCK-A@@ header
line, sha1-10 ee78ad23fe, 4433 B) and the fully spliced file `appH-spliced-r1.tex`
(sha1-10 c43583c524, 1,033,328 B). The generator regenerates both from
`payload_src_r1.tex` (LF source of record).

```latex
\paragraph{Incompatibility locus of the printed left action at the noncentral rank-\(4\) background.} Keep the background, the chart \(x\), the bivector \(\Theta_{kl}=\ell\,c_{kl}{}^mx_m\) and the set \(\Omega\) of the paragraph on the rank-\(4\) stationary point, and test Equation~\eqref{eq:dict-again} as printed, with \(D_\mu\Phi=\partial_\mu\Phi-\mathrm{i}A_\mu\Phi\) of Equation~\eqref{eq:Dmu-Phi} read in the matrix labels and \(\Phi\) matrix-valued. Adopt no reading of \(\Theta^{\mu\nu}\): under the c-number default of Definition~\ref{def:matrix-coords} this background lies outside the hypothesis class of Assumption~\ref{ass:dictionary}, so that reading carries no claim here, while either reading carries the same symbol \(\Theta_{kl}(x)=\ell\,c_{kl}{}^mx_m\) in Equation~\eqref{eq:dict-again}, this being the symbol fixed on the background by the recorded exact commutator identity with symbol \(\Theta_{kl}\partial_l\) and corrections vanishing identically at every order in \(\ell\). Put \(C_k=\Theta_{kl}A^l\), the \(A\)-linear part of the printed symbol. (i) The recorded identity gives the commutator action the symbol \(\mathrm{i}D_k\) with \(D_k=\Theta_{kl}\partial_l\) and zero remainder, while the printed symbol adds left multiplication by \(C_k\): on fields with \(\partial_k\Phi=0\) the printed identity asserts \([X_k,\Phi]\leftrightarrow C_k\Phi\) while the matrix commutator vanishes, so the two disagree at every point of \(\Omega\) where \(C_k\Phi\ne0\). (ii) Independently of the specific symbol map: every commutator is a derivation of the product of matrix-valued fields, and the matching requirement of Assumption~\ref{ass:dictionary} is product-level, since Equation~\eqref{eq:Smicro} contains \(V(\Phi^\dagger\Phi)\) and Equation~\eqref{eq:gauge-eom} contains \(\Phi(\mathrm{i}D_\mu\Phi)^\dagger\)-type products; hence any unital realization of Equation~\eqref{eq:dictionary} on this background forces the \(A\)-linear map \(L_k:\Phi\mapsto C_k\Phi\) to be a derivation, and its defect is
\[
L_k(\Phi_1\Phi_2)-L_k(\Phi_1)\Phi_2-\Phi_1L_k(\Phi_2)=-\Phi_1C_k\Phi_2,
\]
which vanishes for all \(\Phi_1,\Phi_2\) if and only if \(C_k=0\), since \(L_k(\mathbb I)=C_k\); the defect is the right-action mismatch recorded in Section~\ref{sec:status-D} for constant \(\Theta\), recovered there without the embedding ansatz and now at variable \(\Theta\). (iii) The locus is a property of the bivector: \(\operatorname{Pf}\Theta=\ell^2r^2\) is nonzero at every point of \(\Omega\), so \(\Theta^{\sharp}_x\) is invertible and \(C_k=0\) forces \(A(x)=0\): no point of \(\Omega\) admits a nonzero compatible connection, and the printed identity can hold at \(x\) only if \(A(x)=0\). The defect carries no semiclassical suppression: the recorded identity \(\Theta(v)^{\mathsf T}\Theta(v)=\ell^2(v_2^2+v_3^2)\) times the unit matrix at \(v=x\) gives \(\sum_kC_k^\dagger C_k=\ell^2r^2\sum_lA^{l\dagger}A^l\) as an identity of internal matrices, so with \(\mathcal A=\sum_l\operatorname{tr}(A^{l\dagger}A^l)\) the Hilbert--Schmidt defect of the frame mode \(\phi\,\mathbb I\) is the integral of \((2\pi)^{-2}|\phi|^2\mathcal A\) against \(\mathrm d^4x\), at every \(\ell\), independent of \(r\): the failure survives the regime \(r\gg\ell\). (iv) The central \(u(1)\) sector \(A^l=a^l\mathbb I\), recorded in Section~\ref{sec:status-D} as invisible to commutators, is the sharpest case: there the commutator side vanishes identically while the printed term is \(\phi\,\Theta_{kl}a^l\mathbb I\). (v) The rank drives the locus: for a rank-\(2\) bivector of the fuzzy-sphere type embedded in four coordinates the kernel of \(\Theta^{\sharp}\) is two-dimensional at the nonzero orbit points, and the kernel-valued connections have zero defect, so the full failure at rank \(4\) is a nondegeneracy statement, not a formal artifact. Hypotheses and limits: the printed symbol of Equation~\eqref{eq:dict-again}, the recorded exact identity on the Weyl algebra of the background, and unitality and product preservation of the realization on matrix-valued fields, a relaxation that forfeits the product-level matching content of Assumption~\ref{ass:dictionary} because Equation~\eqref{eq:Smicro} is built from products; the selection of the background, its fluctuations, the operator reading itself and the identification in the missing step are outside these statements, which close nothing in Problem~A.
```

Reference targets verified defined in the manuscript (kit `chapter_labels`, 8 distinct):
eq:dict-again, eq:Dmu-Phi, eq:dictionary, eq:Smicro, eq:gauge-eom, ass:dictionary,
def:matrix-coords, sec:status-D. No new labels; no citations; no bibliography changes;
no other file changes; no stale passages created (the inserted paragraph is the locus
record this edge demanded; Sections sec:status-A/sec:status-D are extended, not
contradicted).

Landing contract (machine-verified; `pins164_r1.py` re-derives it):

- PRE  chapters/appH-microscopic-proofs.tex sha1 610b8f2531e33742ccd661f98bb4c741e0fc44a5,
  1,028,906 B; anchor unique, byte offset 78914, line 638, preceded by CRLFCRLF.
- payload 4,422 B (sha1-10 a98cf00540) = block (4,418 B) + CRLFCRLF; block = LF source
  lines rejoined with CRLF.
- POST = PRE + 4,422 B = 1,033,328 B, sha1 c43583c5243602236c80800b0b2267ba0fcdbd4f.
- Closer "close nothing in Problem~A." count 0 -> 1; invariants unchanged:
  "do not close Problem~A." 12, "Status: OPEN" 11, "CRITICAL PATH" 11,
  "PROGRAMME CONDITIONAL" 59.
- Compile certificate (whole manuscript, spliced file substituted out-of-repo):
  CERT PASS, 491 pages, Overfull \hbox > 2pt: 0 (total 0), undefined/multiply-defined
  references: 0.

## Verification scripts

All in this folder; run from the repository root with `python -I` (never heredocs —
the backslash trap is recorded):

- `locus_164_r1.py` (+ `locus_164_r1.out`): sympy checks C1-C10 of every displayed
  formula; off-default parameters (ℓ = 17/10, ℓ = 3/10, irrational points, random
  internal matrices); counterexample teeth (corrupted-sign Pfaffian detector, r = 0
  kernel jump, nonzero-C nonzero-defect, mixed-index collapse detector). Expected
  invariants: `locus: PASS=30 FAIL=0 FIRED=8 DEAD=0`, `LOCUS PASS`.
- `make_payload_r1.py` (+ `gen_r1.out`): kit `check_payload`/`guards` (all kit controls
  fire incl. `long-inline` and `token-count`), RCTRL (8 reference targets), MCTRL 6
  forbidden-word/token controls with false-positive guards, JCTRL (outside-region byte
  identity + mutation control), BCTRL (blank-line join), ECTRL (escape delta, bare LF),
  KCTRL (closer 0->1), IVCTRL (4 invariants + detector-alive control), idempotency.
  Expected: `GEN PASS (kit controls fired; MCTRL 6, JCTRL 1, ECTRL 2, KCTRL 1, BCTRL 1, IVCTRL 5)`,
  `POST  sha1 c43583c5243602236c80800b0b2267ba0fcdbd4f  1033328 B`.
- `verify_164_r1.py` (+ `verify_164_r1.out`): INDEPENDENT of the generator; 35 checks
  (live PRE pins, source LF/ASCII, artifact reproduction, anchor offset/line/blank,
  splice and byte identity, closer, 4 forbidden-pattern absences with teeth, inline
  ≤ 53 B + long-inline teeth control, balance, reference targets in chapters/, CRLF,
  non-ascii count, size/sha pins, 12/11/11/59 invariants, command-count delta).
  Expected: `verify: PASS=35 FAIL=0 FIRED=15 DEAD=0`, `VERIFY PASS`.
- `pins164_r1.py`: sha1-10/size pins table, landing-contract re-derivation with
  mutation control, folder inventory. Expected: `PINS PASS`.
- Cert (out-of-repo compile): `SC="$TEMP/cert164_r1b"; mkdir -p "$SC";
  python -I scripts/payload_kit.py cert "$SC"
  chapters/appH-microscopic-proofs.tex="<abs>/proposals/164-a-rank4-noncentral-left-action-locus/appH-spliced-r1.tex"`
  -> `CERT PASS`, `Output written: 491 pages`, `Overfull hbox: total 0, > 2.0pt 0`,
  `undefined references: 0, multiply defined: 0` (see `cert_r1.out`).
- One-shot patch helpers `_fix_r1.py`, `_fix2_r1.py`, `_fix3_r1.py`, `_findlong_r1.py`
  are retained for audit; their effect is contained in the pinned hashes above
  (`_fix2_r1.py` shortened two > 53 B inline bodies — the ℓ²r²-count, cocycle, and
  defect-integral statements are unchanged).

## Decisions Taken

- Split the two over-length inline bodies (`Θ(v)ᵀΘ(v)=ℓ²(v₂²+v₃²)𝟙` -> "times the unit
  matrix" prose; the defect integral -> "is the integral of ... against d⁴x") instead
  of introducing a second display: keeps the one-paragraph shape and passes the 53-byte
  right-margin guard; semantics identical to the recorded identity.
- Fixed the MCTRL check that compared bytes flag names against the kit's str-appended
  token-count flags (previously vacuous): now both types are matched and a false
  positive on the clean payload aborts. No mathematics affected.
- Anchor chosen before "Missing step." (discussion-then-locus order within sec:status-A)
  rather than after the rank-4 paragraph: keeps all rank-4 definitions one paragraph
  above and leaves the missing-step text intact as the section's closing statement.
- Kept the toy rank-2 contrast inside the payload (marked "not a formal artifact")
  rather than only in the proposal: it is two sentences of computation that defeat the
  strongest objection to the no-go (presentation artifact). Alternative (proposal-only)
  rejected: the ledger reader must see the hypothesis class of the negative result.
- No citations added anywhere: every fact used is recorded manuscript data or
  recomputed; avoids all negative-space traps.

## Milestone assessment

Routine. No milestone trigger: this delivers the edge's locus input (a bounded
conditional-realization obstruction stated reading-agnostically) without deriving a
critical-path step or closing Problem A.

## Status-label recommendation

None. Current critical-path list re-derived from the live ledger: A, B, C, D1, E, F,
G-derived, N (H, I, J optional). Problem A remains "OPEN; CRITICAL PATH for the
matrix-derived label; PROGRAMME CONDITIONAL". This package proposes no label, priority
or completion-classification change anywhere.

## Author decision needed

None.

## Remaining open step

Problem A's missing step — the error-controlled identification of the algebraic
inclusion generated by the frame fields with the printed dictionary properties — is
open and untouched. What this package does not establish: which microscopic object, if
any, replaces the printed left action on this background; the fluctuated-background
locus; the operator-algebraic selection of the realization. The defect cocycle
L_k(Φ₁Φ₂) − L_k(Φ₁)Φ₂ − Φ₁L_k(Φ₂) = −Φ₁C_kΦ₂ is offered as the selection-rule input
for the missing step (ranked avenue (1)).

## Special instructions for the gatekeeper

- Scope limit: judge the inserted paragraph against its stated hypotheses (printed
  eq:dict-again, recorded exact identity, unital product-preserving realization). It
  asserts no reading of Θ^{μν}, no closure, and no status change; confirm each.
- Re-derive, do not trust: the defect cocycle (ii), the Pfaffian/invertibility locus
  (iii), the collapse Σ_kC_k†C_k = ℓ²r²Σ_lA^{l†}A^l and the ρ-cancellation, and that
  the u(1) printed term does not vanish on Ω. Re-run all four scripts and the cert
  (commands and invariant outputs above).
- Anchor critical: re-verify the anchor against the live tree at integration time
  (PRE sha 610b8f2531...; if the tree moved, re-anchor to the same "Missing step."
  paragraph of sec:status-A, blank-line-joined, and re-cert).
- Must NOT be asserted from this package: that Problem A is solved or narrowed as a
  problem label; that either reading O1 is correct or excluded; that the rank-4
  background is the physical vacuum; any semiclassical limit claim beyond the exact
  r-independence of the displayed defect integral.
- The voided sigma-consumption class (item 162) is not present; confirm no σ object
  appears in the payload.
