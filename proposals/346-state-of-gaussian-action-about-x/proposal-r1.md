# Proposal 346-state-of-gaussian-action-about-x, round K=1

## Result

Within the constant-\(\theta_0\) Darboux class (Euclidean section, constant
nondegenerate \(\theta_0\), diagonal weights \(w\), background gauge term about
\(X\) with weights \(w\) and \(\xi=1\), fluctuations represented as symbols in
the Weyl calculus of the constant block \(x\)), this package derives the formal
state data of the Gaussian action about the dressed coordinates
\(X^\mu=x^\mu+\epsilon\theta_0^{\mu\alpha}A_\alpha\) — its kernel \(Q_X\) — to
second order in \(\epsilon\) together with an all-orders recursion. Five exact
results, all machine-checked (194 checks, every positive control firing):

- **(R1) Exact reduction.** The gauge-fixed Gaussian operator
  \(P_X=Q_X^{-1}\) about \(X\), obtained from the recorded \(S_2\) by removing
  the middle term with the background gauge term, has the exact form
  \(P_Xa_k=\sum_lw_l([X_l,[X_l,a_k]]-2[c^{lk},a_l])\) with
  \(c^{lk}=[X_l,X_k]-\mathrm i\theta_0^{lk}\mathbf 1\); the central part of
  \([X_l,X_k]\) drops from the commutator. For a Darboux tuple \(c^{lk}=0\) and
  \(P_X\) is the weighted Laplacian \(\sum_lw_l\,\mathrm{ad}^2_{X_l}\).
- **(R2) Exact \(\epsilon\)-polynomial structure.** Since \(X\) is linear in
  \(\epsilon\), \(P_X=P_0+\epsilon P_1+\epsilon^2P_2\) exactly (\(P_3{+}\equiv0\)),
  with the commutator-defect decomposition
  \(c^{lk}=\mathrm i\epsilon(z^{lk}-z^{kl})+\epsilon^2[a^l,a^k]_\star\),
  \(z^{lk}=(\theta_0\partial a^k)^l\), and the sandwich identity
  \(z^{lk}-z^{kl}=(\theta_0^{T}F\theta_0)^{lk}\), \(F=dA\). The first-order
  operator \(P_1\) is the Laplacian cross term plus a **field-strength
  potential** \(-2\mathrm i\sum_lw_l[(\theta_0^{T}F\theta_0)^{lk},\cdot]_\star\)
  built from the same \(K\)-sandwich as the recorded selection tensor \(K_w\);
  \(P_2\) is explicit.
- **(R3) Plane-wave data and state recursion.** \(\mathrm{ad}_{y^l}e^{\mathrm
  i k\cdot y}=p_l e^{\mathrm i k\cdot y}\), \(p=-\theta_0k\), so \(P_0\) acts as
  multiplication by \(L(k)=\sum_lp_l^2=k^{T}K_wk\); and
  \(Q_X=\sum_{n\ge0}\epsilon^nQ_n\) with \(Q_0=P_0^{-1}=L^{-1}\) on plane waves
  obeys \(Q_n=-Q_0(P_1Q_{n-1}+P_2Q_{n-2})\), \(Q_{<0}=0\), with explicit
  \(Q_1=-Q_0P_1Q_0\), \(Q_2=Q_0P_1Q_0P_1Q_0-Q_0P_2Q_0\); \(P_XQ_X=1\) holds
  through the computed order.
- **(R4) Exact covariance.** Each term of \(P_X\) intertwines \(\mathrm{Ad}_U\),
  so \(P_{UXU^*}\circ\mathrm{Ad}_U=\mathrm{Ad}_U\circ P_X\) and hence
  \(Q_{UXU^*}=\mathrm{Ad}_UQ_X\mathrm{Ad}_U^*\) — the recorded covariance, now
  with a term-by-term mechanism.
