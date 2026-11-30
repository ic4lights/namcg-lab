# Proposal 144-b-nonblock-theta-deltarho0, round 2

This round answers review-r1, which returned ACCEPT WITH REQUIRED REVISIONS (findings 1-6). The mathematics is unchanged apart from what the findings require.

## Response to review-r1

| # | Severity | Finding | Change made |
|---|---|---|---|
| 1 | blocking | `\(\delta` CRLF `ho=0\)` in the payload | Restored `\(\delta\rho=0\)` on one line.<br>The r2 source is derived from r1 by exact byte replacements (`build_src_r2.py`, raw literals).<br>Three new escape guards in `make_payload_r2.py`, each with a positive control (an injected eaten `\r`); see "Escape guards" below. |
| 2 | major | P-invariance was treated as necessary | Payload ¶2 first sentence and ¶3 connection-sector sentence replaced verbatim by the review's corrected snippet.<br>Result 2/3, the (h4) wording and the Adversary/Claim sections now call P "the sufficient criterion used".<br>The obstruction is restated: the 141 argument does not give the connection sector's modular flow or area response; it is not a claim that no density matrix exists. |
| 3 | minor | the 1-form alpha clashes with the gauge parameter alpha = 1 | Renamed the 1-form to `\varpi`, which is unused in sec:status-B.<br>`\lambda`, suggested by the review, is already used there (local rotations lambda_AB and a multiplier lambda in the Lambda^2 paragraphs), so I did not take it.<br>`\(\alpha=1\)` is kept. |
| 4 | minor | the evidence parenthetical overclaimed | Split into two parentheticals: area density "degrees three and four, five pairs", and Weyl "degree three, two pairs".<br>`sym_nonblock_r2.py` V4 now runs at (1,3) and (5/2,1/7).<br>As the review recorded, V4 needs degree >= 3. |
| 5 | minor | scalar-sector directions were unqualified | Inserted "that satisfy the two conditions above". |
| 6 | minor | the composite-reflection check covered the wrong alternatives | Recorded in the fork list: Q moves the slice, so the rp_check failure says nothing about transformations that fix the slice pointwise.<br>Adopted the review's ranked avenues, with the (h4) relaxation first. |

**Escape guards (finding 1).** These are kit-external guards in `make_payload_r2.py`.
- **ESC-TOKENS:** the sequence of backslash-letter commands in the source must equal that in the payload, byte for byte. This is the review's minimum.
- **ESC-INLINE:** every payload line must have balanced `\(`/`\)`.
- **ESC-TAIL:** no payload line may begin with a command tail of the kind an eaten escape leaves (`ho`, `heta`, `au`, `abla`, `ewline`, `eq`, `ar`, `eta`, `ig`, `rac`, `ight`, `ef`, `ext`, `imes`, `angle`), followed by a non-letter.

Controls:
- **Injected corruption.** Injecting the r1 corruption pattern into the r2 payload fires all three guards.
- **The real r1 insert.** On `insert-r1.tex`, ESC-INLINE and ESC-TAIL fire. ESC-TOKENS does not fire there, because the r1 source file was itself corrupted, so its tokens match. This is why the two line-level guards are needed in addition to the token guard.

