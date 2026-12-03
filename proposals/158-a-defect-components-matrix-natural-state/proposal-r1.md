# Proposal 158 r1 — Defect components of a matrix-natural state on the rank-4 background

RESULT: DERIVED (exact boundary-functionals description of the defect components +
support-rigidity coset ceiling) WITH BOUNDED NEGATIVE, NAMED OBSTRUCTION
(no matrix-side datum fixes a nonzero defect amplitude on this background; the
selection output of record 157 is at most a coset of the orbit, never a single
member, for state data on this background).

Target: Problem A (status untouched: `Status: OPEN. Priority: CRITICAL PATH for the
matrix-derived label. Completion: PROGRAMME CONDITIONAL.` — this package requests no
label change, rule 2). Frontier edge `A.map.rank4-defect-components-matrix-natural-state`
(frontier.yaml sha1 af0ae24e306c41f1a22f77210bf39f2aa856411c, 900,576 B, gap 0,
attack_edges[17]; chain-4 dispatch head, rank 3, admitted from review-157 avenue 1).

## Question

On the rank-4 A4,12 background (ρ = ℓ⁻²r⁻², core C_c^∞(Ω), S = G_{n,j,n+1} the
symmetric odd member, deficiency (∞,∞)), do the defect components (g₊,g₋) of a
MATRIX-NATURAL state — built purely from matrix-side data (labels, chart/conjugation,
the (ρ,star,Tr) triple, no supplied continuum state data) — lie in the defect spaces
of some extension U, so that item-157's D3 selection law becomes an actual selector
of an orbit member of {M_e^{iη}U₀}?

Answer: the defect components are derived exactly (they are critical-tail boundary
amplitudes), but (i) for every state Σ ⊆ C₋, so 157's covering hypothesis is
unrealizable and the selection output is a coset with residual subgroup the phases
trivial on C₋; and (ii) no recorded matrix-side datum supplies a nonzero boundary
amplitude — the named obstruction is a y-localisation datum (D4).

## Source reading

