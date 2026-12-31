# Proposal 329-g-dim1-boundary-to-bulk-conversion, round 2

## Round-2 revision map (text only; no new results)

Round 1 returned `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none |
PROGRESS: first | OPEN: 0/0` (review-r1.md, 23603 B, sha256
`02012bd29c2794114fef017819648905eb760a4035e3d764c85903bb6c9afb7f`). The five required
corrections are applied below from the gatekeeper's corrected snippets. No result,
derivation, status, priority or completion label changes; no manuscript text is touched;
`ass:bdy-EE` wording is untouched. The verification pack is **unchanged** and re-run:
42/42 battery checks, 7/7 self-test perturbations fire (see "Verification scripts").

- **M1** applied at "Result" item 2: the corpus-absence claim now says the
  Hamiltonian-constraint / Gauss--Codazzi **relation** is absent while the *term*
  "Gauss--Codazzi" occurs once, at appH L9476, in an unrelated brane paragraph that
  explicitly does not impose those relations. Re-verified verbatim in this round.
- **M2** applied at the "Result" opening: "together with one external 3+1 GR identity
  (C2)" replaces "only", removing the contradiction with item 2.
- **M3** applied at "Decisions Taken" item 1: the uncited appeal to the
  Hamiltonian-constraint literature is **deleted** (no citation is imported; the
  load-bearing reason is self-contained and verified).
- **M4** applied at "What this is and is not" (input list now names `eq:EFE-Leff` of
  `thm:Leff`; the data are qualified as the tube's intrinsic and extrinsic geometry,
  the boundary stress trace and the normal-projected bulk stress), at the C4 section
  ("C1-C3 supply a candidate conversion of that type"), and at the C4 section's closing
  sentence ("in boundary data" removed).
- **M5** applied at R1 ("four corpus grounds that all name the displayed equation") and,
  for internal consistency, at "Decisions Taken" item 2, which carried the same
  "four independent corpus grounds" phrasing.
- **I1** applied at "Result" item 2 (four parameter choices of the single
  Schwarzschild--de Sitter family, at symbolic tube radius), the C2 section, "Claim
  classification", "Verification scripts" and the gatekeeper instructions.
- **I2** recorded at "Verification scripts": what the self-test does and does not control.
- **I3** recorded at R2 and "Proposed changes": the comparison is between `eq:Leff`
  densities and C3 variational traces; C1-C3 do not by themselves determine the
  reconciliation.
- **I4** needs no text change: the stale-pointer deferral in "Target and status" is
  already correct and the gatekeeper concurs.
- **I5** recorded at the C2 section and "Claim classification": the `T_nn` term of C2 is
  hand-derived; the script verifies `T_mu nu = 0` only.

## Result

Re-derived from the corpus definitions of `chapters/ch12-hbev.tex` together with one
external 3+1 GR identity (C2); no text or proof structure is imported from the external
document; verified symbolically by `verify_329_r1.py` (42/42 battery checks; 7/7
self-test perturbations fire):

1. **C1 (trace condition).** Taking the trace of `eq:BY` (ch12 L171-179) and imposing
   the displayed `eq:bdy-EE` `h_ij pi^ij = 0` (ch12 L189-192) gives, with the 3D
   boundary trace `h^i{}_i = 3`,
   `K = -4 pi G_eff tau`, where `tau^ij := T_bdy^ij + (2/sqrt|h|) delta S_ent/delta h_ij`
   and `tau := h_ij tau^ij`. This is corpus-internal (uses only `eq:BY` and
   `eq:bdy-EE`). Dimensionally `[K]=1`, `[G tau]=(-2)+3=1`, consistent.

2. **C2 (Hamiltonian constraint / Gauss-Codazzi).** For a timelike tube with a
   **spacelike** outward unit normal (`epsilon = n.mu n_mu = +1`) in the 4D bulk with
   signature `(-,+,+,+)`, and the corpus `K` convention (`eq:K`, L81-86, sign fixed by
   the corpus anchor L195-196 `K = 2/r_B + O(r_B^-3) > 0`), the Gauss-Codazzi identity
   is
   `R^(3) - K^2 + K_ij K^ij = R - 2 R_mu nu n^mu n^nu`,
   and the vacuum Hamiltonian constraint of `eq:EFE-Leff` (`G_mu nu + Lam g_mu nu =
   8 pi G T_mu nu`) reads
   `Lam = (1/2) R^(3) - (1/3) K^2 + (1/2) Sigma_ij Sigma^ij + 8 pi G T_nn`,
   with `Sigma^ij` the **traceless part** of `K^ij`, `Sigma^ij = K^ij - (1/3) K h^ij`.
   This identity is standard 3+1 GR; it is **not** in the corpus: the
   Hamiltonian-constraint / Gauss--Codazzi **relation** occurs nowhere in `chapters/`
   (grep: `Hamiltonian constraint` and `R^{(3)}` return no hits; the term
   "Gauss--Codazzi" occurs once, at appH L9476, in an unrelated brane paragraph that
   explicitly does not impose those relations). The intrinsic boundary scalar itself
   does appear in the corpus as \(R^{(h)}\) in `eq:Sent-exp` L150 -- the same object as
   \(R^{(3)}\) -- but the constraint relation using it is what is absent, so it enters
   as an external established input, calibrated against the corpus conventions and
   verified by the script on four parameter choices of the Schwarzschild--de Sitter
   family (flat, de Sitter, Schwarzschild, general), at symbolic tube radius.

3. **C3 (converted relation).** Substituting C1 into C2:
   `Lambda_eff = (1/2) R^(3) - (16 pi^2/3) G_eff^2 tau^2 + (1/2) Sigma_ij Sigma^ij
   + 8 pi G_eff T_nn`. Every term has mass dimension 2 = `[Lambda_eff]`.

4. **C4 (8piG-divided form; the dim-1 conversion).** The identity `K/6 = -(2pi/3) G tau`
   (mass dimension 1) is the conversion factor; the `tau^2` term of C3 divided by `8 piG`
   rewrites as `(K/6) tau`, promoting the dim-3 boundary data `tau` to the dim-4 bulk
   structure. Verified.

5. **C5 (fixed-volume reading).** The prose reading "at fixed boundary volume element"
   (ch12 L186-188) gives the stationarity of the **traceless** part of `pi^ij`, i.e.
   `Sigma^ij = 8 pi G (tau^ij - (1/3) h^ij tau)`. Its trace is empty (`0=0`), so it does
   **not** fix `K`: it is complementary to, not equivalent with, the displayed trace
   equation. Verified at the trace level.

6. **R3 (two-tube counterexample), independently re-derived.** At `r_B = 1`, the two
   choices `(M=0, Lam=0)` and `(M=5/12, Lam=-1/4)` both give `K=2`, `R^(3)=2`,
   `tau = -1/(2 pi G)`, but `Sigma^2 = 2/3` vs `1/6`, hence `Lambda_eff = 0` vs `-1/4`
   (matching their bulk cosmological constants). So the trace stress `tau` (equivalently
   the trace condition `K = -4 pi G tau`) alone does **not** determine `Lambda_eff`; the
   traceless extrinsic curvature `Sigma`, `R^(3)` and `T_nn` also enter C3.

