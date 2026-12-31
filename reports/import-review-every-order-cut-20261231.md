# Inclusion analysis: author-pasted draft "Problem A: the dressed symbol and the dressed cut at every perturbative order" (2026-12-31)

Source held verbatim at `reports/imported-draft-every-order-cut-20261231.md`.
Stated provenance: parallel workspace `remote/grok` (commit 2de51a3), round 2, written
against `local/gpu` at 9fe9941. Current tree: `local/gpu` at e91ea18, clean (the author
committed the 342 integration).

Trust status: UNTRUSTED pasted content. Its `verify_A_cut.py` lives in the parallel
workspace, is not in this repository, and was NOT run. Everything below is
orchestrator-level duplication review and hand-verification of specializations against
the current tree - not a gatekeeper verdict and not origination of mathematics.

## Bottom line

Includable only as a FUTURE pipeline package, routed through researcher -> gatekeeper
as branch-original mathematics, serialized behind proposal 343 (same Problem A, chain 4).
NOT a direct import, and NOT now (one subagent slot; 343 just reached its gatekeeper
stage). The draft's section 3 duplicates already-integrated manuscript text and must be
dropped from any payload; sections 1, 2, 4 and eq. (6) are new relative to the tree.

## Duplication map (verified against the current tree at e91ea18)

| Draft section | Status vs. tree |
|---|---|
| (1) every-order symbol formula | NEW. Specializes correctly: n=1 gives theta_0(A - dG) = v_1 (appH L3705, L3845); n=2 gives s_2 = i theta_0[A,G]_star - (i/2)[w,G]_star = h, verbatim the recorded second-order symbol (appH L3716). |
| (2)-(3) transport recursion V_m, Q[F] identity | NEW (bookkeeping differs from the 342 pullback derivation; agrees at order 2, see below). |
| (4)-(5) explicit second-order cut | DUPLICATE of the integrated 342 result (ordinal 239, appH L3843-3884, commit e91ea18). Do NOT re-record. |
| (6) epsilon-dependent test-function split | NEW, minor; the draft itself notes it does not compute the background dependence of a state. |
| (7)-(8) every-order boundary recursion | NEW. Reproduces the integrated B_2 at k=2 (check below). |
| section 5 scope paragraph | COMPLIANT: Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, G-derived open, no closure, spacetime emergent, no status change (rules 2, 3). |

### The (4)-(5) == 342 identity (term by term)

342 records (appH L3856-3873), with v_1 = theta_0 b, v_2 = h, mu = phibar psi,
B_2 = W . n and
W = (1/2) v_1 (v_1 . grad mu) + mu [(1/2)(v_1 . grad) v_1 - v_2 + (1/2) v_1 div v_1].

The draft records (5): B = (1/2){ v div(f v) - f [2h - (v . grad) v] }, with f = phibar psi.
Expand div(f v) = v . grad f + f div v:

    B = (1/2)(v . grad f) v + (1/2) f v div v - f h + (1/2) f (v . grad) v

and under v = v_1, f = mu, h = v_2 the 342 W is

    W = (1/2)(v . grad f) v + (1/2) f (v . grad) v - f h + (1/2) f v div v

Identical term by term: B = W, so the draft's eps^2 boundary integrand B . n is exactly
the recorded B_2. The first-order term matches item (ii) (appH L3581-3588) unchanged.
The region definitions agree: the draft's R_eps = {y : sigma_eps(y) in R} with
sigma = y + eps v + eps^2 h + ... is the 342 R_eps = {y : y + eps v_1(y) + eps^2 v_2(y) in R}
(appH L3850). The draft's premise "Proposals 339, 340 and 341 leave that cut open" was
true at its base 9fe9941 but is stale at e91ea18: 342 recorded precisely this cut.
The agreement of two independent derivations (draft: forward flow transport; 342: pullback
map and Jacobian) is corroboration of 342, worth at most one provenance sentence in a
future package - never a payload.

### Consistency checks on the new content (hand-verified specializations)

- Eq. (1) derivation: sigma = sum_k eps^k/k! D^k (y + eps theta_0 A) gives the eps^n
  coefficient D^{n-1}/n! [D y + n theta_0 A]; with D y^mu = -w^mu this is exactly (1).
  D y^mu = -w^mu holds exactly for constant theta_0: the Moyal commutator of the linear
  coordinate y^mu with G is i theta_0^{mu alpha} d_alpha G, matching the tree's exact
  identity [x^mu, G]_star = i (theta_0 dG)^mu (appH L3713) under the draft's convention
  D g = i [g, G]_star, [f, g]_star = f star g - g star f.