Digest + targeted reads (not a full scan; a full protocol-3(a) scan is due to the
gatekeeper on the next dispatch, verdict integrating ordinal 83). Read IN FULL:
chapters/appH-microscopic-proofs.tex L339-442 (the three record paragraphs: odd
powers of r∂_r; extension-selection tests; the matrix measure supplies no selection
weight), the integrated 157 tail L434-442, the Gaussian-state definition near L150,
the state-and-coarse-graining paragraph near L3912 ("it supplies no state on that
space"); the Problem A passages of ch17; proposals/157 proposal-r2/review-r2;
reports/graph/frontier.yaml edge. Live PRE at build time:
appH sha1 b0758af7d08b0fcbb16a76c39fcfa8729378a971, 1,008,344 B (re-pinned by every
script; the generator ABORTS on drift).

Notation from the record: fibre variables t = ½ln|ξη|, y = ½ln|ξ/η|, s = sgn(ξη);
fibre operator T = q̄(∂_t + λ − iσ), q̄ = q̃e^{2nt}, q̃ = 4ⁿ(−1)ⁿsⁿ(−iσ)^m, m = 2j+1;
λ = n+1; ν_μ = μ/q̃ (μ = ±i), real and odd in σ for odd m; profiles
φ_μ = exp((−λ+iσ)t − (ν_μ/2n)e^{−2nt}); fibre norm ∫₀^∞ x^{λ−2}e^{−(ν/n)xⁿ}dx,
convergent iff ν > 0, λ > 1, at λ = n+1 equal to 1/|ν|; C± = {ν± > 0} complementary
σ-sets (half-lines per s-sheet); (U₀G)(y,σ) = G(y,−σ); 157 law: ψ ∈ Dom(S_{U′}),
U′ = M_{e^{iη}}U₀, iff g₋ = 0 off Σ = {U₀g₊ ≠ 0}, |g₋| = |U₀g₋| on Σ,
e^{iη} = g₋/(U₀g₊) on Σ with k ↦ −k compatibility.

## Derivations

### D1. Defect components are critical-tail data — established derivation

For ψ in the domain of an extension of S̄ (hence in Dom(S*)) and almost every fibre
label put C(t) = e^{(λ−iσ)t}ψ̂. With h = S*ψ̂, C′(t) = e^{λt}h/q̄, so |C′| =
e^{(1−n)t}|h| and Cauchy–Schwarz against the fibre L² norm (weight e^{2t}) gives
∫^{+∞}|C′|dt ≤ ‖h‖(∫e^{−2nt}dt)^{1/2} < ∞ for n ≥ 1: the limit
B_ψ := lim_{t→+∞} e^{(λ−iσ)t}ψ̂ exists finitely. The same estimate on (−∞,a] makes
C(−∞) continuous in the graph norm, so C(−∞) = 0 on Dom(S̄) (it vanishes on the core)
and on the defect spaces (the recorded profiles have C_φ(t) = e^{−(ν/2n)e^{−2nt}} → 0
at t → −∞ on the fibres where ν > 0, i.e. exactly the surviving fibres). Hence for
ψ ∈ Dom(S_U): B_ψ = 0 iff ψ ∈ Dom(S̄), and the defect components are B_ψ|_{C₊}
(carried by φ₊) and B_ψ|_{C₋} (carried by φ₋), supported on disjoint sets.
Scope note (corrected at r2): the t -> -inf half of the D1 claim holds on ALL of
Dom(S*), a.e. fibre label, not only on extension domains: with x = e^{-2t} and
C(t) = e^{(lambda-i sigma)t} psi-hat, psi in Dom(S*) forces I1 = int x^{n-1}|C|^2 dx
and I2 = int x^{1-n}|dC/dx|^2 dx to be finite, and Cauchy-Schwarz with the
conjugate weights x^{n-1}, x^{1-n} makes |C|^2 convergent at x -> infinity, where
I1 forces the limit to be zero (gatekeeper math pass gk158_math_a, T2; the r1 log
example C(t) = ln|t| was checked only on the h = S*psi side - its psi norm diverges
like T ln^2 T, so it lies in neither Dom(S*) nor Dom(Sbar)). The restriction to
extension domains is kept as the payload subject and is true a fortiori. Record
compatibility: "no condition arises at tau = -inf" concerns tau, not t; "a fibre
dies at t -> -inf when nu <= 0" is the same profile fact. Verified numerically: profile ODE identities for all parameters (sympy),
bracket reconstruction ψ = B_ψ φ_side + χ with χ ∈ L² and C(−∞) = 0 across
n ∈ 1..4, j ∈ 0..2, s = ±1, both σ-sheets.

### D2. Surjectivity of the defect map — established derivation (check: fibre_158, verify A3)

ψ = φ₊(B1_{C₊}) + φ₋(B1_{C₋}) lies in Dom(S*) with defect components exactly
(B|_{C₊}, B|_{C₋}) for every amplitude B with the fibre weight 1/|ν| (record closed
form at λ = n+1). Modulo Dom(S̄), B_ψ is the whole of the defect data. Tooth: ν ≤ 0
diverges (the integral explodes; the fibre dies per record).

### D3. Support rigidity and the coset ceiling — established derivation

g₊ is carried by C₊; U₀ is the σ-flip; ν is odd, so flip(C₊) = C₋ (record:
complementary sets). Hence Σ = {U₀g₊ ≠ 0} ⊆ C₋ for EVERY state on this background.
Consequences for the 157 law:
- the covering hypothesis (a state family whose defect supports cover label space)
  is unrealizable by any state family on this background;
- state data fix e^{iη} only on Σ ⊆ C₋; two orbit members agreeing on C₋ share every
  membership decision for every state, so the selection output is a coset
  {M_{e^{iθ}}U₀ : θ fixed on C₋}, residual subgroup the phases trivial on C₋, moving
  equivariantly when the defect multipliers move;
- chart-conjugation (J)-symmetric amplitudes satisfy B(k,σ) = conj B(−k,−σ), and
  when |B| is σ-flip symmetric the ratio B(k,σ)/B(k,−σ) has modulus 1 and is
  AUTOMATICALLY even under k ↦ −k (since conj r = r when |r| = 1). There is no
  η ∈ {0,π} dichotomy — this corrects a pre-derivation guess (recorded here so the
  gatekeeper does not re-introduce it); real amplitudes on a reflection-symmetric
  label set give ratio ±1; modulus-asymmetric B has |ratio| ≠ 1 and yields no domain
  (teeth verified, verify A5).

### D4. No matrix-natural defect amplitude — bounded negative, named obstruction

A nonzero B must localise in the fibre label y: the fibre equation is y-translation
invariant, L²(ℝ,dy) has no nonzero translation-invariant vector, and a constant in y
is not L² (verify A6). No recorded matrix-side datum fixes such a localisation: the
(ρ,star,Tr) triple is extension-blind and carries no defect-component data
(no-supplied-measure-data, post80); the matrix integral "supplies no state on that
space" (record passage near L3912 — tiered as a reading of the record, not a
non-existence theorem); the Gaussian background states (record near L150) are
chart-Schwartz, and since t is logarithmic light-cone momentum their fibre tails
decay like e^{−c e^{2t}}, faster than every exponential in t, so they carry B_ψ = 0
and select nothing (supercritical; verify A4). Named obstruction: a critical-tail
y-localisation datum. What IS matrix-natural and derived here is the structure of
the defect data (D1-D3), not a state carrying it.