**What this is and is not.** C1-C5 are a **conditional continuum-GR relation**. They
**assume** the displayed `eq:bdy-EE` (whose derivation is Missing-step item (iii), still
open), the bulk field equation `eq:EFE-Leff` of `thm:Leff` (itself conditional), and one
external 3+1 GR identity (C2); they express `Lambda_eff` in the tube's intrinsic and
extrinsic geometry (`R^(3)`, `Sigma`), the boundary stress trace `tau` and the
normal-projected bulk stress `T_nn`. They do **not** derive anything from the matrix
theory, and they do **not** compute `S_ent^(IR)` or `T_bdy^(IR)` from the matrix theory.
The frontier `G.dim1` closure note ("alone closes nothing", frontier.yaml L11263) is
confirmed. **Problem G-derived stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No
label change.**

**Hazards resolved / newly found.**
- **Sigma-convention correction (newly found).** The external lead transcribed
  `Sigma^ij = K^ij - K h^ij` but wrote its own C2 with the `-(1/3)K^2` coefficient. That
  coefficient requires `Sigma^ij` to be the **traceless part** `K^ij - (1/3) K h^ij`;
  the `K^ij - K h^ij` convention instead yields a `-K^2` coefficient. Both decompositions
  are verified below (checks C2a/C2b) as equivalent restatements. This proposal uses the
  traceless-part convention. The lead's convention note is internally inconsistent with
  its own C2.
- **R1 (recorded, not edited).** `ass:bdy-EE` carries a genuine internal tension: the
  prose "at fixed boundary volume element" suggests traceless variations (C5), while the
  displayed equation `h_ij pi^ij = 0` is the trace condition (C1). The corpus's operative
  reading is the displayed equation. Recorded for the author; `ass:bdy-EE` wording is NOT
  touched (rule 5 of the external lead; assumption wording is core territory).
- **R2 (sum-vs-difference; newly characterised).** The rigorous conversion (C3) has the
  boundary data entering only through the **sum** `tau = tau_{T_bdy} + tau_{S_ent}`
  (forced by `eq:BY`/`eq:SHBEV`, which subtract both densities), entering quadratically;
  `eq:Leff` instead writes the **difference** `<S_ent^(IR)> - T_bdy^(IR)`. This is a real
  structural mismatch, but it is **confined to the schematic status of `eq:Leff`** (the
  dimensional remark L265 declares "`eq:Leff` is schematic pending this input"). It is
  **not** a PRIOR-CLAIM-ERROR (no false established claim), and it is **not** confirmable
  as a flipped convention, because `T_bdy^(IR)`/`S_ent^(IR)` are nowhere defined
  (grep: `T_bdy^{(IR)}` occurs only inside `eq:Leff` itself, ch12 L220). See "Research
  and reasoning" R2 for the full argument.

## Target and status

- **Problem:** G-derived (ch17 item 7), Missing-step item (iv), frontier id `G.dim1`.
- **ch17 item 7 (L743-746), verbatim:** "Problem~G-derived: the infrared boundary entropy
  density and stationarity relation are derived from the matrix theory, and the
  `\(\Lambda_{\mathrm{eff}}\)` scaling or value follows from them. G-model and G-external
  do not meet this item."
- **appH Problem G ledger label (L9987-9991), verbatim:** "Status: OPEN. Priority:
  CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
- **appH Missing-step item (iv) (L10097-10100), verbatim:** "the mass-dimension-one
  boundary-to-bulk conversion recorded in the dimensional status remark of
  Chapter~\ref{ch:hbev}, without which \eqref{eq:Leff} stays schematic."
- **appH relative-entropy paragraph (L10107), verbatim (close):** "This paragraph feeds
  the missing steps (i)-(ii) of the Problem~G record at input tier only, does not feed
  steps (iii)-(iv), and closes nothing."
- **frontier `G.dim1` (L11252-11266):** `state: untried`, `rank: 17`,
  `closure_relevance: closing-step`, `closure_rank: 6`, `dispatchable_now: yes`,
  `closure_note: "...alone closes nothing."` (the note's pointer "appH L8393-8395" is
  stale; the current location of item (iv) is L10097-10100 — queued for the pathfinder
  correction pass, not this package).
- **ledger 061 (L505-514):** item (iv) named at L507; ranked avenue (2) at L511:
  "dim-1 tube-functional (Missing-step iv) making eq:Leff non-schematic (cheap, high
  feasibility)" — the origin of `G.dim1`.
- **Dependency:** item (iv) is downstream of items (i)-(iii). Item (iii) (derivation of
  `ass:bdy-EE`) is itself open; this proposal **assumes** the displayed `eq:bdy-EE` as a
  corpus input and does not touch items (i)-(iii).
- **Classification of this package:** conditional continuum-GR result + recorded
  tensions. **PROGRAMME-CONDITIONAL at best; it closes no missing step and changes no
  status.**

## Source reading

**Digest + targeted reads.** `scratch/digest.md` reports `DIGEST CURRENT`,
`dirty-chapters: no` (the working tree is dirty only in `reports/` and `proposals/`,
from prior accepted integrations awaiting the author commit; no `chapters/` file is
modified). I read IN FULL:
- `chapters/ch12-hbev.tex` (whole file, 402 lines): `eq:induced` L76-79, `eq:K` L81-86,
  `eq:GHY-again` L89-94, `eq:SHBEV` L112-121, `ass:Sent-density`/`eq:Sent-exp` L138-156,
  the `alpha_0 Lambda_UV^3` cancellation L158-162, `eq:BY` L171-179, `ass:bdy-EE`/
  `eq:bdy-EE` L184-193, the tube-radius paragraph L195-200, `thm:Leff`/`eq:EFE-Leff`/
  `eq:Leff` L202-227, the proof sketch L229-243, the dimensional remark L245-267, "What
  the theorem does not claim" L268-279, `sec:ch12-working` L328-344, Exercises item 4
  L364-367.
- `chapters/appH-microscopic-proofs.tex` L9975-10114 (Problem G section: ledger label
  L9987-9991, working value L9993-9996, Status L9998-10003, bounded obstruction
  L10005-10050, free benchmark L10052-10087, Missing step L10089-10100, relative-entropy
  paragraph L10102-10107) and L10195-10209 (the `(IR)` reference at L10201 and the
  Problem H boundary).
- `chapters/ch17-agenda.tex` L485-528 (Problem G paragraph L491-497, G completion levels
  L499-512, item 7 L743-746) and L700-775 (`sec:ch17-done`, DERIVED definition L710-718).
- `chapters/ch16-falsifiers.tex` L220-234 (the `S_ent^(IR)` reference L226-229).
- `reports/ledger.md` L495-524 (060, 061, 062 records; 061 at L505-514).
- `reports/graph/frontier.yaml` L11240-11279 (`G.dim1` L11252-11266, neighbours).
- Grep across `chapters/` for `T_bdy^{(IR)}`, `S_ent^{(IR)}`, "Hamiltonian constraint",
  "Gauss-Codazzi", `R^{(3)}`, "boundary-to-bulk" (results quoted in "Research and
  reasoning"). Grep in `proposals/265-b-nonconstant-theta/` and current `appH` for the
  "Gauss-law edge sector" (a gauge constraint, appH L6912/L6940/L7083 — **not** the 3+1
  Hamiltonian constraint).

No file was unreadable. I do **not** claim a full scan of every `chapters/**/*.tex`
file; this is "digest + targeted reads". The derivation changes no definition,
assumption, scope statement or status passage, so protocol 3(c) (full scan) is not
triggered.

**Round 2 (this revision).** Digest still reports `DIGEST CURRENT` (`tree-hash
5addd5b94847177f`, `chapters-hash 210ba8b7c73df296`, `dirty-chapters: no`), and
`git status --porcelain -- chapters/ bib/ namcg-book7.tex` is empty, so HEAD equals the
tree for every manuscript file. I re-verified, in full, the specific passages the five
corrections turn on: appH L9476 (the single "Gauss--Codazzi" occurrence in `chapters/`;
the sentence ends "does not impose the Gauss--Codazzi relations"); greps for "Hamiltonian
constraint" and `R^{(3)}` across `chapters/` (no hits); ch12 L146-151 (`eq:Sent-exp`, with
`R^{(h)}` at L150), L198-199 ("reduces to a single condition"), L202-223 (`thm:Leff`,
`eq:EFE-Leff` at L209, `eq:Leff` at L215-221 with the `<S_ent^(IR)> - T_bdy^(IR)`
difference), L232-236 (proof-sketch matching step), L245-265 (dimensional remark),
L364-367 (Exercises item 4); and appH L10096-10100 (Missing-step items (iii) and (iv)).
No full scan performed or claimed; protocol 3(c) is not triggered (this is a text-only
revision of the proposal document, with no payload).