- **(R5) Exact gauge-variation / off-shell identity.** For the recorded \(S_2\)
  operator \(D_X\) and the gauge direction \((T_Xu)_l=[X_l,u]\),
  \((D_XT_Xu)_k=\sum_lw_l([X_l,[c^{lk},u]]-[c^{lk},[X_l,u]])\), a pure Jacobi
  identity with the central part dropped: it vanishes for a Darboux tuple and is
  \(O(\epsilon)\) for a dressed \(X\) with \(F\ne0\), quantifying the recorded
  off-shell character of the Gaussian integral about a nonconstant background
  at the level of the operator data.

Every statement is a **formal** power-series / operator identity on the polynomial
symbol class. No existence, convergence, positivity or self-adjointness of
\(Q_X\) or \(P_X\) is established; the overall kinetic sign is the recorded
datum (appH L4185), not rederived. This is derivation-grade formal data for the
**state ingredient** of route-(b) sub-problem 1 of Problem A; it is **not** the
state clause itself (the Presentation-A algebra construction and the
error-controlled identification remain open, and the state prepared by the
background dynamics is a distinct object). Problem A remains OPEN / CRITICAL
PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem.** The state of the Gaussian action about the dressed coordinates
  \(X\) — the kernel \(Q_X\) — the state clause of route-(b) sub-problem 1 of
  Problem A. This is avenue 1 of the five ranked avenues in the 345 gatekeeper
  review (its own "most promising", and the gating upstream item for
  sub-problem 1); frontier edge `A.beyond-first-order-algebra-all-orders`,
  chain 4, `rank_post345` 1.
- **Current status (re-derived from the live sources, hard-rule-1 duty).**
  Problem A ledger label, `chapters/appH-microscopic-proofs.tex` L12–24 (the
  `Status: OPEN` line at L16): **OPEN**; **CRITICAL PATH** for the
  matrix-derived label; completion **PROGRAMME CONDITIONAL**. Chapter 17
  (`chapters/ch17-agenda.tex` L688–693, L721–723, `sec:ch17-done`) does not
  place A and E in the sequenced list and requires all critical-path problems
  DERIVED for the "Completed infrared derivation (matrix-derived)" label. The
  current critical-path set at the full-GR / matrix-derived scope is A, B, C,
  D1, E, F, G-derived, N (CLAUDE.md hard rule 1; H, I, J optional in their
  stated scopes). **No discrepancy** between the designated target and the
  current sources was found; the target is genuinely open and gating.
- **Original target.** Missing-step block, appH L4152–4182; route-(b)
  sub-problem 1 at L4162–4164: "constructing that algebra on nonconstant
  backgrounds, with its slice, canonical momenta, **state** and centre". The
  state clause is one of four ingredients (slice, momenta, state, centre); the
  slice and momenta-type data were delivered by the 340–345 chain, the electric
  centre and the Presentation-A algebra remain open, and the state was excluded
  from every first-order scope clause (L2296, L2333, L2930, L3627, L4144).
- **Dependencies.** Consumes the recorded \(S_2\) (L1359–1363), the gauge-term
  cancellation (L1366, L2341), the kernel record \(Q_X\) (L2451), the gauge term
  of the kernel and plane-wave data (L2577–2584), \(K_w\) (L2488), the
  first-order commutator record (L2259) and the Darboux-tuple definition
  (L2225). Gates: the error-controlled identification sub-problem (L4164–4169)
  and, through sub-problem 1, the route-(b) re-derivation of the other
  critical-path chains without `ass:dictionary`.
- **Classification.** PROGRAMME-CONDITIONAL. The package supplies formal data
  to a missing step; it derives no critical-path target and closes no missing
  step. It is **not** DERIVED.

## Source reading

