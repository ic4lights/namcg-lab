# Proposal 301-a-third-term-order, round 2

Proposed ordinal 215. Problem A, route (b), first sub-problem (the centre on nonconstant backgrounds). This round answers review `301-r1` (ACCEPT WITH REQUIRED REVISIONS, F1-F4). It adds no new physics. It adds one new verify check (S8) for F1, and two scope qualifiers of my own (snippets 7, 8) that follow from F1.

## Response to review 301-r1

| Finding | Action |
|---|---|
| **F1** (major): wrong reason for consistency with 214 (iii); (ii) called exact | Snippets 1 and 2+4 applied verbatim. The md headline "not an additional area term" is withdrawn (see Result). New check `verify_301_F1.py` (S8) with teeth. My snippets 7 and 8 (below) scope the two remaining unqualified `O(|b|^3)` statements to smooth functions. Without that scope they would contradict snippet 1. |
| **F2** (major, tiering): edge sector at `dR_eps` stated as exact | Snippet 3 and the (v) part of snippet 2+4 applied verbatim. Claim classification: conditional on B's inputs. |
| **F3** (minor): source of the `\LUV^2` order | Snippet 5 applied verbatim. |
| **F4** (minor): "no third term" not scoped | Snippet 6 applied verbatim. |

**Checking the snippets for errors.** I re-derived snippet 1 before applying it.

- **`Y_0` is in 214 (iii)'s class.** `Y_0` is a pointwise matrix multiplication, so `[Y_0, 1_R(J)] = 0 = T_0`. 214 (iii) (appH L2986 PRE) defines its class as "a linear operator on the test functions of the three components whose commutator with `1_R(J)` is `T_w` on each component". `Y_0` meets that definition.
  - My r1 sentence said 214 (iii) concerns "operators acting in the same way on each component". That confused the cut-level class of 214 (iii) with its separate no-cut remark (L2995). The r1 sentence was wrong.
- **The order-`eps` remainder.** `deltaA~ - d lam = (1 - eps Y_0)(1 + eps Y) d lam - d lam = eps (Y - Y_0) d lam + O(eps^2)`.
  - Take `lam` supported in a ball `B` with centre `c` and diameter `< 2|b|`, and evaluate at `y_0 = c - b`.
  - Since `|y_0 - c| = |b|` exceeds the radius, `d lam(y_0) = 0`, so `Y_0 d lam(y_0) = 0`.
  - But `Y d lam(y_0) = s a_S (lam(c) - lam(c - 2b))`. Because `c - 2b` lies outside `B`, this equals `s a_S lam(c)`.
  - With `lam(c) = 1`, this value does not scale with `|b|`, so it is not `O(eps |b|^3)`. Snippet 1 is correct as written.
- **One precision; no snippet text is wrong.** The review says "evaluate on B−b. There ∂λ=0". That holds on all of `B - b` only when diam `B < |b|`.
  - For `|b| < diam B < 2|b|`, the sets `B - b` and `B` overlap, and `d lam` vanishes only on `(B - b) \ B`.
  - That set still contains a neighbourhood of the centre `c - b`, which is all the argument needs.
  - S8 checks both regimes (the R2 line). Snippet 1 says only "supported on a scale below `2|b|`" and does not assert the stronger claim, so no snippet edit is needed.

**My snippets 7 and 8 (new in r2; gatekeeper to check).** After snippet 1, two sentences still state `|b|^3` orders without scope:
- (ii) "Then `deltaA~ = d lam` up to `O(eps |b|^3)`, for every mode with `b_2=0`." This is false for the test functions of snippet 1, so it becomes "for smooth `lam`".
- (v) "The part `Y - Y_0`, of order `|b|^3`, is a Moyal correction" becomes "of order `|b|^3` on smooth functions".

Both now match (i) ("On smooth functions ... `Y = Y_0 + O(|b|^3)`") and the review's own Claim 4 ("correct as stated, but only on smooth functions").

## Result

