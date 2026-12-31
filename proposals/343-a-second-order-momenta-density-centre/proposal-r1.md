# Proposal 343-a-second-order-momenta-density-centre, round 1

## Result

One additive manuscript paragraph, plus a 45-check symbolic verification and an
out-of-repo compile certificate, recording the **second-order dressed derivative,
induced density, centre and gauge (orbit) covariance** of the Darboux-class
Presentation-A lift. Everything below is verified exactly on polynomial data by
`verify_343_r1.py` (45 checks, `EXIT 0`) and compiles with no new Overfull \hbox above
2pt (`output_cert_343_r1.txt`, `CERT PASS`). The established results are:

1. **All-orders anti-self-adjointness.** The flux vector of the dressed gauge
   derivative \(\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta\),
   \(X_\epsilon^{\mu\beta}=\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\), is
   divergence-free at every order in \(\epsilon\):
   \(\operatorname{div}X_\epsilon^\mu=\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta
   \sigma^\mu\equiv0\), the antisymmetric \(\theta_0\) against the symmetric Hessian of
   \(\sigma^\mu\). Hence the dressed derivative is **exactly** anti-self-adjoint against
   the flat density, \((\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu
   \partial_\beta)^*=-\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu
   \partial_\beta\). This refines the corpus first-order record's vanishing
   \(\operatorname{div}V=0\) to an identity of every order.
2. **Boundary-flux corrections.** \(X_\epsilon^\mu\cdot n=\theta_0^{\mu\beta}n_\beta
   +\epsilon\,\theta_0^{\alpha\beta}(\partial_\alpha v_1^\mu)n_\beta
   +\epsilon^2\theta_0^{\alpha\beta}(\partial_\alpha h^\mu)n_\beta+O(\epsilon^3)\).
3. **The centre identification is density-sensitive.** Against a density \(\rho\) the
   adjoint is \(-\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta
   -\mathrm i X_\epsilon^\mu\cdot\nabla\rho/\rho\). Against the cut Jacobian density
   \(J_\epsilon=1-\epsilon\operatorname{div}v_1+O(\epsilon^2)\) this adds the bulk term
   \(\tfrac{\mathrm i\epsilon}{2}\theta_0^{\mu\beta}\partial_\beta(\theta_0F)\)
   (\(F=dA\)), generally nonzero — a double-\(\theta_0\) contraction that the single
   antisymmetry-against-Hessian mechanism does not cancel; against the graph density it
   is \(O(\epsilon^2)\).
4. **Gauge (orbit) covariance** under \(G\mapsto G+\lambda\) (with \(A\) fixed):
   \(\delta h^\mu=\mathrm i\theta_0^{\mu\alpha}[A_\alpha,\lambda]_\star
   -\tfrac{\mathrm i}{2}([w^\mu,\lambda]_\star+[(\theta_0\partial\lambda)^\mu,G]_\star
   +[(\theta_0\partial\lambda)^\mu,\lambda]_\star)\); \(\operatorname{div}(\theta_0
   \partial\lambda)=0\); and the Poisson part of \([(\theta_0\partial\lambda)^\mu,
   \lambda]_\star\) is a total divergence.

**Corrected planning error (recorded for integrity).** The compacted round-1 plan carried
a claimed "second-order bulk obstruction \(O^\mu=\theta_0^{\alpha\beta}\partial_\alpha
\partial_\beta h^\mu\neq0\)". Re-derivation before encoding showed this is **false**:
\(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta\equiv0\) for any symbol, so
\(\operatorname{div}X_\epsilon^\mu\equiv0\) at all orders and there is no such bulk
obstruction. The genuine second-order centre data are items 1–3 above. The proposal text
contains **no** "bulk obstruction" claim.

Nothing here closes Problem A; it remains OPEN.

## Target and status

**Problem.** Problem A (`sec:status-A`, `chapters/appH-microscopic-proofs.tex` L12–24).

**Current ledger (verbatim, L16–17).** "Status: OPEN. Priority: CRITICAL PATH for the
matrix-derived label. Completion: PROGRAMME CONDITIONAL."