**digest + targeted reads.** `scratch/digest.md` current (head `a3ed08d`,
chapters-hash `96997b86bf984923`, `dirty-chapters: yes` — the uncommitted 344
and 345 integrations). Read in full: the appH Problem A ledger entry (L12–24);
the rank-4 quadratic-fluctuation records (L1355–1366); the Jordan-cut paragraph
on nonconstant backgrounds (L2223–2302, Darboux tuple L2225, first-order
commutator L2259, scope clause L2296); the weights-of-the-Darboux-tuple-selection
paragraph (L2335–2377, \(S_2\) record L2339, cancellation L2341, gauge directions
in kernel L2358); the Faddeev–Popov paragraph (L2378–2446, \(D_X\) L2386,
off-shell record L2410); the replica-data-on-weights paragraph (L2448–2501,
kernel record \(Q_X\) L2451, \(K_w\) L2488, inputs clause L2500); the gauge-term-
of-the-Gaussian-kernel paragraph (L2575–2625, \(Q_{X,g}\) L2577, plane-wave
\(p=-\theta_0k\) L2580, \(D_x=L\Pi\) L2582, off-shell note L2619); the
constant-block restriction lift (L3557–3634, item (iv) State L3598–3604); the
345 integrated paragraph (L4028–4151, boundedness/state-exclusion L4144); the
Missing-step block (L4152–4185, route-(b) clause L4162–4164, supply verdicts and
kinetic-sign datum L4184–4185); `chapters/ch17-agenda.tex` L683–757;
`chapters/ch03-matrix-action.tex` (eq:Smatrix, `ass:dictionary` L362); the 345
gatekeeper review (full); the 345 proposal (full, as the quality standard); the
343 and 345 ledger records (`reports/ledger.md`); the frontier edge block
(`reports/graph/frontier.yaml`, `rank_post345`, `lead_for_researcher_post345`,
`conflates_with_post345`); and `reports/sme-scout-20261229-1113.md` (full — no
scout route targets \(Q_X\); weighed, no duplication). Live pin re-verified
before writing: `chapters/appH-microscopic-proofs.tex` sha1
`3254a1a4e25bb9b0fe9a03922bc2403126744d1b`, 1,854,298 B, 11,468 CRLF, 0 bare LF,
no BOM. `scripts/label_index.py` run for `ass:dictionary` (defined
`ch03-matrix-action.tex:362`), `def:rhoD` (`ch06-entanglement-equilibrium.tex:176`),
`sec:ch17-done` (`ch17-agenda.tex:711`) — all exist; the payload's single
`\ref{ass:dictionary}` resolves. The foreign untrusted
`proposals/344-every-order-dressed-symbol-cut/verify_A_cut.py` was **not** run.

## Research and reasoning

**The class and the calculus.** The kernel record (L2451) defines \(Q_X\) as the
kernel of the Gaussian action about \(X\) with the background gauge term about
\(X\), weights \(w\), \(\xi=1\), and works in the Weyl calculus of the constant
block \(x\). This package stays in that calculus (not in the calculus of the
selected tuple \(Y\) used by the 340–345 symbol chain — a different layer; the
two are not conflated). The dressed coordinates are
\(X^\mu=x^\mu+\epsilon\theta_0^{\mu\alpha}A_\alpha\), symbol
\(\sigma^\mu=y^\mu+\epsilon a^\mu\) with \(a^\mu=\theta_0^{\mu\alpha}A_\alpha\);
\(X\) is linear in \(\epsilon\), so every operator below is an exact polynomial
in \(\epsilon\), not merely a formal series.

**The reduction (R1).** The recorded \(S_2\) (L1359–1363) has the middle term
\(-\sum_lw_l[X_k,[X_l,a_l]]\); the recorded background gauge term
\(\tfrac1{2g^2}\|\sum_lw_l[X_l,a_l]\|^2_{\mathrm{HS}}\) removes it (L1366, L2341).
The remaining operator is \(P_Xa_k=\sum_lw_l([X_l,[X_l,a_k]]-2[[X_l,X_k],a_l])\).
Writing \([X_l,X_k]=\mathrm i\theta_0^{lk}\mathbf 1+M_{c^{lk}}\), the central
part drops from the commutator (\([\mathrm i\theta_0^{lk}\mathbf 1,a_l]_\star=0\)),
giving the \(c^{lk}\) form. The cancellation mechanism is the trace cyclicity
identity \(\mathrm{Tr}([X_k,a_k][X_l,a_l])=-\mathrm{Tr}(a_k[X_k,[X_l,a_l]])\),
verified on random Hermitian matrices (T1b); the overall action sign is the
record's convention and is **not** rederived (the kinetic-sign datum, L4185, is
untouched). The reduction is thus the composition of two integrated records plus
an algebraic drop — established corpus content plus a machine-checked identity,
not a new sign convention.

