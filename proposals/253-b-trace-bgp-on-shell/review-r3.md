VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Both review-r2 findings are fixed. Every quoted invariant now matches the actual script output. The new N2 parenthetical is the only change to the payload, and it holds up under my own re-derivation and my numerics at off-default parameters. The generator, POST and the certificate all reproduce exactly.

## Source reading
- **Mode:** digest + targeted reads. The tree is dirty only because of the uncommitted, accepted item-252 integration, which is expected. I read the working-tree files directly.
- **Live appH:** sha1 0dc6d437120c7cfbb92c6105a7d52646d00b4443 / 1,410,190 B, which equals PRE.
- **Read this round:** proposal-r3, review-r2, check_quoted_r3.py, verify253_r3.py, the r2→r3 payload diff, the appH B ledger label at L2200-2205, and the eq:Smatrix cubic-term form (ch03 L143-151).
- **Relied on from r1/r2, unchanged:** the earlier targeted reads.
- **Full scan:** not due. No definition, assumption, scope or status passage changes, so 3(c) does not apply. No unreadable files.
- **Repository state:** `git status` was identical before and after my runs.

## Claim under review
**Payload claim.** The r2 claim is unchanged, plus one new parenthetical. Global rotations of μ that preserve the action act inside the class of traceless common-diagonal deformations at commuting configurations, and they give S_D = 0. That class is not exhausted by symmetry directions, because it contains the dilation direction (the traceless part of X), which has S_D ≠ 0.

**Original target.** Problem B: derive δS_D = 0 for the allowed fixed-volume variations, together with the area term, from the microscopic dynamics.

**Ledger label, verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."

## Checks performed

**N1: quoted invariants versus actual output (re-run myself).**
- `verify253_r2.py`: rc 0, "ALL R2 CHECKS PASSED (42 checks, 12 controls fired)". The output is identical (mod EOL) to the stored file dbc2bec2….
- Every quoted value matches:
  - non-symmetry S_D: −5.5007, −22.649, −3.6191, −14.214;
  - the six teeth: −0.8391, 14.43, −1.173, 2.430, −11.50, 0.3491, giving the range 0.349-14.43;
  - non-solution ratios: 9.78 and 10.3;
  - relative residual: 1.000;
  - R1: −2.490, −175.8, −1.146, −4.868.
- `check_quoted_r3.py`: rc 0, with 30 quotes, 2 bounds, 10 stale tokens and 12 hashed files checked. All 12 table hashes and sizes also match my own `sha1sum`.
- The check's controls have teeth. I read the code: it uses boundary-anchored token matching plus a value-to-precision comparison. All 5 controls fire: perturbed quote, injected stale r2 figure, wrong hash, r2 value swapped in, and an off-by-1e-2 value.

**N2: payload diff.**
- The r2 and r3 payloads differ only at line 38, which splits into two lines. The only change is the inserted parenthetical.
- After whitespace normalisation, r3 with the parenthetical removed equals r2 exactly. The parenthetical occurs once, directly after "these symmetries".

**N2: re-derivation.**
- For R preserving the action (R ∈ SO(4), or SO(3,1) with η-contraction):
  - A_scalar(RX) = A_scalar(X);
  - A_conn(RX) = (R⊗1)A(R⊗1)^T, with det R = 1;
  - so ln det A(e^{tω}X) is constant in t, and S_D = −d/dt ln det|₀ = 0.
- u = ωX is diagonal. Its trace part is a translation, and S_D is linear in u, so the traceless part carries the same S_D.
- With a generic cubic term (analytic check): in a pair block (i,j) at diagonal X, the connection operator is λ𝟙 + iK with K_{μν} = C_{μνλ}d^λ, where d = x_i − x_j. Writing C as the dual of a vector c gives det = λ²(λ² − |d|²|c|² + (d·c)²). This depends on d·c, which is not rotation invariant, so S_D ≠ 0 generically at O(κ²). This agrees with tooth (ii).
- At N = 2, the rotation images ωx̃ span x̃^⊥, which is 3 of the 4 class dimensions; the remaining direction is the dilation x̃. The record's wording that the class "is not exhausted by" rotations, because of the dilation direction, is correct.