**Original target (Problem A item of `sec:ch17-done`).** Assumption~\ref{ass:dictionary}
derived, **or** the chains of the other critical-path problems re-derived without
invoking it. Neither is achieved; the general matrix-to-modular map — a sub-problem of
the second route for the chains that use the algebra of Definition~\ref{def:rhoD} —
remains unproved.

**This package's slot: route (b) sub-problem 1** (Missing step, L3896–3899):
"constructing that algebra on nonconstant backgrounds, with its slice, canonical
momenta, state and centre". The slice was fixed by 340, the cut by 342; **343 extends
the canonical-momenta (dressed derivative), induced-density and centre clauses, and the
gauge covariance, to second order.** The **state** and the **error-controlled
identification** with \(H_D\) or \(U_{\mathrm{ent}}\) are **not** addressed.

**Classification of the package.** The second-order refinements are **DERIVED** (exact
symbolic verification on polynomial data); the overall problem stays **PROGRAMME
CONDITIONAL** — nothing is closed, no scope is reduced.

**Dependencies (all in the current tree).** 340 (second-order symbol remainder
\(\sigma=y+\epsilon v_1+\epsilon^2v_2\), \(h\), slice graph); 341 (operator identity);
342 (cut relabelling, pullback density, boundary transport — integrated; current tree
`==` `appH-spliced-342-r1.tex`); the orbit-covariance paragraph (L3636–3700: first-order
dressed centre, \(\operatorname{div}(\theta_0b)=\tfrac12\theta_0F\),
\(\operatorname{div}(\theta_0\partial\lambda)=0\), formal adjoint
\(-\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta-\mathrm
i\epsilon\operatorname{div}V\)); the constant-block centre theorem; the dressing record.

## Source reading

**Digest + targeted reads.** The working tree is permanently dirty, so
`make_digest --check` is vacuous here; every anchor-critical pin was re-hashed against
live bytes before use. Passes read in full this session: Problem A ledger label
(L12–24); orbit-covariance paragraph (L3636–3700); 340 second-order symbol remainder
paragraph (L3702–3760); 342 second-order cut paragraph (ends L3884); Missing step
(L3886–3916). Live pin re-verified: `chapters/appH-microscopic-proofs.tex` =
1,838,483 B, sha1 `e3f7549eb2f5ee9b3bf5e27c771168937a14c566`, 11,202 CRLF, 0 bare LF;
this equals `proposals/342-a-second-order-cut/appH-spliced-342-r1.tex` (342 integrated).
No unreadable files; no full scan claimed.

## Research and reasoning

**Setup (340/corpus conventions).** Presentation-A lift \(X^\mu=x^\mu+\epsilon\theta_0
^{\mu\alpha}A_\alpha\), selected Darboux tuple \(Y=e^{\mathrm i\epsilon G}xe^{-\mathrm
i\epsilon G}\), \(b=A-\partial G\), \(w^\mu=(\theta_0\partial G)^\mu\),
\(E=\exp_\star(\mathrm i\epsilon G)\), and
\(\sigma^\mu=E^{-1}\star X^\mu\star E=y^\mu+\epsilon v_1^\mu+\epsilon^2v_2^\mu+O(\epsilon^3)\)
with \(v_1=\theta_0b\), \(v_2=h=\mathrm i\theta_0^{\mu\alpha}[A_\alpha,G]_\star
-\tfrac{\mathrm i}{2}[w^\mu,G]_\star\). The Moyal ordering is pinned by the corpus
identity \(b=A-\partial G\) (check A0 refutes the opposite ordering).

**Section A (convention pinning, 2D + 4D).** \([y^\mu,G]_\star=\mathrm i(\theta_0
\partial G)^\mu\) exactly (A1); \(\sigma=y+\epsilon\theta_0b+\epsilon^2h\) on two
witnesses (A2); the dressed derivative is exact for \(\deg\sigma\le2\) and its Moyal tail
is nonzero at \(\deg\sigma=3\) (A3, A3t tooth \(-\tfrac{3\mathrm i}{2}\)).