**The \(\epsilon\)-structure (R2).** Expanding \(\sigma^\mu=y^\mu+\epsilon
a^\mu\): \([X_l,X_k]_\star=\mathrm i\theta_0^{lk}+\epsilon([y^l,a^k]_\star+
[a^l,y^k]_\star)+\epsilon^2[a^l,a^k]_\star\), and by the recorded first-order
identity \([y^\mu,f]_\star=\mathrm i(\theta_0\partial f)^\mu\) (L3713),
\([y^l,a^k]_\star=\mathrm i(\theta_0\partial a^k)^l=\mathrm i z^{lk}\). Hence
\(c^{lk}=\mathrm i\epsilon(z^{lk}-z^{kl})+\epsilon^2[a^l,a^k]_\star\). The
sandwich identity \(z^{lk}-z^{kl}=(\theta_0^{T}F\theta_0)^{lk}\) with
\((\theta_0^{T}F\theta_0)^{lk}=\theta_0^{\mu l}F_{\mu\nu}\theta_0^{\nu k}\) was
derived by index chain and **confirmed numerically** (T2) — this resolves the
transpose/sign convention in favour of the corpus \(K_w\) sandwich convention
(L2488). The \(O(\epsilon)\) potential of \(P_1\) is therefore
\(-2\mathrm i\sum_lw_l[(\theta_0^{T}F\theta_0)^{lk},\cdot]_\star\): a
field-strength potential in the same \(K\)-sandwich tensor class as \(K_w\).

**The state recursion (R3).** \(Q_X=P_X^{-1}\) with \(P_X=P_0+\epsilon
P_1+\epsilon^2P_2\) and \(P_0\) invertible on plane waves (\(L(k)\ne0\) for
\(k\ne0\)) gives the recursion
\(Q_n=-Q_0(P_1Q_{n-1}+P_2Q_{n-2})\); this is the \(\epsilon\)-collection of
\(P_XQ_X=1\), verified on concrete matrices through \(O(\epsilon^5)\) (T3b). The
recursion is generated by the two operator families \(P_1,P_2\); its convergence
is **not** claimed (the corpus takes \(Q_X\) as an input kernel, L2451/L2500).

**Covariance and off-shell identity (R4, R5).** Both are exact algebraic
identities verified on random Hermitian matrices with **no** Darboux assumption
(T4, T5): the covariance uses the rational Givens unitary so that \(UU^T=I\)
holds in exact rational arithmetic and the residual is a concrete zero matrix;
the gauge-variation identity is pure Jacobi with the central part dropped, and
its \(c^{lk}\)-data is exactly the off-shell defect (vanishing for Darboux
tuples, \(O(\epsilon)\) for dressed \(X\) with \(F\ne0\)).