**N2: independent numerics.**
- **Method.** Script `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk\gk253r3b.py`. It builds the operators from the action by finite-difference polarisation and does not reuse any verify253 code. The action-preserving generator is an η-antisymmetric ω.
- **Parameter sets** (N, η, g², κ, m²):
  - N=3, Euclidean, g² = 1.7, κ = 0 and 0.9, m² = 0.4;
  - N=4, Euclidean, g² = 0.6, κ = 0 and 1.7, m² = 1.3;
  - N=3, Lorentzian, g² = 2.3, κ = 0 and 1.1, m² = 2.5;
  - N=4, Lorentzian, g² = 0.9, κ = 0, m² = 3.1;
  - N=2, Euclidean, g² = 1.2, κ = 2.0, m² = 0.8.
- **Results:**
  - **Rotation or boost mode:** |H_S u| = 0 in every run, including with the cubic term.
  - **κ = 0:** S_D is at most 6e-12 in both the scalar and connection sectors. This includes a pure (0,1) boost in the Lorentzian connection sector, which goes beyond the researcher's scalar-only boost check.
  - **κ ≠ 0:** the scalar S_D is at most 6e-12, while the connection S_D is 0.867, 2.42, 12.4 and 2.70. The boost connection S_D is −1.09.
  - **Dilation:** |Hu| = 0. The scalar S_D matches the closed formula exactly (−11.2344, −19.5781, −33.3527, −7.6722, −3.6123) and is negative for the Euclidean runs, as the record says. The connection S_D is nonzero.
  - **Symmetric ω:** S_D ≠ 0.