**Cause.** The corruption arose because this tool environment collapses `\\` to `\` in shell heredocs. `make_payload_r2.py` was patched for exactly this, and its guard lines were re-checked on disk (`TOK = re.compile(rb'\\[A-Za-z]+')`).

## Result

Edge: `B.nonblock-theta-deltarho0`, switched from `B.radial-log-term` (see Target choice).

**Setting.** Poisson limit, Gaussian order, n_D = 0, first order about a constant block Theta-bar (Theta^12 = theta1, Theta^34 = theta2). Write omega = Theta^{-1} = omega-bar + eps d(varpi), with varpi invariant under the rotation of (x1,x2) acting on the chart and the matrix index together:

varpi = A(x1dx2 - x2dx1) + C(x1dx1 + x2dx2) + B_beta dx^beta, with coefficients smooth in (r^2, x3, x4).

1. **Class identities (established).**
   - delta rho = 0 holds iff theta1 d omega_12 + theta2 d omega_34 = 0. Such directions keep sqrt G fixed pointwise, and delta G is traceless.
   - The nonconstant delta rho = 0 directions are non-block.
   - A_G(Sigma) = ∫(Theta^34)^{-2} d^2x exactly, with first-order density change -2 d omega_34|_Sigma / theta2.
2. **Reflection lemma (established at first order).** P is the reflection x2 -> -x2 of the chart and the index. P-invariance is the *sufficient* criterion used for the reduced density matrix of the state prepared by x2 < 0 to be the half-plane integral on the background itself.
   - The scalar operator is P-invariant iff two linear conditions hold. With delta rho = 0 these conditions admit nonconstant area-density changes: degrees 3 and 4, five pairs, with nonzero Weyl tensor at degree 3 and two pairs.
   - The connection coupling adds the conditions d_beta A = 0 and d_s curl B = 0. Together these force d varpi to be constant. The only fully P-invariant direction is therefore the constant relative block rescaling.
3. **Consequences (conditional).**
   - *Scalar components, positive:* along the nonconstant directions that satisfy the two scalar conditions, the 141 argument applies. Their Lambda^2 entropy N_s Lambda^2 A_G/(48 pi) responds to a nonconstant change of A_G at fixed volume density.
   - *Connection sector, bounded:* the same directions break P. Its reduced density matrix is the integral over the P-doubled background, which is rotation-invariant only if the action is P-invariant. So in this class the 141 argument does not give its modular flow or its area response.
   - This is the sector whose rho^2 X carries c_A - c_T = 4 (n_D = 0). The coincidence is recorded, not explained.

Nothing is closed. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and DERIVED stays gated on A (ch17 L673-676).

## Target choice

Unchanged from r1, and accepted in review-r1.

`B.radial-log-term` reduces to evaluating the integrated sigma_per (appH L388-403) on the radial metric:
- its F-dependence is only the 2-jet F1/F0^3 at Sigma;
- it sits at the wrong order (Lambda^0, where the first law consumes Lambda^2);
- its variations do not hold the volume fixed;
- its coefficient is edge- and scheme-dependent (adversary B1-B4).

`B.nonblock-theta-deltarho0` targets the delta rho = 0 nonconstant directions on which c_T is defined, and on which no derived replica existed (141 scope sentence).

`B.ncone-cellscale-tip` ranks below it. My reading, at conjecture level, is that for the fixed-state replica of constant Theta the continuum flat-cone trace holds at every proper time.

## Target and status

- Problem B (appH sec:status-B L176-179): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- ch17 L121-137: "CRITICAL PATH; OPEN." Closure requires three things: fixed-volume variations of the tensor block from the microscopic action, a specified map g^(0) -> g, and no use of an existing metric.
- Missing step: appH L199-208.
- Gate: ass:dictionary, so B is DERIVED only after A (ch17 L673-676).
- Discrepancies: none.
- Classification: PROGRAMME-CONDITIONAL.

## Source reading

Digest + targeted reads, as in r1 (appH L174-337, L370-470, L608-666 and L2825-2860; ch03 L425-520; ch17 L110-137 and L665-676; reviews 141 r1/r2; adversary chain 3; frontier). r2 adds review-r1 in full.

PRE was re-hashed live before pinning: 3322fef563f10700472eb1b744383a8a743b02b5, 946040 B, which is unchanged. Chain 143 has not landed.

## Research and reasoning

The derivations are unchanged from r1, and review-r1 re-derived the lemma by hand. Summary:
- **Class identities.** delta Pf omega = -(theta1 d omega_12 + theta2 d omega_34)/(theta1 theta2), and sqrt G = rho^2.
  - *Area:* on Sigma, rotation-fixed vectors vanish, so G^{-1} is block diagonal with parallel block (Theta^34)^2 I.
- **Metric P-conditions.** The scalar operator is P-invariant iff t1 d3A + t2(2 d_s B4 - d4 C) = 0 and t1 d4A - t2(2 d_s B3 - d3 C) = 0.
- **Coupling P-conditions.** The coupling conditions contain d_beta A = 0 and d_s curl B = 0.
- **The lemma.**
  - delta rho = 0 then equates a function of r^2 alone with a function of (x3,x4) alone, so both are constant.
  - Regularity at r = 0 makes A constant.
  - The metric conditions then remove the mixed components, so d varpi is constant. The converse also holds.

**Reflection, corrected (finding 2).**
- The state Psi_- prepared by x2 < 0 always has a reduced density matrix: the lower half-space integral glued to its P-image.
- That object equals the half-plane integral on the background when the action is P-invariant (sufficient). Weaker sufficient conditions are not examined: invariance up to transformations of a half-space that fix the slice pointwise, or equality of the Dirichlet-to-Neumann data of the two half-spaces.
- What the lemma establishes, via the review's observation: for the connection sector along these directions, the P-doubled background is rotation-invariant only if the action is P-invariant. The rotation-invariance input of the 141 angular-quantisation argument is therefore missing.
- Hence the obstruction is to the geometric modular flow and the fixed-state replica derivation in this class, not to the existence of a density matrix.

**Scalar sector (finding 5 wording).** At Gaussian order, with Phi-a mixing excluded as at appH L311, the reduced state factorises. Its scalar factor is the rotation-invariant integral along directions that satisfy the two scalar conditions. Review-r1 notes that this strengthens the r1 statement; the payload wording is unchanged beyond the finding-5 qualifier. For scalar content G_T = G_A already (appH L309), so this contributes nothing to the gap.

No new literature.

## Claim classification

- **Established identities:** the parametrisation (within the smoothness class); the d omega components; delta rho; tracelessness; non-block necessity; A_G = ∫(Theta^34)^{-2} on Sigma; the first-order area density; the two metric P-conditions; the two coupling conditions; the lemma.
- **Established exact computations:**
  - metric-only solutions with nonconstant area density (degrees 3 and 4, five pairs);
  - nonzero linearised Weyl tensor (degree 3, pairs (1,3) and (5/2,1/7); fails at degree 2).
- **Numerical:** for the flat covariance, reflection positivity holds for P and fails for Q (rotation by pi in (x2,x4)). Q moves the slice, so this concerns no relevant relaxation (finding 6).
- **Conditional:**
  - P-invariance as the sufficient density-matrix criterion used;
  - the scalar-sector fixed-state replica and its Lambda^2 area response (Poisson limit, Gaussian order, the 141 argument, sector factorisation without Phi-a mixing, ass:dictionary, ass:emergent-op);
  - the bounded connection-sector obstruction to the 141 argument within (h1)-(h7).
- **Conjecture (not in payload):** a common cause for the connection-sector obstruction and the rho^2 X gap; that B.ncone-cellscale-tip gives nothing for Tr rho_D^n.
- **Unresolved:** the connection-sector modular flow and area response along these directions; stationarity; ass:EE; G_T = G_A for the model; g^(0) -> g.

## Proposed changes

File: chapters/appH-microscopic-proofs.tex, sec:status-B.
- Insert the block in `payload_src_r2.tex` (CRLF form `insert-r2.tex`, sha1 30cfe04d5853e547215c7e94c404fde5027fffa7, 5818 B). It goes immediately before the unique line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism`, which follows the blank line after the 141 paragraph's closer.
- Nothing is replaced. No new label. The only `\ref` is `ass:EE` (ch06 L71). No citation.
- The changes against r1 are exactly findings 1-5; diff `payload_src_r1.tex` against `payload_src_r2.tex`.
- The r1 files are kept unchanged.
- No stale passages.