- Eq. (2): from (D sigma)^{-1} partial_eps sigma, coefficient recursion gives
  V_0 = s_1 = v and V_1 = 2 s_2 - (D v) v = 2h - (v . grad) v, as the draft states.
- Eq. (8) at k=2: W_1 = -f V_eps; W_2(0) = -f V_1 + v div(f v) = 2B, so
  (1/2!) Int W_2(0) . n = Int B . n, reproducing (4)-(5) and hence the recorded B_2.
- The draft's V_1 = 2h - (v . grad) v and 342's pullback u_2 = (v_1 . grad) v_1 - v_2
  are different bookkeeping objects (Eulerian flow velocity vs. Lagrangian pullback map);
  they need not coincide, and the observable output B_2 does.

## Rule 6 classification (if this ever becomes a package)

- Eq. (1): established identity, FORMAL power series (the draft's own words: "the
  standard expansion of conjugation"; "formal power series in eps"). As an operator
  statement it is conditional on the existence of the actual smooth symbol.
- Eqs. (2)-(3), (7)-(8): established recursion, conditional on the section 2 assumption
  (actual real symbol exists, jointly smooth near supp f); otherwise formal boundary
  coefficients. The draft states this caveat honestly; any integrated text MUST carry it.
- Eq. (6): established identity (term-by-term application), minor.
- No closure claim; scope paragraph compliant; no invented numbers detected in the
  sections checked; the 341-review citation (L104, "most promising") verified true but
  CONSUMED by 342 - the draft must not re-propose the second-order cut as open.

## Value under the derivation-first directive (2026-11-20)

- Target edge: A.beyond-first-order-algebra-all-orders (frontier chain 4, Problem A,
  state attempted-open, rank 3 post-342). The 342 review kept avenue 6 (O(eps^3) symbol
  and momentum/state data) dispatchable; this draft attacks exactly that avenue.
- It is derivation-grade data for the every-order symbol/cut ingredients of the
  Presentation-A algebra construction, of the same bounded-sub-lemma class as 340/341/342.
- It is NOT a missing-step closure: the draft itself supplies neither canonical momenta,
  nor prepared state, nor centre beyond first order, does not address the identification
  sub-problem or route (a), and does not extend the bare X cut or control the 341
  operator difference. Problem A stays open; the G-derived gate is NOT released by this.

## Stale anchors and normalization needed before any package

- Route-(b) sub-problem-1 anchor "appH L3845-3862": stale. At e91ea18 that range is
  inside the 342 paragraph; the Missing-step route-(b) sub-problem-1 text is now at
  L3896-3898 (paragraph starts L3886). The draft's other anchors (L3577-3588 cut,
  L3702-3718 notation, L3583-3587 measure, sec:status-A L16-17) are still accurate.
- Spelling: the draft uses \varepsilon throughout; the manuscript uses \epsilon.
  Normalize on import (CLAUDE.md import rule). Markdown \( \) / \[ \] delimiters become
  the payload's inline/display math per manuscript convention.
- EOL: foreign branch, likely LF; normalize to CRLF per repo convention.

## Required corrections if routed as a package (next proposal, ID 344 at current count)

1. Drop section 3 / eqs. (4)-(5) from the payload; cite the recorded 342 paragraph as
   the second-order instance instead. Keep at most one corroboration sentence.
2. Restate the premise: the cut is recorded through order 2; the new content is the
   every-order continuation (eqs. (1), (2)-(3), (6), (7)-(8)).
3. Re-anchor against the then-current tree (post-342, post-343) at integration time.
4. Rebuild the verification IN-REPO (proposal folder or scratch/): the parallel
   workspace's verify_A_cut.py is untrusted and absent. The gatekeeper re-runs it; the
   every-order claims (n >= 3, k >= 3) need independent re-derivation, not just the
   order 1-2 / k=2 specializations checked here.
5. The payload's scope paragraph must carry the formal caveat (existence, convergence,
   self-adjointness not established; finite-order statements are concrete, every-order
   statements are formal) and end with one scoped status sentence.
6. Right-margin discipline: display math must fit the line width (no Overfull hbox > 2pt).

## Routing recommendation

Serialize behind 343 (same Problem A / chain 4; disjoint-work rule; one subagent slot).
After 343's verdict stage resolves, task the researcher with this draft as SOURCE
MATERIAL for a new bounded package: adopt sections 1, 2, 4 (and 6 if coherent), drop the
duplicate section 3, normalize, re-anchor, rebuild verification. The draft's "round 2"
history lives in the parallel workspace; this repo's pipeline review starts fresh. The
author's paste is preserved verbatim; nothing is integrated on its basis, no status is
changed, and the frontier edge is not re-ranked by this analysis (pathfinder annotates
at its next pass).