**Exact, at first order in `eps` and to all orders in `|b|`** (one mode, `b_2 = 0`):
- `D_eps = (1 + eps Y) d`, with `Y v = s a_S (b . A_b v)`, where `A_b` is the segment integral along `b`;
- 214 (iv)'s pulled-back constraint factorises into the `Y` part and the cut part `-Xi_h`;
- `Y = Y_0 + O(|b|^3)` **on smooth functions**, with `Y_0 = 2 s a_S b^T`.

**At the order of `Y_0`** (Poisson order; smooth test functions; leading `|b|`):
- `A~ = (1 - eps Y_0) A` is B's variable formed with the bivector `Theta_X` of `X`, pulled back to `y`. In `A~`:
  - the Gauss law is flat and the centre is the flat centre;
  - the normal is relabelled to `n~ = n + 2 eps s (b.n) a_S`;
  - the 214 (iv) centre tilt is this relabelling, **at that order**.
- With the deformed cut, the first-order entropy change in `A~` is state + cut, with no third term **at that order**. This is conditional on differentiability.
- In 214's variable `A`, with the state fixed, the third term equals the dressed-state change minus a Gram Jacobian. That is, it is a change of the reference of the classical term.

**What does not hold (F1).**
- `Y_0` commutes with `1_R(J)`, so it lies inside 214 (iii)'s class, and 214 (iii)'s exact obstruction applies to it.
- In `A~`, that obstruction persists through `Y - Y_0` at scale `|b|`. For `lam` supported on a scale below `2|b|`, `deltaA~ - d lam = eps (Y - Y_0) d lam` is order `eps`, not `eps |b|^3` [S8].
- **The r1 headline is withdrawn.** It said the third term of 214 (iv) is a relabelling and "not an additional area term". The correct statement is narrower: *at the order of `Y_0`*, the third term is a relabelling (state + classical-term reference).
- Whether `Y - Y_0` contributes at area order once B's proper-time limits are imposed (`|b| Lambda << 1`) is open (avenue 2).

**Tier 3 (lattice).** In `A`, frozen plane:
- the area density is `alpha eps (tr Y - 3 n.Yn)`;
- `alpha ≈ 0.0073` and `0.0084` per spacing squared in the two discretisations;
- it is nonzero in these computations, and of order `L_UV^2` by dimension.

**Conditional.** B's edge sector enters at `dR_eps`, under the inputs recorded in B's locality / Gauss-charge paragraph.

**Classification:** PROGRAMME-CONDITIONAL. No label change.

## Target and status