## Claim classification (rule 6)

| claim | tier |
|---|---|
| B_ψ exists on extension domains; C(−∞)=0 there; B=0 iff Dom(S̄); components = B|C± | established derivation |
| surjectivity with weight 1/|ν| | established derivation (full-grid patch by gatekeeper math pass gk158_math_a; shipped verify covers one point — see review finding 3) |
| Σ ⊆ C₋ for every state; coset ceiling; residual subgroup | established derivation |
| J-symmetric ratio: \|ratio\|=1, k-parity automatic; real ⇒ ±1 | established derivation (dichotomy guess withdrawn) |
| C(−∞)=0 on all of Dom(S*) (a.e. label); log example not L2 | established derivation (gatekeeper math pass gk158_math_a T2 + teeth; shipped pack display-only — see review finding 2) |
| Gaussians chart-Schwartz ⇒ B = 0 | conditional on chart/fibre dictionary reading |
| matrix integral supplies no state | record reading (not a theorem) |
| no matrix-side datum localises y | bounded negative over the recorded data; open beyond it |

## Decisions taken

- Subject of D1 kept as "a state in the domain of an extension" (the payload
  subject). The r1 record had withdrawn an alleged Dom(S*) log-tail counterexample
  to C(-inf)=0: at r2 that entry is corrected - the log example is not in L2, and
  the true statement is stronger, C(-inf)=0 on all of Dom(S*) (gatekeeper theorem,
  gk158_math_a T2). The second occurrence of Dom(S*) (surjectivity) is correct as
  stated and kept.
- Vocabulary taken from the record: "fibre", \(\widehat\psi\), \(\mathrm i\),
  "defect spaces", "fibre weight", complementary σ-sets; "circle-label reflection"
  not needed; the withdrawn forms appear nowhere in proposal, payload, or manuscript
  text (guard-injected only in the audit scripts).
- κ is never mentioned: κ-blindness preserved (U_κ gauge, ext(S) κ-free); no
  κ-selection story is implied by the coset statement.
- No \cite/\ref/\eqref/\label; one scoped closer ending "do not close Problem~A.";
  the Problem A ledger wording is untouched (artifact check compares counts).
- Longest inline body 42 B ≤ 53 (gatekeeper-proven hard limit <62); all inline math
  stays on one line.

## Remaining open (recorded, not closed here)

- Whether any matrix-side structure beyond the recorded data localises y to give a
  canonical B ≠ 0 (the named obstruction).
- The same question on the other rank-4 background class if its defect spaces admit
  a natural state; per-background rigidity Σ ⊆ C₋ is a property of each odd member's
  fibre structure.
- No status, priority, or completion label change is proposed for Problem A.

