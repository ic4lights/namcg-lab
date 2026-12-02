# Proposal 155-a-matrix-side-measure, round 1

Edge: `A.map.rank4-matrix-side-measure` (chain-4 dispatch head, rank 2, admitted post-integration-79 from review-154-r4 avenue 1).

## Result

On the rank-4 A_{4,12} background, with the chart, the set Omega, the density rho = l^-2 r^-2, the core C_c^infty(Omega) and the symmetric odd member S = G_{n,j,n+1} (n >= 1, m = 2j+1 odd, deficiency (inf,inf)) exactly as fixed in the live manuscript, the matrix side carries **exactly one** candidate measure structure and it yields **exclusion data, not selection data**, for the self-adjoint extensions S_U of S. Three statements, all exact and verified symbolically (script `verify_155.py`, FIRED = 29/29):

1. **Uniqueness/rigidity of the matrix measure triple (rho, star, Tr).** The trace density is the Liouville measure of the chart Poisson structure: `rho * |det d(x)/d(zeta,p)| = 1` with `det = -l^4|zeta|^2 = -PfTheta`, so Tr Q(f) is the Weyl phase measure in chart coordinates; in (u,v,tau,phi) it is the constant measure `(2 l^2)^-1 du dv dtau dphi` on R^3 x S^1; up to a constant it is the ONLY density whose integral against a Poisson bracket vanishes (the Hamilton fields span, rho-divergence-free), the Lebesgue measure of the one-point coordinates is not invariant (div V_0 = 2l, re-derived exactly), and the Pfaffian and with it the whole triple are invariant under Poisson automorphisms and changed by non-Poisson coordinate changes (V3 with injected non-symplectic control). There is no second matrix-side measure, inner product or trace available on this background.
2. **Descent is exact and U-blind.** The triple descends to the fibre L^2 defect-data space as exactly the already-known closed-form weight `1/|nu|` at lambda = n+1 (re-derived: branch condition of the Gamma closed form is (lambda-1)/n > 0, numerically on 40 instances and by mpmath quadrature at lambda = n+1), and that weight does not depend on the extension parameter U. Every functional of the triple is a functional of (rho, d^4x, star) data on Omega and is therefore blind to U (blindness proof V4g). No new weight exists to distinguish extensions.
3. **Positivity excludes the whole family uniformly.** The only remaining measure-side structure is positivity, an extension's positivity restricts to the core form `<f,Sf>` which is common to all extensions and U-independent, and the core form is two-signed: the principal symbol of S is re-derived from S = (eps+n+1) B^n D^m as EXACTLY `(-1)^{n+j+1} 4^n (u xi_u + v xi_v + sigma) sigma^m (xi_u xi_v)^n` (agreement with the live L363, including the sign, is new positive corroboration; V4b), which takes both signs off `u = v = 0` for every n >= 1 and odd m (V4c, full range n 1..4, m in {1,3,5}, with on-line teeth: two-signed for odd n, single-signed for even n, matching L365-374), while the skew-adjoint polarization witness (V4e) and negative-eigenvalue witness (V4f), each with discriminating controls, show that a symmetric two-signed core form admits no self-adjoint nonnegative extension. Positivity therefore rejects every S_U at once; it selects none of them.

