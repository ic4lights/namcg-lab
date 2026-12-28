# Interim run digest: 2026-12-27/28, Problem A focus (continuation after the M5 stop)

Branch: local/gpu. Nothing has been committed. Every item below sits uncommitted in the working tree for the author to commit.

## Integrated this continuation (ordinals 217-225; total accepted 83)

| Ord | Pkg | What |
|---|---|---|
| 217 | 304 | Jordan-cut half-space modular flow at the constant block. It is inner exactly for the time-paired normal, and K_0 matches Q_a for a unique H_quad. Bounded no-go: the diamond flow is inner for no operator. Inputs: OS reconstruction and the time-zero/wedge equality. |
| 218 | 305 | Corrections bundle. Adds the (Phi) carrier obligation to A's Missing step (A-302-2). Adds pointers to 217 in the free/Poisson lemma. ch03 now states the e^{iS} weight convention and calls it the conjugate of e^{iS_L} (A-303-1). Drops the "reduced-YM" phrase. |
| 219 | 306 | A partial transpose built from the matrices makes the whole Gaussian measure reflection positive. OS reconstruction then follows from matrix data, so 217's input (i) is matrix-derived at Gaussian order. Bounded no-go: point maps, via a det argument, and none of them is also a quartic symmetry. |
| 220 | 308 | Strict time-zero-field class, one loop. The first-order relative bound fails for every m (threshold). For m>0 positivity fails. For m=0 the form is positive above x_+, under the finite-c hypothesis. Citation: Widder 1941, Ch. VI, Thm 21 plus the closing remark of Sec. 21. |
| 221 | 309 | m=0 on the odd-N clock-shift torus. M_N >= 0 exactly, so the x_+ pole is absent. Interlacing lemma and heat-kernel no-go. At large N the planar part dominates and the propagator tends to a contact term. q=0 negativity is numerical and probably a finite-volume effect. |
| 222 | 310 | Pointer-only edits: 219's results added to B's scope sentence, and to the free/Poisson lemma. Full scan done (gk310). |
| 223 | 312 | M3 correction: five appH clauses plus ch02 called eq:Smatrix "bosonic" although S_matter is unspecified; they now say "matter term ... not specified". New conditional content lemma: at the constant block only D=10 IKKT content (s=16) cancels the one-loop self-energy, giving O(A^4) (IKKT1997 Sec. 3.2). |
| 224 | 313 | A non-formal continuum window at the constant block under one common proper-time cut-off t0. Species identities then hold per proper time; the transverse self-energy vanishes for every t0>0 and every sigma >= 0; the regulator is item 221's (1-e^{-as})/s class with a = 1/(4 t0). Finite-N Pfaffian lemma. Two rounds: r1 ACCEPT WITH REQUIRED REVISIONS (five findings), r2 ACCEPT. |
| 225 | 314 | One-loop four-point positivity, route (b) sub-problem 2. The O(A^4) term equals IKKT (3.51) F^4; at order g^2 the tree terms decide four-point positivity. A bounded sub-lemma: Gamma^(4) < 0 on real linearly polarised single waves, with the closed-form plane-wave kernel (2 planar, 14 nonplanar) and UV finiteness at sigma > 0. Round 2 is a wording correction: the leg generator is the contraction Sigma_i^{(p,a)} = sum (Theta p)_mu a_I Sigma_i^{muI}, a simple bivector, with weighted species trace (3/2)|Theta p|^4|a|^4. The gatekeeper re-derived this analytically and found its own r1 notation wrong. Two rounds. |

Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No label was changed by any item.

Note for the ledger reader: the ledger now carries two `## 225` headers, because a 2026-12-16 entry (B.os-versus-krein-majorant-reading) already used that ordinal. Ordinal reuse is pre-existing drift, not introduced by package 314.

## Decisions waiting for the author

1. **Package 311 (STRUCTURAL, fundamentality): S_matter field content.** See `proposals/311-core-smatter-field-content/review-r1.md`, "Author decision brief", and the ledger "311 ... AWAITING AUTHOR". The question: should the matter term of eq:Smatrix be fixed to the D=10 IKKT content (O2: traceless complex chiral-16, no Majorana condition, C=0)?
   - If yes, the author must also say whether the core becomes the 10-matrix action, or whether the 6 transverse matrices are part of S_matter.
   - If no, it stays explicitly unspecified (O1).
   - O2 costs: no Lambda_UV^2 Newton term and no Lambda^4 vacuum term, so F needs another source for G_eff; D is fixed at 10; the transverse scalars are massless at one loop; a fermion sector is needed in the dictionary.
   - Gatekeeper's view: O2's benefit is formal, one-loop and constant-block only, and no regulator is known to preserve it. O1 loses no mathematics, and 312 already carried the option-independent parts.
2. **Package 307 (STALLED, not integrated).** The mathematics is confirmed. The stall came from wording of numerical envelopes. review-r3 supplies a verbatim r4 snippet. The author can authorise r4, which is within the round cap, or leave it stalled.
3. **Carried over from before:** the Frenkel-Hartnoll double-counting flag; the batched-corrections queue; audit discrepancies D1-D4; stray tracked artefacts.

## Visualization swarm

Still working on its own from inbox 61. Delivered so far: A4-X/A5-X fixes, modules A7-A10 (A10 approved with a five-component correction), the A8-X/A9-X figures, and the print variants pr_a1x_tangency_print and pr_f_cone_constants_print (outbox 72).
- None of these has been graded yet. Batch grading is queued for the visual-bridge agent.
- No figure is in the manuscript. Adding one needs the pipeline plus author approval.
- Notes sent this continuation: inbox 64, 67, 74 and 75.

## Next research avenues (ranked, from review-r2 of package 314)

1. **Tree-level four-leg reflected form at order g^2 on the strict time-zero class** (V plus connection exchange). This is the first order that actually decides interacting four-point positivity, and a positive outcome would be derivation-grade data for item 217(i) at chaos 2. Highest value.
2. **Four-linear form of Gamma^(4) with two R_pi-reflected legs at g^4**, using the per-q Widder criterion of item 220 in the two-particle channel. Item 225 supplies exactly the species-trace and leg-sign input this consumes.
3. **Connection-fluctuation quartic term** - the same reduction with delta(-Box) != 0, relaxing the "transverse coordinates vanish" hypothesis.
4. **Finite-N common regulator** (avenue 2 of item 224), relaxing the "content supplied, common t0" hypotheses.
5. The density step for the rho Hermiticity argument - a further no-go only; lowest value.

Avenues 1 and 3 relax hypotheses the payload itself names as scope limits; avenue 4 relaxes the regulator hypothesis. None is closed by anything in 314.

## Where the run stopped

Paused at the author's request immediately after integration 225. The loop is idle: no agent is running, no proposal is mid-round, and package 314 is fully closed through integration.

## To review

`git status`, `git diff --stat -- chapters bib`, `reports/ledger.md` (blocks 217-225, 307 STALLED, 311 AWAITING AUTHOR).

One housekeeping item outside the repository: the integrator's certificate left a temp mirror at `%TEMP%\integ314cert\`. Its deletion was denied by the permission system. It is inert and outside the repo.