**Section B (slice, tilt, graph density).** The slice graph height \(\phi_1=-g|_\Pi\),
\(\phi_2=(g\partial_sg-h^s)|_\Pi\) (B1, 340 record); the second-order tilt identity
(B2a–c) and the graph density \(w_\epsilon=1+\tfrac12\epsilon^2|\nabla\phi_1|^2|_\Pi
+O(\epsilon^3)\) with vanishing \(\epsilon^1\) term (B3a–c, teeth B3t); density
rescaling preserves the pairing (B4); 2D even data give \(\phi_2=0\) (B5, 340
rank-two vanishing).

**Section C (relabelling Jacobian, 342 replication).** \(\det\nabla G_\epsilon
=1-\epsilon\operatorname{div}v_1+\epsilon^2[\operatorname{div}u_2+\tfrac12((\operatorname{
div}v_1)^2-\operatorname{tr}((\nabla v_1)^2))]+O(\epsilon^3)\) (C1a,b);
\(G_\epsilon\) is the inverse of \(F_\epsilon\) (C3); canonicity
\(\operatorname{div}(\theta_0b)=\tfrac12\theta_0F\) (C2, corpus L3657); the 342 pullback
coefficients \(-\operatorname{div}(\mu v_1)\) and \(\operatorname{div}W\) (C4a,b, with the
review enhancement \(p_2=\operatorname{div}W\)); the auxiliary identity
\(\operatorname{div}[(v_1\cdot\nabla)v_1]=\operatorname{tr}((\nabla v_1)^2)
+(v_1\cdot\nabla)(\operatorname{div}v_1)\) (C5). Two implementation bugs were caught and
fixed before these checks were trusted: a composition helper, and sympy's sequential
`.subs()` (replaced by single-pass `.xreplace()`), the latter being the sole cause of an
earlier C4b failure.

**Section D (centre — the corrected analysis).** With
\(D_\epsilon^\mu=\mathrm i X_\epsilon^\mu\cdot\nabla\), \(X_\epsilon^{\mu\beta}=\theta_0
^{\alpha\beta}\partial_\alpha\sigma^\mu\):
- D1a–c, D1t: \(\operatorname{div}X_\epsilon^\mu=\theta_0^{\alpha\beta}\partial_\alpha
  \partial_\beta\sigma^\mu=0\) at \(\epsilon^0,\epsilon^1,\epsilon^2\) (and, the mechanism
  being order-independent, at every order). **This is the correction to the round-1 plan**:
  the \(\epsilon^2\) coefficient is \(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta
  h^\mu=0\), not a nonzero obstruction.
- D2, D2b: the pointwise total-divergence identity \(g(Df)+f(Dg)+\mathrm i(\operatorname{div}
  X)fg=\mathrm i\partial_\beta(X^\beta fg)\), hence \((D_\epsilon^\mu)^*=-D_\epsilon^\mu\)
  exactly against the flat density.
- D3a–c: the flux series \(X_\epsilon^\mu\cdot n\) with symbolic normals; the \(\epsilon^2\)
  coefficient \(\theta_0^{\alpha\beta}(\partial_\alpha h^\mu)n_\beta\) is new.
- D4: the density-weighted adjoint identity, stated in the polynomial \(\rho\)-weighted
  form \(\rho g(Df)-f[\rho(D)^*_\rho g]=\mathrm i\partial_\beta(\rho X^\beta fg)\) (the
  \(1/\rho\) is cleared by multiplying through by \(\rho\); an earlier inline form failed
  only because `expand` does not cancel \(1/\rho\), `simplify`/`cancel` confirming the
  identity).
- D5, D5b: against the cut Jacobian density the correction
  \(\theta_0^{\mu\beta}\partial_\beta(\operatorname{div}v_1)\) is generally nonzero — on
  the 4D witness it equals \((-2,0,0,0)\) — while the flat correction \(\operatorname{div}
  X_\epsilon=0\). The difference is the density gradient.