**Named non-existence input (the edge's own prescribed honest outcome, `missing_inputs`: "If no such matrix-side object exists the honest outcome is a named non-existence input for the Missing-step/gating record (rule 6), never a re-run of the operator-level tests"): on this background there exists no matrix-side measure, inner product or trace supplying selection data for the self-adjoint extensions of S.** The outcome is NOT a re-run of the operator-level tests: it settles the measure side itself (uniqueness + descent + rigidity), which the operator-level analysis was blind to by construction. Problem A remains OPEN; nothing is derived for it; the package records the edge-closing negative together with positive verification data (exact sign re-derivation, exact divergence 2l, exact Liouville identity). Tier: bounded exclusion + named non-existence input.

The binding-discipline checks from review-154 were honoured: the selection analysis is not re-posed through any withdrawn form (no `W# = CWC`, no "theta even in sigma", no tau-covariant class; none of these appear in the payload); the result is chart-convention checked (the rigidity statement is a Poisson-automorphism statement, V3, so it is not an artifact of the density convention); the exclusion is reality-class-independent (it applies to every U, hence to every member of the full class {W U_0 : W Wbar = I}), so it neither selects from nor closes the surviving-modulus analysis of item 154.

## Target and status

- Problem: **A** (matrix-to-modular map, Assumption ass:dictionary). Live verbatim, `chapters/appH-microscopic-proofs.tex` L15-20 (re-hashed this session: `e24431f60c4c7d703be16c04d2d94c33fe1b0afa` / 1,000,541 B): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved. A scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model."
- Chapter 17 criterion (near `chapters/ch17-agenda.tex` L703-706), verbatim: "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."
- Edge target (frontier.yaml, verbatim): a candidate matrix-side measure/inner product/trace inducing a weight on the fibre L^2 deficiency-data space that gives SELECTION or EXCLUSION data for the self-adjoint extensions of S; positive outcome = matrix-side selection data, negative outcome = named non-existence input.
- Classification: **DERIVED: nothing for Problem A.** The package is a bounded exact negative (non-existence of the requested matrix-side object on this background) plus positive exact re-verifications of existing manuscript identities. **PROGRAMME CONDITIONAL unchanged; Problem A stays OPEN / CRITICAL PATH for the matrix-derived label.** Dependencies: requires the item-153 fibre computation (L339-359) and the item-154 extension-selection paragraph (L361-374), both live; gates nothing downstream (recorded as a completed negative for chain 4).
- Discrepancy flag: none. Ledger, Chapter 17 and the frontier edge agree that A is open and that this edge is a supplier edge for the item-154 modulus.

## Source reading

digest + targeted reads. Digest status: `scratch/digest.md` exists but is weak on this permanently dirty tree (`make_digest --check` is vacuous when dirty); every live file relied on was re-hashed directly instead. Read in full this session (targeted ranges of live files): `chapters/appH-microscopic-proofs.tex` L14-21 (ledger), L175-183 (trace/density paragraph), L326-383 (items 152/153/154 and the Missing-step anchor); `chapters/ch17-agenda.tex` L695-715 (criterion); `reports/graph/frontier.yaml` the block `- id: A.map.rank4-matrix-side-measure` (verbatim quoted below in pathfinder section); `proposals/154-a-odd-q-extension-selection/review-r4.md` (in full, binding avenues and discipline); `scripts/payload_kit.py` (API surface used). `scripts/label_index.py ass:dictionary` run this session: defined at `chapters/ch03-matrix-action.tex:346`, used at appH L19, 136, 162, 174 (read; none bear against the payload, which carries no \ref). Unreadable files: none. Tooling note: `grep.exe` crashes in this Windows environment (leaves `grep.exe.stackdump`); ALL anchor/content verification was done with `python -I` byte/UTF-8 reads (appH is UTF-8, CRLF).

## Research and reasoning

**Exact question (NAMCG terms).** The matrix model supplies: the background data of appH L146-163 (rank-4 stationary point A_{4,12}), the chart x (x_0 = -l zeta.p, x_1 = l(zeta_1 p_2 - zeta_2 p_1), x_2 = -l zeta_1, x_3 = -l zeta_2) on Omega = {r^2 = x_2^2 + x_3^2 > 0}, and the trace/pairing data quoted verbatim at L176-182: "put \(\rho=1/\operatorname{Pf}\Theta=\ell^{-2}r^{-2}\) on \(\Omega\) ... the Jacobian determinant \(-\ell^4|\zeta|^2=-\operatorname{Pf}\Theta\) give \(\operatorname{Tr}Q(f)=\frac{1}{(2\pi)^2}\int_\Omega\rho\,f\,\mathrm d^4x\), \(\operatorname{Tr}(Q(f)^\dagger Q(g))=\frac{1}{(2\pi)^2}\int_\Omega\rho\,\bar f g\,\mathrm d^4x\) ... Up to a constant factor, \(\rho\) is the only density \(\mu\) with \(\int_\Omega\mu\,\{f,g\}\,\mathrm d^4x=0\) ... \(V_0\) has divergence \(2\ell=\ell\operatorname{tr}\operatorname{ad}E_0\), since \(\mathcal A_{4,12}\) is not unimodular." Question: does any of this (or any other matrix-side measure/inner product/trace on these data) induce a weight on the defect-data space of S (the G(y,sigma) L^2 data of L339-359, L361-374) that depends on, and so distinguishes, the extension parameter U?

**Step 1 - identify the candidate measures (V2a-V2h, V3a-V3c).**
- Chart Jacobian: det d(x)/d(zeta,p) = -l^4|zeta|^2, verified symbolically (V2a); det = (PfTheta)^2-sign-checked identity PfTheta = +l^4|zeta|^2 in convention (V2c-V2d); the Poisson tensor has rank 4 on the generic set (V2e) with an injected rank-drop control at zeta = 0 (V2f). Hence `rho |det| = 1`: the trace measure IS the Weyl phase measure pulled back (V2b). Independently, rho d^4x = omega wedge omega / 2 with sqrt(det omega) = (PfTheta)^-1: it is the Liouville volume (hand check recorded in prior rounds).
- Uniqueness: the manuscript's own span argument (L182) says rho is, up to a constant, the only density annihilating all brackets; V2g re-derives div_Leb(V_0) = 2l EXACTLY (script line `V2g value div_Leb(V0) = 2*ell`, matching L182) and V2h that the rho-divergence vanishes. So the measure side of the background has exactly one canonical density.
- Rigidity: for a linear symplectic (Poisson) Cayley-type change of chart coordinates, Pf is invariant (V3a-V3b) so (rho, star, Tr) is unchanged under Poisson automorphisms; the injected NON-symplectic control changes Pf (V3c), so the density is genuinely fixed by the background structure up to a constant and is not a chart artifact. This answers the mandated convention-artifact test: a genuine matrix-side weight would have to commute with Poisson automorphisms, and the only thing that does is rho d^4x itself - which is U-blind (Step 2).

**Step 2 - descend the triple to the defect data (V1a-V1h).** In the coordinates of item 152 (L326-330) the Jacobian |d(x)/d(u,v,tau,phi)| = e^{2tau}/2 (V1a) gives `rho d^4x = (2 l^2)^-1 du dv dtau dphi` constant on R^3 x S^1 (V1b). The fibre L^2 norm of the defect solution `psi_hat = exp((-lambda + i sigma) t - (nu/2n) e^{-2nt}) G(y,sigma)` (L355-357) is, with x = e^{-2t}, `int_0^inf x^{lambda-2} e^{-(nu/n) x^n} dx`, convergent iff nu > 0 and lambda > 1, closed form `n^{-1} (n/nu)^{(lambda-1)/n} Gamma((lambda-1)/n)` (L359). V1d proves the sympy Piecewise branch condition is exactly `(lambda-1)/n > 0` (isinstance check on StrictGreaterThan after simplify failed on the abstract branch - documented); V1e confirms the identity numerically on 40 instances (n 1..4, lambda in {1.5, 2.0, 3.25, n+1, n+3}, nu in {0.3, 2.5}); V1f specializes symbolically to weight 1/nu at lambda = n+1; V1g evaluates the integral by mpmath quadrature at lambda = n+1 and gets 1/nu to full precision; V1h (control) shows lambda = n+3 differs. The descended measure on defect data is therefore EXACTLY the manuscript's existing fibre weight - no new factor of matrix origin appears - and it depends on (s, sigma, n, m, lambda) only, not on U. Combined with V4g (every functional built from integrating against rho d^4x, star-products, or Tr on core data is invariant under U, since U acts only on the boundary/defect datum, and the core C_c^infty is common to all extensions), no (rho, star, Tr)-derivable object can see U.

**Step 3 - positivity (the only surviving measure-side structure) excludes, not selects (V4b-V4g).** An extension S_U positive on its domain restricts to the core form `<f,Sf>`, f in C_c^infty, which is U-independent - so positivity either holds for all extensions or none (this is V4g's contrapositive, and it is the mechanism by which the measure side can give EXCLUSION data). The core form is two-signed: the order-L = 2n+m+1 principal symbol, re-derived from S = (eps + n + 1) B^n D^m acting on e^{i(xi_u u + xi_v v + sigma tau)/delta} data, equals EXACTLY `(-1)^{n+j+1} 4^n (u xi_u + v xi_v + sigma) sigma^m (xi_u xi_v)^n` for (n,m) in {1,2} x {1,3} (V4b; the ratio of extracted homogeneous-degree-L part to the model monomial is exactly the claimed sign, which re-derives the live L363 including the prefactor - the i^{m+1} = (-1)^{j+1} phase is carried correctly); it is nonzero and keeps its degree under u -> 2u (V4d); it takes both signs at every point off u = v = 0 for n 1..4, m in {1,3,5}, and ON the line u = v = 0 it is two-signed exactly for odd n and single-signed for even n (V4c, the item-154 on-line teeth reproduced). Then two operator-level witnesses with discriminating controls: V4e (skew-adjoint model T = i diag(1,2,3): Re<f,Tf> = 0 on all f yet T is not symmetric; polarization lemma - a symmetric operator that is also skew-symmetric is zero - so a purely skew part admits no self-adjoint extension; control: Hermitian diag passes) and V4f (a 2x2 Hermitian model with one negative eigenvalue and Re-form two-signed has no nonnegative self-adjoint extension; positive-control V4fCTRL with a positive matrix). These model the manuscript's own core-form argument (L361-374: no Friedrichs, no Krein, spectrum unbounded both directions for every S_U). Conclusion: positivity kills the entire family at once; it is exclusion data, and exclusion of everything selects nothing.

**Auxiliary (not in payload, marked conditional).** V4a: S is not the generator of a first-order point-action cone group - the commutator [S, M_{u+vV+tau}] retains derivative terms (hasDerivOf test), against a first-order-generator control (multiplier h = u + tau gives [L, M_h] = (a_1 + a_3) f with no derivative terms, after an earlier control error - h = u+v+tau has partial_u h = 0 - was caught and fixed). This is conditional on the premise that the matrix coordinates act by point multiplication in the chart; it explains structurally why no positive cone from a group representation can house S, but nothing in the payload depends on it.

**Lines examined and abandoned (recorded honestly, no payload content).** (i) A D-bar closure argument for the defect data: rejected - the boundary term at t = 1 makes polynomial orthogonality incompatible with the defect equation, the line was unsound. (ii) A real-time cone-group theorem for positivity: rejected as unsound before use; replaced by the honest witness arguments V4e/V4f above.

**Comparison with the original target.** The target asked for selection OR exclusion data, or a sharp obstruction with the precise reason and what would close it. Delivered: a sharp, fully derived negative for selection (non-existence, named, with the mechanism: the measure side is U-blind by rigidity V3 + descent V1, and positivity is extension-blind by core restriction), plus exact exclusion data (the whole family is out, uniformly), plus the reason and the closing condition (see "Remaining open step"). This is the edge's `missing_inputs`-prescribed outcome, earned by measure-side work rather than a re-run of the operator-level tests.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | rho d^4x is the Liouville volume; pullback = Weyl phase measure, rho\|det\|=1, det = -l^4\|zeta\|^2 = -PfTheta | established identity (V2a-V2d; re-verification of L176-182) |
| 2 | rho is, up to a constant, the only Hamilton-invariant density; div_Leb V_0 = 2l exactly; rho-div V_0 = 0 | established (L182 span argument; V2g-V2h re-derive the divergence exactly) |
| 3 | (rho, star, Tr) rigid under Poisson automorphisms, changed by non-Poisson changes | established for linear symplectic changes tested + general Pfaffian covariance (V3a-V3c, control fires) |
| 4 | rho d^4x = (2l^2)^-1 du dv dtau dphi | established (L326-330; V1a-V1b) |
| 5 | fibre weight descends to exactly 1/nu at lambda = n+1, independent of U | established (V1d-V1g; descent, not new data) |
| 6 | no (rho,star,Tr)-functional distinguishes extensions | established argument (V4g) given that U acts only on defect data (L361 manuscript fact) |
| 7 | principal symbol = (-1)^{n+j+1} 4^n (u xi_u + v xi_v + sigma) sigma^m (xi_u xi_v)^n, order 2n+m+1 | established identity, re-derived with exact sign (V4b; agrees L363) |
| 8 | symbol two-signed off u=v=0 for all n>=1, odd m; on-line two-signed iff n odd | established (V4c full-range + teeth; agrees L365-374) |
| 9 | no nonnegative/self-adjoint-compatible positivity at the core form level; every S_U excluded | conditional result: follows from 6-8 + von Neumann/polarization (V4e-V4f witnesses model the mechanism; the general statement is the manuscript's own L361-374 conclusion) |
| 10 | matrix side supplies EXCLUSION, not SELECTION; no matrix-side selection weight exists on this background | established for the class of functionals of (rho, star, Tr) and the unique canonical density (claims 1-6); named non-existence, bounded to this background/density/core |
| 11 | S not a first-order cone-group generator | unresolved-adjunct / conditional on point-action premise (V4a; auxiliary only) |
| 12 | Problem A closure | NONE claimed; A stays OPEN |

## Proposed changes

One file, additive insertion. `chapters/appH-microscopic-proofs.tex` (integrator executes; researcher never edits chapters/).

- **Anchor** (unique, verified twice this session): the two-line pair
  boundary-first: `\paragraph{Missing step.}` + CRLF + `An error-controlled identification`
  Occurs exactly once (count = 1) at byte 58213 = 53122 + 5091 (item-154 integration arithmetic checks out), first line 376 (1-based). NOTE: `\paragraph{Missing step.}` ALONE is not unique (occurs 9x) - the pair is the anchor.
- **Insertion point**: immediately BEFORE the anchor. The anchor line and the entire Missing-step paragraph (L376-383, ending `... still Assumption~\ref{ass:dictionary}.`) are KEPT verbatim; the preceding paragraph (item-154, ending `... do not close Problem~A.` at L374) and its trailing blank line are KEPT; nothing else in the file changes.
- **Payload** = `payload_src_r1.tex` (LF source, sha1 `917b56e9f042e3a35bffd936ab030e3c559f8a91`, 2,277 B) normalized to CRLF by `payload_kit.to_crlf_payload` = INS sha1 `33912450a801e63235f1ee5348d87c975e876439`, 2,303 B. Resulting POST (already built, byte-checked): `appH-spliced-r1.tex`, sha1 `687abc1b2d2fea7151441f2f98599b46958d4f4c`, 1,002,844 B = 1,000,541 + 2,303 exactly; splice identity `post == pre[:i] + payload + pre[i:]` asserted in the generator; POST contains the anchor exactly once and the payload exactly once.
- Payload content: no `\label`, no `\ref`, no `\cite`; the status/priority/completion tokens, "CRITICAL PATH", "PROGRAMME CONDITIONAL" are forbidden by guard config and their guards have injected positive controls that all fire; one `\paragraph{...}` only; pure ASCII; all inline math short (93-byte long-inline control fires); one scoped status sentence at the end ("These are exact symbolic and operator-level statements on this background and this density only; they select no extension, record a named non-existence input at the missing step below, and do not close Problem~A."); no process language (control fires).
- Stale passages elsewhere: **none.** The payload contradicts nothing; it re-states (with re-derivations) facts already at L176-182/L326-330/L361-374 and adds only the non-existence record. No replacement text is needed anywhere.

````latex
\paragraph{The matrix measure supplies no selection weight.} Keep the same background, the chart \(x\),
the set \(\Omega\), the density \(\rho=\ell^{-2}r^{-2}\), the core and the symmetric odd member
\(S=G_{n,j,n+1}\) of the paragraph on extension-selection tests, and the trace data
\(\operatorname{Tr}Q(f)=(2\pi)^{-2}\int_\Omega\rho f\,\mathrm d^4x\) of the paragraph on the matrix
trace. That trace measure is the Liouville measure: its pullback by the chart is the Weyl phase
measure, \(\rho\,|\det\partial x/\partial(\zeta,p)|=1\) with
\(\det\partial x/\partial(\zeta,p)=-\ell^4|\zeta|^2=-\operatorname{Pf}\Theta\); it is
\((2\ell^2)^{-1}\mathrm du\,\mathrm dv\,\mathrm d\tau\,\mathrm d\varphi\) on
\(\mathbb R^3\times S^1\); up to a constant it is the only Hamilton-invariant density on \(\Omega\);
and the Lebesgue measure of the one-point coordinates is not invariant, the divergence being
\(2\ell\). The Pfaffian, and with it the triple \((\rho,\star,\operatorname{Tr})\), is invariant
under Poisson automorphisms and is changed by a coordinate change that is not Poisson, so the
density in the trace and pairing is fixed by the background up to a constant. Descending this triple to the defect data of
\(S\) reproduces the fibre weight \(1/|\nu|\) at \(\lambda=n+1\) and supplies no further weight, and
that weight does not depend on the extension parameter \(U\). The remaining structure is positivity:
the core form \(\langle f,Sf\rangle\) is common to all extensions, and the principal symbol of \(S\),
re-derived from \(S=(\varepsilon+n+1)B^nD^m\) as the order-\((2n+m+1)\) expression
\((-1)^{n+j+1}4^n(u\xi_u+v\xi_v+\sigma)\sigma^m(\xi_u\xi_v)^n\), takes both signs off \(u=v=0\) for
every \(n\ge1\) and odd \(m\). Positivity therefore excludes the whole extension family at once
rather than selecting a member of it. Every functional of the matrix measure triple is blind to
\(U\): the matrix side yields exclusion data, not selection data, and on this background a
matrix-side measure that selects self-adjoint extensions of \(S\) does not exist. These are exact
symbolic and operator-level statements on this background and this density only; they select no
extension, record a named non-existence input at the missing step below, and do not close Problem~A.
````

## Verification scripts

All in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\155-a-matrix-side-measure\`:

| File | sha1 | B | Checks |
|------|------|---|--------|
| `verify_155.py` | `6b3b662b6a9aa913273ab75e607bc544e362f53e` | 12,683 | 29 checks V1a-h (descent/branch/closed form/quadrature + CTRL), V2a-h (Jacobian, Liouville, rank + CTRL, div 2l exact, rho-div 0), V3a-c (Pfaffian rigidity + non-symplectic CTRL), V4a-b,d-g (commutator adjunct + control, exact principal symbol incl. sign, two-signedness full range + teeth, degree invariance, polarization + Hermitian CTRL, negativity + positive CTRL, U-blindness), V4c (two-signedness n 1..4 x m {1,3,5} + odd/even-n on-line teeth) |
| `verify_155.out` | `9fef08d630c87b0f9ef240ebfd8183a3ee9d65b8` | 2,816 | saved green log, ends `FIRED = 29 / 29` |
| `make_payload_r1.py` | `dd3581133d9fbee2fa1ed0acca248896ce8ea184` | 4,355 | PRE pin, anchor uniqueness, escape survival, kit guards + 24 kit controls, 14 package injected controls (banned tokens x5, injected \ref, injected \label, closer duplication, 93-byte long-inline, doubled \paragraph, process language, closure claim, closer-tail removal, UTF-8 byte), splice identity, byte accounting |
| `make_payload_r1.out` | `c87d6633c9cb50b31d99647f14f378680d84fb42` | 2,422 | saved deterministic rerun: `LIVE-APP-PIN-OK`, `ANCHOR-UNIQUE-OK byte 58213`, `ESCAPE-SURVIVAL-OK`, `payload guards: CLEAN`, 38 `CTRL-*FIRED` lines (24 kit + 14 package), zero DEAD, `SPLICE-IDENTITY-OK ANCHOR-BYTE 58213`, PRE/INS/POST lines, `DONE` |
| `payload_src_r1.tex` | `917b56e9f042e3a35bffd936ab030e3c559f8a91` | 2,277 | LF ASCII payload source |
| `appH-spliced-r1.tex` | `687abc1b2d2fea7151441f2f98599b46958d4f4c` | 1,002,844 | POST bytes (= PRE + INS exactly) |
| `cert_r1.out` | `37c8a702e0f6b1fc2395845e1ec58bafaf5e490a` | 710 | compile certificate (below) |

**Reproduction pack** (run with `-I`; scripts use only stdlib/sympy/mpmath and repo `scripts/payload_kit.py`):

1. `cd C:/Users/redgi/Projects/namcg-lab@gpu/proposals/155-a-matrix-side-measure && python -I verify_155.py`
   expected invariants: line `V2g value div_Leb(V0) = 2*ell` (exact match to appH L182); final line `FIRED = 29 / 29`; exit 0.
2. From the repo root: `python -I proposals/155-a-matrix-side-measure/make_payload_r1.py`
   expected invariants: `payload guards: CLEAN`; `CTRL-` lines ALL `FIRED` (38 total), none `DEAD`;
   `PRE  sha1 e24431f60c4c7d703be16c04d2d94c33fe1b0afa 1000541 B`
   `INS  sha1 33912450a801e63235f1ee5348d87c975e876439 2303 B`
   `POST sha1 687abc1b2d2fea7151441f2f98599b46958d4f4c 1002844 B`; `DONE`. (Refuses to run if live appH drifts from the pin - LIVE-APP-PIN-OK must print.)
3. Compile certificate (already run; scratch dir must be OUTSIDE the repo, kit deletes it):
   `python scripts/payload_kit.py cert C:/Users/redgi/Projects/tmp-155-cert chapters/appH-microscopic-proofs.tex=proposals/155-a-matrix-side-measure/appH-spliced-r1.tex --probe "matrix measure supplies no selection weight"`
   saved result (`cert_r1.out`): `CERT PASS`; `rc=[0, 0, 0, 0]`; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0; **Overfull hbox: total 0, > 2.0 pt 0, max 0.000 pt** (payload adds zero right-margin breaches); 483 pages, 3,507,623 B; probe present exactly 1x; git diff --check rc=0 with the injected trailing-space control FIRED; scratch trees removed True.
4. citecheck: N/A - no BibTeX entries added or referenced; payload carries no \cite (guard + control).

## Decisions Taken

1. **Shipped the payload.** The non-existence record is integration-worthy: it is the edge-closing honest outcome in the manuscript's own vocabulary (mirroring the "named non-existence input" the Missing-step region records), it forecloses rule-6-wasting re-runs of the measure modality on this background, and it carries new positive data (exact sign re-derivation of p_S, exact 2l divergence, Liouville identity) rather than mere restatement. Alternatives (record in proposal only) rejected: the frontier alone does not stop a future re-dispatch of the same modality.
2. **Abandoned two unsound lines** (D-bar closure via polynomial orthogonality - boundary term at t = 1 kills it; a real-time cone-group positivity theorem - not soundly statable): replaced by the honest witness arguments V4e/V4f. Recorded rather than padded.
3. **Rescoped the rigidity sentence.** An earlier draft claimed the background "carries exactly one measure triple of matrix origin"; the proof only fixes the density up to a constant (uniqueness of Hamilton-invariant density + Pfaffian rigidity), so the shipped text says "fixed by the background up to a constant". No overclaim survives.
4. **V4a kept auxiliary, excluded from the payload** (conditional on the point-action premise; the payload's claims never need it).
5. **Payload length** ~20 wrapped source lines vs the dispatch's "~15-line" suggestion: the extra lines are the rigidity/artifact test and the scope sentence required by the dispatch itself; no padding. Rejected alternative: dropping the rigidity clause, which would leave the artifact check the dispatch mandated unrecorded.
6. **Kept tau-covariance and reality-class statements OUT of the payload** (already at L374; re-stating risks divergence, adds nothing).
7. **On-line teeth reproduced** (two-signed iff n odd at u=v=0) rather than assumed - item-117 parameter-coverage discipline applied to V4c with counterexample controls throughout (every guard has an injected positive control that fires).

## Milestone assessment

Routine. No M1-M5 trigger: no critical-path step derived, no missing link closed without new inputs (the package supplies the prescribed *negative* input), no materially false claim corrected, no status change. The exact-sign re-derivation of p_S corroborates existing manuscript text; it is not a new milestone object.

## Status-label recommendation

Derived from the live sources this session: Chapter 17 full-GR criterion requires A, B, C, D1, E, F, G-derived, N; the problem ledger marks Problem A OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL (L15-20 quoted above). **Affected labels: none. No change proposed.** This package does not close, narrow or advance any status; Problem A stays exactly as labelled.

## Author decision needed

None. (No scope change, no core change, no label change; spacetime remains emergent throughout - nothing in this package touches the geometric interpretation.)

## Remaining open step

- **For the edge** (selection target): closure would need a matrix-side object that acts nontrivially on the extension parameter U while remaining derivable from the model. The package proves no such object exists among the structures of this background: the measure side is U-blind (rigidity + descent) and positivity is extension-blind (core restriction). What would have to be found instead: (i) per-U boundary or asymptotic data at r = 0 carrying matrix content - but L359 records that the defect data carry no trace at r = 0 on this background; (ii) matrix data from other sectors (fermions, additional generators) or from the full non-quadratic dynamics/state rather than the background measure; (iii) a different background whose measure side is not rigid. Any of these is outside this edge's hypothesis class, not a weakening of it.
- **For Problem A** (unchanged): the Missing-step identification at L376-383 - an error-controlled identification of the algebraic inclusion generated by K_0 (or [Xhat, Phi]) with H_D or U_ent[I(A:B)] for the general non-quadratic matrix model - remains the open step; this package neither consumes nor advances it.

## Residual work

1. Pathfinder bookkeeping (not mine to write): edge `A.map.rank4-matrix-side-measure` -> done-with-named-non-existence-input; chain-4 head passes per post79_note to `A.map.rank4-full-reality-class-selection` (rank 3).
2. If integration occurs, integrator: re-hash live appH at splice time (must equal `e24431f6...`/1,000,541; abort on drift), splice `appH-spliced-r1.tex` bytes' INS segment before the unique two-line anchor (byte 58213, line 376), expect POST `687abc1b...`/1,002,844, re-run `python scripts/build_check.py`, re-hash POST after build. The payload bytes are frozen; the certificate covers them.
3. A future package MAY use V4a's point-action premise if the cone-group adjunct is ever needed; it is deliberately not load-bearing anywhere here.

## For the pathfinder

- Edge `A.map.rank4-matrix-side-measure` (frontier verbatim: "If no such matrix-side object exists the honest outcome is a named non-existence input for the Missing-step/gating record (rule 6), never a re-run of the operator-level tests"): **completed exactly on that prescribed branch.** Record as: state -> done (negative, named non-existence input delivered; measure-side modality on the rank-4 background is now settled: unique rigid triple, U-blind descent, uniform positivity exclusion; operator-level tests were NOT re-run - the measure side itself was settled).
- The uniform exclusion is reality-class-independent: it holds for every U, hence for every member of {W U_0 : W Wbar = I}. It therefore does NOT close `A.map.rank4-full-reality-class-selection`; that edge's target (criteria inside the surviving class) is unchanged in form, but note any candidate criterion there inherits the same core-form exclusion for positivity-type criteria (selection criteria of positivity type are dead for the whole class - a fact that should constrain its search space). Tau-relaxations (avenue 3) are unaffected (orthogonal to the measure side).
- Do not schedule further matrix-measure/weight edges on this background, density and core (rule 6): the non-existence is established for functionals of (rho, star, Tr) and the unique Hamilton-invariant density. New measure-type edges are only meaningful with a genuinely new ingredient (other sector, other background, dynamics/state).
- post79_note order stands: chain-4 head after this edge = `A.map.rank4-full-reality-class-selection` (3), then locus (3) / local-weyl-products (4); `A.map.rank4-alphan-representation-selection` remains rank 10.

## Special instructions for the gatekeeper

1. **Byte verification is primary**: confirm PRE pin `e24431f6`/1,000,541 = live appH (unchanged by any chain since item 79 integration), INS `33912450`/2,303, POST `687abc1b`/1,002,844 and POST = PRE[:58213] + INS + PRE[58213:]; re-run both scripts (`python -I verify_155.py` -> `FIRED = 29 / 29`; `python -I proposals/155-a-matrix-side-measure/make_payload_r1.py` -> guards CLEAN, 38 CTRL-FIRED, 0 DEAD). Certificate bytes frozen; if re-run, scratch outside the repo.
2. **Re-derive independently** (highest value): V4b's exact prefactor `(-1)^{n+j+1}` against L363 (this is new positive data, and the i^{m+1} phase bookkeeping is where an error would hide); V2g's exact 2l; the V1 closed form at lambda = n+1; the V4g blindness argument (check its premise against L361: U acts only on defect data).
3. **Must NOT be asserted** by anything integrated: that Problem A is closed/advanced; any status/priority/completion change; that some extension IS selected; any claim beyond "on this background, this density, this core" (the payload's scope sentence is the boundary); no dependence on V4a.
4. **Withdrawn forms**: verify the payload contains none of `W# = CWC`, "theta even in sigma", any nonempty tau-covariant class claim, and no process language / banned tokens (guards + fired controls are on record in `make_payload_r1.out`).
5. Anchor caution: `\paragraph{Missing step.}` alone occurs 9x - the unique anchor is the two-line pair; the splice is additive and the anchor text is kept verbatim (byte-check the region around 58213 in the POST file).
6. No citations added (citecheck N/A); no \ref/\label in the payload (`label_index` consulted: ass:dictionary at appH L19/136/162/174, none affected); no manuscript file other than appH would change; `git diff --check` behaviour certified.