## Verification artifacts (this folder)

- payload_src_r1.tex (LF, sha1 210b170dc9e85ecc3610cb20e7c4ea2e4df146c8, 1,967 B) — the
  manuscript text, max inline 42 B, one closer.
- make_payload_r1.py — deterministic generator; pins PRE sha1/size, two-line anchor
  unique at byte 66,016 (PRE line 443), bare heading ×9, closer 9; runs payload_kit
  guards + 24 built-in positive controls + 7 own controls; ABORTS on PRE drift.
  Last run: guards CLEAN, ESCAPE-SURVIVAL OK.
- insert-r1.tex (sha1 1662b1990fd02037abcd730e08ec17d7aa4baca0, 1,992 B, 24 CRLF,
  0 bare LF).
- appH-spliced-r1.tex (sha1 74b6f1a39a00bed41be0c4fd58ce0895d2e4dd86, 1,010,336 B =
  PRE + 1,992; closer 9 → 10; payload at POST lines 443-466, anchor POST line 467).
- verify_158_r1.py / verify_158_r1.out — math re-checks (A1-A6, full parameter grid,
  teeth), artifact integrity (B1), and guard controls: FIRED=40/40, VERIFY-158 ALL OK.
- token_count_r1.py — delimiter-scan audit (no regex): maxinline 42, closer 1,
  forbidden/withdrawn 0, token pins \psi 7, \widehat 2, \sigma 6, \nu 3, \lambda 1,
  \Sigma 3, \theta 1, \bar 2, \pm 1.
- fibre_158.py / fibre_158.out — scratch sympy/numpy model checks: FIBRE-158 ALL OK.
- cert_r1.out — payload_kit compile certificate: CERT PASS, rc=[0,0,0,0], 485 pages,
  undefined refs/cites 0, multiply defined 0, Overfull \hbox >2pt 0, max 0.000pt,
  git diff --check clean with fired control. (Page count 485 reflects the current
  tree; the dispatch note's 483 predates recent integrations.)

## Integration pins (for the gatekeeper/integrator)

- Live PRE at build time: appH b0758af7d08b0fcbb16a76c39fcfa8729378a971, 1,008,344 B.
  Re-verify before splicing; on drift re-run make_payload_r1.py (it aborts rather
  than guess) and re-cert.
- Anchor: `\paragraph{Missing step.}` CRLF + `An error-controlled identification`
  — unique at byte 66,016 (PRE line 443); bare paragraph token occurs 9× — never
  anchor on it. Closer `do not close Problem~A.` 9 PRE → 10 POST.
- Splice = pre[:66016] + insert-r1.tex + pre[66016:] (byte-exactness asserted in
  verify B1); POST = appH-spliced-r1.tex bytes above.
- After integration run scripts/build_check.py (expect 0 undefined refs/cites,
  0 Overfull \hbox > 2pt; the spliced-tree certificate already shows the paragraph
  introduces none) and scripts/make_digest.py. Leave uncommitted; author merges.

## Gatekeeper instructions

Re-derive D1 (the two Cauchy–Schwarz estimates and the log-tail counterexample) and
D3 (flip(C₊) = C₋ from ν odd); re-run make_payload_r1.py, verify_158_r1.py
(FIRED=40/40 expected) and fibre_158.py; re-run the certificate with
`python -I scripts/payload_kit.py cert <scratch-dir> chapters/appH-microscopic-proofs.tex=proposals/158-a-defect-components-matrix-natural-state/appH-spliced-r1.tex`.
The NEXT dispatch after the verdict runs the MANDATORY FULL protocol-3(a) scan of
every current chapters/**/*.tex file (verdict integrating ordinal 83).

## Frontier/process notes

Edge consumed: review-157 avenue 1 delivered its content — the selection law is an
actual selector only up to the C₋-trivial coset, and its covering hypothesis is
provably unrealizable on this background (record this as a constraint on Problem A's
map programme). The y-localisation datum is the named stopping point; no further
derivation edge on this background is opened by this package. No κ story; no status
change; zero citations introduced.