**Section E (gauge/orbit covariance).** Orbit shift \(G\mapsto G+\lambda\), \(A\) fixed
(orbit-covariance paragraph): E1 verifies \(\delta h\) against the direct expansion
\(h(G+\lambda)-h(G)\) (exact star-bilinearity); E1t teeth; E2 \(\operatorname{div}(\theta_0
\partial\lambda)=0\); E4a the first-order slice-height shift \(+(\theta_0\partial\lambda)^s
|_\Pi\) (corpus orbit covariance); E4b the exact second-order IFT-coefficient shift
\([\partial_s(g\,\delta g)+\delta g\,\partial_s\delta g-\delta h^s]|_\Pi\), reducing to
\(\partial_s(g\,\delta g)-\delta h^s\) modulo \(O(\lambda^2)\) (the round-1 note had a
sign ambiguity on \(\partial_s(g\,\delta g)\); the verified sign is **plus**); E5 the
total-divergence identity for the Poisson part of \([(\theta_0\partial\lambda)^\mu,
\lambda]_\star\), the \(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta\lambda\) term
dropping.

**Comparison with the original target.** The package supplies second-order
derivation-grade data for the momenta/density/centre clauses of route (b) sub-problem 1
and its gauge covariance. It does **not** construct the state, does **not** perform the
error-controlled identification with \(H_D\) or \(U_{\mathrm{ent}}\), does **not** derive
Assumption~\ref{ass:dictionary}. The identification gate (route (a)/`ass:dictionary`) is
author-held and untouched; the reading-question (S)/(H3) clause is a different object and
is not touched.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | \(\operatorname{div}X_\epsilon^\mu=\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta\sigma^\mu\equiv0\) at all orders | established identity (symbolic, D1a–d) |
| 2 | \((D_\epsilon^\mu)^*=-D_\epsilon^\mu\) exactly against flat density | established (D2, D2b) |
| 3 | Flux corrections at \(\epsilon^1,\epsilon^2\) | established (D3a–c) |
| 4 | Density-weighted adjoint \(-D_\epsilon-\mathrm iX_\epsilon\cdot\nabla\rho/\rho\) and its pointwise identity | established (D4) |
| 5 | Jacobian-density correction \(\tfrac{\mathrm i\epsilon}{2}\theta_0\partial(\theta_0F)\) generally nonzero | established on a witness (D5); "generally" = double-\(\theta_0\) structure, vanishes for constant \(F\) |
| 6 | Graph-density correction is \(O(\epsilon^2)\) | established (B3 + D5 structure) |
| 7 | Orbit-covariance \(\delta h\) formula | established exact star identity (E1) |
| 8 | \(\operatorname{div}(\theta_0\partial\lambda)=0\) | established (corpus + E2) |
| 9 | Slice-height orbit shifts (first and second order) | established (E4a,b) |
| 10 | Total-divergence identity for the Poisson part of \([(\theta_0\partial\lambda)^\mu,\lambda]_\star\) | established (E5) |
| 11 | The round-1 "bulk obstruction \(O^\mu\neq0\)" | **refuted** (it is identically zero) |
| 12 | Non-closure of Problem A; state and identification not addressed | scope statement (not a derivation) |
| 13 | Physical significance of the density-dependent bulk term for the Gauss-law centre | **conjecture/mechanism** — not derived here |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. **Purely additive** — one paragraph, no
existing text removed or replaced.

**Anchor (verified unique, count 1, PRE line 3886).** The two-line "Missing step." stem;
the stem `\paragraph{Missing step.}` alone occurs nine times, so the splice uses stem +
first body line:

