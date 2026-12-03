# Proposal 160-a-rank4-matrix-label-refinement, round 2

## Result

Round 2 implements the composite review of round 1 (`review-r1.md`, ACCEPT WITH REQUIRED
REVISIONS) in full: R1 (m=0 scoping of the meromorphic sentences), R2 (the false operator
attribution of the `+c/2` symbol-slot shift is removed from the payload; the paragraph now
states the two slot conventions with equal footing, the honest tandem `-c/2` shift of the
flat-reduced adjoint, the invariant drift-minus-slot value (`lambda` honest, `lambda-c`
recorded) and the tie `nu_h = conj(nu_r)` at odd m, `-conj(nu_r)` at even m), R3 (the sigma
negative is restated as "no nonzero translation"; the recorded flip is named), R4 (`c != 0`
added to the count sentence) and R5 (operator-level slot extraction with order-exactly-m
vanishing at the honest root, negative control at the recorded root, c=0 reduction to
`(-i sigma)^m`; the S1 control is relabelled so the honest slot is no longer called wrong;
m=0 sweeps added). The inserted paragraph attributes nothing false: it says the
flat-reduced convention moves the symbol slot to `z - c/2` and the recorded convention of
the preceding paragraph is the same datum at deformation parameter `-c` (equivalently the
sigma-flip up to `(-1)^m`) with its `(qbar_c, nu_c)` pair self-consistent for its own fibre
ODE. Wording is robust to landing order with the separate appH L495-503 correction package:
no sentence calls the preceding paragraph's paragraph wrong or corrected. Verification:
guards CLEAN with 22/22 kit controls fired, idempotent splice (POST = PRE[72446:] split,
byte identity asserted), verify pack PASS 214 / FAIL 0 / FIRED 32 (need 32), payload_kit
selftest PASS (23 controls), fresh out-of-repo certificate CERT PASS (487 pages, 0
Overfull hbox > 2pt, probe 'Complexified label structure' = 1). No problem closes; the
payload closer states this.

Diff summary r1 -> r2 (payload regions, r1 line numbers of the review):
- L16-23 (slot-shift block): replaced by the two-conventions block -- flat-reduced adjoint
  `(-partial_tau - c/2)^m B^n (lambda-2-c/2-E)`, weighted adjoint factor `(-partial_tau-c)^m`,
  tandem `-c/2` shifts, drift-minus-slot invariants, convention tie, m=0 coincidence clause;
  the false `+c/2` operator reading is gone.
- L21 psi-hat display: exponent now carries a convention-generic `nu`; the sentence after
  the display says `nu` is read from the convention used for the symbol slot.
- L23-24 (pole sentence): "pole of order m ... for every nonzero m" (R1).
- L27-30 (Re nu formula): convention now explicit -- the formula as written in the recorded
  convention, with `c -> -c` in the flat-reduced one (R2).
- L30-36 (count/support sentences): "for m >= 1 and c != 0" (R1, R4), "even m >= 2"
  (merged idiom), plus "the flat-reduced line Re z = -c/2 yields the same label set" and
  "the same transition set in both conventions" (verified set-symmetry, S4d/S7).
- L44-45 and L51-52 (sigma negative): opener "relabelling by translation"; closer "no
  recorded unitary acts on sigma by a nonzero translation, the recorded flip
  `(U_0 G)(y,sigma) = G(y,-sigma)` reversing it" (R3).
- L52-53 tier sentence: rescoped -- "exact operator identities" now covers the conjugation,
  adjoint, action, commutator, anomaly and slot-extraction statements; the
  recorded-convention sentences are labelled as fixing that convention's slot; the
  meromorphic claims are continuation statements; the phase-dressing claim stays a
  finite-dimensional mode computation; single scoped closer unchanged (R2).

## Target and status