**Comparison with the original target.** Sub-problem 1 asks for the algebra "with
its slice, canonical momenta, state and centre". This package delivers the
**state** ingredient's formal kernel data (R1–R5). It does **not** assemble the
algebra, does **not** perform the identification, does **not** construct the
state prepared by the background dynamics (a distinct frontier edge), and does
**not** extend the electric centre. The 345 boundedness sentence (L4144, "they
do not construct the state of the Gaussian action about \(X\)") is **not**
contradicted: it scopes the 345 paragraph, and the 346 payload's own scope
sentence states that the prepared state, the centre, the algebra, the cut and
the identification are not constructed.

**Literature.** No external references are cited: the package is an internal
corpus derivation. The SME scout report
(`reports/sme-scout-20261229-1113.md`) was weighed; none of its routes (R1
\(C_2\) spectral bound, R2 four-leg reflected form, R3 IKKT constraints, R4
implementability lineage) targets \(Q_X\), so there is no duplication and no
literature result is imported.

## Claim classification

- **R1 exact reduction** — established (corpus records L1359–1366, L2341 plus
  the central-part drop; machine-checked T1, T1b). Formal operator identity.
- **R2 \(\epsilon\)-polynomial structure, \(c\)-decomposition, sandwich identity,
  explicit \(P_1,P_2\)** — established (exact for \(X\) linear in \(\epsilon\);
  machine-checked T2 on three \(\theta_0\) pairings and five polynomial profiles
  each, degree \(\le2\); the sandwich sign confirmed numerically).
- **R3 plane-wave data** — established (corpus record L2580–2584 plus T3).
  **State recursion \(Q_n\)** — established as a formal operator recursion
  (\(\epsilon\)-collection of \(P_XQ_X=1\); machine-checked T3b); convergence
  **not** claimed (unresolved analytic step).
- **R4 covariance** — established (machine-checked T4, exact rational arithmetic,
  no Darboux assumption); it is the mechanism behind the recorded covariance
  L2451.
- **R5 gauge-variation / off-shell identity** — established (machine-checked T5,
  pure Jacobi, no Darboux assumption); quantifies the recorded off-shell
  character L2410/L2619.
- **Formal self-adjointness of \(P_1,P_2\)** — **not claimed in the payload**
  (deliberately dropped to stay inside the "no self-adjointness" caveat); it is
  a formal algebraic consequence of star-product cyclicity, mentioned here only
  as a remark, classified **formal/unverified-by-this-package**.
- **Existence / convergence / positivity of \(Q_X,P_X\)** — **not claimed**
  (unresolved; the 345 formal caveat carries over).
- **State prepared by the background dynamics** — **not constructed** (distinct
  object; distinct frontier edge).
- **The state clause / sub-problem 1 / Problem A** — **open**; this package is
  derivation-grade input, not a step of the clause.

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`. One new paragraph, spliced
**before** the Problem-A "Missing step." paragraph (the same anchor the 345
payload used), i.e. immediately after the 345 beyond-first-order paragraph
(L4028–4151) and before the Missing-step block (L4152). No existing sentence is
removed or replaced.

**Anchor (quoted exactly, verified to occur once in PRE at line 4152):**

```latex
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

The payload (`payload_src_346_r1.tex`, INS 5,234 B) is the paragraph drafted
above; it opens with
`\paragraph{The state of the Gaussian action about the dressed coordinates: the
kernel at every order (formal continuation; bounded).}` and closes with the
scoped status line `This state-of-the-Gaussian-action paragraph leaves
Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its completion
PROGRAMME CONDITIONAL.` It uses one pre-existing `\ref` (`ass:dictionary`,
verified) and introduces no new label.

**What is kept.** The 345 paragraph above (L4028–4151) is unchanged; the
Missing-step block below (L4152–4185) is unchanged. The payload's scope sentence
explicitly preserves the 345 boundedness statement (the prepared state, centre,
algebra, cut and identification are not constructed), so no stale passage needs
replacement.

**Byte accounting** (POST recomputed independently by slicing; PRE+INS=POST):

| quantity | sha1 | bytes | note |
|---|---|---|---|
| PRE  | `3254a1a4e25bb9b0fe9a03922bc2403126744d1b` | 1,854,298 | post-345 tree; 11,468 CRLF; 0 bare LF; no BOM |
| INS  | `3f9b5f721e824f4ff8249fc24f1f38ff9c68a546` | 5,234 | payload; 103 CRLF; ends `PROGRAMME CONDITIONAL.\r\n\r\n` |
| POST | `7501a3802a6b64f01094e13ac16ba4f248acd51e` | 1,859,532 | PRE+INS; anchor moves L4152→L4255; payload at POST L4152–4254 |

**Integration ordinal if accepted: 243** (the next free ordinal after the 345
record at 242; `reports/ledger.md` L11220–11238).

## Verification scripts

All under `proposals/346-state-of-gaussian-action-about-x/`.

- `verify_346_r1.py` — the independent machine check (sympy only, no repo
  imports). 194 checks, **all PASS**, exit code 0, wall time ≈ 78 s. Checks
  T0–T5 with a positive control that **fires** for every identity (wrong sign,
  wrong orientation, dropped term, un-conjugated defect, recursion without the
  \(P_2\) term, wrong-sign plane-wave momentum). Witnesses: 2D default
  \(\theta_0^{01}=1\); 4D default \(\theta_0^{01}=\theta_0^{23}=1\) (\(K_w=I\));
  4D off-pairing \(\theta_0^{03}=\theta_0^{12}=1\); five polynomial dressing
  profiles per witness (three deterministic plus two random rational, degree
  \(\le2\) — the identities are exact polynomial identities, degree-independent;
  degree 3 makes the D=4 nested commutators exceed the re-run budget).
- `output_verify_346_r1.txt` — the **actual** run output (218 lines; `ALL CHECKS
  PASS`; `checks: 194 total, 194 PASS, 0 FAIL`).
- `payload_src_346_r1.tex` — the payload source (ASCII, normalized to CRLF by
  the kit).
- `make_payload_346_r1.py` — the generator (PRE pin assert, kit self-test,
  backslash-survival guard, `check_payload` with 22 injected positive controls
  all FIRED, canonical `splice_before`, POST recomputed by slicing).
- `output_payload_346_r1.txt` — the generator output (`GENERATE OK`; `payload
  guards: CLEAN`; all `CTRL-*` FIRED; `SELFTEST PASS`).
- `appH-spliced-346-r1.tex` — the spliced file consumed by the certificate.
- `output_cert_346_r1.txt` — the out-of-repo compile certificate (`CERT PASS`;
  0 undefined citations/references/multiply-defined; **Overfull hbox > 2pt: 0**,
  max 0.245 pt; 726 pages; both probes found; `git diff --check` clean; injected
  trailing-space control FIRED).

**Reproduction pack** (re-run commands and expected invariant outputs):

```
# 1. mathematical checks (from the repository root; ~78 s; sympy 1.14)
python -u -I proposals/346-state-of-gaussian-action-about-x/verify_346_r1.py
#   expect: last line "ALL CHECKS PASS"; "checks: 194 total, 194 PASS, 0 FAIL"; exit 0
#   invariants that must hold: T1 "D + gauge-Hessian = reduced P_X";
#   T2 "P_X = P_0+eps P_1+eps^2 P_2 ... P_3+=0" and the sandwich
#   "z^{lk}-z^{kl} = (theta_0^T F theta_0)^{lk}"; T3 "P_0 e^{ik.y} = L(k) e^{ik.y}";
#   T3b "P_X Q_X = 1 + O(eps^5)"; T4 covariance; T5 gauge-variation; every [tooth] FIRES

# 2. payload build + guards (from the repository root)
python -I proposals/346-state-of-gaussian-action-about-x/make_payload_346_r1.py
#   expect: "GENERATE OK"; "payload guards: CLEAN"; all CTRL-* FIRED;
#   PRE sha1 3254a1a4... 1854298 B; INS 5234 B; POST = PRE+INS = 1859532 B

# 3. out-of-repo compile certificate (scratch OUTSIDE the repo)
python -I scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/appH-microscopic-proofs.tex=proposals/346-state-of-gaussian-action-about-x/appH-spliced-346-r1.tex \
  --probe "field-strength potential" --probe "term-by-term mechanism"
#   expect: "CERT PASS"; Overfull > 2.0pt: 0; both probes >= 1; git diff --check rc=0
```

## Decisions Taken

1. **Class.** Euclidean section, constant nondegenerate \(\theta_0\), diagonal
   weights \(w\) (\(w=\delta\) for the explicit plane-wave data), gauge term
   about \(X\) with \(\xi=1\) — the kernel record's convention (L2451, L2577).
   Rejected: general \(h\ne w\) gauge terms (the cancellation L2341 is scoped to
   \(h=\pm\sqrt\xi\,w\)); the Lorentzian section (not treated).
2. **Reduction sign.** The corpus record's convention (L1366, L2341); the
   cancellation is taken as an established record and the mechanism (trace
   cyclicity) is verified, but the overall action sign is **not** rederived —
   the kinetic-sign datum (L4185) is untouched. Rejected: rederiving the sign
   from the printed action (would re-open a recorded datum issue).
3. **Symbol calculus.** Of the constant block \(x\) (the kernel record's
   calculus), not of the selected tuple \(Y\) (the 340–345 chain). The two layers
   are kept distinct and not conflated.
4. **Sandwich convention.** \(z^{lk}-z^{kl}=+(\theta_0^{T}F\theta_0)^{lk}\) with
   \((\theta_0^{T}F\theta_0)^{lk}=\theta_0^{\mu l}F_{\mu\nu}\theta_0^{\nu k}\),
   confirmed numerically (T2). Rejected: the opposite orientation (a firing
   control shows it differs whenever \(F\ne0\)).
5. **Self-adjointness dropped from the payload.** Stated only as a formal remark
   in this proposal, to stay inside the "no self-adjointness" caveat. Rejected:
   asserting it in the manuscript text.
6. **T5b "iff" relabelled.** The off-shell defect check is a biconditional
   consistency check (\(c=O(\epsilon)\) nonzero iff \(F\ne0\)), not a mutation
   control; recorded as a `check`, not a `tooth`.
7. **Random profiles capped at degree 2.** The identities are exact polynomial
   identities, degree-independent; degree 3 exceeds the re-run budget for the
   D=4 nested commutators. Coverage retained via three deterministic profiles
   plus two random rational profiles per witness and three \(\theta_0\) pairings.
8. **Covariance unitary.** Rational Givens rotations (concrete orthogonal, exact
   rational arithmetic) instead of a QR unitary (algebraic entries, where the
   identity holds only on the orthogonal manifold and `simplify` would not
   reduce the residual). This makes T4 an exact concrete-matrix check.
9. **Integration ordinal 243** (next free after 345's 242).
10. **No label change, no scope change, no core change.** Problem A stays OPEN /
    CRITICAL PATH / PROGRAMME CONDITIONAL; the payload records exactly that.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. The package establishes formal
ingredient data (the kernel \(Q_X\) expansion and its recursion) inside the
constant-\(\theta_0\) Darboux class with an explicit boundedness sentence; it
delivers the **state ingredient's formal data**, not the state clause (the
algebra construction and the identification remain open), derives no
critical-path target, closes no missing step, changes no core definition, and
touches no status label. Like the 345 package, it is derivation-grade input to
sub-problem 1 of route (b), not a step of it. The gatekeeper decides.

## Status-label recommendation

**None.** Problem A remains OPEN, CRITICAL PATH for the matrix-derived label,
completion PROGRAMME CONDITIONAL — exactly as the new payload's closing line
records, as the ledger label (appH L16) states, and as Chapter 17
(`sec:ch17-done`, L721–723) requires. The current critical-path set re-derived
from the agenda and ledger is A, B, C, D1, E, F, G-derived, N; no affected label
changes. No ledger or Chapter 17 entry is touched.

## Author decision needed

**None.** The package is entirely within the researcher role: it adds a bounded
formal-data paragraph to the problem-ledger appendix next to the relevant
records, changes no core definition or assumption, proposes no status/priority/
completion change, and makes no critical-path dependency optional.

## Remaining open step

To close the **state clause** of route-(b) sub-problem 1 (and ultimately
Problem A), in dependency order:

1. **Assemble the Presentation-A algebra** on nonconstant backgrounds (the
   algebra of which the state is one ingredient): the slice, momenta and centre
   data of the 340–345 chain together with the state data of this package. The
   state ingredient alone does not construct the algebra.
2. **The error-controlled identification** (Missing-step L4164–4169): identify
   the algebraic inclusion generated by \(K_0\) (or \([\hat X,\Phi]\)) with
   \(H_D\) of a causal diamond or with \(U_{\mathrm{ent}}[I(A:B)]\), for the
   general (non-quadratic) matrix model before the composite metric is defined.
3. **The prepared-state identification** (distinct frontier edge
   `A.route-b.lifted-versus-prepared-state-identification`): identify this
   kernel state with the state prepared by the background dynamics. The two are
   different objects; this package does not address it.
4. **Analytic completion of \(Q_X\)**: existence, convergence and positivity of
   the resolvent series (the formal caveat). A genuine analytic step beyond the
   formal recursion.
5. **`ass:dictionary` itself** (route (a)) — independent of this package; the
   kinetic-sign datum (L4185) remains a datum.

This package closes **none** of 1–5. It supplies the formal state data that step
1 consumes.

## Special instructions for the gatekeeper

- **Scope limits.** The payload claims only formal operator identities on the
  polynomial symbol class. It does **not** claim existence, convergence,
  positivity or self-adjointness of \(Q_X\) or \(P_X\); it does **not** rederive
  the kinetic-sign datum (L4185); it does **not** treat the Lorentzian section;
  it does **not** construct the prepared state, the electric centre, the
  Presentation-A algebra, the bare cut, or the identification.
- **What must not be asserted.** That the state clause is "constructed" or that
  Problem A advances toward DERIVED; that the prepared state is identified; that
  \(Q_X\) exists as an operator; that the 345 boundedness sentence (L4144) is
  contradicted (it scopes the 345 paragraph, and the 346 scope sentence
  preserves it).
- **What to re-check.**
  (i) The sandwich sign: T2 confirms \(z^{lk}-z^{kl}=+(\theta_0^{T}F\theta_0)^{lk}\)
  in the corpus \(K_w\) convention (L2488); the wrong orientation is a firing
  control.
  (ii) The reduction sign: T1 confirms \(D_X+\text{gauge-Hessian}=\) reduced
  \(P_X\) in the record's convention; the wrong sign is a firing control; the
  trace-cyclicity mechanism is T1b.
  (iii) The \(\epsilon\)-truncation: T2 confirms \(P_3{+}=0\) (exact, since
  \(X\) is linear in \(\epsilon\)).
  (iv) The recursion: T3b confirms \(P_XQ_X=1+O(\epsilon^5)\) on concrete
  matrices; the recursion without the \(P_2Q_{n-2}\) term is a firing control.
  (v) The covariance: T4 uses rational Givens (exact rational arithmetic, no
  on-manifold caveat); the un-conjugated defect is a firing control.
  (vi) The gauge-variation identity: T5 (pure Jacobi, no Darboux assumption);
  the wrong term sign is a firing control; T5b confirms the off-shell defect is
  \(O(\epsilon)\) iff \(F\ne0\).
  (vii) Byte accounting: PRE+INS=POST (1,854,298 + 5,234 = 1,859,532); POST
  recomputed by slicing; anchor unique at PRE L4152.
  (viii) The compile certificate: 0 Overfull \hbox > 2 pt (max 0.245 pt), 0
  undefined references, probes found.
- **Re-run.** `python -u -I
  proposals/346-state-of-gaussian-action-about-x/verify_346_r1.py` (expect
  `ALL CHECKS PASS`, 194/194, exit 0, ≈78 s); then the generator and the
  certificate per the reproduction pack above.
- **Not run.** The foreign untrusted
  `proposals/344-every-order-dressed-symbol-cut/verify_A_cut.py` was not run.