```latex
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

The payload is spliced **before** this anchor (canonical `splice_before`), i.e. it is
inserted after the 342 second-order cut paragraph (which ends "…its completion PROGRAMME
CONDITIONAL." at PRE line 3884) and before "Missing step." The anchor is preceded by a
CRLF blank line, and the payload ends with a blank line, so the join preserves the
blank-line separation. `splice_before` asserts `len(post)=len(pre)+len(payload)`,
`post.count(anchor)==1`, `post.count(payload)==1`, and recomputes POST by slicing.

**Payload** (`payload_src_343_r1.tex`, normalized to CRLF; 3,330 B; INS sha1
`ea2d0f99578d426a372b99e72779177c3ddf746a`):

```latex
\paragraph{The second-order dressed derivative, induced density and centre of the
Darboux-class lift (derived; bounded).}
Keep the notation of the paragraph on the second-order symbol remainder of the
Darboux-class lift: \(\sigma^\mu=y^\mu+\epsilon v_1^\mu+\epsilon^2v_2^\mu+O(\epsilon^3)\),
with \(v_1=\theta_0b\) and \(v_2=h\). The dressed gauge derivative of the orbit
covariance paragraph, at second order, is \(\mathrm i\,\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\,\partial_\beta\),
with flux vector \(X_\epsilon^{\mu\beta}=\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\).
Then
\[\operatorname{div}X_\epsilon^\mu=\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta\sigma^\mu=0\]
at every order in \(\epsilon\): the antisymmetric \(\theta_0\) is contracted with the
symmetric Hessian of \(\sigma^\mu\). The dressed derivative is therefore exactly
anti-self-adjoint against the flat density, its formal adjoint being the same
operator with a minus sign; this refines the first-order vanishing
\(\operatorname{div}V=0\) of the orbit covariance paragraph to an identity of every
order. The boundary flux is not constant:
\[
X_\epsilon^\mu\cdot n=\theta_0^{\mu\beta}n_\beta+\epsilon\,\theta_0^{\alpha\beta}(\partial_\alpha v_1^\mu)n_\beta+\epsilon^2\,\theta_0^{\alpha\beta}(\partial_\alpha h^\mu)n_\beta+O(\epsilon^3).
\]
The centre identification is density-sensitive. Against a density \(\rho\) the formal
adjoint is the dressed derivative with a minus sign, plus
\(-\mathrm i\,X_\epsilon^\mu\cdot\nabla\rho/\rho\). Against the cut Jacobian density
\(J_\epsilon=1-\epsilon\operatorname{div}v_1+O(\epsilon^2)\) this adds the bulk term
\[\mathrm i\epsilon\,\theta_0^{\mu\beta}\partial_\beta(\operatorname{div}v_1)=\tfrac{\mathrm i\epsilon}{2}\,\theta_0^{\mu\beta}\partial_\beta(\theta_0F),\qquad F=dA,\]
which is generally nonzero: it carries two factors of \(\theta_0\), and the single
antisymmetry-against-Hessian mechanism that kills \(\operatorname{div}X_\epsilon\)
does not cancel it. Against the graph density of the one-particle space the
correction is \(O(\epsilon^2)\). The second-order Gauss-law centre therefore depends
on which density the smearing uses. Under the orbit shift \(G\mapsto G+\lambda\) the
second-order symbol moves by
\[\delta h^\mu=\mathrm i\,\theta_0^{\mu\alpha}[A_\alpha,\lambda]_\star-\tfrac{\mathrm i}{2}\bigl([w^\mu,\lambda]_\star+[(\theta_0\partial\lambda)^\mu,G]_\star+[(\theta_0\partial\lambda)^\mu,\lambda]_\star\bigr),\]
with \(\operatorname{div}(\theta_0\partial\lambda)=0\), and the Poisson part of
\([(\theta_0\partial\lambda)^\mu,\lambda]_\star\) is the total divergence
\[\mathrm i\,\theta_0^{\mu\gamma}\partial_\alpha\bigl[\theta_0^{\alpha\beta}(\partial_\gamma\lambda)(\partial_\beta\lambda)\bigr].\]
These second-order refinements of the dressed derivative, the induced density and the
centre do not construct the state prepared by the background dynamics, the bare
electric centre, general non-Darboux backgrounds, the order-\(\epsilon^3\) symbol,
the identification sub-problem of the missing step, or Assumption~\ref{ass:dictionary},
and they close nothing in Problem~A. This second-order centre and density
determination leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and
its completion PROGRAMME CONDITIONAL.
```

**Kept unchanged:** every existing sentence. The 342 paragraph's scope clause ("the
momenta, the state and the centre are not extended beyond first order") is a statement
about the 342 package and is **not** edited; 343 is a subsequent, separate paragraph that
supplies that extension. The two read as a chronological progression (each paragraph
bounds its own scope), as 340→341→342 already do. Flagged for the gatekeeper (see below).

**Stale passages elsewhere:** none replaced. The only cross-passage interaction is the
342 scope clause above, recorded rather than edited.

**No new labels, no `\cite`.** The single `\ref{ass:dictionary}` is an existing label
(ch03). No `\label` is introduced.

## Verification scripts

All under `proposals/343-a-second-order-momenta-density-centre/`. Reproduction pack —
run from the repository root.

**1. Symbolic verification.** `verify_343_r1.py` (Sections A–E, 45 checks).

```
python -I proposals/343-a-second-order-momenta-density-centre/verify_343_r1.py
```

Expected invariant output (last two lines): `ALL CHECKS PASS (45 checks)` and `EXIT 0`;
`grep -c '^FAIL'` on stdout returns `0`. Key invariants to re-check: D1c
(`div X_eps` \(\epsilon^2\) coefficient `= 0`, the corrected statement), D5
(`theta_0 d(div v_1) = ['-2','0','0','0']`, nonzero teeth), E1 (`delta h` identity), E4b
(second-order slice shift). Verbatim stdout: `output_verify_343_r1.txt`.

**2. Payload generation + hygiene guards.** `make_payload_343_r1.py` (payload_kit).

```
python -I proposals/343-a-second-order-momenta-density-centre/make_payload_343_r1.py
```

Expected: `SELFTEST PASS`; `PRE sha1 e3f7549eb2f5ee9b3bf5e27c771168937a14c566 1838483 B
-- pin OK`; `payload guards: CLEAN`; all 22 `CTRL-* FIRED`; `POST sha1
a6488e6fc6a06fc63c1ee5874bcf66b7e50eee2d 1841813 B`; `GENERATE OK`. Writes
`appH-spliced-343-r1.tex`. Verbatim: `output_payload_343_r1.txt`.

**3. Out-of-repo compile certificate** (scratch dir outside the repository).

```
python -I scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/appH-microscopic-proofs.tex=proposals/343-a-second-order-momenta-density-centre/appH-spliced-343-r1.tex \
  --probe "which density the smearing uses"