Problem A, `appH-microscopic-proofs.tex` L16-20 (verbatim, unchanged by this package):
"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL." Original target (Missing step, L542-549): derive the
matrix-side label structure of the defect data as a consequence of the matrix dictionary,
error-controlled. This package is the additive comparison-datum paragraph (r1 scope,
unchanged by the review's routing) plus the corrections required for r2; DERIVED status is
NOT claimed for anything (PROGRAMME-CONDITIONAL throughout). Dependencies: none of the
critical-path set is gating for this package; the review separated the L495-503 attribution
correction into its own package (M3 rule), and this paragraph is worded to survive either
landing order. Problem N untouched. No status/priority/completion label is changed anywhere
(rule 2).

## Source reading

digest + targeted reads. Read in full this round: `review-r1.md` (all 56 lines),
`chapters/appH-microscopic-proofs.tex` L355-365 (flip L361), L480-535 (conjugation,
adjoint anti-involution, recorded shift, norm, dichotomy, m=0 clause), L336-342 (recorded
formal transpose), `verify_160_r1.py` (all 190 lines), `scripts/payload_kit.py`
(splice_report/signature region), gatekeeper journals `scratch/gk160-verdict/slot_v4.py`
(read-only reference for the dispatched extraction pattern; my own implementation is in
`verify_160_r2.py` S6). Live PRE re-pinned from disk: `aa23b6e2ae7e7cbcd378a8f6d66f2cd9f709e602`
/ 1,014,774 B; two-line anchor `\paragraph{Missing step.}` CRLF `An error-controlled
identification` count 1 at byte 72,446 (asserted by the generator). Digest status: the
tree is permanently dirty so `DIGEST CURRENT` is vacuous; disk was trusted and the
dependency files were re-read and re-hashed. Unreadable files: none.

## How each round-1 finding was addressed

- Finding 1 (BLOCKING, m=0) -> R1: pole sentence scoped "for every nonzero m"; count and
  position sentences scoped "for m >= 1 and c != 0"; fragmentation "odd m ... even m >= 2"
  (merged idiom L487/L527/L533); the genuine m=0 fact is included: "At m=0 the conventions
  coincide: nu = mu/(4^n(-1)^n s^n), purely imaginary at mu = +/- i, with no pole and no
  label transitions." Sweeps: S4c (constant, no pole, no transitions) and the c=0
  non-isolation controls S4c.isol/S4c.isolRe that fire exactly when the count formula would
  be applied outside its hypotheses.
- Finding 2 (MAJOR + PRIOR-CLAIM-ERROR) -> R2: the payload no longer states or implies that
  the `+c/2` slot is the slot of `W_c G^{dagger_c} W_c^{-1}`. It states the honest tandem
  `-c/2` shift of the flat-reduced adjoint (drift-minus-slot = lambda), the recorded
  convention as the same datum at parameter `-c` / sigma-flip up to `(-1)^m`, the
  self-consistency of the recorded `(qbar_c, nu_c)` pair for its own fibre ODE, and the
  tie `nu_h = conj(nu_r)` (odd) / `-conj(nu_r)` (even) with the odd-m equality and even-m
  complementarity of the Re-based statements. RESEARCHER-DECISION resolved to option (b),
  both conventions with equal footing (see Decisions Taken). Tier sentence rescoped so
  "exact operator identities" does not cover the recorded-convention attribution. No
  cross-reference to a future corrected paragraph (landing-order robust).
- Finding 3 (MAJOR, sigma flip) -> R3: opener now "admits no exact matrix-side relabelling
  by translation"; closer now "no recorded unitary acts on sigma by a nonzero translation,
  the recorded flip `(U_0 G)(y,sigma) = G(y,-sigma)` reversing it" -- true as written
  (appH L361).
- Finding 4 (MINOR, c != 0) -> R4: "for m >= 1 and c != 0" precedes the count/position
  clause; supported by the firing S4c.isol/S4c.isolRe controls showing the c=0 line is
  non-isolated (whole-line real-nu at odd m, whole-line Re = 0 at even m).
- Finding 5 (r2 gate) -> R5: (i) S6 operator-level extraction: UNIT equivalence
  `W_c G^{dagger_c} W_c^{-1} = (W_c G W_c^{-1})^{dagger 0}` on a generic `F(u,v,tau)`
  reproducing `( -D - c/2 )^m B^n (lambda-2-c/2-E)`; sigma-symbol of the weighted and flat
  operators on `e^{i sigma tau}` extracted; honest root order EXACTLY m (`S6.flat/wt honest`,
  `S6.c0 root0/order`); recorded root not even a root (`S6.flat/wt recroot notroot`);
  c=0 exact factor `( -i sigma )^m` by polynomial remainder (`S6.c0 exact factor`).
  Injected positive controls: `S6.negctrl` (4) and `S6.parctrl` (4) fire, proving the
  negative control and the parameter-sign discrimination bind. (ii) S1 relabelled:
  `S1.qbar` checks the recorded-convention display, `S1.qhon` checks the flat-reduced slot,
  and the control `S1.slotsep` now fires because the two conventions give genuinely
  different data -- the honest slot is never called wrong. (iii) m=0 sweeps S4c. Full suite
  re-run: PASS 214 FAIL 0 FIRED 32 (need 32) rc 0. Fresh certificate for the r2 spliced
  bytes: CERT PASS (the r1 cert covered r1 bytes only).
- Finding 6 (INFO): hygiene re-verified on the r2 payload (max inline 53 B, longest body
  53, over53 = 0, single closer, 0 citations so citecheck N/A); the page count is
  unchanged at 487 in the fresh cert, so the r1 485->487 observation does not recur.

## Research and reasoning

Honest slot (established identity, re-derived here at operator level): the mu_c-divergence
gives `D^{dagger c} = -D - c` (recorded L484-485); anti-multiplicativity of the adjoint and
`E^{dagger c} = -E - 2 - c`, `B^{dagger c} = B` give
`G^{dagger c} = (-D-c)^m B^n (lambda-2-c-E)`; the recorded conjugation
`W_c G W_c^{-1} = (E+lambda-c/2) B^n (D-c/2)^m` (L481-483, reproduced in S1.conj r1) and
unitary equivalence `(W_c G W_c^{-1})^{dagger 0} = W_c G^{dagger_c} W_c^{-1}` (S6.UNIT,
exact on generic `F`) give the flat-reduced adjoint
`(-D-c/2)^m B^n (lambda-2-c/2-E)`. On `e^{i sigma tau}` the symbol factor vanishes at
`sigma = +i c/2` (flat) with order exactly m and at `sigma = -i c/2` (the recorded root) it
is nonzero -- so the recorded `+c/2 - i sigma` is not a slot of the reduced adjoint; it is
the honest slot at deformation parameter `-c` (S7.minus c) and equals the honest slot under
`sigma -> -sigma` up to `(-1)^m` (S7.flip). The tail slot is convention-free: both reduced
ODEs carry drift `lambda - c/2 - i sigma`, hence drift-minus-slot `lambda` (honest) and
`lambda - c` (recorded), the invariant the paragraph states. Consequence algebra (S7.tie,
S7.abs, S7.re): `nu_h = conj(nu_r)` at odd m, `-conj(nu_r)` at even m, `|nu|` equal always,
Re equal (odd) / negated (even), so every Re-based or support-based statement is either
convention-independent (odd) or must be labelled (even); the positive sets are
complementary at even m. The meromorphic geometry of `nu(z) = mu/(K z^m)` is the same
function on the two lines `Re z = +/- c/2`; the real-nu label sets and Re-nu zero sets are
sigma-symmetric and therefore coincide for the two conventions (S4d, S4d.Rezeroset).
psi-hat with the convention's own `nu` solves the corresponding fibre ODE identically
(recorded: S2.odec r1; honest: S7.odeh, m = 1, 2, 3), while recorded `nu` in the honest
ODE does not solve (S7.recfail; matches the review's CROSS residuals). All r1-verified
matrix-side content (U_{0,n} commutation and `k -> k + n`, noncommutation with
`e^{i alpha tau-hat}`, flip phi-covariance, constant-phase commutant, anomaly coefficients
`-ell^3 alpha/2` on `x0^3` and `+ell^3 n/2` on `x0^2 x1` from the recorded L172 formula)
is carried unchanged; only the sigma-negative wording is corrected (R3).

Comparison with the original target: unchanged from r1 -- this is a comparison datum for
the matrix-derived label (Problem A, PROGRAMME CONDITIONAL), not the Missing-step
derivation; nothing closes.

Literature: none used; no citations in the payload (citecheck N/A). Gatekeeper journal
scripts were read as readable references only and were not modified.

## Claim classification

- Established identity/derivation (this package's scripts or recorded text): two-slot
  structure and multipliers (S0/S3 r1); conjugation L481-483 (S1.conj); honest adjoint
  and UNIT, slot extraction order-exactly-m, recorded-root negativity, c=0 reduction
  (S6); convention ties (S7.minus c/flip/tie/abs/re); meromorphic pole/reflection/Re
  formula/count/positions for `m >= 1, c != 0` (S4); unboundedness and fragmentation
  counts (S4b); set-coincidence of the two label lines (S4d); m=0 facts (S4c); psi-hat
  solves each convention's own ODE, recorded-nu fails the honest one (S2, S7.odeh,
  S7.recfail); matrix-side actions and anomaly coefficients (S5/S5b r1; recorded L164/L172).
- Conditional (tiered in the payload): the phase-dressing commutant statement is a
  finite-dimensional phi-mode model computation (S5b), as stated.
- Phenomenological input: none.
- Conjecture/mechanism: none asserted.
- Unresolved: the attribution correction of integrated appH L495-503 is separate manuscript
  work (this package neither performs nor preempts it); Problem A's Missing step stays open.

## Proposed changes

File `chapters/appH-microscopic-proofs.tex` -- one pure insertion, no edit of existing
text, no equation replaced, nothing kept-deleted: nothing is deleted.

Anchor (exists once; verified by generator assertion `pre.count(anchor) == 1` at byte
72,446): the two-line sequence

    \paragraph{Missing step.}
    An error-controlled identification

(PRE line 542). The payload is inserted immediately BEFORE this anchor, after the
preceding 159-sequence paragraph (which ends with "...and they do not close Problem~A."),
exactly as in r1. Boundary quotation (kept, untouched): first bytes of anchor
`\paragraph{Missing step.}`; last bytes of the preceding paragraph (from the 159 text):
"...they do not close Problem~A.". Stale passages elsewhere: none introduced by this
package; the recorded-convention sentences describe appH L495-503 as one convention and
become fully redundant-but-consistent once that separate correction lands (no dangling
reference either way). Cross-references added: none (`\ref`/`\cite`/`\label` count 0 in
payload; verified by guards new-label/cite). Payload text (LF source `payload_src_r2.tex`
sha1 `2b5b0f282bf3768835d55f476c59af667c44932d`, 5,252 B; fenced copy byte-identical):

```latex
\paragraph{Complexified label structure and matrix-side label actions.}
On this chart family the fibre reduction uses the defect label through two
independent slots: the symbol slot \(z=-\mathrm i\sigma\), entering
\(\bar q=4^n(-1)^n s^n z^m\mathrm e^{2nt}\) and
\(\nu_\mu=\mu/(4^n(-1)^n s^n z^m)\), and the tail slot
\(\lambda-\mathrm i\sigma\), entering the fibre norm. Both slots are
generated by recorded multipliers of one positive operator: the radius
\(\hat r=|(X_2,X_3)|=\ell|\zeta|\) obeys \(\mathrm e^{\hat\tau}=\hat r\) in
the coordinates \(\tau=\ln r\), so the deformation of the preceding paragraph
has \(W_c=\hat r^{c/2}\), while
\[
\mathrm e^{\mathrm i\alpha\hat\tau}=\ell^{\mathrm i\alpha}U_{\alpha,0},
\]
and the multiplier \(\mathrm e^{a\hat\tau}\) acts by
\(\partial_\tau\mapsto\partial_\tau-a\): the real and imaginary powers of
\(\hat r\), affiliated to \(\mathrm W^*(X_2,X_3)\), carry the two slots.
For \(c\ne0\) two symbol-slot conventions must be told apart. The
flat-reduced convention reduces the \(\mu_c\)-adjoint
\(G_{n,j,\lambda}^{\dagger_c}\) by \(W_c\); that adjoint applies
\((-\partial_\tau-c)^m\), \(B^n\), \(\lambda-2-c-E\), and the
\(W_c\)-reduced adjoint applies \((-\partial_\tau-\tfrac c2)^m\), \(B^n\),
\(\lambda-2-\tfrac c2-E\), so that the symbol slot moves by
\(z\mapsto z-\tfrac c2\) (weighted \(-\mathrm i\sigma-c\)) and the tail by
\(\lambda\mapsto\lambda-\tfrac c2\): the two slots shift together, and drift
minus slot equals \(\lambda\). The recorded convention of the preceding
paragraph shifts instead \(z\mapsto z+\tfrac c2\) with the same tail, so
there drift minus slot is \(\lambda-c\); its \((\bar q_c,\nu_c)\) pair is
self-consistent for its own fibre ODE, its label shift is the same datum at
deformation parameter \(-c\), equivalently \(\sigma\mapsto-\sigma\) up to
\((-1)^m\), and the two conventions are tied by
\(\nu_{\mathrm h}=\bar\nu_{\mathrm r}\) at odd \(m\) and
\(\nu_{\mathrm h}=-\bar\nu_{\mathrm r}\) at even \(m\):
\(\operatorname{Re}\nu\) and \(|\nu|\) coincide at odd \(m\), while at even
\(m\) the positive sets are complementary. At \(m=0\) the conventions
coincide: \(\nu\equiv\mu/(4^n(-1)^n s^n)\), purely imaginary at
\(\mu=\pm\mathrm i\), with no pole and no label transitions. In either
convention the deformed defect equation is solved by
\[
\widehat\psi_{\mu,c}=\exp\Bigl((-\lambda+\tfrac c2+\mathrm i\sigma)t-\tfrac{\nu}{2n}\,\mathrm e^{-2nt}\Bigr)G(y,\sigma),
\]
with \(\nu\) read from the convention used for the symbol slot. Viewed as a
function of \(z\), the multiplier \(\nu_\mu\) extends meromorphically with a
pole of order \(m\) at \(z=0\), i.e.\ at \(r=0\), for every nonzero \(m\);
for \(\mu=\pm\mathrm i\) it obeys \(\nu(\bar z)=-\bar\nu(z)\), which forces
the \(\sigma\)-parities recorded for \(\nu_c\), even modulus and odd real
part, at every \(c\) in both conventions, and
\(\operatorname{Re}\nu_{\pm\mathrm i}\) equals
\(\mp\sin(m\theta)/(4^n(-1)^n s^n\rho^m)\), where
\(\theta=\arg(\tfrac c2+\mathrm i\sigma)\) and
\(\rho=|\tfrac c2-\mathrm i\sigma|\) in the recorded convention and with
\(c\mapsto-c\) in the flat-reduced one. Hence for \(m\ge1\) and \(c\ne0\)
the recorded label line \(\operatorname{Re}z=c/2\) meets the real-\(\nu\)
rays \(z^m\in\mathrm i\mathbb R\) in exactly \(2\lfloor m/2\rfloor\) labels,
at \(\sigma=(c/2)\tan((2j+1)\pi/2m)\), none at \(\sigma=0\), and the
flat-reduced line \(\operatorname{Re}z=-c/2\) yields the same label set;
the defect support \(\{\operatorname{Re}\nu>0\}\) is unbounded for every
\(c\ne0\) and fragments across \(m\) (odd \(m\)) or \(m-1\) (even \(m\ge2\))
label transitions at \(\sigma=-(c/2)\tan(k\pi/m)\), the same transition set
in both conventions, against the single half-line transition recorded at
\(c=0\). The matrix-side label actions split as well:
\(U_{0,n}\) commutes with \(G_{n,j,\lambda}\) exactly, its coefficients
being \(\varphi\)-free, and relabels the \(\varphi\)-label of the defect
data by the exact \(\mathbb Z\)-action \(k\mapsto k+n\); the recorded flip
is \(\varphi\)-covariant, and in the \(\varphi\)-mode truncation a phase
dressing of the flip stays \(\varphi\)-covariant only for constant phase,
because the commutant of the shift among diagonal multipliers is scalar.
The \(\sigma\)-label itself admits no exact matrix-side relabelling by
translation: the commutator
\([G_{n,j,\lambda},\mathrm e^{\mathrm i\alpha\hat\tau}]\) is nonzero,
\(\tau\)-translations act on defect data only through the character
\(\mathrm e^{\mathrm i\sigma t_0}\), and the recorded \(U_{\alpha,n}\)
shifts \((x_0,x_1)\) by \((-\ell\alpha,\ell n)\) with the cubic Weyl-map
anomaly (nonzero on cubics, \(-\ell^3\alpha/2\) on \(x_0^3\),
\(+\ell^3 n/2\) on \(x_0^2x_1\), zero in degree \(\le2\)); no recorded
unitary acts on \(\sigma\) by a nonzero translation, the recorded flip
\((U_0G)(y,\sigma)=G(y,-\sigma)\) reversing it. The conjugation, adjoint,
action, commutator and anomaly statements and the slot extractions above
are exact operator identities on this chart family, the recorded-convention
sentences fix that convention's slot, the meromorphic claims are exact
continuation statements, and the phase-dressing claim is a
finite-dimensional mode computation; they do not close Problem~A.
```

## Verification scripts

All in this folder; run from the repo root with `python -I`.
- `verify_160_r2.py` -> `verify_160_r2.out`: r1 suite (S0-S3, S5 relabelled S1 block) plus
  S4c (m=0), S4d (two-line label-set coincidence), S6 (operator-level slot extraction,
  UNIT, roots, c=0), S7 (convention ties, honest-ODE solve, recorded-nu failure).
  Expected invariants: `PASS 214 FAIL 0`, `FIRED(32)` (the 32 listed names),
  `MUT.minimum PASS need>= 32`, exit 0. The 12 new fired controls are
  `S4c.isol m=1`, `S4c.isol m=3`, `S4c.isolRe m=2`, `S4c.isolRe m=4`,
  `S6.negctrl n,m in {(1,1),(1,3),(2,3),(1,2)}`, `S6.parctrl` same grid -- each is an
  injected mutation or negative-candidate that MUST fire, proving the R5 teeth bind.
- `audit160_r2.py payload_src_r2.tex`: `PASS inline bodies=101 longest=53 over53=0`,
  displays 2/2, braces balanced, per-line inline balance badlines=0, closer=1, no process
  words, 393 backslashes survive, rc 0.
- `make_payload_r2.py` -> `make_payload_r2.out`: guards `payload guards: CLEAN` + 22
  `CTRL-FIRED` lines; `PRE aa23b6e2... 1014774 B`, `INS d458334b2509969329a4afb36346e77609079d98
  5335 B CRLF=82`, `POST 1e40050ce02b027607a2091635fb554b9b07656c 1020109 B`, anchor PRE
  line 542 -> POST line 624, payload POST lines 542-623, `IDEMPOTENT PASS`; asserts the
  byte identity `POST = PRE[:72446] + INS + PRE[72446:]` and anchor uniqueness.
- `scripts/payload_kit.py selftest` (repo tool, run not modified): `SELFTEST PASS (23 ...)`.
- Certificate (out-of-repo scratch, `%TEMP%\cert160-r2-01`): `cert_r2.out` ends `CERT PASS`,
  `Overfull hbox: total 0, > 2.0pt 0`, `Output written: 487 pages`,
  `probe 'Complexified label structure': 1`, replaced-file hash equals the POST pin,
  injected trailing-space control FIRED, scratch trees removed.
- `pins160_r2.py`: prints the pin table below and the folder digest (recompute before
  integration to confirm r1 artifacts are frozen and r2 outputs reproduce).
Reproduction pack (commands / expected invariants):
1. `python -I proposals/160-a-rank4-matrix-label-refinement/verify_160_r2.py` ->
   `PASS 214 FAIL 0` / `MUT.minimum PASS need>= 32` / rc 0.
2. `python -I proposals/160-a-rank4-matrix-label-refinement/audit160_r2.py proposals/160-a-rank4-matrix-label-refinement/payload_src_r2.tex` -> rc 0, `over53=0`.
3. `python -I proposals/160-a-rank4-matrix-label-refinement/make_payload_r2.py` ->
   `IDEMPOTENT PASS`, INS/POST hashes as pinned above.
4. `python scripts/payload_kit.py selftest` -> `SELFTEST PASS`.
5. `python scripts/payload_kit.py cert <fresh-dir-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/160-a-rank4-matrix-label-refinement/appH-spliced-r2.tex --probe "Complexified label structure"` -> `CERT PASS`.
6. `python -I proposals/160-a-rank4-matrix-label-refinement/pins160_r2.py` -> table below.

## Decisions Taken

- RESEARCHER-DECISION (review-r1): option (b), both conventions with equal footing, chosen
  over (a) honest-convention-primary. Reason: it is the reviewer's recommendation when
  shortest, and here it is the shortest wording that (i) states the honest tandem shift and
  drift-slot invariant, (ii) preserves the recorded nu_c geometry the rest of the
  159-sequence uses, (iii) is robust to either landing order of the separate appH L495-503
  correction (it calls nothing wrong, so it cannot become stale when the correction lands),
  and (iv) makes the even-m Re-based caveats structural (labelled by convention) rather
  than a sentence patch. Rejected (a) because marking the integrated paragraph's convention
  as secondary in-text preempts the separate correction package's scope and adds a
  value-judgement the current sources cannot carry until that package exists.
- Named the W_c-reduced adjoint "the flat-reduced convention reduces the mu_c-adjoint ...
  by W_c" once, so the slot sentences have a single subject (review's optional improvement),
  and stated the drift-slot invariant explicitly (lambda vs lambda-c) -- both adopted.
- S1 control renamed `S1.qbar` -> split into `S1.qbar` (recorded display check) +
  `S1.qhon` (flat-reduced display check) + fired control `S1.slotsep` (conventions differ),
  so the honest slot is never labelled wrong (R5(ii)); the r1 mutation byte is retained.
- Kept r1's m in the S6 grid where the symbol extraction is polynomial in sigma and used
  the Phi = u^3 v^3/36 homogeneously for n = 1, 2 to keep B^n nonzero; recorded-root
  negative control uses exact rationals (7/10) so order-of-vanishing is exact arithmetic,
  not floating point.
- The payload does not cross-reference the future corrected paragraph (dispatch instruction:
  no cross-reference to a "corrected" paragraph) and never says "recorded ... is wrong";
  wording chosen so integration before or after the correction package is accurate either
  way.
- Routine: kept max-inline 53 (no new box; the r1 53 B commutator body reflows unchanged),
  kept the single closer, LF payload / CRLF insert via `to_crlf_payload`, idempotency
  asserted in the generator.

## Milestone assessment

Routine. No MILESTONE.md trigger: no critical-path step is derived, no missing link is
closed; the package repairs three wording/attribution defects in an insertion and upgrades
its verification teeth, as required by the r2 review.

## Status-label recommendation

None. Derived current critical-path list from the agenda/ledger (unchanged since r1): A, B,
C, D1, E, F, G-derived, N. Affected labels: none. Problem A remains `Status: OPEN.
Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`
(appH L16-20); Problem N untouched. No label is edited anywhere in this package.

## Author decision needed

None. (The L495-503 correction stays a separate researcher package per the r1 separation
ruling; that routing is orchestrator work, not an author decision.)

## Remaining open step

For this target (Problem A matrix-derived label): the Missing step at appH L542-549 -- the
error-controlled derivation of the label from the matrix dictionary -- remains open; this
paragraph is a comparison datum. As manuscript work: the separate correction package
re-attributing appH L495-503 (and labelling the attribution-dependent clauses L508-513,
L518-525 at even m) per the r1 disposition; neither is closed here. Nothing in this
package may be presented as selecting a convention as "the" matrix-derived one: the honest
slot is the operator slot of `W_c G^{dagger_c} W_c^{-1}` (established), the recorded slot is
a true slot of the parameter `-c` datum (established); which enters the matrix dictionary is
the Missing step.

## Special instructions for the gatekeeper

Scope limit: verify the seven changed regions against the r1 payload and the r1 review's
R1-R5 definitions; re-derive at least (i) S6.UNIT and one order-exactly-m extraction with
the recorded root shown not to be a root, (ii) S7.tie/even-m complementarity, (iii) the
claim that the payload restates no false attribution (read the payload standalone and
against appH L480-535), (iv) that "the same label set / same transition set in both
conventions" is what S4d and S7 actually check (setwise coincidence of sigma-symmetric
sets, not pointwise label identity), and (v) R1/R4 scoping completeness (no unscoped nonzero-m
assertion remains). The recorded-convention sentences must not be asserted as operator
facts of `W_c G^{dagger_c} W_c^{-1}`, and the paragraph must not assert the L495-503 text
is wrong (landing order). Confirm the r1 artifacts are byte-frozen (re-run
`pins160_r2.py`; r1 pins: payload_src_r1.tex acf7d36323ed0751a8fbf49a30fd95f4603f5b8e
/ 3,442 B; insert-r1.tex c8cc0a485bf8b66f008d9b1b3c81a7acebbafa36 / 3,499 B;
appH-spliced-r1.tex 6fe8440afef280b29940eaca3f0e4aed8cad502e / 1,018,273 B;
verify_160_r1.py 3e0cb5be1e8388d43008ffa2ceed7b50a753cae4 / 10,601 B). Do not integrate
`chapters/` yourself; no label moves are proposed; spacetime remains emergent (no
fundamental-metric content).

## Artifact pins and folder digest

(pins computed from disk immediately after the last artifact write; folder digest over
sorted name:sha1 lines, recorded last; `proposal-r2.md` is the only file excluded and is
LF-only.)
d3f4f14dfdc7350df0fc4b6424b95037062de951  TARGET.md  403
6fe8440afef280b29940eaca3f0e4aed8cad502e  appH-spliced-r1.tex  1018273
1e40050ce02b027607a2091635fb554b9b07656c  appH-spliced-r2.tex  1020109
a82ef6ed554251d7b59ea3e868c1cb57df513511  audit160_r2.py  1669
893eccbaf5b6b6d4104224643a779e01e1283ed6  cert_r1.out  695
a0b234d12bff0f0969c9e45996a7e86fe6a0aaeb  cert_r2.out  717
c8cc0a485bf8b66f008d9b1b3c81a7acebbafa36  insert-r1.tex  3499
d458334b2509969329a4afb36346e77609079d98  insert-r2.tex  5335
856c40909980b4eb64721cc780a744dbe7f3d0d2  make_payload_r1.out  888
b6c0fbceaedbf5cf7241353452405d612451eba5  make_payload_r1.py  1393
76a21196888ca730239ca4ecc2e7e48880d462e5  make_payload_r2.out  840
5d2ce5da8031f06c7c3a446cde96797869ecd715  make_payload_r2.py  1725
6589412d8a0efcfff18e727f263734cd6e42bc38  pass-math-r1.md  11154
b0736f406c58bd5ba83fb166e8f719069409fe23  pass-repro-r1.md  10304
786159b1554c825b64ba64668c89daf4526aa3d6  patch160_r1.py  1287
acf7d36323ed0751a8fbf49a30fd95f4603f5b8e  payload_src_r1.tex  3442
2b5b0f282bf3768835d55f476c59af667c44932d  payload_src_r2.tex  5252
b48f6c669cfd454ef1c6f18299ae20e434337397  pins160_r2.py  738
d80146f6f49ace82c441a4eed14c48a4e3776ff8  proposal-r1.md  29348
4e465bc6862d54022b68fda4fa63e1d5ac247d9c  review-r1.md  16644
2fc94b0cf43c847e7b6dc61e7b74ec310207124c  verify_160_r1.out  475
3e0cb5be1e8388d43008ffa2ceed7b50a753cae4  verify_160_r1.py  10601
9ab84804db370def8fda6be012b5d3dc2639812d  verify_160_r2.out  722
80b8c83c05d00d8cfcfd8bbf7d9f2c841d6d0429  verify_160_r2.py  17278
FOLDER-DIGEST 09b2a9fa6a91d066b60433ddd1254b166076cf7d files=24