- **Problem A** (`sec:status-A`), from the problem-ledger appendix, unchanged: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Chapter 17 (`sec:ch17-done`) puts A in the critical-path set of the full-GR / matrix-derived scope, together with B, C, D1, E, F, G-derived and N.
- **Original target** (A's Missing step, appH L3018 ff. PRE): either
  - route (a): derive `ass:dictionary`; or
  - route (b): re-derive the other chains without it.

  Route (b)'s first sub-problem is the Presentation-A algebra on nonconstant backgrounds, with its slice, momenta, state and centre. This package belongs there.
- **Dependencies:** items 209-214; B's locality / Gauss-charge / edge-sector paragraph and B's edge-integral paragraph (B is OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL).
- **Result type:** PROGRAMME-CONDITIONAL.
- No discrepancy between the ledger and Chapter 17 for A in the passages read.

## Source reading

- **Mode:** digest plus targeted reads. This is not a full scan, and none is required: no definition, assumption, scope or status passage changes.
- **PRE re-hashed this round:** `a217fd3e3768aa8c92cfea892fd32d8f7759d426` / 1716987. This matches the pin.
- **Re-read in full this round:**
  - item 214 (appH L2961-3016 PRE), in particular the class statement in (iii), L2985-3003;
  - the full Missing-step anchor (L3018-3019);
  - review `301-r1`.
- **Carried from r1 (passages unchanged):** items 209-213, B's paragraphs L6222-6257, and B's gauge-sector remark L3717-3722.
- No unreadable files.

## Research and reasoning

Sections (i)-(v) of r1 stand, with the scope corrections below. Only the changes are restated here.

### (ii') Relation to 214 (iii) (corrects the last bullet of r1 (ii))

- **`Y_0` is in the class.** 214 (iii)'s class is the operators whose commutator with `1_R(J)` is `T_w` on each component; the operator itself may mix components. `Y_0` is a multiplication, so `[Y_0, 1_R(J)] = 0`, which is `T_0` on each component.
- **So 214 (iii)'s exact statement applies to `Y_0`.** For `lam` supported in a ball `B` about `y_0 + b` with diameter `< 2|b|`, `Y_0 d lam - a_S Xi_s lam` is not a gradient.
- **In `A~` the statement becomes the S8 fact.** `deltaA~ - d lam = eps (Y - Y_0) d lam` is order `eps` on such `lam` [S8]. The flat Gauss law in `A~` therefore holds only on smooth test functions at leading `|b|` (the order of `Y_0`). At scale `|b|`, the tilt is carried by `Y - Y_0`.
- **The same holds for 214 (iv)'s exact tilt.** In `A~` at the deformed cut, its part at scale `|b|` is carried by `Y - Y_0`.
- **Not a PRIOR-CLAIM-ERROR in 214.** 214 is correct, and this package is consistent with it once scoped.

### Consequence for the (iii) chain rule

- "No third term in `A~`" holds at the order of `Y_0`.
- Beyond that order, the third term in `A~` is the change of the constraint `(1 + eps(Y - Y_0)) d` with state and cut held fixed. Its commutator with `1_R(J)` lives on segments of length `2|b|` that cross `dR`. On smooth test functions it is of order `|b|^2` [S7].
- Is this term subleading to area order once B's proper-time limits are imposed? The expected relative order is `(|b| Lambda)^2`, but this is not shown. It is avenue 2.

### Fork record (revised)

These are the hypotheses behind "the `A`-variable third term is at area order". For each: the relaxation explored, and what it gave.

1. **214's variable.** Relaxed to B's variable: the third term is absent, but **only at the order of `Y_0`**. This is a positive result. The 214 (iii) obstruction persists in `A~` through `Y - Y_0` at scale `|b|` (F1, S8).
2. **L2 reference.** The third term is a reference Jacobian plus a reassignment of the state. The reference is not fixed. (The author's double-counting flag is recorded only.)
3. **Leading `|b|` / smooth functions.** This is now the **load-bearing hypothesis** for the absence of the third term in `A~`. Relaxing it is avenue 2.
4. **One mode with `b_2 = 0`.** Not relaxed.
5. **State held fixed.** Not relaxed.

**Ranked open avenues (derivation-first):**
1. **`omega_eps` in `A~` at Poisson order.** With the constraint flat at the order of `Y_0`, B's scheme gives the first-order area term as state + cut. The output would be derivation-grade data for the state / centre sub-problem of route (b). It is gated on the off-shell structure for `F != 0` (the Faddeev-Popov paragraph).
2. **`[Y - Y_0, 1_R(J)]` in B's proper-time scheme for `|b| Lambda << 1`.** This decides whether the exact 214 (iii) obstruction contributes at area order in `A~`. Positive aim: show that it is subleading. Then the state + cut split of avenue 1 is complete at area order.
3. **Modes with `b_2 != 0`**, combined with the scout's cover-lift.
4. **(Bottom.) The classical-term reference from the matrix theory.** Gated on the author's double-counting flag.

## Claim classification

| Claim | Class |
|---|---|
| `s(y+tb)=s(y)`; `D_eps = (1+eps Y) d` with the exact segment integral | established (exact) |
| factorisation into `Y` and the `-Xi_h` cut part | established (exact, first order) |
| `Y = Y_0 + O(|b|^3)` on smooth functions | established (series) |
| `Y_0` commutes with `1_R(J)`, so it lies in 214 (iii)'s class; at scale `< 2|b|`, `(Y - Y_0) d lam` is order 1, not `|b|^3` | established (exact; S8 with teeth) |
| `A~` is the pull-back of B's variable with `Theta_X`; flat Gauss law, flat centre, relabelled `n~` | established at the order of `Y_0` (Poisson order, smooth functions) |
| `beta_eps` is symplectic, commutes with `1_R(J)`, preserves the 212 cut to first order | established |
| state + cut with no third term in `A~` | conditional (differentiability), at the order of `Y_0` |
| third term in `A` = dressed-state change minus Gram Jacobian | established at the order of `Y_0` (finite-dim exact, lattice-checked) |
| `L = alpha (tr Y - 3 n.Yn)` | established in the frozen model |
| `alpha ≈ 0.0073 / 0.0084` per spacing squared, nonzero; volume-extensive cancellation | numerical (tier 3, lattice regulator) |
| order `L_UV^2` of the third term in `A` | dimension + tier-3 nonvanishing |
| B's edge sector at `dR_eps` | conditional (B's inputs: electric centre, edge-integral normalisation, edge operator symbol) |
| Moyal remainder `O(|b|^2)` (commutator form) on smooth functions | established (symbolic) |
| `Y - Y_0` at the cutoff / with proper-time limits; `omega_eps`; the reference; `b_2 != 0` | unresolved |
| r1 headline "not an additional area term" | **withdrawn** (true only at the order of `Y_0`) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

- **Placement:** one new paragraph, directly after the item-214 paragraph and before A's Missing step.
- **Anchor:** the full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. It occurs exactly once in PRE; the short form occurs 9 times.
- **Nothing is replaced or removed.**
- **Refs:** `sec:status-B` (x1) and `ass:emergent-op` (x1), both verified. No new labels, no citations.
- **Source:** `payload_src_appH_r2.tex` (LF). It is generated from the r1 source by review snippets 1, 2+4, 3, 5, 6 and my snippets 7, 8. `make_payload_r2.py` asserts that each is applied exactly once. The full diff is in `diff_r1_r2.txt`.

```latex
\paragraph{The first-order Gauss law as a change of variable, and the order of the third term (derivation within the class; not closure).}
Keep the setting and notation of the preceding paragraph, and let \(\mathcal A_b\) act on the test functions of each component by \(\mathcal A_bv(y)=\int_{-1}^{1}v(y+tb)\,\mathrm dt\).

(i) \emph{The Gauss operator.} Since \(q\cdot b=0\), \(s(y+tb)=s(y)\) for every \(t\), so \(\Xi_s\lambda(y)=s(y)\bigl(\lambda(y+b)-\lambda(y-b)\bigr)\), and exactly
\[
  D_\epsilon=(1+\epsilon\mathcal Y)\,\partial,\qquad
  \mathcal Yv=s\,a_S\,\bigl(b\cdot\mathcal A_bv\bigr).
\]
Hence, to first order,
\[
  \partial\lambda+\epsilon\Xi_r\lambda=\bigl(1+\epsilon(\mathcal Y-\Xi_h)\bigr)\,\partial(\lambda+\epsilon\Xi_h\lambda):
\]
of the tilt \(1_R\Xi_r\psi\) of item~(iv) of the preceding paragraph, the part \(-\Xi_h\) is the pull-back of the cut, and the rest is \(\mathcal Y\).
On smooth functions \(\mathcal A_b=2+\tfrac13(b\cdot\partial)^2+O(\lvert b\rvert^4)\), so \(\mathcal Y=\mathcal Y_0+O(\lvert b\rvert^3)\), with \(\mathcal Y_0v=2s\,a_S\,(b\cdot v)\) a multiplication that mixes the components.

(ii) \emph{The variable.} With \(\zeta=\theta_0a\), the gauge transformation is \(\delta a^\mu=-\{X^\mu,\lambda\}\) at the order of \(\mathcal Y_0\), and \(\tilde A=(1-\epsilon\mathcal Y_0)A\) is, to first order, the pull-back to the coordinates \(y\) of the variable of the paragraph on locality of the coupling on the replica cover in Section~\ref{sec:status-B}, formed with the bivector \((\partial X)\theta_0(\partial X)^{\mathrm T}\) of \(X\) in place of \(\theta_0\).
Then, for smooth \(\lambda\), \(\delta\tilde A=\partial\lambda\) up to \(O(\epsilon\lvert b\rvert^3)\), for every mode with \(b_2=0\).
The map \((A,E)\mapsto(\tilde A,(1+\epsilon\mathcal Y_0^{\mathrm T})E)\) is symplectic, and as a multiplication it commutes with \(1_R(J)\) for every \(R\), and to first order with the cut of item~(ii) of the third preceding paragraph.
At the order of \(\mathcal Y_0\), in \(\tilde A\) the invariant subalgebra and its centre at a cut are therefore those of the flat Gauss law, and at \(1_R(J)\) the centre is generated by the normal flux of \(\tilde E\), which in \(E\) is the flux along \(\tilde n=n+2\epsilon s\,(b\cdot n)\,a_S\); at that order the tilt of the centre at the fixed cut in item~(iv) of the preceding paragraph is this relabelling.
Since \(\mathcal Y_0\) commutes with \(1_R(J)\), it lies in the class of item~(iii) there, and that obstruction, which uses \(\lambda\) supported on a scale below \(2\lvert b\rvert\), holds also in \(\tilde A\): for such \(\lambda\), \(\delta\tilde A-\partial\lambda=\epsilon(\mathcal Y-\mathcal Y_0)\partial\lambda\) is not of order \(\epsilon\lvert b\rvert^3\), and the tilt at that scale is carried by \(\mathcal Y-\mathcal Y_0\).

(iii) \emph{The third term.} Take the deformed cut directly, as item~(i) of the preceding paragraph allows for every closed space.
In \(\tilde A\) the constraint does not depend on \(\epsilon\) at the order of \(\mathcal Y_0\), so the first-order change of the entropy of the invariant subalgebra with its centre, if it is differentiable, is the change of the state with the cut held fixed plus the change of the cut with the state held fixed, for magnetic modes as well, with no third term at that order.
In \(A\), with the state held fixed, the third term equals the change of the state \(\omega_0\circ\beta_\epsilon\), \(\beta_\epsilon\) the map above, at the flat Gauss law, minus the derivative of \(\tfrac12\ln\det\) of the Gram matrix of the \((1+\epsilon\mathcal Y_0)u_k\), with \(u_k\) an \(L^2\)-orthonormal basis of the centre: a change of the reference of the classical term.
The conditional term is not changed by the relabelling.

(iv) \emph{Its order in \(A\).} Where \(\partial R\) is the tangent plane and \(\mathcal Y_0\) is frozen, let \(Y\) be the symmetric part of \(\mathcal Y_0\).
Rotations about \(n\), the reflections, the vanishing for \(Y\) a multiple of \(1\), which leaves the range of \(D_\epsilon\) unchanged, and for antisymmetric \(\mathcal Y_0\), which rotates the components of the componentwise vacuum, give the third term per unit area as
\[
  \alpha\,\epsilon\,\bigl(\operatorname{tr}Y-3\,n\cdot Yn\bigr)
  =2\alpha\,\epsilon\,s\,\bigl(a_S\cdot b-3(a_S\cdot n)(b\cdot n)\bigr).
\]
On a lattice normal to \(\partial R\), with continuous tangential momenta and the componentwise vacuum, \(\alpha\) is about \(0.0073\) and \(0.0084\) times the inverse square of the lattice spacing in two discretisations of the cut, with the classical part dominant and the conditional part of either sign.
The two terms of (iii) are each of the order of the volume and cancel to this boundary term.
So in \(A\) the third term is an area term, of order \(\LUV^2\) by dimension and nonzero in these lattice computations, while in \(\tilde A\) it vanishes at the order of \(\mathcal Y_0\); the difference is the reference of the classical term and the expression of the state.

(v) \emph{The edge sector.} In \(\tilde A\) the Gauss charge of the paragraph on locality of the coupling on the replica cover is the flux through the boundary of the deformed cut, so, under the inputs recorded there, the edge sector enters with that boundary, and its \(U(1)\) edge, Kabat and holonomy readings remain one term: the relabelling supplies none.
The part \(\mathcal Y-\mathcal Y_0\), of order \(\lvert b\rvert^3\) on smooth functions, is a Moyal correction; its commutator with \(1_R(J)\) lives on the segments that cross \(\partial R\), with a weight constant along each, and its form on smooth test functions is of order \(\lvert b\rvert^2\), the order-\(\lvert b\rvert\) terms cancelling.

These are exact identities in (i), identities and a reduction at the order of \(\mathcal Y_0\) in (ii) and (iii), a symmetry statement with lattice computations in (iv), and in (v) a statement under the inputs of the paragraph on locality of the coupling on the replica cover, with a symbolic expansion.
They do not construct \(\omega_\epsilon\) in either variable, fix the reference of the classical term, compute the part \(\mathcal Y-\mathcal Y_0\) at the cutoff or with the proper-time limits, or include the background electric field in the constraint.
They do not treat \(b_2\neq0\), several Fourier components or orders beyond the first, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

(The block is byte-identical to `payload_src_appH_r2.tex`: sha1 `08b8edcc9c07ee155720d66f4143a59b430b283a`, 6516 B, LF. The CRLF payload is `payload_appH_r2.crlf.tex`.)

- **Stale passages elsewhere:** 214's closer remains literally true, so it is not edited.
- **Ledger wording:** I adopt the reviewer's 215 line unchanged. It already says "at the order of Y_0" and "214 (iii)'s exact obstruction persists there through Y-Y_0 at scale |b|", and it omits the withdrawn headline.

## Verification scripts

**`verify_301.py`** (from r1, unchanged): S1-S7 and L1-L5. I re-ran it this round in both modes. The outputs are byte-identical (`cmp`) to `verify_301.out` and `verify_301_offdef.out`.

**`verify_301_F1.py`** (new; S8, for F1).
- **Setup:** a constant-block `theta_0`; `q_1 = 0`, so `b_2 = 0`; and a `C^2` bump `lam = (1 - |y-c|^2/rho^2)^3` with `rho < |b|` (diameter `< 2|b|`).
- **Runs:** three scales of `|b|`, and two diameter ratios, one below `|b|` and one in `(|b|, 2|b|)`.
- **Checks:**
  - `Y_0 d lam = 0` exactly at the centre `c - b`.
  - `Y d lam` equals `s a_S lam(c) != 0`, and agrees with the shift difference. It is computed by quadrature of the segment integral, not by the FTC shortcut.
  - `d lam = 0` on sampled points of `(B - b) \ B`.
  - `d lam = 0` on all of `B - b` when diam `< |b|`. For `|b| < diam < 2|b|`, `d lam` is nonzero somewhere on `B - b` (the R2 line).
  - `(Y - Y_0) d lam` at `c - b` is independent of `|b|`, so it is not `O(|b|^3)`.
- **Teeth:**
  - With diameter `> 2|b|`, `Y_0 d lam != 0` at `c - b`.
  - For a smooth `lam` at scale `L >> |b|`, the ratio `|(Y - Y_0) d lam| / |Y_0 d lam|` scales exactly as `|b|^2` (ratio 4.000 when `|b|` is halved). So the order-1 result at scale `< 2|b|` is a property of the scale, not of the code.

**`make_payload_r2.py`.**
- Builds the r2 source from the r1 source (pinned sha1) by the 8 replacements, asserting each exactly once.
- Runs the kit guards with all their positive controls.
- Runs its own guards, each with a positive control: backslash survival, escape-prone commands, status/process tokens, number provenance, verify output (r1 and S8) and F1 wording.
- Splices the payload and recomputes POST by slicing.

Reproduction pack (from the repo root):

```
python scripts/payload_kit.py selftest
python proposals/301-a-third-term-order/verify_301.py              -> identical to verify_301.out (ALL PASS; alpha 0.0073, 0.0084)
python proposals/301-a-third-term-order/verify_301.py --offdef     -> identical to verify_301_offdef.out
python proposals/301-a-third-term-order/verify_301_F1.py           -> verify_301_F1.out        (29 PASS lines, ALL PASS)
python proposals/301-a-third-term-order/verify_301_F1.py --offdef  -> verify_301_F1_offdef.out (29 PASS lines, ALL PASS)
python proposals/301-a-third-term-order/make_payload_r2.py         -> make_payload_r2.out
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/301-a-third-term-order/appH-microscopic-proofs-spliced-r2.tex --probe "is not of order"
```

Expected invariants:
- **S8:** `Y_0 d lam = 0` (an exact zero), and `|Y d lam| / |s| = |a_S|` at every `|b|` scale.
- **Tooth 2:** ratio 4.000.
- **INS:** `9a8d1f26fff806152f2b58a7c380aa22e94bf2c5` / 6559 B.
- **POST:** `e23308cfbee821b4166329eeada55eaffda6d512` / 1723546 B (= 1716987 + 6559).

Hashes:
- `verify_301_F1.py`: `14826a1079dc6791ac1cdac17ac06675a6f12e2a`
- `make_payload_r2.py`: `77f793cf5f455384bea0a38fec35316554c3c42a`
- r2 LF source: `08b8edcc9c07ee155720d66f4143a59b430b283a`

```
# make_payload_r2.out
r1 source 0c438b407b306aa9c907314be9a74d0f2f2e7772 5846 B; review snippets 1, 2+4, 3, 5, 6 and researcher snippets 7, 8 applied exactly once each
CTRL-FIRED snippet-uniqueness
source 08b8edcc9c07ee155720d66f4143a59b430b283a 6516 B
PRE a217fd3e3768aa8c92cfea892fd32d8f7759d426 1716987 B
anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
CTRL-FIRED anchor-uniqueness
anchor context: preceded directly by the item-214 Gauss-law paragraph (no other paragraph in between)
CTRL-FIRED anchor-context
pinned token counts: \ref=2, \eqref=0, \cite=0, \mathcal=31, \Xi=6, \partial=12, \epsilon=19, \LUV=1
payload guards: CLEAN
CTRL-FIRED bom
CTRL-FIRED bare-lf
CTRL-FIRED bare-cr
CTRL-FIRED control-byte
CTRL-FIRED double-blank
CTRL-FIRED trailing-ws
CTRL-FIRED label:no-such-label-kit
CTRL-FIRED display-balance
CTRL-FIRED inline-balance
CTRL-FIRED brace-balance
CTRL-FIRED long-inline
CTRL-FIRED non-ascii
CTRL-FIRED start
CTRL-FIRED closer
CTRL-FIRED closer-count
CTRL-FIRED closure-claim
CTRL-FIRED process-language
CTRL-FIRED cite:NoSuchKeyKit1999
CTRL-FIRED new-label
CTRL-FIRED escape-tail
CTRL-FIRED inline-split
CTRL-FIRED double-backslash-cmd
CTRL-FIRED orphan-name
CTRL-FIRED token-count:\ref
refs: sec:status-B (x1), ass:emergent-op (x1); labels verified by the kit label guard
backslash-survival: CLEAN
CTRL-FIRED backslash-survival
escape-prone commands survive; CTRL-FIRED escape-prone
status/process tokens: CLEAN
CTRL-FIRED status-tokens
CTRL-FIRED process-tokens
numbers in payload: [b'0', b'0.0073', b'0.0084', b'1', b'12', b'13', b'2', b'3'] ; unlisted: []
CTRL-FIRED number-provenance
verify outputs (default, off-default): ALL PASS, every PASS line relied on present; alpha values match payload
CTRL-FIRED verify-output
F1 outputs (default, off-default): ALL PASS, S8 zero/nonzero, scaling and both teeth present
CTRL-FIRED F1-output
F1 wording: old reason removed, class statement and scale statement present, order scoping x4
CTRL-FIRED F1-wording
INS 9a8d1f26fff806152f2b58a7c380aa22e94bf2c5 6559 B
POST e23308cfbee821b4166329eeada55eaffda6d512 1723546 B (= PRE + INS, recomputed by slicing)
insertion line 3018

# cert-r2.log
compile certificate (cert): out-of-repo copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphics
e23308cfbee821b4166329eeada55eaffda6d512 chapters/appH-microscopic-proofs.tex (1723546 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 686 pages, 4784731 bytes
probe 'is not of order': 1
probe 'of order |b|': 11
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

The second probe (`of order |b|`) tells us nothing, because the phrase also occurs elsewhere in the book. The first probe is unique.

**Right margin.** Snippet 1 adds inline math. The cert reports 0 Overfull boxes in total (none above 2pt), so no display or `\allowbreak` was needed.

## Decisions Taken

- **Snippets 1-6 applied verbatim.** I re-derived them and found no error. The review's sentence "on B−b, ∂λ=0" is exact only for diameter `< |b|`. That point is recorded and tested (S8, R2 line), but it does not appear in any snippet text, so no snippet edit is needed.
- **Snippets 7 and 8 added (mine).** They put the smooth-function scope on the two remaining `|b|^3` statements.
  - Reason: after snippet 1, the unqualified "`deltaA~ = d lam` up to `O(eps |b|^3)`" contradicts snippet 1 within the same item.
  - Rejected: leaving them because the review did not flag them. That would leave an internal inconsistency.
- **Headline.** The r1 headline is withdrawn. The positive result is now stated at the order of `Y_0`. The persistence of 214 (iii) at scale `|b|` is promoted to the Result, so that it routes avenue 2.
- **Verify layout.** S8 is in a new script. The r1 script and its outputs stay pinned and byte-identical.

## Milestone assessment

Routine. At the order of `Y_0`, the package identifies 214 (iv)'s tilt with the change to B's own variable. It also records that 214 (iii)'s obstruction persists at scale `|b|`. No critical-path step is derived. Not a breakthrough candidate.

## Status-label recommendation

- **Critical-path set** (Chapter 17 and the ledger): A, B, C, D1, E, F, G-derived, N.
- **A** stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No change is recommended.

## Author decision needed

None. The double-counting question is recorded as in r1: noted, not decided, and absent from the payload.

## Remaining open step

For this mode class, the first sub-problem of route (b) still needs:
- `omega_eps` in `A~`;
- the reference of the classical term, from the matrix theory;
- `[Y - Y_0, 1_R(J)]` in B's proper-time scheme, which is where 214 (iii)'s exact obstruction lives in `A~`;
- `b_2 != 0`, several modes and higher orders;
- the background-electric term.

The second sub-problem, identification with `H_D`, is untouched. `ass:dictionary` is not used and not derived.

## Special instructions for the gatekeeper

- **Snippets 7 and 8 are mine,** not from review `301-r1`. Each adds "on smooth functions" or "for smooth `lam`" to an `O(|b|^3)` statement. Please check them.
- **The payload must not be read as either of these withdrawn claims:**
  - "no third term in `A~`" beyond the order of `Y_0`;
  - "214 (iv)'s third term is not an area term".
- **Re-run `verify_301_F1.py` at off-default values**, e.g. other diameter ratios in `(0, 1)` and other scales. For every ratio `< 1` the zero at `c - b` must be exact. For ratio `> 1` it must fail (the tooth).
- **Integrator:**
  - re-hash PRE (`a217fd3e…` / 1716987);
  - do the canonical splice of `payload_appH_r2.crlf.tex` before the unique full Missing-step anchor;
  - verify POST (`e23308cf…` / 1723546);
  - run `build_check.py`;
  - edit nothing else.