## Research and reasoning

### Conventions fixed by the corpus

- Metric signature `(-,+,+,+)`; 4D bulk, 3D timelike boundary (tube). The corpus uses a
  "timelike conformal boundary, or a large-radius timelike tube" (ch12 L97-99), so the
  tube has a **spacelike** outward unit normal `n^mu`, `n.mu n_mu = +1` (`epsilon = +1`).
- `K_ij = nabla_(mu n_nu) e^mu_i e^nu_j`, `K = h^ij K_ij` (`eq:K`, L81-86), with **no**
  epsilon factor and **no** sign flip. The sign is fixed by the corpus anchor L195-196:
  `K = 2/r_B + O(r_B^-3)` in asymptotically flat space, i.e. `K > 0` for the outward
  normal on a large tube. The script reproduces `K = 2` at `r_B = 1` in flat space
  (check `R3-A-K=2`), confirming the convention.
- `G = G_eff`. The field equation is `eq:EFE-Leff`: `G_mu nu + Lambda_eff g_mu nu =
  8 pi G_eff T_mu nu^total` (ch12 L208-212), the standard `+Lambda` convention.
- The boundary is 3-dimensional, so `h^i{}_i = 3` (used in C1 and C5).

### C2 — Hamiltonian constraint (external GR, calibrated and verified)

The corpus contains the field equation (`eq:EFE-Leff`) but not its normal-normal
projection. Contracting `eq:EFE-Leff` with `n^mu n^nu` and using the Gauss-Codazzi
identity for a hypersurface with spacelike unit normal gives, step by step:

- `2 G_mu nu n^mu n^nu = 2 R_mu nu n^mu n^nu - R (n.n) = 2 R_mu nu n^mu n^nu - R`
  (since `n.n = +1`).
- Gauss-Codazzi (verified below): `2 R_mu nu n^mu n^nu = R - R^(3) + K^2 - K_ij K^ij`.
- Hence `2 G_mu nu n^mu n^nu = -R^(3) + K^2 - K_ij K^ij`, i.e.
  `R^(3) - K^2 + K_ij K^ij = -2 G_mu nu n^mu n^nu = 2 Lambda - 16 pi G T_nn`
  (using `G_mu nu n^mu n^nu = 8 pi G T_nn - Lambda`).
- Therefore `Lambda = (1/2) R^(3) - (1/2) K^2 + (1/2) K_ij K^ij + 8 pi G T_nn`.
- Decomposing `K_ij = Sigma_ij + (1/3) K h_ij` with `Sigma` traceless gives
  `K_ij K^ij = Sigma^2 + K^2/3`, so
  `Lambda = (1/2) R^(3) - (1/3) K^2 + (1/2) Sigma_ij Sigma^ij + 8 pi G T_nn`. **(C2)**

The script verifies the Gauss-Codazzi identity `R^(3) - K^2 + K_ij K^ij = R - 2 R_mu nu
n^mu n^nu` and the vacuum constraint `Lambda = R^(3)/2 - K^2/2 + K_ij K^ij/2` exactly for
four parameter choices of the single Schwarzschild--de Sitter family (flat, de Sitter,
Schwarzschild, general SdS), all at symbolic tube radius `r_B` (checks
`C2-GaussCodazzi`, `C2-Hamiltonian-vacuum`, four cases each). That calibrates the
implementation and the `K` sign convention; it does not establish generality beyond this
one family, and C2 is a general identity. The `T_nn` term of C2 is **hand-derived**: the
script verifies the vacuum case `T_mu nu = 0` only. It also verifies both Sigma
decompositions:
- **C2b (traceless part, used here):** `Sigma^2 = K_ij K^ij - K^2/3` gives
  `Lambda = R^(3)/2 - K^2/3 + Sigma^2/2`. PASS.