```

Expected: `CERT PASS`; `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` (the single
0.245pt box is pre-existing in the baseline; 342's certificate reports the same), so the
payload adds **no** Overfull \hbox above 2pt; undefined references/citations 0; probe
found; `git diff --check rc=0`. Verbatim: `output_cert_343_r1.txt`.

The kit checks mechanics only (parameter coverage, off-default values and the
mathematics' counterexample teeth are this proposal's job): the D/E teeth checks above
are the mathematical controls.

## Decisions Taken

All choices below change no status/priority/completion label, no Chapter 17 scope, no
critical-path set and no core assumption; they favour the NAMCG infrared / full-GR
derivation by advancing the route (b) sub-problem 1 momenta/density/centre clauses with
derived data.

1. **Encode and verify Section E rather than ship it unverified.** A proposal asserting an
   unverified gauge-covariance result would violate the evidentiary rules; encoding the
   recorded orbit-covariance formulas into sympy and running them is completing the
   verification tool, not re-deriving. All four E checks pass.
2. **Corrected the round-1 "bulk obstruction" error before encoding.** The compacted plan's
   \(O^\mu=\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta h^\mu\neq0\) is false
   (\(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta\equiv0\)). The proposal records the
   corrected all-orders anti-self-adjointness + density-dependence instead, and the
   correction is flagged in Result and Claim classification (#11). Rejected alternative:
   carrying the obstruction claim forward.
3. **Cleared the \(1/\rho\) in D4** by stating the density-weighted adjoint identity in the
   polynomial \(\rho\)-weighted form; `expand` alone does not cancel \(1/\rho\) (a coding
   artefact, not a mathematical failure — `simplify`/`cancel` confirm the identity).
4. **Omitted the round-1 E3 sub-calculation** \(\Delta r_2=\operatorname{div}\delta h+
   \operatorname{tr}(\nabla v_1\cdot K)-\tfrac12\operatorname{tr}(K^2)\): the definition of the
   quantity \(r_2\) it varies was not recoverable from the compacted context, and inventing
   it would violate "do not invent". The payload's gauge-covariance content
   (\(\delta h\), \(\operatorname{div}(\theta_0\partial\lambda)=0\), total divergence) is
   complete without it; the omission is recorded under Remaining open step. Rejected
   alternative: reconstructing \(r_2\) by guesswork.
5. **Headline = the density-dependence of the second-order centre** (Section D), with gauge
   covariance (Section E) as supporting, because the Jacobian-density correction is the
   consequential new second-order structural finding.
6. **Placement** before "Missing step." (after 342), the natural continuation; 342's text is
   not edited (proposal-only, minimal-additive rule).
7. **Closer token** chosen as a single-source-line fragment (mechanical guard compliance).

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger fires. The package is derivation-grade data for a
named missing step (route (b) sub-problem 1's momenta/density/centre clauses), not a closed
critical-path step and not a missing link closed without new inputs. It does not derive
Assumption~\ref{ass:dictionary}, does not construct the state, and does not perform the
identification. The identification gate (route (a)/`ass:dictionary`) is author-held and
untouched.

## Status-label recommendation

**None.** Problem A remains OPEN, CRITICAL PATH for the matrix-derived label, completion
PROGRAMME CONDITIONAL (ledger L16–17). No label change is warranted; none is made. The
package adds derived second-order data without closing anything.

## Author decision needed

**None.** No core change, no scope reduction, no label change. The identification gate
(route (a)/`ass:dictionary`) remains author-held and is not touched by this package.

## Remaining open step

To close route (b) sub-problem 1 — and thereby advance Problem A — the remaining pieces
are, in order:

1. **The state** prepared by the background dynamics on the nonconstant background
   (the one-particle data of 343 are kinematic; the state is not constructed).
2. **The error-controlled identification** of the algebraic inclusion generated by \(K_0\)
   (or of \([\hat X,\Phi]\)) with the modular Hamiltonian \(H_D\) of a causal diamond, or
   with \(U_{\mathrm{ent}}[I(A:B)]\), for the general (non-quadratic) matrix model before
   the composite metric is defined.
3. **The overarching target:** derive Assumption~\ref{ass:dictionary} (route (a)) or
   re-derive the other critical-path chains without it (route (b)).

Within 343's own scope, the open refinement is the **second-order gauge covariance of the
induced density** (the round-1 \(\Delta r_2\) calculation), not grounded this round; the
first-order orbit-invariance \(\operatorname{div}(\theta_0\partial\lambda)=0\) and the
\(\delta h\) variation of the symbol are established.

## Special instructions for the gatekeeper

- **Scope limits.** The payload records second-order refinements only. It must not be read
  as closing Problem A, constructing the state, or addressing the identification
  sub-problem; the closing sentence ("…leaves Problem~A OPEN, CRITICAL PATH …, and its
  completion PROGRAMME CONDITIONAL") must stay verbatim.
- **Do not revert the correction.** D1c establishes \(\operatorname{div}X_\epsilon\) at
  \(\epsilon^2\) **equals 0**; the refuted "bulk obstruction \(O^\mu\neq0\)" must not
  reappear anywhere in the text or claims.
- **Re-check the D5 teeth honestly.** \(\theta_0^{\mu\beta}\partial_\beta(\operatorname{div}
  v_1)\) is nonzero on the tested 4D witness but **vanishes for constant field strength
  \(F\)**; the payload says "generally nonzero", which is accurate (double-\(\theta_0\)
  structure), but confirm "generally" is not read as "always".
- **E4b sign.** The verified sign on \(\partial_s(g\,\delta g)\) is **plus** (the round-1
  note carried a minus); the script and payload use plus. Re-check.
- **342 interaction.** Confirm the integrator does not edit 342's scope clause and that the
  chronological reading (342 bounds itself, 343 extends) is acceptable.
- **Compile baseline.** The certificate's single 0.245pt Overfull \hbox is pre-existing
  (342 reports it too); confirm no NEW box above 2pt is introduced.
- **Parameter coverage.** The D/E checks use specific polynomial witnesses (2D and 4D); the
  structural identities (\(\operatorname{div}X_\epsilon=0\), \(\delta h\), total divergence)
  are profile-independent, but the gatekeeper may re-run with off-default \(\theta_0\) pairs
  or profiles to test the teeth.