```latex
\paragraph{Rotation-covariant directions with \(\delta\rho=0\) about constant \(\bar\Theta\) and the reflection of the slice (conditional; not closure).}
(full text: proposals/144-b-nonblock-theta-deltarho0/payload_src_r2.tex; applied as insert-r2.tex / appH-spliced-r2.tex)
```

## Verification scripts

Run from the repo root.

- **`build_src_r2.py`.** It derives `payload_src_r2.tex` from r1 by exact byte replacements, each asserted to occur exactly once. Expected output: `payload_src_r2.tex written, 5816 B`.
- **`sym_nonblock_r2.py 3`.** Expected: 42 PASS lines and `ALL PASS` (`sym_nonblock_r2.out`).
  - It is r1 plus the V4 Weyl check at a second pair: `V4 (1, 3)` and `V4 (5/2, 1/7)` both nonzero and both traceless.
  - Other invariants are as in r1: the V1 condition sets; V2 constant d varpi at five pairs, with three teeth each; area density -2 d omega_34/t2.
  - The r1 outputs `sym_nonblock_r1.out` (degree 3) and `sym_nonblock_r1_deg4.out` (degree 4) stand for V0-V3 and V5, which are unchanged.
- **`rp_check_r1.py`.** Unchanged: `RESULT PASS`.
- **`make_payload_r2.py 3322fef563f10700472eb1b744383a8a743b02b5`** (`make_payload_r2.out`):
  - `PRE appH sha1=3322fef563f10700472eb1b744383a8a743b02b5 bytes=946040`
  - `payload guards: CLEAN`, then 19 kit CTRL-FIRED lines and `CTRL-FIRED hard-number`
  - `escape guards: CLEAN`; `CTRL-FIRED ESC-TOKENS`; `CTRL-FIRED ESC-INLINE`; `CTRL-FIRED ESC-TAIL`
  - `R1-INSERT flagged by: ESC-INLINE ESC-TAIL`
  - `INS  sha1=30cfe04d5853e547215c7e94c404fde5027fffa7 bytes=5818`
  - `POST appH sha1=c10ee6c9eb215d7dd9fd3e9e93fe880ba9351375 bytes=951858 (PRE+INS=951858) anchor PRE L664 -> POST L686`
  - `SLICE-CHECK OK`