- **C2a (lead's transcription `K^ij - K h^ij`):** `Sigma_1^2 = K_ij K^ij + K^2` gives
  `Lambda = R^(3)/2 - K^2 + Sigma_1^2/2` (the `-K^2` form). PASS.

Both are the same constraint; the `-(1/3)K^2` coefficient of the lead's C2 corresponds to
the **traceless-part** convention (C2b), not the lead's transcribed `K^ij - K h^ij`.
**This is the Sigma-convention correction noted in "Result".**

### C1 — trace condition (corpus-internal)

`eq:BY` (L171-179): `pi^ij = (1/8 pi G)(K^ij - K h^ij) - T_bdy^ij -
(2/sqrt|h|) delta S_ent/delta h_ij`. Define the combined boundary stress
`tau^ij := T_bdy^ij + (2/sqrt|h|) delta S_ent/delta h_ij`, so
`pi^ij = (1/8 pi G)(K^ij - K h^ij) - tau^ij`. Trace with `h_ij` (3D boundary,
`h^i{}_i = 3`, `h_ij K^ij = K`):
`h_ij pi^ij = (1/8 pi G)(K - 3K) - tau = -K/(4 pi G) - tau`.
Imposing the displayed `eq:bdy-EE` `h_ij pi^ij = 0` gives **`K = -4 pi G tau`**. **(C1)**
Verified (`C1-trace-adjusted-trace=-2K`, `C1-K=-4piGtau`). Note this uses the displayed
equation (reading A), which is the corpus's operative reading (see R1).

### C3 — converted relation

Substitute `K = -4 pi G tau` (so `K^2 = 16 pi^2 G^2 tau^2`) into C2:
`Lambda_eff = (1/2) R^(3) - (16 pi^2/3) G^2 tau^2 + (1/2) Sigma_ij Sigma^ij + 8 pi G
T_nn`. **(C3)** Verified (`C3-substitute-C1-into-C2`). All terms dimension 2.

### C4 — 8piG-divided form and the dim-1 conversion

Divide C3 by `8 pi G`:
`Lambda_eff/(8 pi G) = R^(3)/(16 pi G) - (2 pi/3) G tau^2 + Sigma^2/(16 pi G) + T_nn`.
From C1, `K = -4 pi G tau` gives `K/6 = -(2 pi/3) G tau` (both dimension 1). Hence the
`tau^2` term rewrites as `(K/6) tau`: `-(2 pi/3) G tau^2 = (K/6) tau` on the trace
condition. The dim-1 factor `K/6` (equivalently `-(2pi/3) G tau`) is the conversion that
promotes the dim-3 boundary data `tau` to the dim-4 bulk structure. Verified
(`C4-conversion-K/6`, `C4-tau2-as-(K/6)tau`).

Relation to the dimensional remark (L245-267): the remark asks for "a boundary-to-bulk
conversion of mass dimension one, with its normalization specified by the boundary
geometry and variational prescription." C1-C3 supply a candidate conversion of that
type: the trace
condition (C1, from the variational prescription `eq:BY` + `eq:bdy-EE`) converts the dim-3
boundary stress `tau` to the dim-1 `K`, and the Hamiltonian constraint (C2, from the
boundary geometry) assembles `Lambda_eff`. Whether this fully satisfies the remark's
normalization requirement — and whether it is the conversion the proof sketch's
"matching" step (L255-261) envisions — is for the gatekeeper. What is established: C3 is
a dimensionally complete relation for `Lambda_eff`.

### C5 — fixed-volume-element reading

If stationarity is imposed at **fixed boundary volume element** (`delta sqrt|h| = 0`,
i.e. traceless variations `h^ij delta h_ij = 0`), the Euler-Lagrange condition is that the
**traceless part** of `pi^ij` vanishes: `pi^ij - (1/3) h^ij pi = 0`. Using `eq:BY`, the
traceless part is `(1/8 pi G) Sigma^ij - (tau^ij - (1/3) h^ij tau)`, so the condition is
`Sigma^ij = 8 pi G (tau^ij - (1/3) h^ij tau)` — the traceless part of the combined stress.
**(C5)** Its trace is `0 = 0` (empty), so C5 does **not** fix `K`; it is complementary to
(six equations together with C1 give `pi^ij = 0`), not equivalent with, the displayed
trace equation. Verified at the trace level (`C5-traceless-part-trace-zero`,
`C5-K-unfixed`). The derivation in this proposal follows reading A (the displayed
equation), per the corpus's operative usage (R1).

### R1 — two readings of `ass:bdy-EE` (recorded; NOT edited)

`ass:bdy-EE` (L184-193) says: "The physical vacuum is a stationary point of
`S_HBEV` **at fixed boundary volume element**, in the sense that the trace-adjusted
boundary stress vanishes, `h_ij pi^ij = 0`." Two readings:
- **Reading A (displayed equation):** `h_ij pi^ij = 0`, the trace condition. One scalar
  equation. Gives C1.
- **Reading B ("fixed boundary volume element"):** traceless variations, giving the
  traceless part of `pi^ij` to vanish. Five equations. Gives C5.

These are complementary, not equivalent. The corpus's **operative reading is A**, on
four corpus grounds that all name the displayed equation:
1. L198-199: "equation `eq:bdy-EE` reduces to **a single condition** on the integration
   constant" — "a single condition" matches the one-equation reading A, not the
   five-equation reading B.
2. Exercise 4 (L364-367): "Reduce `eq:bdy-EE` on a spherically symmetric tube ... and
   show that it constrains `Lambda_eff` rather than `M`" — names the displayed equation.
3. appH Missing-step item (iii) (L10096-10097): "a derivation of the stationarity
   condition~`eq:bdy-EE`" — names the displayed equation.
4. The `thm:Leff` proof sketch (L234-235): "matched to `h_ij pi^ij` ... Imposing
   `eq:bdy-EE` fixes the constant" — uses the trace.

The tension is that the prose "trace-adjusted boundary stress" is ambiguous (it could read
as "the trace of the boundary stress" = A, or "the boundary stress with its trace part
removed" = B), and "fixed boundary volume element" suggests B. This is a genuine internal
tension in the assumption wording. Per rule 5 of the external lead and the task
instruction, `ass:bdy-EE` wording is **not** edited; the tension and the operative reading
are recorded and surfaced to the author (see "Author decision needed").

### R2 — sum-vs-difference sign hazard (resolved as: real tension, confined to the schematic status of `eq:Leff`)

**The two structures.**
- `eq:SHBEV` (L112-121): integrand `K/(8 pi G) - T_bdy - S_ent`. Both boundary densities
  enter with the **same** (minus) sign.
- `eq:BY` (L171-179): `pi^ij = (1/8 pi G)(K^ij - K h^ij) - T_bdy^ij -
  (2/sqrt|h|) delta S_ent/delta h_ij`. Both enter with the same sign, summed into `tau^ij`.
- `eq:Leff` (L214-221): `Lambda_eff/(8 pi G) = <S_ent^(IR)>_dM - T_bdy^(IR)`. A
  **difference**.

**Why the rigorous conversion has the sum structure.** The trace condition (C1) fixes `K`
in terms of `tau = tau_{T_bdy} + tau_{S_ent}` (the **sum** of the two trace variations).
The converted relation (C3) then depends on `tau^2 = (tau_{T_bdy} + tau_{S_ent})^2` — a
sum, with a cross term. There is no algebraic route from `eq:BY` to a **difference**
`<S_ent> - T_bdy` of the densities: the variational principle sums the two stresses, and
C3 inherits that sum structure.

**Why the `(IR)` projection cannot flip the sign.** The `alpha_0 Lambda_UV^3` cancellation
(L158-162, L205-206, L236-239) subtracts the `alpha_0 Lambda^3` piece from `S_ent` and the
corresponding piece from `T_bdy` (so that `S_HBEV` vanishes on the reference condensate,
L130-132). This is a **linear** operation on the two densities; it preserves the relative
sign structure of the action (sum). It cannot turn the action's sum into `eq:Leff`'s
difference.

**Why this is not a PRIOR-CLAIM-ERROR.** `T_bdy^(IR)` and `S_ent^(IR)` are **never
defined** in the corpus. Grep confirms: `T_bdy^{(IR)}` occurs only at ch12 L220 (inside
`eq:Leff` itself); `S_ent^{(IR)}` occurs at ch12 L218/L273, ch16 L227/L358, ch17
L493/L683, appH L10201 — all references, no definition beyond "the infrared part of the
boundary entropy density after the `Lambda_UV^3` subtraction" (L222-223). Moreover the
dimensional remark (L265) explicitly declares "`eq:Leff` is schematic pending this input"
and dimensionally incomplete (L252-253). So the corpus does **not** assert `eq:Leff` as a
complete, established equation; its RHS is a schematic placeholder. A mismatch between a
schematic placeholder and a rigorous derivation is not a false established claim.

**Resolution.** The sum-vs-difference mismatch is a **real structural tension**, but it is
**confined to the schematic status of `eq:Leff`**. It is **neither** a confirmable flipped
convention (the convention of `T_bdy^(IR)` is undefined) **nor** a PRIOR-CLAIM-ERROR (no
false established claim). It is a genuine obstacle that must be resolved when `eq:Leff` is
made rigorous: the RHS must be reconciled with the sum structure forced by `eq:BY` —
either by defining `T_bdy^(IR)` with a sign flipped relative to `eq:BY` (and stating so),
or by rewriting `eq:Leff`. The proof sketch's intended route (L229-243: Stokes, matching
the on-shell bulk variation to a boundary integral) is heuristic and is not reconstructable
as a strict derivation from the corpus, so I cannot exclude that a different intended route
produces the difference; but the rigorous route derived here (C1-C3) produces the sum.
This is surfaced to the gatekeeper and author; it is **not** silently patched, and no
manuscript text is changed.

**Scope note on the comparison.** The comparison is between `eq:Leff`'s RHS, which
contains the *densities* `S_ent^(IR)` and `T_bdy^(IR)`, and C3's `tau`, which contains
their *variational traces* (`T_bdy^ij` and `(2/sqrt|h|) delta S_ent/delta h_ij`). The
sum-vs-difference tension is real at the level of the corpus's own declarations, but C1-C3
do not by themselves determine the reconciliation: whether `T_bdy^(IR)`/`S_ent^(IR)` denote
the densities or their traces is nowhere defined in the corpus, and settling that is what
a future R2-resolution package must do. No payload should overstate the comparison.

### R3 — two-tube counterexample (independently re-derived)

At `r_B = 1`, bulk `f = 1 - 2M/r - Lambda r^2/3` (the exact Schwarzschild-de Sitter form, the `r_0 -> 0` limit of the corpus regular-core working model `eq:fr-with-L` L332-337; the Hamiltonian-constraint structure is independent of this choice):
- **Case A** `M=0, Lambda=0` (flat): `f=1`, `K=2`, `R^(3)=2`, `Sigma^2 = 2/3`,
  `Lambda_eff = 0`.
- **Case B** `M=5/12, Lambda=-1/4`: `f(1) = 1 - 5/6 + 1/12 = 1/4`, `K=2`, `R^(3)=2`,
  `Sigma^2 = 1/6`, `Lambda_eff = -1/4`.

Both satisfy the trace condition with the same `tau = -K/(4 pi G) = -1/(2 pi G)`, yet
`Lambda_eff` differs (`0` vs `-1/4`). The distinguishing datum is `Sigma^2` (`2/3` vs
`1/6`), the traceless extrinsic curvature — a genuinely bulk/geometry datum on the tube,
independent of the trace stress. **Conclusion:** the trace stress `tau` alone does not
determine `Lambda_eff`; C3 requires `Sigma`, `R^(3)` and `T_nn` in addition. Verified
exactly (`R3-A-K=2`, `R3-B-K=2`, `R3-A-R3=2`, `R3-B-R3=2`, `R3-tau=-1/(2piG)`,
`R3-tauA=tauB`, `R3-A-Sigma2=2/3`, `R3-B-Sigma2=1/6`, `R3-A-Lam_eff=0`,
`R3-B-Lam_eff=-1/4`, `R3-Sigma2-distinguishes`).

**Refinement of the external lead's framing.** The lead's R3 says "the full boundary
stress data (`tau^ij`, not just `tau`) enters C3." Strictly, C3 uses only the **trace**
`tau` of the combined stress (not the full tensor `tau^ij`) together with the traceless
extrinsic curvature `Sigma`. The full `tau^ij` would enter only under reading B (C5). The
counterexample varies `Sigma` (geometry), not `tau^ij`. The broader point (trace stress
alone is not enough) is correct; the precise datum that distinguishes the two tubes is
`Sigma`.

### R4 — dimension bookkeeping (verified)

From the dimensional remark (L248-251): `[Lambda_eff]=2`, `[G_eff]=-2`; the `eq:Sent-exp`
terms and `T_bdy` each have mass dimension 3. Hence `[tau]=3` (sum of dim-3 trace
variations). With `[K]=1` (extrinsic curvature):
- C1 consistency: `[G tau] = (-2)+3 = 1 = [K]`. PASS.
- C3 terms all dimension 2: `[G^2 tau^2] = -4+6 = 2`; `[Sigma Sigma] = [K]^2 = 2`;
  `[G T_nn] = (-2)+4 = 2` (bulk stress `[T_mu nu]=4`); `[R^(3)] = 2`; `[Lambda_eff]=2`.
  PASS.
Verified (`R4-[Gtau]=[K]=1`, `R4-[G^2tau^2]=2`, `R4-[SigmaSigma]=2`, `R4-[GTnn]=2`).

### Comparison with the original target

The original target (Missing-step item (iv)) is "the mass-dimension-one boundary-to-bulk
conversion ... without which `eq:Leff` stays schematic." C1-C3 supply a candidate
dimensionally complete conversion (C3) and identify the dim-1 factor (C4). **However**,
this does not close item (iv) in the sense of the matrix-derived programme, because:
1. It **assumes** `ass:bdy-EE` (item (iii), open).
2. It does **not** compute `S_ent^(IR)`/`T_bdy^(IR)` from the matrix theory (items
   (i)-(ii), open).
3. ch17 item 7 (L743-746) and the G completion levels (L499-512) require the entropy
   density and stationarity **derived from the matrix theory**, with `Lambda_eff` following
   from them. A classical GR identity derived from the HBEV boundary condition does not
   meet item 7 (the corpus passages say so explicitly: L505-507 "G is DERIVED only when
   the entropy density and stationarity relation are derived from the matrix theory";
   L268-279 "Problem~G also requires deriving the entropy density and boundary
   stationarity from the matrix theory").
4. The frontier `G.dim1` closure note (L11263): "alone closes nothing."

So the result is a **conditional continuum-GR conversion**, a candidate input to item
(iv), not a closure of item (iv) or of Problem G-derived.

## Claim classification

- **C1 (trace condition `K = -4 pi G tau`):** established derivation, corpus-internal
  (from `eq:BY` + displayed `eq:bdy-EE`). Verified.
- **C2 (Hamiltonian constraint / Gauss-Codazzi):** established identity (external 3+1 GR,
  a consequence of `eq:EFE-Leff`); **not** in the corpus (the Hamiltonian-constraint /
  Gauss--Codazzi relation occurs nowhere in `chapters/`; the term "Gauss--Codazzi" occurs
  once, appH L9476, in an unrelated brane paragraph); the 3+1/tube application is new to
  the corpus; calibrated to the corpus `K` convention and verified on four parameter
  choices of the single Schwarzschild--de Sitter family at symbolic `r_B`. The `T_nn` term
  is hand-derived; the script verifies `T_mu nu = 0` only.
- **C3 (converted relation):** conditional result (corpus-internal C1 + external C2).
  Verified algebraically.
- **C4 (8piG-divided form; dim-1 conversion `K/6 = -(2pi/3) G tau`):** established
  identity given C1. Verified.
- **C5 (fixed-volume reading):** established derivation (traceless part of `pi^ij`);
  verified at the trace level. Conditional on reading B, which is **not** the corpus's
  operative reading.
- **R3 (two-tube counterexample):** established computation; verified exactly.
- **R4 (dimension bookkeeping):** established; consistent with the corpus dimensional
  remark.
- **Sigma-convention correction:** established (the `-(1/3)K^2` coefficient requires the
  traceless-part `Sigma`); verified (C2a/C2b).
- **R1 (two readings of `ass:bdy-EE`):** unresolved tension in the corpus wording; the
  operative reading (A) is established from four corpus grounds; the tension is recorded,
  not resolved (author decision).
- **R2 (sum-vs-difference):** unresolved tension confined to the schematic status of
  `eq:Leff`; established that the rigorous route yields the sum structure and that
  `T_bdy^(IR)`/`S_ent^(IR)` are undefined; **not** a PRIOR-CLAIM-ERROR.
- **The conversion satisfies the dimensional remark's normalization requirement:**
  unresolved / for the gatekeeper.
- **Closure of item (iv) or Problem G-derived:** **not claimed**; remains open.

## Proposed changes

**No manuscript changes are proposed this round.** Reasons:
1. The task instruction permits a payload only if the derivation is "fully
   corpus-verified." C1, C3, C4, C5 are corpus-internal (given C2), but **C2 (the
   Hamiltonian constraint / 3+1 decomposition) is external GR and is not present in the
   corpus**. Introducing it would add a new formalism to `ch12`, which is more than a
   "minimal, precise insertion" and warrants gatekeeper assessment first.
2. This is round 1; the derivation and the R1/R2 tensions need a gatekeeper verdict before
   any manuscript text records them.
3. `ass:bdy-EE` wording is off limits (rule 5), so even a clarifying note adjacent to it
   would need author routing.

**Round 2 (this document): no payload, per the gatekeeper's disposition.** review-r1.md
recommends "Revise (text-only, no manuscript integration)" and defers any payload:
Missing-step item (iv) is not discharged, R2 is unreconciled, and a payload quoting the
M1/M4 statements must wait for these corrections. A future payload could annotate the
dimensional remark (ch12 L245-267) or appH Missing-step item (iv) (L10097-10100) with the
explicit conditional relation C3 and the dim-1 factor C4, clearly labelled conditional and
programme-conditional, and record the R2 sum-vs-difference tension; it would change **no**
definition, assumption, scope statement or status passage. It is **not** proposed here. The
derivation-grade follow-up is the separate R2-resolution package (define `T_bdy^(IR)` and
`S_ent^(IR)` precisely and determine whether `eq:Leff`'s difference can be reconciled with
`eq:BY`'s sum).

## Verification scripts

- **`verify_329_r1.py`** (this folder; **byte-unchanged in round 2**). Derives C1, C3, C4
  and C5 from the corpus definitions, verifies the external C2 identity computationally
  from the SdS metric, and verifies R3/R4. Structure:
  - Symbolic 4D tensor machinery (Christoffel, Ricci, Ricci scalar) for the SdS metric
    `f = 1 - 2M/r - Lambda r^2/3`.
  - `tube_geometry(m, lam, rb)`: computes `R^(3)`, `K`, `K_ij K^ij`, `R_mu nu n^mu n^nu`,
    `R`, and the mixed `K^i_j` on the tube `r = r_B`, with the corpus `K` convention and
    the spacelike outward normal (`epsilon = +1`).
  - Battery of 42 checks (C2 Gauss-Codazzi + Hamiltonian + both Sigma conventions over
    four parameter choices of the single Schwarzschild--de Sitter family at symbolic
    `r_B`; C1; C3; C4; C5; R3 counterexample; R4 dimensions).
  - `--selftest`: 7 injected perturbations, each must FIRE (positive controls). What the
    self-test does **not** control: it confirms that the comparison mechanism reports a
    nonzero residual when a value is perturbed (4 perturbations move the target value --
    R3-B `Sigma^2`, R4 `[G tau]`, the C2 `R_nn` sign, the C2 vacuum `Lambda` target -- and
    3 perturb the tested expression -- the C1 sign, the C2b `K^2` coefficient, the C1
    boundary dimension). It does **not** validate the Christoffel/Ricci/extrinsic-curvature
    computation itself; that is controlled by the battery's comparison against analytically
    known values (`Lambda`, `K=2`, `R^(3)=2`, `Sigma^2 = 2/3` vs `1/6`, `Lambda_eff = 0`
    vs `-1/4`) and, independently, by the gatekeeper's own finite-difference tensor
    implementation recorded in review-r1.md ("Checks performed" item 2), which reproduces
    every invariant.
- **Generators for this document (round 2):** `patch_r2_text.py` (the 24 anchored
  corrections, `proposal-r1.md` -> `proposal-r2.md`) and `reflow_r2.py` (line-width pass
  over the six touched paragraphs). Neither touches `proposal-r1.md`, which stays the
  pinned baseline; its sha256 is
  `43389bbd6a281dfe659dd86590241e1fdd85eac77f10d86c3b909723a6661fb5`.
- **Outputs saved:** `output_verify_329_r1.txt` (battery),
  `output_verify_329_r1_selftest.txt` (self-test + battery), and the round-2 re-runs
  `output_verify_329_r2.txt`, `output_verify_329_r2_selftest.txt`. The round-2 outputs are
  **byte-identical** to the round-1 outputs (`diff` empty), confirming the pack is
  unchanged and deterministic. Generator logs: `output_patch_r2.txt`,
  `output_patch_r2_selftest.txt`, `output_reflow_r2.txt`, and the reflow controls in
  `output_reflow_r2_selftest.txt`.

**Reproduction pack** (exact re-run commands and expected invariant outputs):

```
cd proposals/329-g-dim1-boundary-to-bulk-conversion
python -I -B verify_329_r1.py
#   expected: "BATTERY: 42/42 checks passed, 0 failed." and "RESULT: ALL CHECKS PASS"
#             exit code 0
python -I -B verify_329_r1.py --selftest
#   expected: "Self-test: 7/7 perturbations fired (all must fire)."
#             "BATTERY: 42/42 checks passed, 0 failed."
#             "SELFTEST: ALL PERTURBATIONS FIRED" and "RESULT: ALL CHECKS PASS"
#             exit code 0
python -I -B patch_r2_text.py            # regenerates proposal-r2.md from proposal-r1.md
#   expected: 25 "[G1 ok]" lines (24 anchored corrections plus the
#             title/revision-map insertion), "G4 backslash accounting" ok,
#             "G2 reverse-application recovers proposal-r1.md byte-for-byte: ok",
#             "RESULT: PATCH APPLIED, ALL GUARDS PASS"
python -I -B patch_r2_text.py --selftest #   controls only, writes nothing
#   expected: CTRL-ANCHOR, CTRL-ANCHOR-2, CTRL-BACKSLASH all "fired (good)"
python -I -B reflow_r2.py --selftest
#   expected: CTRL-MARKER, CTRL-DUP, CTRL-WIDTH all "fired (good)"
python -I -B reflow_r2.py                # line-width pass over the six touched paragraphs
#   expected: six "[ok]" lines, "G4: all non-target content byte-identical: ok",
#             "G6: lines over 92 chars not inherited from proposal-r1.md: 0",
#             "RESULT: REFLOW APPLIED, ALL GUARDS PASS"
python -I -B reflow_r2.py --check        # idempotence: reports no change needed
```

`proposal-r2.md` is **generated**, not hand-edited: delete it and re-run
`patch_r2_text.py` then `reflow_r2.py` in that order to reproduce it. Both scripts are
deterministic (re-running `patch_r2_text.py` reproduces the same bytes) and both carry
exactly-once anchors with injected positive controls, so a drifted source aborts rather
than silently mis-patching.

The pack itself is **not modified in round 2** (no correction changes a checked
statement); its sha256 is
`5d6bba8d69cc9d625fbb8a5b03861563ec4762f7c35c22b17f6585568101cce0`, identical before and
after the re-run. One docstring imprecision is noted rather than silently patched: the
script's own header says it re-derives "from the corpus definitions of
chapters/ch12-hbev.tex only", which is the M2 phrasing; the corrected statement is that
C2 is verified computationally *from the SdS metric* by the script's own tensor machinery,
while the corpus supplies no such identity. The corpus-input list in that header likewise
names `thm:Leff`/`eq:Leff` but not `eq:EFE-Leff` (M4a). Neither affects any check.

Key invariants the gatekeeper can re-derive by hand:
- Gauss-Codazzi (de Sitter tube, `M=0`): `R^(3) - K^2 + K_ij K^ij = 2 Lambda` and
  `R - 2 R_mu nu n^mu n^nu = 4 Lambda - 2 Lambda = 2 Lambda`. Equal.
- Vacuum Hamiltonian (flat, `r_B=1`): `R^(3)/2 - K^2/2 + K_ij K^ij/2 = 2/2 - 4/2 +
  (K_ij K^ij)/2`. With `K=2`, `K_ij K^ij = 2` (flat tube): `1 - 2 + 1 = 0 = Lambda`. PASS.
- C1: `h_ij(K^ij - K h^ij) = K - 3K = -2K`; `(1/8 pi G)(-2K) - tau = 0 => K = -4 pi G tau`.
- R3 case B: `f(1) = 1 - 2(5/12) - (-1/4)/3 = 1 - 5/6 + 1/12 = 1/4`;
  `K = (2 - 3M/r - Lambda r^2)/(r sqrt(f)) = (2 - 5/4 + 1/4)/(1/2) = 2`;
  `Lambda_eff = R^(3)/2 - K^2/2 + K_ij K^ij/2 = -1/4`.
- Dimensions: `[G tau] = -2+3 = 1 = [K]`; `[G^2 tau^2] = -4+6 = 2`.

Environment: Python 3 with sympy 1.14.0. The script is pure Python + sympy; no external
data, no network.

## Decisions Taken

1. **Sigma convention: use the traceless part `Sigma^ij = K^ij - (1/3) K h^ij`.**
   Reason: the external lead's own C2 carries the `-(1/3)K^2` coefficient, which
   requires the traceless part; the lead's transcribed `K^ij - K h^ij` gives `-K^2`
   instead. Rejected alternative: the `K^ij - K h^ij` convention (would give a `-K^2`
   coefficient, inconsistent with the lead's C2). Both are verified (C2a/C2b) as
   equivalent restatements, so the choice affects only the coefficient bookkeeping, not
   the constraint.
2. **Follow reading A (the displayed trace equation) for `ass:bdy-EE`.** Reason: four
   corpus grounds that all name the displayed equation (L198-199 "a single condition";
   exercise 4; appH item (iii); the proof sketch) all use the displayed equation.
   Rejected alternative: reading B (C5), which is complementary but not the operative
   reading; C5 is still derived and recorded for completeness.
3. **No manuscript payload this round.** Reason: C2 is external GR / new formalism for the
   corpus; round 1 needs a gatekeeper verdict first; `ass:bdy-EE` is off limits. Rejected
   alternative: proposing an optional payload annotating the dimensional remark or appH
   item (iv). Deferred to a possible round 2.
4. **Do not edit `ass:bdy-EE` or any manuscript text.** Reason: rule 5 of the external
   lead and the task instruction; assumption wording is core territory (author decision /
   M5 envelope). The R1 tension is surfaced, not patched.
5. **Record R2 as a tension confined to `eq:Leff`'s schematic status, not a
   PRIOR-CLAIM-ERROR.** Reason: `eq:Leff` is declared schematic (L265); `T_bdy^(IR)`/
   `S_ent^(IR)` are undefined, so a flipped convention cannot be confirmed; the rigorous
   route (C1-C3) yields the sum structure. Rejected alternatives: (a) declaring `eq:Leff`
   "wrong" (overclaim — it is schematic); (b) ignoring the mismatch (not honest). Surfaced
   to gatekeeper/author.
6. **Do not claim closure of item (iv) or Problem G-derived.** Reason: the result assumes
   `ass:bdy-EE`, does not compute the matrix-theory entropy density, and ch17 item 7 /
   the G completion levels / the frontier closure note all require a matrix-theory
   derivation. G-derived stays OPEN.

**Round-2 decisions (all routine; none changes a status, priority or completion label).**

7. **M3: delete the uncited literature appeal rather than supply a reference.** Reason:
   the load-bearing reason -- the `-(1/3)K^2` coefficient requires the traceless part -- is
   self-contained and verified (checks C2a/C2b), and this proposal imports no literature
   citations at all. Rejected alternative: citing a standard 3+1 GR reference, which would
   require running `scripts/citecheck.py` on a new BibTeX record and would add a citation
   the proposal does not otherwise need.
8. **M2: retain the external-document handling parenthetical.** The gatekeeper's snippet
   abbreviates the opening with an ellipsis and does not reproduce "(no text or proof
   structure imported from the external document)". That parenthetical records rule 1 of
   `external-lead.md` and is not contradicted by M2 (whose target is the word "only"), so
   it is kept, rephrased as a separate clause. Rejected alternative: dropping it, which
   would lose the untrusted-data handling record.
9. **Snippet formatting.** The gatekeeper's snippets are written in manuscript LaTeX
   (`Theorem~\ref{thm:Leff}`, `\(\Lambda_{\mathrm{eff}}\)`, `\(R^{(3)}\)`). This
   proposal is a markdown document whose own convention is backticked label names and
   plain-text math, so the snippets are applied in that convention with every substantive
   element preserved (`eq:EFE-Leff` of `thm:Leff` named as an input; the data qualified as
   intrinsic/extrinsic geometry, boundary stress trace and normal-projected bulk stress;
   "candidate conversion of that type"). The corpus term is written "Gauss--Codazzi" only
   where it names the single corpus occurrence (whose corpus spelling is
   `Gauss--Codazzi`); the proposal's existing hyphenated "Gauss-Codazzi" elsewhere is left
   unchanged to keep the diff minimal. No semantic content differs.
10. **M5 extended to "Decisions Taken" item 2.** The gatekeeper's M5 snippet targets R1.
    The same "four independent corpus grounds" phrasing also appears in Decisions Taken
    item 2; leaving it would preserve inside this document the exact imprecision M5
    corrects, so both now read "four corpus grounds that all name the displayed equation".
    "Claim classification" and "Author decision needed" already said "four corpus
    grounds" and are unchanged.
11. **No payload this round, and no edit to `verify_329_r1.py`.** Reason: the gatekeeper
    disposition is "Revise (text-only, no manuscript integration)", and no correction
    changes a checked statement, so the pinned pack is re-run as-is rather than edited
    (editing a gatekeeper-reproduced artifact would break its re-run record without adding
    mathematical content). The two docstring imprecisions it carries are recorded in
    "Verification scripts" instead.
12. **Informational items I1, I2, I3, I5 incorporated; I4 needs no change.** I2 is
    recorded more precisely than the review's wording: the 7 perturbations split 4 target
    values / 3 tested expressions, and neither side validates the geometric computation
    (verified by reading `selftest()` in the pack).

## Milestone assessment

**Routine.** No MILESTONE.md trigger applies. This package supplies a conditional
continuum-GR conversion and records two tensions; it derives no critical-path step from
the matrix theory, closes no missing step, and changes no status. Round 2 is a text-only
revision of the proposal document; review-r1.md records `MILESTONE: none`, and no
trigger fires for the corrections themselves. The frontier `G.dim1` closure note ("alone
closes nothing") is confirmed. (The gatekeeper re-reads MILESTONE.md and decides.)

## Status-label recommendation

**None; no label change.** Derived critical-path list from the current sources (ch17
`sec:ch17-done` L720-752 and the appH problem-ledger appendix): A, B, C, D1, E, F,
G-derived, N are required at the full-GR / matrix-derived scope; H, I, J are optional
within their stated scopes. **Problem G-derived remains OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL** (appH L9987-9991, re-quoted verbatim above). This package changes no status,
priority or completion classification. The only label-adjacent observation is the stale
frontier pointer in `G.dim1`'s closure note ("appH L8393-8395" should be L10097-10100),
which is a bookkeeping item queued for the pathfinder correction pass, not a status change.

## Author decision needed

1. **`ass:bdy-EE` wording (R1).** The assumption carries a genuine internal tension: the
   prose "at fixed boundary volume element" (suggesting traceless variations, reading B)
   vs the displayed equation `h_ij pi^ij = 0` (the trace condition, reading A). The
   operative reading is A (four corpus grounds). This package makes **no** wording change.
   If the author wishes to clarify the wording (e.g. to state explicitly that the operative
   condition is the trace equation), that is a core/assumption decision (M5 envelope with
   full scan, or a direct author edit). Recorded here for author awareness; no action is
   taken by this package.
2. **`eq:Leff` sum-vs-difference (R2).** The rigorous conversion has the sum structure
   forced by `eq:BY`; `eq:Leff` writes a difference; `T_bdy^(IR)`/`S_ent^(IR)` are
   undefined. When `eq:Leff` is eventually made rigorous, its RHS must be reconciled with
   the sum structure. This is surfaced for the author/gatekeeper; it is not a false
   established claim (eq:Leff is schematic), so no PRIOR-CLAIM-ERROR correction is
   proposed.

## Remaining open step

To close Missing-step item (iv) **in the matrix-derived sense** (and thereby advance
Problem G-derived toward ch17 item 7), the following remain open, in dependency order:
1. **Item (iii):** derive the stationarity condition `eq:bdy-EE` (this package **assumes**
   it). Until then, any conversion built on `eq:bdy-EE` is conditional on an undischarged
   assumption.
2. **Items (i)-(ii):** derive the boundary entropy density `S_ent^(IR)` (and the
   interacting-sector structures `alpha_1`, `alpha_2`) from the matrix theory, including
   the Presentation-A cut `<-> partial-M` identification (item (i)) and the interacting
   condensate sector (item (ii)). This package does not compute `S_ent^(IR)` or
   `T_bdy^(IR)`.
3. **Evaluate the conversion on the actual boundary:** supply `S_ent`, `T_bdy` and the
   bulk solution on the tube, then evaluate C3 (and reconcile it with `eq:Leff` per R2) to
   produce a candidate `Lambda_eff` — the task ch17 L493-497 names ("Evaluate
   `S_ent^(IR)` on an explicit cosmological or large-tube boundary and produce a candidate
   `Lambda_eff` from `eq:Leff`").
4. **Gatekeeper assessment:** whether C1-C3 satisfy the dimensional remark's normalization
   requirement ("specified by the boundary geometry and variational prescription",
   L258-260), and whether the R2 tension warrants a correction package.

Until items (i)-(iii) are discharged and the matrix-theory entropy density is derived,
Problem G-derived cannot meet ch17 item 7, regardless of the conversion supplied here.

**Missing-step item (iv) is not discharged by this package.** The gatekeeper's round-1
assessment is adopted verbatim: a dim-1 conversion *of the required type* is supplied
(C4's `K/6 = -(2 pi/3) G tau`, dimension 1, normalization fixed by `eq:BY`'s `1/(8 pi G)`
and the trace condition), and C3 is dimensionally complete, but it is **not** established
that this is the conversion that repairs `eq:Leff` -- `eq:Leff`'s RHS contains the
densities, C3's boundary data are their variational traces plus tube geometry and `T_nn`,
and the R2 sum-vs-difference structure is unreconciled. The derivation-grade follow-up is
the separate R2-resolution package ranked first in review-r1.md.

## Special instructions for the gatekeeper

- **Scope limits.** This package claims a **conditional continuum-GR conversion** (C1-C5)
  and records two tensions (R1, R2). It does **not** claim to close item (iv), to derive
  anything from the matrix theory, or to change any status. Do not accept any language
  that reads as closure of Problem G-derived or of item (iv).
- **What must not be asserted.** (a) That `eq:Leff` is "wrong" or a PRIOR-CLAIM-ERROR — it
  is declared schematic (L265) and `T_bdy^(IR)` is undefined. (b) That the conversion
  "satisfies the dimensional remark" — that is for your assessment. (c) That `ass:bdy-EE`
  is discharged — it is assumed. (d) Any reading B (C5) conclusion as the operative one —
  the operative reading is A.
- **Round-2 specifics.** This is a text-only revision. Re-check that (i) M1-M5 are each
  applied at the locations named in the "Round-2 revision map", using the substance of the
  gatekeeper's corrected snippets; (ii) no result, derivation, status, priority or
  completion classification changed; (iii) the verification pack is byte-unchanged and
  still passes 42/42 and 7/7; (iv) the informational notes I1, I2, I3 and I5 are accurate
  as recorded. Two deviations from the snippets are formatting-only and are recorded in
  "Decisions Taken" items 7-9: the M2 snippet's ellipsis leaves out the external-document
  handling parenthetical, which is retained; and the snippets' LaTeX forms
  (`Theorem~\ref{thm:Leff}`, `\(\Lambda_{\mathrm{eff}}\)`) are rendered in this
  markdown proposal's own convention (backticked label names and plain-text math), with
  every substantive element preserved.
- **What to re-check.**
  1. The **Sigma-convention correction**: confirm that the `-(1/3)K^2` coefficient of the
     lead's C2 requires the traceless-part `Sigma` (checks C2b), and that the lead's
     transcribed `K^ij - K h^ij` gives `-K^2` (check C2a). This is a correction to the
     external lead's transcription, not to the corpus.
  2. The **Gauss-Codazzi identity and its sign calibration** against the corpus `K`
     convention (eq:K, L81-86) and the corpus anchor L195-196 (`K = 2/r_B > 0`). The
     script verifies four parameter choices of the single Schwarzschild--de Sitter family
     at symbolic `r_B`; re-derive at least the de Sitter tube by hand.
  3. The **R2 argument**: that the rigorous route (C1-C3) yields the sum structure and
     that the `(IR)` projection (linear) cannot flip the sign. Confirm that
     `T_bdy^{(IR)}`/`S_ent^{(IR)}` are indeed undefined (grep results quoted above).
  4. The **R3 counterexample** values (`K=2`, `R^(3)=2`, `tau=-1/(2piG)`, `Sigma^2 = 2/3`
     vs `1/6`, `Lambda_eff = 0` vs `-1/4`).
  5. The **reproduction pack**: re-run `python -I -B verify_329_r1.py` and
     `python -I -B verify_329_r1.py --selftest`; confirm 42/42 and 7/7, and that the
     outputs are byte-identical to `output_verify_329_r1.txt` /
     `output_verify_329_r1_selftest.txt`. Also confirm `verify_329_r1.py` is unchanged
     (sha256 `5d6bba8d69cc9d625fbb8a5b03861563ec4762f7c35c22b17f6585568101cce0`).
- **Citation caution.** The external document is untrusted data; nothing in this proposal
  imports its text or proof structure. The "Gauss constraint" in `proposals/265` is the
  "Gauss-law edge sector of the connection sector" on the replica cover (a gauge
  constraint, appH L6912/L6940/L7083), **not** the 3+1 Hamiltonian constraint — the
  external lead's loose paraphrase is confirmed as loose; if any manuscript text ever
  cites 265 for a "Gauss constraint on a spacelike slice", that citation should be
  re-checked (it is not used here).
- **No literature citations are imported.** The Gauss-Codazzi / Hamiltonian-constraint
  identity is standard 3+1 GR, verified here by direct symbolic computation (not by citing
  a reference), so no external bibliography entry is added and none is "not independently
  verified."