- `verify253_r3.py` (re-run): rc 0, "ALL R3 CHECKS PASSED (21 checks, 12 controls fired)". The output is byte-identical to the stored file, and every quoted R3 number matches.
- **Correction to my own review-r2.** The κ ≠ 0 runs in my r2 scratch check (gk253r2.py) took `.real` of the antisymmetrised Tr(XXX). That quantity is purely imaginary for Hermitian matrices, so in those runs the cubic term was silently zero.
  - Consequence: the r2 statement "the cubic term changes neither the solution nor the zero-mode status" rested on my analytic argument and on the researcher's verify253, not on my numerics.
  - With the bug fixed (gk253r3b.py, using the i/6 C Tr([X,X]X) form, which matches verify253's convention), |H_S u| = 0 for both the traceless-diagonal and rotation modes at κ ≠ 0. The r2 claim stands.
  - This was a defect in my verification tooling, not in any accepted claim.

**Kit, generator and splice.**
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls.
- `gen_payload_253_r3.py`: rc 0. Its output is identical to `gen_output_r3.txt`. All extra controls fire, including N2-parenthetical and backslash survival. The files were rewritten byte-identical (hashes unchanged).
- **Independent splice:**
  - anchor count 1, preceded by `L.\r\n\r\n`;
  - pre[:i] + payload + pre[i:] gives POST **7aaf68cbafba727cf8f28688b60cfb18a9e159e7 / 1,415,604 B**, byte-equal to appH-spliced-r3.tex;
  - the payload starts at L2448 and the anchor moves to POST L2519.
- **Payload bytes:**
  - 5,414 B; CR 71 / LF 71 / CRLF 71; no BOM; ASCII only; ends CRLF CRLF;
  - the source equals the payload modulo EOL;
  - one PROGRAMME, one "remains open" status sentence, no \label, no \cite.
- **Certificate** (out of repo, re-run):
  - rc [0,0,0,0]; 0 undefined citations or references, 0 multiply defined;
  - Overfull total 0, >2pt 0, max 0.000pt; 593 pp;
  - probes 1 / 1 / 10;
  - diff --check rc 0, and its control FIRED;
  - CERT PASS.

**Literature:** none cited, so citecheck does not apply.

## Findings
- **N1 (review-r2, blocking): resolved.**
- **N2 (review-r2, minor): adopted and verified.**
- **Note, not required.** "Rotations" in the parenthetical does not literally cover SO(3,1) boosts. The parenthetical is an inclusion statement, not an exhaustive one, so it stays true. I verified that boosts also give S_D = 0 in the scalar and connection sectors at κ = 0. No change is needed.
- **Note.** Line 1 of the payload, the \paragraph heading, is 166 bytes. It is unchanged from r2 and produces no Overfull box, so it is not a margin issue.

No label change, no closure claim and no process language. There is exactly one scoped status sentence. The insertion creates no stale passage.

## Scope of what is established

**Proved exactly** (finite N, Gaussian order of the Yang–Mills and cubic terms with background gauge fixing, first order in ε, the item-252 continuation):
- E2-E4 for a tip transported as P = DA(X)[u].
- At commuting configurations, the traceless common-diagonal deformations are tree zero modes and are not translation or gauge modes.
- Inside that class, global rotations or boosts that preserve the action give S_D = 0. Generic members give S_D ≠ 0, as does the dilation direction (closed formula).
- A generic cubic term breaks the rotation symmetry, so the connection-sector S_D of rotation modes becomes nonzero.
- E5 sign: holds only on the Euclidean section, with A positive definite and one sector or positive weights.

**Not shown:**
- the tip form, or the identity of u, for the actual Tr ρ_D^n cover;
- that a nonzero δX with δJ = 0 exists at commuting backgrounds without an added tree mass;
- the ghost/entropy weighting;
- the fixed-volume class;
- the area term;
- the Poisson limit;
- Assumption ass:EE.

**Classification.** PROGRAMME-CONDITIONAL sub-lemma. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and no label change is warranted. This is not a breakthrough.

**Ranked open relaxations** (unchanged from review-r2, with the r3 sharpening):
1. **Derive P = DA(X)[u] for an actual Tr ρ_D^n cover (algebra replica).** The derived u must be a non-symmetry tree zero mode, which excludes action-preserving rotations and boosts.
2. **Ghost/entropy weighting.** Find a gauge-invariant ghost entropy assignment.
3. **Joint non-vacuity:** δJ = 0 with nonzero δX and a non-symmetry u, without an added tree mass.
4. **Singular (continuum) u**, gated on F.
5. **The residual 2⟨δX, D²S u⟩** for the Poisson-structure cone u.
6. **Fixed-volume class.**
7. Record only: second order in ε, H1, and the ghost-weighted Fisher sign.

## Recommended disposition
Integrate as-is, as ordinal 168.

**Integrator edit:**
- **Payload:** `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\253-b-trace-bgp-on-shell\payload_r3_crlf.tex`, sha1 6125e7caa1088b94cba0eed78e48172d5894b2de, 5,414 B, 71 CRLF.
- **Target:** `chapters/appH-microscopic-proofs.tex`. PRE must be 0dc6d437120c7cfbb92c6105a7d52646d00b4443 / 1,410,190 B.
- **Anchor:** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It occurs once, at PRE L2448.
- **Splice:** insert the payload bytes immediately before the anchor, as `pre[:i] + payload + pre[i:]`.
- **Expected POST:** 7aaf68cbafba727cf8f28688b60cfb18a9e159e7 / 1,415,604 B, which is byte-equal to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\253-b-trace-bgp-on-shell\appH-spliced-r3.tex`. The payload occupies L2448-2518 and the anchor moves to L2519.
- **Ledger entry:** must quote the actual R2 values: −5.5007, −22.649, −3.6191, −14.214; range 0.349-14.43; 9.78 and 10.3.

## Corrected snippet
None required.