- **`python scripts/payload_kit.py cert <scratch outside repo> chapters/appH-microscopic-proofs.tex=proposals/144-b-nonblock-theta-deltarho0/appH-spliced-r2.tex --probe "Rotation-covariant directions" --probe "doubled by" --probe "two pairs"`** (`cert_r2.out`):
  - rc = [0,0,0,0]
  - 0 undefined citations or references, 0 multiply defined
  - Overfull hbox total 0, max 0.000pt
  - probes 1, 1 and 3 ("two pairs" also occurs elsewhere in the book)
  - diff-check control FIRED
  - `CERT PASS`

## Decisions Taken

- **Edge switch:** unchanged from r1, and accepted.
- **Symbol `\varpi` rather than `\lambda`.** `\lambda` is already used in sec:status-B, so taking it would recreate the clash finding 3 removes.
- **P is now the sufficient criterion used (finding 2).** I adopted the review's replacement sentences verbatim, rather than proving necessity, which is not available.
- **Fork ranking.** I adopted the review's ranking, because relaxing (h4) directly tests whether the obstruction is real or only a weakness of the criterion.
- **Escape guards.** Kept proposal-local. Whether to move them into `payload_kit` is a tooling choice for the orchestrator.

## Milestone assessment

Routine.

## Status-label recommendation

- Critical-path set: A, B, C, D1, E, F, G-derived, N.
- B is unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- No change proposed.

## Author decision needed

None.

## Remaining open step

Closing B still requires delta S_D = 0 at fixed volume for the tensor block of the full content, with g^(0) -> g specified, after A.

**Hypotheses of the bounded obstruction:**
- (h1) first order
- (h2) constant Theta-bar
- (h3) rotation covariance
- (h4) the hyperplane reflection P on the chart and index as the *sufficient* criterion used
- (h5) a fixed matrix index, with no field redefinition
- (h6) Poisson limit / Gaussian order
- (h7) n_D = 0

**Explored:**
- Metric-only, i.e. the scalar sector: positive.
- Composite reflections Q that move the slice: they fail reflection positivity (rp_check). This is irrelevant to the relevant relaxation of (h4), which concerns transformations fixing the slice pointwise (finding 6).

**Open avenues, ranked (adopting review-r1's ranking):**
1. **Relax (h4).** Test Psi_+ = Psi_- for the connection sector up to a transformation of the upper half-space that fixes the slice pointwise, or equivalently compare the Dirichlet-to-Neumann data of the two half-spaces. This directly tests whether the obstruction is real.
2. **Relax (h5).** A local index rotation S(x) making S O_v S^{-1} P-invariant. This is adjacent to Problem D (local frame rotations, appH L464-470), and its outcome transfers there.
3. **Relax (h2).** A nonconstant rotation-invariant background, e.g. the 141 radial block.
4. **Relax (h1).** Second order, or exact Pf-preserving profiles.
5. **Relax (h6)/(h7).** Dirac fields, or Moyal order.
6. **Last.** The P-doubled density matrix of the connection sector, read directly through its non-geometric modular flow.

Gating: B's DERIVED label waits on A; avenue 2 transfers to D.

## Adversary tests

As in r1, with B2 updated for finding 2.

- **B1, accepted.** I did not run the log edge. This package adds a new non-block class and an exact reflection lemma.
- **B2.**
  - The object is the chart wedge via ass:dictionary; no diamond is claimed.
  - The variations are exactly those at fixed volume density (delta sqrt G = 0 pointwise). Fixed 3-volume of slices is not claimed.
  - The order is Lambda^2.
  - Of the three ch17 closure requirements, the package feeds only the first. It feeds it positively for the scalar sector. For the connection sector it records that, in this class, the 141 argument does not give the area response, with P as the sufficient criterion used.
- **B3.** No edge convention enters a claimed number.
- **B4.** Only the Lambda^2 coefficient is used, with one proper-time limit per operator.

## Special instructions for the gatekeeper

- Verify by bytes that the payload contains `\(\delta\rho=0\)` at every occurrence and that no line starts with `ho=` (ESC guards).
- The payload text changed only per findings 1-5; diff `payload_src_r1.tex` against `payload_src_r2.tex`.
- Must not be asserted:
  - that no density matrix exists for the connection sector;
  - that the gap is explained;
  - that G_T = G_A for the model;
  - stationarity;
  - any label change.
- Re-hash appH before ACCEPT. If chain 143 lands, re-run `make_payload_r2.py <new sha1>`; the anchor is in sec:status-B.
