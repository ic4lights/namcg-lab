# Proposal 344-every-order-dressed-symbol-cut, round 2

Gatekeeper verdict on round 1: **ACCEPT WITH REQUIRED REVISIONS** | MILESTONE: none | FLAGS:
RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/1. The mathematics was found sound and
independently reproduced (including, exactly, the two diagnostic numbers the proposal quotes);
the payload was found correct, self-contained, margin-compliant and non-overclaiming. Round 1
failed only on the *record*: the end-to-end extraction check D2 was described five times as
covering four witnesses by two regions, when the pack runs it on the two 2D witnesses only.

Round 2 changes exactly three things and re-derives nothing:

| # | Finding | Where | Action taken in round 2 |
|---|---------|-------|-------------------------|
| F1 | **major, required** | proposal prose, five locations (r1 L184, L196-198, L226, L428-429, L609-611) | All five statements corrected to "the two 2D witnesses (W2C, W2Q) by two regions (disc, square)", with an explicit map of what the 3D and 4D witnesses do and do not cover. The supplied snippets are applied from `review-r1.md` "Corrected snippet - Finding 1"; **two deviations are flagged below (W1 forced by evidence, W2 a precision qualifier), both revertible on request**. No payload change results from F1. D2 is **not** extended to 3D/4D in this round (recorded avenue 2, not required for closure). |
| F2 | **minor, RESEARCHER-DECISION** | payload L71-75 vs already-integrated `appH` L3894-3896 | **Option (a) taken** (the gatekeeper's recommended minimal edit): the duplicated display is replaced by the coefficient-wise identity `\[\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta s_n^\mu=0,\qquad n\ge1,\]`. Payload regenerated, generator re-run, compile certificate re-run, new files persisted under round-2 names, superseded round-1 sha1 recorded. Rationale in Decisions Taken 19. |
| F3 | minor, no action | `n` as symbol order (payload L25-26) and as outward normal (L33, L60) | Recorded only. Corpus precedent (`appH` L3894 normal `n`; L3733 "Every term of order n"); roles separated by seven lines and by context. No change. |
| A1 | **additional, found by the researcher in round 2** | r1 L207 (F1 ceilings) | r1 stated the 343-correspondence ceilings as "n<=4 (2D) / n<=3 (3D, 4D)". The pack's F loop is `for wit, N in ((W2C, 4), (W2Q, 4), (W3, 3), (W4, 4))` (`verify_344_r1.py` L919) and `output_verify_344_r1.txt` L90 reads `F1[4D off-default] ... n <= 4`. Corrected to "n<=4 (2D and 4D) / n<=3 (3D)". This *strengthens* the recorded coverage to what the script actually does; it is not a new claim. |

Nothing else changes. The mathematics, the derivation, the formal caveats, the scope paragraph,
the closing sentences and the claim classification are carried forward verbatim from round 1.
**Problem A stays `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL.`** Nothing is closed; no identification with `H_D` or
`U_ent` is made or implied; `ass:dictionary` is not derived.

## Result

The every-order formal continuation of the dressed symbol and the dressed cut of the
constant-\(\theta_0\) Darboux-class Presentation-A lift is derived, stated as formal power
series identities, and machine-verified to \(n\ge3\) (symbol, A4a/A4b) and \(k\ge3\) (boundary
recursion, the induction D1) on four witnesses. The **end-to-end cut extraction (D2) is
verified exactly on the two 2D witnesses (W2C, W2Q) by two regions (disc, square)**; the 3D and
4D witnesses are **not** covered for D2, because the region helpers `poly_region_int`,
`poly_circle_int` and `poly_square_boundary_int` are 2D-only (`verify_344_r1.py` L357-384) and
the D2 loop is hard-coded to `(W2C, W2Q)` (L789-790). The block-coverage map is stated
explicitly in Research and reasoning item 4.

1. **Symbol formula** \(s_n^\mu=\frac{\mathcal D^{\,n-1}}{n!}\bigl(n(\theta_0A)^\mu-w^\mu\bigr)\), \(n\ge1\), for
   \(\sigma^\mu=y^\mu+\sum_{n\ge1}\epsilon^ns_n^\mu\); specializations \(s_1=v_1=\theta_0b\), \(s_2=v_2=h\)
   (the recorded second-order symbol), \(s_3=\tfrac16\mathcal D^2(3\theta_0A-w)\).
2. **Transport recursion** \(V_m=(m+1)s_{m+1}-\sum_{k=1}^{m}(D_ys_k)V_{m-k}\) for
   \(V_\epsilon=(D_y\sigma_\epsilon)^{-1}\partial_\epsilon\sigma_\epsilon\), with \(V_0=v_1\),
   \(V_1=2v_2-(v_1\cdot\nabla)v_1\).
3. **Q[F] transport identity** \(\frac{d}{d\epsilon}Q[F]=Q[\partial_\epsilon F-\operatorname{div}(FV_\epsilon)]\),
   derived by two independent routes (smooth cutoff + chain rule + integration by parts;
   pullback + Jacobi formula + change of variables).
4. **Every-order boundary recursion** \(Z_1=-fV_\epsilon\), \(Z_{k+1}=\partial_\epsilon Z_k-(\operatorname{div}Z_k)V_\epsilon\)
   (renamed from the draft's \(W_k\), which collides with the Weyl operator \(W_k=e^{\mathrm ik\cdot X/2}\)
   of appH L2637), with \(F^{(k)}=\operatorname{div}Z_k\) for \(k\ge1\), and the **cut extraction**
   \([\epsilon^k]I(\epsilon)=\frac{1}{k!}\int_{\partial R}Z_k(0,y)\cdot n\,d\sigma\), \(k\ge1\), for a fixed
   test density \(f\) (\(\partial_\epsilon f=0\)).
5. **Order-\(\epsilon^2\) test-function split** for background-dependent \(f_\epsilon\) (draft eq. (6)),
   with the fixed-f scope stated explicitly and a verified tooth showing the naive substitution fails.

Every object is a formal power series in \(\epsilon\); existence, convergence and self-adjointness are
NOT established, and the payload carries this caveat in the notation paragraph and again in the scope
paragraph. At the shared orders the machinery reproduces the integrated records exactly: \(s_1,v_1\);
\(s_2,h\) (appH L3716); \(k=1\) gives item (ii) first-order transport (appH L3583-3587); \(k=2\) gives
\((1/2!)Z_2(0)=W_{342}\) term by term (\(B=W\)) and \([\epsilon^2]I=\int_{\partial R}B_2\,d\sigma\); the
symbol data carry the 343 identity \(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta s_n^\mu=0\)
**coefficient by coefficient** (round 2, Finding 2: the payload now displays it in that form instead of
re-recording the total-\(\sigma\) identity already integrated at appH L3894-3896); and
the inverse map \(u_1=-v_1\), \(u_2=(Dv_1)v_1-v_2\) matches appH L3853-3854.

No mathematical error was found in the imported draft (eqs. (1), (2), (3), (6), (7), (8) all verified
by independent re-derivation plus machine checks). Four corrections were made to MY normalization of the
draft before submission (Decisions Taken 12-15): one misattribution (the bare-vs-dressed operator
difference is recorded in the paragraph on the operator identity of the dressed coordinate, appH L3782,
not the orbit-covariance paragraph), one unscoped finiteness claim (polynomial scoping per the corpus
convention at appH L3834-3835), one dropped range (\(k\ge1\) on the induction claim, restored), and one
imprecise tuple phrasing ("commuting tuple \(J^Y\)", appH L2283). One implementation bug in MY first
verification script (missing \((j+1)\) factor in the literal partial derivative) was found via the
Reynolds-transport oracle and fixed; the draft recursion was correct (Decisions Taken 1).

Problem~A stays OPEN, CRITICAL PATH for the matrix-derived label, and its completion PROGRAMME
CONDITIONAL. Nothing is closed; no operator-level datum beyond first order is derived; the package is a
bounded formal continuation in the class of 340/341/342/343.

## Target and status

Unchanged from round 1 (re-verified live this round: `chapters/` and `bib/` are clean at HEAD
`a3ed08d`, and the appH PRE pin is unchanged).

- **Problem**: Problem A, infrared dictionary, label `sec:status-A` (problem-ledger appendix,
  `chapters/appH-microscopic-proofs.tex` L12-24). Verbatim ledger label (L16-17): "Status: OPEN.
  Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Original target** (the Problem~A item of `sec:ch17-done`, `chapters/ch17-agenda.tex` L711; Missing-step
  text appH L3927-3956): either route (a) a derivation of `ass:dictionary` from the matrix
  model that specifies the Hilbert space, the Weyl map, the continuum limit and the error at each order
  in \(\Theta\), and supplies the Presentation-A carrier of \(\Phi^I{}_A\) with its left action in
  `eq:Dmu-Phi`; or route (b) a re-derivation of the chains of the other critical-path problems without
  `ass:dictionary`. For the chains that use the Presentation-A algebra of `def:rhoD`, route (b) includes
  two sub-problems (appH L3936-3946): constructing that algebra on nonconstant backgrounds with its
  slice, canonical momenta, state and centre; and an error-controlled identification of the algebraic
  inclusion generated by \(K_0\) (or of \([\hat X,\Phi]\)) with \(H_D\) of a causal diamond, or with
  \(U_{\mathrm{ent}}[I(A:B)]\), for the general (non-quadratic) matrix model before the composite metric
  is defined. "Neither sub-problem is part of the statement of Assumption~\ref{ass:dictionary}, and the
  two do not meet the item by themselves" (L3944-3946).
- **This package's edge**: `A.beyond-first-order-algebra-all-orders` (frontier chain 4, Problem A),
  route (b) sub-problem 1, the "orders beyond the first" clause of the Darboux-class Presentation-A
  lift. Source material: the O(\(\epsilon^3\)) symbol and every-order continuation avenue recorded at
  reports/ledger.md L11092-11094 and the 342-review avenue list; executed through the imported draft
  (untrusted, read-only) and the import review's six required corrections.
- **Classification**: PROGRAMME-CONDITIONAL. The package derives formal every-order symbol/cut data
  inside the lift; it does not derive the original target, does not extend momenta, state or centre
  beyond first order, does not construct the Presentation-A algebra beyond first order, does not derive
  `ass:dictionary`, and does not address the identification sub-problem.
- **Round-2 note on the ledger's rescission block** (`reports/ledger.md` L11190-11200, AUTHOR DECISION
  2026-12-31): that record undoes author *holds* on route (a) and re-dispatches route (a) work. It does
  **not** change this package's scope. This package is route (b) work on the orders-beyond-the-first
  clause; the rescission neither enlarges nor narrows it, and nothing here should be read as route (a)
  progress. The rescission also records "The in-flight 344 (route (b) every-order dressed symbol and
  cut) is unaffected and continues."

## Source reading

**digest + targeted reads** (no full scan; this proposal changes no definition, assumption, scope
statement or status passage of the corpus, so protocol 3(c) is not triggered).

Round-2 disclosures:

- The orchestrator's dispatch stated the digest was compact and `DIGEST CURRENT`. `scratch/digest.md`
  (6,611 B) carries `head: a3ed08de5781...`, `dirty-chapters: no` and all 30 chapter files marked
  unchanged. Per the standing note that `--check` is vacuous on this tree, I did **not** rely on it: I
  re-hashed the PRE pin live (`chapters/appH-microscopic-proofs.tex` = 1,841,813 B, sha1
  `a6488e6fc6a06fc63c1ee5874bcf66b7e50eee2d`, 11,243 CRLF, 0 bare LF, 0 bare CR) and confirmed
  `git status --porcelain chapters/ bib/` is empty at HEAD `a3ed08d`. The generator re-pins the same
  sha1 and length and asserts them (`output_payload_344_r2.txt`: "PRE sha1 a6488e6f... 1841813 B --
  pin OK").
- Read IN FULL this round: `review-r1.md` (31,184 B, sha1
  `8226293d7290ffb0bce589747fc28d7caf4640fa`, 192 LF lines), `proposal-r1.md` (50,963 B,
  sha1 `8046623a...`), `payload_src_344_r1.tex`, `make_payload_344_r1.py`, `verify_344_r1.py`
  (working tree, 44,654 B — the fixed version, **not** reverted to HEAD's 43,100 B snapshot),
  `output_verify_344_r1.txt`, `output_payload_344_r1.txt`, `output_cert_344_r1.txt`,
  `scripts/payload_kit.py`, `reports/ledger.md` L11080-11200 (the 340/341/342/343 records and the
  AUTHOR DECISION 2026-12-31 rescission block).
- `review-r1.md` grew **during this round**, from 27,039 B (sha1 `54d640f5...`) to 31,184 B
  (sha1 `8226293d...`), by the gatekeeper appending `## Addendum to review-r1 (post-submission
  completion of my independent part C)` at L177-193 after issuing the verdict. Read in full.
  Net effect on round 2: **none beyond this record.** The Addendum resolves the gatekeeper's own
  part-C FAIL as a scrambled Cauchy-convolution index in its temporary script `gk344_c.py` (the
  correct convolution takes `[e^{k-p}]detM` against `[e^p]divVg`, not `[e^{1-k}]divVg`; residual
  exactly 0 at k=0,1 on W2C, against the scrambled pair's visibly nonzero residual), confirms
  route B's Jacobi step by two independent implementations on two witnesses, reports 15 further
  PASS including a third integration route (exact symbolic polar/circle integrals), and states
  explicitly that "No finding against the proposal arises from part C" and that Findings 1,
  2 and 3 "stand as written". It adds no finding and changes no verdict.
- The Addendum did **not** touch the `Corrected snippet - Finding 1` text: all six fenced blocks
  of `review-r1.md` sit at L126-169, entirely before the Addendum heading at L177
  (`verify_344_r2_prose.py` P8b2 re-checks this), and the six snippets are re-extracted from the
  post-addendum file and never retyped (P0a-P0d). Their normalized sha1 is pinned at
  `d0333047b5217180022772c01b575c22399d1a9a` (1,879 B) so that any later amendment of the
  supplied text fires.
- The pre-addendum bytes of `review-r1.md` (27,039 B, sha1 `54d640f5...`) are **not** preserved
  by me: that file is the gatekeeper's, it changed on disk between my first read and my edits,
  and I write only inside this proposal folder. The change is recorded here by hash and size so
  the gatekeeper can confirm it is its own addition.
- The Addendum's transparency note (the gatekeeper's `gk344_c.py` printed `GKC_EXIT=0` while
  reporting `failures: 1`, so its exit status does not propagate the failure count) is a warning
  about reading exit codes. Both verification scripts do propagate: `verify_344_r1.py` and
  `verify_344_r2_prose.py` end with `sys.exit(1 if FAILS else 0)` and print `EXIT 0`/`EXIT 1`;
  `apply_344_r2_prose_edit.py` and `apply_344_r2_payload_edit.py` do the same. The generator
  `make_payload_344_r2.py` instead uses bare asserts, so a failure raises and its `GENERATE OK`
  terminator is never printed. `verify_344_r2_prose.py` P9 checks that every persisted round-2
  output's terminator agrees with its own verdict tally, with positive controls.
- Targeted reads of `chapters/appH-microscopic-proofs.tex`: L3884-3933 (the integrated 343 paragraph in
  full, including the L3894-3896 display and gloss that Finding 2 concerns, and the Missing-step anchor
  at L3927-3928). All other appH passages cited below were read in full in round 1 and are unchanged
  (the file is byte-identical to the round-1 PRE pin).
- `scratch/digest.md`; `MILESTONE.md` not re-read this round (round 1 assessed it in full; the verdict
  is unchanged and is restated below).
- Unreadable files: none.
- The gatekeeper's independent verification code lives outside the repository
  (`C:/Users/redgi/AppData/Local/Temp/gk344chk/`); nothing of mine was written outside
  `proposals/344-every-order-dressed-symbol-cut/`.

Labels: the payload's only `\ref`s are `def:rhoD` and `ass:dictionary`; both were verified to exist with
no duplicates in round 1 (`scripts/label_index.py`) and the round-2 kit guard re-checks every `\ref`
against the live chapter label set (`CTRL-FIRED label:no-such-label-kit` confirms the guard has teeth).
No `\label` and no `\cite` is added in round 2.

## Research and reasoning

Notation (all corpus-verified): \(X^\mu=x^\mu+\epsilon\theta_0^{\mu\alpha}A_\alpha\),
\(Y=e^{\mathrm i\epsilon G}xe^{-\mathrm i\epsilon G}\), \(E=\exp_\star(\mathrm i\epsilon G)\),
\(\sigma^\mu=E^{-1}\star X^\mu\star E\) (appH L3704-3707); \(b=A-\partial G\), \(v_1=\theta_0b\),
\(v_2=h\), \(w^\mu=(\theta_0\partial G)^\mu\) (L3714, L3845-3846); \(\mathcal Dg=\mathrm i[g,G]_\star\)
(new notation introduced in place in the payload); \(\mu=\bar\phi\psi\) the cut density (L3851).
Hypotheses (inputs, stated): constant \(\theta_0\) Darboux class; \(A,G\) polynomial for the
finiteness phrasing (smooth formal data otherwise); \(R\) with smooth boundary; \(f\) smooth, fixed
(\(\partial_\epsilon f=0\)) for the recursion and extraction, compactly supported.

**1. Symbol formula (hand-derived; machine-checked A4a/A4b/A4t).** Conjugation gives
\(\sigma^\mu=\sum_{k\ge0}\frac{\epsilon^k}{k!}\mathcal D^k(y^\mu+\epsilon(\theta_0A)^\mu)\): the
star-exponential adjoint action \(\operatorname{ad}_{-\mathrm i\epsilon G}=\mathcal D\) term by term,
exact as a formal series. The corpus identity \([x^\mu,G]_\star=\mathrm i(\theta_0\partial G)^\mu\)
(L3713) gives \(\mathcal Dy^\mu=\mathrm i[y^\mu,G]_\star=-w^\mu\) exactly (the Moyal series truncates
for linear arguments, so this holds for any \(G\)). Collecting the \(\epsilon^n\) coefficient
(\(n\ge1\)): from the \(k=n\) term \(\frac{1}{n!}\mathcal D^ny^\mu=-\frac{1}{n!}\mathcal D^{n-1}w^\mu\)
and from the \(k=n-1\) term \(\frac{1}{(n-1)!}\mathcal D^{n-1}(\theta_0A)^\mu\), hence
\(s_n^\mu=\frac{\mathcal D^{n-1}}{n!}(n(\theta_0A)^\mu-w^\mu)\). Teeth (machine): the
\((2\theta_0A+w)\) variant fails to give \(h\) (A4t1); the \(\mathcal Dy=+w\) variant gives
\(\theta_0(A+\partial G)\ne\theta_0b\) (A4t2); the opposite ordering \(E\star X\star E^{-1}\) gives
\(b=A+\partial G\), refuting the corpus \(b=A-\partial G\) (A4t3). A4a checks the closed form against
the nested expansion to \(n\le4\) (2D witnesses) / \(n\le3\) (3D, 4D); A4b checks it against the
intertwining recursion \(E\star\sigma=X\star E\). **Coverage: A1-A4 run on all four witnesses**
(output lines 4-26).

**2. Transport recursion (hand-derived; machine-checked B1/B2/B2t/B3).** At \(\epsilon=0\),
\(D_y\sigma=\mathrm{id}\), so \((D_y\sigma_\epsilon)^{-1}\) exists near \(\operatorname{supp}f\) for
small \(\epsilon\) (formally: invertible constant term). The defining equation
\((D_y\sigma_\epsilon)V_\epsilon=\partial_\epsilon\sigma_\epsilon\) (B3, checked coefficient-wise to
\(m\le3\), 2D-C witness) plus \([\epsilon^m]\partial_\epsilon\sigma=(m+1)s_{m+1}\) (literal partial
derivative: the \((j+1)\) factor, see item 6) and the Neumann inverse of
\(D_y\sigma_\epsilon=\mathrm{id}+\sum_{k\ge1}\epsilon^kD_ys_k\) give
\(V_m=(m+1)s_{m+1}-\sum_{k=1}^{m}(D_ys_k)V_{m-k}\). B2 checks the recursion against the
independently-computed Neumann inverse to \(m\le2\) (2D) / \(m\le1\) (3D, 4D); B1 checks
\(V_0=v_1\), \(V_1=2v_2-(v_1\cdot\nabla)v_1\); B2t is the \(2h+(v\cdot\nabla)v\) sign tooth.
**Coverage: B1, B2, B2t run on all four witnesses** (output lines 30-41); B3 on 2D-C only (line 42).

**3. Q[F] identity (hand-derived, two routes; machine-checked at the core C1/C2 and end-to-end D2).**
Route A (smooth cutoff): for smooth \(\eta\), pointwise in \(y\),
\(V_\epsilon\cdot\nabla_y[\eta(\sigma_\epsilon(y))]=\sum_\mu\eta'(\sigma^\mu)(D_y\sigma_\epsilon
V_\epsilon)^\mu=\sum_\mu\eta'(\sigma^\mu)\partial_\epsilon\sigma^\mu=\partial_\epsilon[\eta(\sigma_\epsilon(y))]\)
(the chain rule; C1 checks its coefficients to \(\epsilon^2\) on the two 2D witnesses and to
\(\epsilon^1\) on the 4D witness, tooth C1t). Integration by parts
(\(\int FV\cdot\nabla\chi=-\int\operatorname{div}(FV)\chi\) for compactly supported \(F\); C2 checks
the product-rule core, tooth C2t) turns the derivative of \(Q_\eta[F]=\int F\,\eta(\sigma_\epsilon)\,dy\)
into \(Q_\eta[\partial_\epsilon F-\operatorname{div}(FV_\epsilon)]\) exactly; the draft's cutoff /
global-diffeomorphism paragraph justifies \(\eta\to1_R\) locally (multiply the deformation by a cutoff
equal to one near \(\operatorname{supp}F\); the modified map is a global diffeomorphism for small
\(\epsilon\); no transversality condition on \(v\) is needed).
Route B (pullback, reconstructs the sharp case transparently): \(Q[F](\epsilon)=I_F(\epsilon)=\int_RF(\epsilon,G_\epsilon(z))\det\nabla G_\epsilon(z)\,dz\)
with \(G_\epsilon=\sigma_\epsilon^{-1}\); differentiating \(\sigma_\epsilon(G_\epsilon(z))=z\) gives
\(\partial_\epsilon G_\epsilon=-V_\epsilon\circ G_\epsilon\); Jacobi's formula gives
\(\partial_\epsilon\det\nabla G_\epsilon=-\det\nabla G_\epsilon\operatorname{div}V_\epsilon(G_\epsilon)\);
hence \(\frac{d}{d\epsilon}I_F=\int_R[\partial_\epsilon F-\operatorname{div}(FV_\epsilon)](G_\epsilon)\det\nabla G_\epsilon
=\int_{R_\epsilon}[\partial_\epsilon F-\operatorname{div}(FV_\epsilon)]\,dy=Q[\partial_\epsilon F-\operatorname{div}(FV_\epsilon)]\)
by the change of variables \(y=G_\epsilon(z)\). The Eulerian picture agrees: \(R_\epsilon=G_\epsilon(R)\)
moves with Eulerian velocity field \(-V_\epsilon\) (the particle at \(y\) has Lagrangian velocity
\(\partial_\epsilon G_\epsilon(\sigma_\epsilon(y))=-V_\epsilon(y)\)), so Reynolds transport gives the
same identity. Honest note: an early reading of mine applied Reynolds transport with the Lagrangian
velocity at the wrong point and dropped the \(\nabla f\cdot w\) term, producing an apparent
contradiction with the first-order transport coefficient; the pullback route above (and the boundary
parametrization \(y=G_\epsilon(x)\), \(x\in\partial R\) in the Eulerian route) resolve it, and the
machine end-to-end check D2 (item 4) is the arbiter.
Honest granularity statement (F1-corrected): the pack checks the chain-rule core (C1), the
integration-by-parts core (C2), and the composed identity end-to-end through D2 (\(k\le3\), two 2D
witnesses, two regions, exact integrals); it does not check route B's intermediate Jacobi step
pointwise at every order.

**4. Boundary recursion and cut extraction (hand-derived; machine-checked D1/D2r/D2).** Iterate
\(F^{(0)}=f\), \(F^{(k+1)}=\partial_\epsilon F^{(k)}-\operatorname{div}(F^{(k)}V_\epsilon)\); set
\(Z_1=-fV_\epsilon\), \(Z_{k+1}=\partial_\epsilon Z_k-(\operatorname{div}Z_k)V_\epsilon\). Induction
(\(k\ge1\)): \(F^{(1)}=\partial_\epsilon f-\operatorname{div}(fV_\epsilon)=-\operatorname{div}(fV_\epsilon)=\operatorname{div}Z_1\)
(\(\partial_\epsilon f=0\)); the step uses \(\operatorname{div}\partial_\epsilon=\partial_\epsilon\operatorname{div}\):
\(F^{(k+1)}=\operatorname{div}(\partial_\epsilon Z_k-(\operatorname{div}Z_k)V_\epsilon)=\operatorname{div}Z_{k+1}\).
Then Taylor and the divergence theorem:
\([\epsilon^k]I=\frac{1}{k!}\frac{d^k}{d\epsilon^k}I\big|_0=\frac{1}{k!}\int_RF^{(k)}(0,y)\,dy=\frac{1}{k!}\int_{\partial R}Z_k(0,y)\cdot n\,d\sigma\).
D2r checks the inverse-map residual \(\sigma_\epsilon(G_\epsilon)=z\bmod\epsilon^4\); D2 checks the
extraction end-to-end for \(k=1,2,3\) on the two 2D witnesses (W2C, W2Q) \(\times\) two regions
(disc, square), with the left side computed by exact pullback integration (independent of the
recursion). The 3D and 4D witnesses are covered for the symbol formula (A4a/A4b), the transport
recursion (B1/B2/B2t), the induction (D1), the 343 correspondence (F1/F2) and the inverse map
(F3/F3t); the chain rule (C1) is covered on the 4D witness but not on the 3D witness; and neither
3D nor 4D is covered for the end-to-end extraction, whose region helpers are 2D. G1a-G1c check
the integral helpers against sympy polar/Cartesian integrals and the
divergence theorem on both regions; G2 checks the 2D determinant series bookkeeping; G3 checks
\(E\star E^{-1}=1\bmod\epsilon^4\).

**Block-coverage map (the F1 correction, stated explicitly).** Reading
`output_verify_344_r1.txt` line by line and `verify_344_r1.py` at the loops that produce it:

| Block | 2D-C | 2D-Q | 3D | 4D (off-default \(\theta\)) | Evidence |
|-------|------|------|----|------------------------------|----------|
| A1, A2, A3 (corpus anchors, \(s_1\), \(s_2=h\)) | yes | yes | yes | yes | output L4-15 |
| A4a (nested expansion) | yes, \(n\le4\) | yes, \(n\le4\) | yes, \(n\le3\) | yes, \(n\le3\) | output L16-19 |
| A4b (intertwining recursion) | yes, \(n\le3\) | yes, \(n\le3\) | yes, \(n\le2\) | yes, \(n\le2\) | output L20-23 |
| A4t1-3 (symbol teeth) | yes | — | — | — | output L24-26 |
| B1, B2, B2t (transport recursion + tooth) | yes, \(m\le2\) | yes, \(m\le2\) | yes, \(m\le1\) | yes, \(m\le1\) | output L30-41 |
| B3 (defining equation, coefficient-wise) | yes, \(m\le3\) | no | no | no | output L42 |
| C1 (chain rule) | yes, to \(\epsilon^2\) | yes, to \(\epsilon^2\) | **no** | yes, to \(\epsilon^1\) | output L46-48; script L631-636 |
| C2 (integration-by-parts core) | yes | — | — | — | output L50 |
| **D1 (induction \(F^{(k)}=\operatorname{div}Z_k\))** | yes | yes | yes | yes | output L55-58; script L55-58 of output |
| **D2r, D2 (end-to-end extraction, \(k\le3\))** | yes, disc + square | yes, disc + square | **no** | **no** | output L59-66; script L789-796 |
| D3a/D3b/D3t, D4a/D4b/D4t, D5t | yes | — | — | — | output L67-73 |
| E1, E1t (test-function split) | yes, disc | yes, square | no | no | output L77-80 |
| F1 (343 correspondence, symbol data) | yes, \(n\le4\) | yes, \(n\le4\) | yes, \(n\le3\) | yes, **\(n\le4\)** | output L84-91; script L919 |
| F2 (343 flux correspondence) | yes | yes | yes | yes | output L85-91 |
| F3, F3t (inverse map + tooth) | yes | yes | yes | yes | output L92-99 |
| G1a-G3 (helpers, determinant, star-exponential) | yes | — | — | — | output L103-107 |

The table above is the block-by-block statement of the same coverage, with the output-line and
script-line evidence for each cell; its C1 row is the evidence for the W1 deviation of Decision 21.
The extraction formula itself,
\([\epsilon^k]I=(1/k!)\oint_{\partial R}Z_k(0)\cdot n\,d\sigma\), is the divergence theorem and carries
no witness-dependent structure; D1 verifies the witness-dependent content over the full determined
range on all four witnesses. Extending D2 to 3D/4D would need ball/sphere boundary helpers and is
recorded as avenue 2, not done here.

**5. Corroboration at shared orders (machine-checked D3a/D3b/D4a/D4b/F1/F2/F3).** \(c_1=-\operatorname{div}(\mu v_1)\)
is the 342 first pullback coefficient (D3a, appH L3856); \(R_1=-\int_{\partial R}\mu(v_1\cdot n)\,d\sigma\)
is item (ii)'s first-order transport (D3b, L3583-3587; tooth D3t); \((1/2!)Z_2(0)=W_{342}\) term by
term, i.e. \(B=W\) (D4a; tooth D4t: the \(v_2\)-sign-flipped variant differs by \(2\mu h\));
\(c_2=\operatorname{div}W_{342}\) pointwise (D4b, the 342 divergence identity);
\(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta s_n^\mu=0\) for \(n\le4\) (2D **and 4D**) /
\(n\le3\) (3D) is the 343 every-order identity on the symbol data (F1; the F2 flux-correspondence check
is implied by the A1/A2 teeth and the F1 identity, not independent evidence - documented in the script);
the inverse map \(u_1=-v_1\), \(u_2=(Dv_1)v_1-v_2\) (L3853-3854) and my derived \(u_3\) match the
substitution solve (F3; tooth F3t on the \(u_2\) sign). The draft's eq. (6) split is checked against
the pullback route with \(f_\epsilon\) (E1; tooth E1t on the mixed-term sign). The fixed-f tooth D5t
fires: the naive \(f_\epsilon\)-substitution into the \(Z\)-extraction gives a different \(\epsilon^2\)
coefficient (difference \(-5\pi/16\)), confirming the scope statement "the displayed split is an
order-\(\epsilon^2\) statement, not an every-order recursion".

**6. The (j+1) bug (researcher implementation bug; draft correct).** My first implementation of the
\(Z\)-recursion coefficient extraction used \([\epsilon^j]\partial_\epsilon Z_k=(Z_k)_{j+1}\); the
correct extraction for a literal partial derivative is \([\epsilon^j]\partial_\epsilon Z_k=(j+1)(Z_k)_{j+1}\).
The factor is 1 at \(j=0\) (so \(Z_1\), \(Z_2\), \(F^{(1)}\), \(F^{(2)}(0)\) and the \(k=1,2\)
extractions passed either way) but 2 at \(j=1\), which corrupted \(W_3\to R_3\). The failure was
caught by the Reynolds-transport oracle: rigorous transport on the moving region (item 3) forces
\(\int_R(F^{(k)}(0)-k!\,c_k)=0\) for every \(k\); at \(k=3\) this failed by \(-67\pi/8\) on the
W2Q/disc witness while all intermediate quantities were internally consistent. A hand "verification"
of \(F^{(3)}(0)\) initially replicated the same missing factor (not independent); the oracle broke the
tie. After the fix, D2 passes for both 2D witnesses \(\times\) two regions \(\times\) \(k=1,2,3\)
(the 3D and 4D witnesses pass D1, the induction, over the full determined range).
The draft's eqs. (7)-(8) state the recursion as formal series identities with \(\partial_\epsilon\) a
literal partial derivative, which is correct as written; the bug was mine, not the draft's. Lesson
recorded for the pack: every hand check that replicates an implementation's conventions is not
independent evidence; an oracle derived from different first principles is.

**7. Draft assessment.** No mathematical error found in the draft. Eq. (1) verified by re-derivation
and A4a/A4b; eq. (2) by B1/B2/B3; eq. (3) by both routes above plus C1/C2; eq. (4)-(5) equal the
integrated 342 record term by term (\(B=W_{342}\), D4a) - dropped from the payload per import-review
correction 1 and cited instead; eq. (6) by E1 with the fixed-f scope tooth D5t; eqs. (7)-(8) by D1/D2
with the renaming note. The draft's section-2 existence assumption ("the actual real symbol exists and
is jointly smooth ... The formal series alone does not establish existence, convergence or
self-adjointness") and section-4 two-case statement ("If the actual symbol is smooth, this holds
through any finite order. Otherwise (7) and (8), computed with the formal series, define the
corresponding formal boundary coefficients") are compressed in the payload into the global formal
caveat ("Every object below is a formal power series in \(\epsilon\); no existence, convergence or
self-adjointness is established.") plus the scope-paragraph statement that the order-\(\epsilon^3\)
symbol "is given only as a formal coefficient whose actual existence is not established". The gatekeeper
confirmed in round 1 that this compression preserves the substance (no existence/convergence/
self-adjointness claim is made anywhere in the payload); it is unchanged in round 2.

**8. Literature.** No external citations: the payload introduces no `\cite`, no new BibTeX entry, and
imports no external mathematical result (all identities are internal to the corpus or derived here).
`scripts/citecheck.py` was therefore not needed; nothing in the payload rests on an unverified
literature claim. The draft's `verify_A_cut.py` and its parallel-workspace provenance are not used as
evidence; all verification is the in-repo pack below. Round 2 adds no literature and no citation.

**9. Round-2 Finding-2 edit: why the coefficient-wise display is the right content.** The round-1
payload displayed \(\operatorname{div}X_\epsilon^\mu=\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta
\sigma^\mu=0\), which appH L3894 already records verbatim (modulo a trailing comma), followed by the
gloss "that is \(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta s_n^\mu=0\) for every \(n\)" -
which restates appH L3895-3896 in different words. The two statements are equivalent because
\(\sigma^\mu=y^\mu+\sum_{n\ge1}\epsilon^n s_n^\mu\) and \(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta
y^\mu=0\) (the Hessian of a coordinate vanishes), so the total identity splits coefficient by coefficient.
The *new* content of this package is the coefficient-wise statement on the symbol data, which is what
F1 checks and what the round-1 review lists as derived relative to the corpus. Round 2 therefore keeps
that content in the display and drops the duplicate, keeping the paragraph's display-per-identity style
and its consume-by-reference framing ("the every-order identity of the second-order dressed derivative
paragraph"). No new assumption: the mechanism (constant antisymmetric \(\theta_0\) against a symmetric
Hessian) is the corpus's, applied to \(s_n^\mu\) instead of \(\sigma^\mu\).

## Claim classification

Unchanged from round 1 (the round-2 edits touch the coverage record and one payload display, not any
mathematical claim).

- **Established (formal identities), conditional on the stated hypotheses** (constant \(\theta_0\)
  Darboux class; smoothness of the formal symbol near \(\operatorname{supp}f\) for finite-order
  readings; \(\partial_\epsilon f=0\) for the recursion/extraction; polynomial symbols for the
  finiteness phrasing): the symbol formula and its specializations; the transport recursion and
  \(V_0,V_1\); the chain rule; the Q[F] identity (smooth-cutoff form exact; sharp form by the pullback
  derivation); the induction \(F^{(k)}=\operatorname{div}Z_k\) (\(k\ge1\)); the cut extraction
  \([\epsilon^k]I=\frac{1}{k!}\int_{\partial R}Z_k(0)\cdot n\,d\sigma\); the order-\(\epsilon^2\)
  test-function split (an \(\epsilon^2\) statement only); the corroboration identities at the shared
  orders (\(s_1=v_1\), \(s_2=h\), \(k=1\to\) item (ii), \(k=2\to B=W_{342}\), \(B_2=W\cdot n\),
  \(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta s_n^\mu=0\) coefficient by coefficient, inverse
  map \(u_1,u_2\)). Machine verification (86 checks) supports but does not replace these derivations.
- **Input (not derived here)**: the constant-\(\theta_0\) Darboux class and the lift data \(A,G\);
  the corpus records consumed as anchors (L3583-3587, L3713, L3716, L3853-3858, L3869, L3892-3896,
  L2637); the smoothness hypotheses above.
- **Unresolved (not established)**: existence, convergence, self-adjointness of the formal series; the
  actual order-\(\epsilon^3\) and beyond symbols as operator data; canonical momenta, state and centre
  beyond first order; the Presentation-A algebra of `def:rhoD` beyond first order; `ass:dictionary`;
  the identification sub-problem; the cut of the bare noncommuting \(X\); control of the bare-vs-dressed
  operator difference recorded in the 341 paragraph. **And, as a verification-coverage matter (not a
  mathematical one): the end-to-end extraction is not machine-verified in 3D or 4D.**
- **Conjecture**: none asserted. **Phenomenological input/fit**: none.

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`. Pure insertion; nothing is removed, replaced or
rewritten; no existing equation is touched. **Round 2 changes the inserted payload in one place only**
(the 343-corroboration display, Finding 2); the anchor, the insertion point, the scope and the closer
are unchanged.

- **Anchor** (occurs exactly once in PRE at line 3927; the stem `\paragraph{Missing step.}` alone occurs
  nine times, hence the two-line anchor), quoted with its boundary:
  `\paragraph{Missing step.}` / `Either route of the Problem~A item of Section~\ref{sec:ch17-done}:`
- **Insertion point**: immediately before the anchor, i.e. after the integrated 343 paragraph (which
  ends `...leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its completion
  PROGRAMME CONDITIONAL.` at L3925, followed by one blank line). The payload is preceded by that blank
  line and ends with its own closer plus one blank line, so the blank-line join is preserved.
- **Stale passages elsewhere**: none. The payload does not replace any existing passage; the draft's
  stale premise and stale anchors (import review, "Stale anchors" section) live only in the untrusted
  draft and are corrected in the payload text (premise restated; anchors re-verified live).
- **Draft content dropped or rephrased** (all pipeline corrections, none mathematical): draft section 3
  eqs. (4)-(5) dropped as a term-by-term duplicate of the integrated 342 result (cited instead via the
  \(k=2\) corroboration sentence); process language removed ("proposal 341" -> "the paragraph on the
  operator identity of the dressed coordinate"; "Proposals 330-332" -> omitted, the induced-density
  discussion is out of scope for this paragraph; `verify_A_cut.py` -> the in-repo pack);
  `\varepsilon`->`\epsilon`; markdown delimiters -> manuscript `\(...\)`/`\[...\]` conventions; LF ->
  CRLF; the draft's `W_k` -> `Z_k` (Weyl-operator collision, appH L2637); the draft's `dS` -> the
  corpus boundary measure `d\sigma`; the draft's "prepared state" phrasing -> the corpus phrasing
  "the state and the centre are not extended beyond first order". **Round 2 adds one more drop**: the
  round-1 343-corroboration display, itself a duplicate of appH L3894 (Finding 2), replaced by the
  coefficient-wise form.
- **Payload** (`payload_src_344_r2.tex`, 5,902 B, sha1 `731e2fd94d453231235f79f8a20f2dd2132a8af0`,
  101 CRLF, ASCII-only, pure CRLF, no BOM, ends `PROGRAMME CONDITIONAL.\r\n\r\n`).
  Superseded round-1 payload: `payload_src_344_r1.tex`, 6,016 B, sha1
  `4ffc2f1a7204f68365b7d7e758f2182d0e7678db`, 102 CRLF - **preserved untouched on disk**, not deleted
  (Decision 20). Pre-correction round-1 versions are recorded in Decisions Taken 12 and 17.

```latex
\paragraph{The dressed symbol and the dressed cut at every perturbative order
(formal continuation; bounded).}
The second-order dressed cut is recorded in the paragraph on the second-order cut of
the Darboux-class lift, and the second-order dressed derivative in the paragraph on
the second-order dressed derivative, induced density and centre. This paragraph
continues the dressed symbol and the dressed cut to every perturbative order within
the constant-\(\theta_0\) Darboux class. Keep the notation of the paragraph on the
second-order symbol remainder: \(X^\mu=x^\mu+\epsilon\theta_0^{\mu\alpha}A_\alpha\),
\(E=\exp_\star(\mathrm i\epsilon G)\), \(\sigma^\mu=E^{-1}\star X^\mu\star E\),
\(b=A-\partial G\), \(v_1=\theta_0b\), \(v_2=h\), so that
\(\sigma^\mu=y^\mu+\epsilon v_1^\mu+\epsilon^2v_2^\mu+O(\epsilon^3)\). Write
\(\mathcal Dg=\mathrm i[g,G]_\star\) for the star-commutator derivation and
\(w^\mu=(\theta_0\partial G)^\mu=\theta_0^{\mu\alpha}\partial_\alpha G\). Every
object below is a formal power series in \(\epsilon\); no existence, convergence or
self-adjointness is established.

Conjugation gives the formal series
\[
  \sigma^\mu=\sum_{k\ge0}\frac{\epsilon^k}{k!}\,\mathcal D^k
  \bigl(y^\mu+\epsilon(\theta_0A)^\mu\bigr),
\]
and since \(\mathcal Dy^\mu=-w^\mu\) the coefficients of
\(\sigma^\mu=y^\mu+\sum_{n\ge1}\epsilon^ns_n^\mu\) obey the symbol formula
\[
  s_n^\mu=\frac{\mathcal D^{\,n-1}}{n!}\bigl(n(\theta_0A)^\mu-w^\mu\bigr),
  \qquad n\ge1 .
\]
For \(n=1\) this is \(s_1=v_1=\theta_0b\), for \(n=2\) it is \(s_2=v_2=h\), the
recorded second-order symbol, and for \(n=3\) it is \(s_3=\tfrac16\mathcal D^2(3\theta_0A-w)\);
on polynomial symbols each \(s_n\) is a finite polynomial that retains
all Moyal terms.

Let \(R\subset\mathbb R^d\) have smooth boundary and outward normal \(n\), let
\(R_\epsilon=\{y:\sigma_\epsilon(y)\in R\}\), and let \(I(\epsilon)=\int_{R_\epsilon}f\,dy\)
for a fixed smooth test density \(f\), which in the cut form is \(f=\bar\phi\psi\).
The transport velocity \(V_\epsilon=(D_y\sigma_\epsilon)^{-1}\partial_\epsilon\sigma_\epsilon\),
expanded as \(V_\epsilon=\sum_{m\ge0}\epsilon^mV_m\), has coefficients
\[
  V_m=(m+1)s_{m+1}-\sum_{k=1}^{m}(D_ys_k)\,V_{m-k},
  \qquad V_0=v_1,\quad V_1=2v_2-(v_1\cdot\nabla)v_1 .
\]
For a smooth \(F(\epsilon,y)\) supported in one fixed compact set for small
\(\epsilon\), put \(Q[F](\epsilon)=\int F(\epsilon,y)\,1_R(\sigma_\epsilon(y))\,dy\) over
\(\mathbb R^d\). The chain rule
\[\partial_\epsilon[\eta(\sigma_\epsilon(y))]=V_\epsilon\cdot\nabla_y[\eta(\sigma_\epsilon(y))]\]
holds for smooth \(\eta\); integration by parts and approximation of the indicator
then give
\[
  \frac{d}{d\epsilon}Q[F]=Q\bigl[\partial_\epsilon F-\operatorname{div}(FV_\epsilon)\bigr] .
\]
Set \(F^{(0)}=f\) and iterate \(F^{(k+1)}=\partial_\epsilon F^{(k)}-\operatorname{div}(F^{(k)}V_\epsilon)\),
and define the boundary flux vectors
\[
  Z_1=-fV_\epsilon,\qquad Z_{k+1}=\partial_\epsilon Z_k-(\operatorname{div}Z_k)\,V_\epsilon ,
\]
written \(Z_k\) because \(W_k=e^{\mathrm ik\cdot X/2}\) already denotes the Weyl
operator of this appendix. By induction \(F^{(k)}=\operatorname{div}Z_k\) for \(k\ge1\), and
therefore
\[
  [\epsilon^k]\,I(\epsilon)=\frac{1}{k!}\int_{\partial R}Z_k(0,y)\cdot n\,d\sigma ,
  \qquad k\ge1 .
\]
The symbol formula, the transport recursion, the boundary recursion and the cut
extraction together determine every coefficient of the fixed-test-function dressed
cut without inverting \(\sigma_\epsilon\).

At \(k=1,2\) this reproduces the recorded cut. The case \(k=1\) gives the
first-order boundary transport \(-\int_{\partial R}(v_1\cdot n)\,f\,d\sigma\) of
item (ii), and the case \(k=2\) gives \(Z_2(0)=2W\) with \(W\) the vector of the
second-order cut paragraph, so that \([\epsilon^2]I=\int_{\partial R}W\cdot n\,d\sigma=\int_{\partial R}B_2\,d\sigma\).
The symbol data also carry the every-order
identity of the second-order dressed derivative paragraph,
\[\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta s_n^\mu=0,\qquad n\ge1,\]
the antisymmetric \(\theta_0\) against the symmetric Hessian.

If the test density itself depends on the background,
\(f_\epsilon=f_0+\epsilon f_1+\epsilon^2f_2+O(\epsilon^3)\) with common compact
support, the first application of the transport identity term by term gives
\[
  [\epsilon^2]\,I(f_\epsilon)=\int_Rf_2\,dy-\int_{\partial R}f_1\,(v_1\cdot n)\,d\sigma
  +\int_{\partial R}W[f_0]\cdot n\,d\sigma ,
\]
with \(W[f_0]\) the second-order cut vector at density \(f_0\). This separates the
change of the fixed cut, the mixed change and the change of the cut; it does not
compute the background dependence of a state. The boundary recursion and the cut
extraction require \(\partial_\epsilon f=0\): for a background-dependent
\(f_\epsilon\) one has \(F^{(k)}\ne\operatorname{div}Z_k\), and the displayed split
is an order-\(\epsilon^2\) statement, not an every-order recursion.

These are formal statements about the symbol of the dressed coordinate matrices and
the spectral cut \(1_{\sigma^{-1}(R)}(J^Y)\) of the commuting tuple \(J^Y\). They
do not extend the cut of the bare noncommuting coordinates \(X\), and they do not
control the difference between the two operators recorded in the
paragraph on the operator identity of the dressed coordinate. The Presentation-A algebra of Definition~\ref{def:rhoD}, the momenta, the
state and the centre are not extended beyond first order; the order-\(\epsilon^3\)
symbol is given only as a formal coefficient whose actual existence is not
established; Assumption~\ref{ass:dictionary} is not derived; and the identification
sub-problem is not addressed. This every-order formal continuation leaves
Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its completion
PROGRAMME CONDITIONAL.
```

- **Byte accounting** (generator-persisted, `output_payload_344_r2.txt`): PRE 1,841,813 B sha1
  `a6488e6f...` + INS 5,902 B sha1 `731e2fd9...` = POST 1,847,715 B sha1
  `30f44f5f148ff222ca9ffe6156f280194557d798`; 1,841,813 + 5,902 = 1,847,715 exactly. Anchor PRE line
  3927, POST line 4028; payload occupies POST lines 3927-4027; `splice_before` recomputes POST by
  slicing and asserts the blank-line join. Round 1 for comparison: INS 6,016 B, POST 1,847,829 B,
  anchor at POST line 4029, payload POST lines 3927-4028. The 114 B difference is exactly the
  Finding-2 edit (195 B removed, 81 B added) plus the one fewer CRLF.
- **No** new labels, no new citations, no bib changes, no changes to any other file.

## Verification scripts

All under `proposals/344-every-order-dressed-symbol-cut/`. Round-2 files are new names; **no round-1
file was modified or deleted** (Decision 20). The verify script is self-contained (imports only `sys`,
`itertools`, `math`, `sympy`; reads no files; corpus constants are re-encoded as sympy expressions with
their appH line provenance in comments), so it can be re-run from any working directory.

**File inventory (round 2).**

| File | Bytes | sha1 | Role |
|------|-------|------|------|
| `proposal-r2.md` | (this file) | (see report) | round-2 proposal record |
| `proposal-r1.md` | 50,963 | `8046623a5f80dfb31b8b260d9c792eafdbf37769` | round-1 record, preserved |
| `review-r1.md` | 31,184 | `8226293d7290ffb0bce589747fc28d7caf4640fa` | gatekeeper r1 review **+ part-C Addendum**; read in full |
| `payload_src_344_r2.tex` | 5,902 | `731e2fd94d453231235f79f8a20f2dd2132a8af0` | **round-2 payload** (101 CRLF) |
| `payload_src_344_r1.tex` | 6,016 | `4ffc2f1a7204f68365b7d7e758f2182d0e7678db` | superseded payload, preserved |
| `make_payload_344_r2.py` | 5,002 | `91f2681be1d845ca4e5e91ec6126c1ffc2e5c979` | round-2 generator |
| `make_payload_344_r1.py` | 3,479 | `75c3f92871153b1e1908cb31a93390c681413394` | round-1 generator, preserved |
| `apply_344_r2_payload_edit.py` | 10,228 | `033a9147ebef8ab8b6124f740497382b6d5ae73a` | Finding-2 byte surgery + 36 checks |
| `appH-spliced-344-r2.tex` | 1,847,715 | `30f44f5f148ff222ca9ffe6156f280194557d798` | spliced file for the certificate |
| `appH-spliced-344-r1.tex` | 1,847,829 | `59d37665009ce39fa9daafb7b6e82afa327491d5` | superseded splice, preserved |
| `output_payload_344_r2.txt` | 1,591 | `4eaa3d18b628798a93a59a988a32eb79e8d4eebf` | generator output |
| `output_cert_344_r2.txt` | 827 | `d179c4527c7d7b99d5a57839569981e4c2395fb1` | compile certificate output |
| `output_payload_edit_344_r2.txt` | 3,245 | `e6b9a18fe4c4cf9628de72940c5144d22060aaa6` | Finding-2 edit check output |
| `verify_344_r1.py` | 44,654 | `a6e34aaf7abb1460926714ecd6f46579de2fa48e` | verification pack, **unchanged in round 2** |
| `output_verify_344_r1.txt` | 9,367 | `8e2896421cd67f759a037b84f63a534b6708daaf` | pack output, preserved |
| `output_verify_344_r2.txt` | 9,367 | `8e2896421cd67f759a037b84f63a534b6708daaf` | pack re-run in round 2; **byte-identical** to the r1 output (P8e) |
| `verify_344_r2_prose.py` | 22,294 | `463e831b47b9b4390112acdac4b7757d27de9cec` | round-2 prose, payload-block, snippet-pin and exit-propagation check (68 checks) |
| `output_verify_344_r2_prose.txt` | (this run) | (dispatch reply) | its output; written last, after every other edit to this file |
| `apply_344_r2_prose_edit.py` | 24,744 | `572f858e925944fd0f4fe2a2f3722150ae223537` | the E1-E9 prose surgery; content-based mode detection, post mode re-verifies (33 checks) |
| `output_apply_prose_edit_344_r2_dry.txt` | 2,980 | (dispatch reply) | dry run, **pre-refactor** script version (40 checks) |
| `output_apply_prose_edit_344_r2.txt` | 3,174 | (dispatch reply) | the `--write` run that applied E1-E9, **pre-refactor** script version (41 checks) |
| `output_apply_prose_edit_344_r2_postmode.txt` | (this run) | (dispatch reply) | post-mode re-verification with the current script (33 checks) |

Note on self-reference and on the output hashes.  `verify_344_r2_prose.py` prints this
file's own length and sha1 on its last two lines, and `output_verify_344_r2_prose.txt` is
produced by the run that checks this file, so no hash of an output can be recorded inside
this file without invalidating the output it describes.  The four output hashes marked
"(dispatch reply)" above are therefore reported in the round-2 dispatch message, and item 5
is run **after** every other edit to this file, so the persisted output corresponds to this
file as it stands.  The two script hashes are recorded here and are
final: neither script is edited after the runs that persist their outputs.

**Reproduction pack** (exact commands and expected invariant outputs):

1. Finding-2 payload edit (36 checks, with positive controls):
   `python -I proposals/344-every-order-dressed-symbol-cut/apply_344_r2_payload_edit.py`
   Expected final lines, verbatim: `ALL CHECKS PASS (36 checks)` then `EXIT 0`. Invariants the
   gatekeeper should re-check: `X0a r1 contains OLD exactly once  count=1`;
   `X1a byte accounting ... 6016 - 195 + 81 = 5902`; `X2b CTRL the detector FIRES on r1`;
   `X2c the detector does NOT fire on r2`; `X2d CTRL the detector FIRES on a mutant r2 with OLD
   restored`; `X4a ... new 79 B vs appH 100 B`; `X5a` delta equals the pinned dict; `X5c ... (7/7
   teeth fire)`; `X6a payload_src_344_r2.tex on disk equals the computed bytes  disk sha1
   731e2fd94d453231235f79f8a20f2dd2132a8af0`. Add `--write` to recreate the payload from scratch.
   Persisted output: `output_payload_edit_344_r2.txt`.
2. Verification pack (**unchanged; re-run this round**):
   `python -I proposals/344-every-order-dressed-symbol-cut/verify_344_r1.py`
   Expected final lines, verbatim: `ALL CHECKS PASS (86 checks)` then `EXIT 0` (on failure: the failed
   check names and `EXIT 1`, exit status 1). Persisted outputs: `output_verify_344_r1.txt`
   and `output_verify_344_r2.txt` (re-run this round), both 9,367 B, sha1
   `8e2896421cd67f759a037b84f63a534b6708daaf`, byte-identical to each other - the pack is
   unchanged in round 2 and its output is reproducible. Key invariants the gatekeeper should
   re-check
   off default: D2 (end-to-end \([\epsilon^k]I=\frac{1}{k!}\oint Z_k(0)\cdot n\), \(k\le3\), witnesses
   W2C/W2Q \(\times\) disc/square; W3/W4 are covered by D1 only among the region-dependent checks, the
   region helpers being 2D); D4a (\((1/2!)Z_2(0)=W_{342}\) term by term); D5t (fixed-f tooth, difference
   \(-5\pi/16\)); A3 (\(s_2=h\)); F1 (\(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta
   s_n^\mu=0\), \(n\le4\) on 2D and 4D, \(n\le3\) on 3D); teeth A4t1-3, B2t, C1t, C2t, D3t, D4t, E1t,
   F3t must all fire (variants fail). Parameter coverage beyond defaults: 4D witness with off-default
   \(\theta\) (\(\theta_{03}=\theta_{12}=1\)), square region, non-default polynomial degrees,
   \(n\le4\)/\(k\le3\) ceilings.
3. Payload generator (run from the repository root):
   `python -I proposals/344-every-order-dressed-symbol-cut/make_payload_344_r2.py`
   Expected key lines, verbatim: `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants
   hold)`; `PRE sha1 a6488e6fc6a06fc63c1ee5874bcf66b7e50eee2d  1841813 B  -- pin OK`; `anchor unique;
   PRE line 3927; preceded by blank line`; `INS sha1 731e2fd94d453231235f79f8a20f2dd2132a8af0  5902 B
   CRLF=101`; `INS == source bytes (already canonical CRLF): True`; `escape-survival: OK (backslash
   multiset identical)`; `duplication guard: OK (appH L3894 display absent; coefficient-wise form
   present;` / `CTRL fired on the round-1 payload)`; `payload guards: CLEAN`; 22 lines
   `CTRL-FIRED ...` and zero `CTRL-DEAD`; `POST  sha1 30f44f5f148ff222ca9ffe6156f280194557d798
   1847715 B`; `anchor PRE line 3927, POST line 4028`; `payload POST lines 3927-4027`; `GENERATE OK`.
   Persisted output: `output_payload_344_r2.txt`, 1,591 B, sha1
   `4eaa3d18b628798a93a59a988a32eb79e8d4eebf`. Generator: `make_payload_344_r2.py`, 5,002 B, sha1
   `91f2681be1d845ca4e5e91ec6126c1ffc2e5c979`. The generator writes
   `appH-spliced-344-r2.tex` (1,847,715 B, sha1 `30f44f5f148ff222ca9ffe6156f280194557d798`) for the
   certificate. Kit lines pasted from the persisted output: `payload guards: CLEAN`; CTRL-FIRED for
   bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label:no-such-label-kit,
   display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer,
   closer-count, closure-claim, process-language, new-label, escape-tail, inline-split,
   double-backslash-cmd, orphan-name (22/22 fired, 0 dead).
4. Out-of-repo compile certificate (scratch OUTSIDE the repository, per kit assertion):
   `python -I scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/namcg344cert-r2 chapters/appH-microscopic-proofs.tex=proposals/344-every-order-dressed-symbol-cut/appH-spliced-344-r2.tex --probe "every perturbative order" --probe "already denotes the Weyl operator of this appendix" --probe "paragraph on the operator identity of the dressed coordinate"`
   Expected, verbatim: replacement line `30f44f5f148ff222ca9ffe6156f280194557d798
   chapters/appH-microscopic-proofs.tex (1847715 B)`; `sequence: pdflatex; bibtex; pdflatex; pdflatex
   rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined references: 0, multiply defined: 0, "There were
   undefined": 0`; `bibtex Warning--: 0`; `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` (the single
   0.245pt box is the pre-existing baseline box, identical in the 342/343 certificates and in the round-1
   344 certificate; right-margin discipline satisfied: zero boxes above 2pt); `Output written: 722 pages,
   5009294 bytes`; probes 2, 1, 1; `throwaway repo (core.autocrlf=input): git diff --check rc=0, 0
   lines`; `control (trailing space injected): git diff --check rc=2 -> FIRED`; `scratch trees removed:
   True`; `CERT PASS`. Persisted output: `output_cert_344_r2.txt`, 827 B, sha1
   `d179c4527c7d7b99d5a57839569981e4c2395fb1`.
   **Probe note**: the three probes are the round-1 set, unchanged. No new probe was added for the
   Finding-2 edit because the edit is entirely inside a *display*; `pdftotext` rendering of
   sub/superscripted math is not reliable enough to probe, and a text probe cannot distinguish round 1
   from round 2 (the edit changed no prose line). The change is proved mechanically instead, by
   `apply_344_r2_payload_edit.py` (X1, X2, X5) and by the generator's duplication guard.
5. Round-2 prose and payload-block check:
   `python -I proposals/344-every-order-dressed-symbol-cut/verify_344_r2_prose.py`
   Expected final lines: `ALL CHECKS PASS (NN checks)` then `EXIT 0`. It asserts that (i) each of
   the five F1-corrected sentences occurs exactly once in `proposal-r2.md`, up to the two
   documented deviations W1/W2 and the two ellipsis expansions, with every superseded round-1
   sentence absent; (ii) the A1 ceiling correction is present and the r1 form absent; (iii) no
   sentence and no line of `proposal-r2.md` ties D2 or the extraction to four witnesses except
   through a printed allow-list of the five legitimate corrective / co-occurrence lines; (iv) the
   fenced `latex` payload block in `proposal-r2.md` is byte-identical to
   `payload_src_344_r2.tex` up to the trailing blank line and LF/CRLF; (v) the six snippets are
   extracted from `review-r1.md` and their normalized sha1 is pinned; (vi) round-1 files are
   untouched and the round-2 pack output is byte-identical to the round-1 one; (vii) the exit-code
   propagation of both scripts is checked on the persisted outputs; and (viii) every positive
   control fires (a mutant with the r1 sentence restored, a mutant with the r1 payload block
   restored, a mutant with a backslash eaten, a mutant D2/four-witness line, a mutant
   exit-code line).
   Persisted output: `output_verify_344_r2_prose.txt`.
6. Round-2 prose surgery (E1-E9), one-shot:
   `python -I proposals/344-every-order-dressed-symbol-cut/apply_344_r2_prose_edit.py`
   The script does **not** gate on a sha1 pin: it detects its mode from two mutually exclusive
   content marks (the withdrawn re-worded sentence, present only pre-surgery; the supplied
   snippet's second sentence with the W1 substitution, present only post-surgery), so it stays
   re-runnable after later edits move this file on. The sha1 audit trail is printed, not enforced:
   PRE 68,527 B, sha1 `6b7c406cdfb981ab37857f758465c570dab41c85`; the post-surgery states recorded
   when the branch was written are `728c5318...` (74,195 B), `9d4cb8d3...` (74,195 B) and
   `191576ae...` (77,904 B). Against the file as it now stands it runs in **post mode** and
   prints, verbatim: `X1 surgery SKIPPED: the file on disk is already post-edit`, then
   `ALL CHECKS PASS (33 checks)` and `EXIT 0`; it writes nothing. In **pre mode** it applies the
   seven anchored replacements plus the two anchor-and-insert edits, asserts the byte accounting
   `68527 + 5668 = 74195`, and writes only with `--write`. Invariants the gatekeeper should re-check:
   `X0e W1_ORIG occurs exactly once in the supplied snippet 2  count=1`; `X0f the deviation touches
   only the W1 span  delta +80 B`; `X2d snippet 2 (with W1) occurs exactly once, contiguously
   count 1`; `X2e/X2f the withdrawn re-wording is gone`; `X3b CTRL re-inserting C1 into the 3D/4D
   list breaks contiguity`; `X3c CTRL the un-deviated supplied snippet is absent from the record`.
   The snippets are extracted from `review-r1.md` at run time, never retyped, so this script and
   `verify_344_r2_prose.py` both fail if the supplied text is amended.
   **Honesty note on the two earlier outputs**: `output_apply_prose_edit_344_r2_dry.txt` (40 checks)
   and `output_apply_prose_edit_344_r2.txt` (41 checks, the run that wrote the file) were produced by
   the pre-refactor version of the script, before the post-mode branch was added; they are not
   reproducible with the current script against the current file, and are kept as the audit trail of
   the surgery itself. The current script's own run is
   `output_apply_prose_edit_344_r2_postmode.txt` (33 checks, `EXIT 0`).
7. Not run: the draft's `verify_A_cut.py` (absent from this repository; task instruction: MUST
   NEVER BE RUN). No foreign script was executed.

Hand-derived vs machine-checked, honestly:
- **Hand-derived, machine-checked**: symbol formula (A1-A4); transport recursion (B1-B3); chain rule
  and product rule cores (C1-C2); induction \(F^{(k)}=\operatorname{div}Z_k\) over the full determined
  range (D1); inverse-map residual (D2r); end-to-end extraction \(k\le3\) on the two 2D witnesses by
  two regions (D2); corroboration identities (D3a/b, D4a/b, F1-F3); split (E1); integral helpers and
  determinant/star-exponential teeth (G1-G3).
- **Hand-derived, not pointwise machine-checked at every step**: route B of the Q identity (Jacobi +
  change of variables - verified end-to-end through D2 and through the C1/C2 cores, not stepwise);
  the Eulerian-velocity reading of the Reynolds oracle (used to find the (j+1) bug, not separately
  coded); the draft's cutoff/diffeomorphism justification paragraph (route A's local-global step -
  argued, not coded).
- **Machine-only**: nothing. Every checked claim has a hand derivation in this section or in the
  script's comments.
- **Not machine-checked anywhere (round-2 record)**: the end-to-end extraction in 3D and 4D. This is a
  coverage gap, not a doubt about the formula, which is the dimension-independent divergence theorem.

## Decisions Taken

Round-1 Decisions 1-18 stand unchanged and are not repeated here; they are recorded in
`proposal-r1.md` L486-558 and none of them is re-opened by round 2. Round-2 decisions:

19. **Finding 2: option (a) taken** (the gatekeeper's recommended minimal edit), not option (b).
    Reasons, in order of weight:
    (i) **Option (b) is not executable by me.** It requires recording the duplication in
    `reports/ledger.md`; the proposal-only rule forbids me to write anywhere outside
    `proposals/344-every-order-dressed-symbol-cut/`. Choosing (b) would mean handing a bookkeeping step
    to the orchestrator that can be lost, whereas (a) is fully actionable now.
    (ii) **(a) removes the defect rather than annotating it.** CLAUDE.md's "the smallest text that
    accurately records the result" and the corpus's consume-by-reference discipline (the 341 and 342
    ledger records both stress "consumed not re-derived"; import-review correction 1 exists for exactly
    this) point at deleting the duplicate. A ledger annotation would leave the payload re-recording
    integrated text and would have to be re-adjudicated by every future duplication review.
    (iii) **(a) puts the NEW content on display.** The coefficient-wise identity
    \(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta s_n^\mu=0\), \(n\ge1\), is the statement F1
    checks and the one the round-1 review lists under "DERIVED relative to the corpus"; in round 1 it
    sat in a subordinate "that is ..." clause behind a duplicate display. The paragraph's
    display-per-identity style is preserved.
    (iv) **(a) is margin-safe and certified.** The replacement display is 79 B against the 100 B appH
    L3894 display and the 101 B display it replaces (`X4a`, `X4b`), appH L3894 compiles with no
    overfull box, and the round-2 certificate reports the identical margin figures to round 1
    (total 1, > 2.0pt 0, max 0.245pt, 722 pages).
    (v) **No new physics, no new assumption.** The mechanism is the corpus's (constant antisymmetric
    \(\theta_0\) against a symmetric Hessian); the only change is which object it is applied to.
    Rejected alternative: option (b), keep the display and record the duplication - rejected on (i)
    and (ii). Rejected alternative: drop the display entirely and keep only the prose sentence (the
    review's "stricter alternative") - rejected because it would lose the coefficient-wise statement
    from the payload's displayed content and break the paragraph's display-per-identity style for no
    gain in margin safety.
20. **Supersession and file policy for round 2.** New files carry round-2 names
    (`*_r2.tex`, `*_r2.py`, `output_*_r2.txt`, `appH-spliced-344-r2.tex`); **no round-1 file was
    modified, overwritten or deleted**, so the auditable round-1 bytes survive (the Decision-17
    precedent of recording superseded hashes, upgraded to preserving the bytes themselves per the
    pinned-file supersession lesson). Superseded hashes: payload `4ffc2f1a7204f68365b7d7e758f2182d0e7678db`
    (6,016 B) -> `731e2fd94d453231235f79f8a20f2dd2132a8af0` (5,902 B); splice
    `59d37665009ce39fa9daafb7b6e82afa327491d5` (1,847,829 B) ->
    `30f44f5f148ff222ca9ffe6156f280194557d798` (1,847,715 B); generator output
    `53c07a217b7908fde9c72b97d65a0d3c02c020bd` -> `4eaa3d18b628798a93a59a988a32eb79e8d4eebf`;
    certificate output `80e05a72957fb91983c1719d53699bf273acee68` ->
    `d179c4527c7d7b99d5a57839569981e4c2395fb1`. The round-1 generator and the round-1 spliced file are
    kept for the gatekeeper's diff; the integrator must splice the **round-2** files.
21. **Deviation W1 from the supplied Finding-1 snippet (forced by evidence; revertible only by
    reintroducing a false statement).** The supplied L196-198 snippet lists "the chain rule (C1)" among
    the blocks for which "the 3D and 4D witnesses are covered". The pack does not run C1 on the 3D
    witness: `verify_344_r1.py` L631-636 calls `chain_rule` on `W2C`, `W2Q` and `W4` only, and
    `output_verify_344_r1.txt` L46-48 contains `C1[2D-C]`, `C1[2D-Q]` and `C1[4D]` with no `C1[3D]`.
    Propagating the snippet verbatim would put a false coverage statement into the normative
    block-coverage map - the same defect class Finding 1 exists to remove. Minimal correction applied:
    C1 is moved out of the "3D and 4D" list and stated as "covered on the 4D witness but not on the 3D
    witness". Every other word of the snippet is verbatim. The full coverage map is now given as a
    table in Research and reasoning item 4, line-referenced to the persisted output.
22. **Deviation W2 from the supplied Finding-1 snippet (precision qualifier; revertible on request).**
    The supplied L428-429 snippet says "W3/W4 are covered by D1 only". Read literally against the same
    sentence, which goes on to list A3 and F1 as key invariants and both run on W3/W4, that is false;
    the intended reading is "among the region-dependent extraction checks". Five words were added
    ("among the region-dependent checks") to make the intended reading explicit. This is a wording
    choice, not a mathematical one, and is recorded here so the gatekeeper can revert it if the
    verbatim form is preferred.
23. **Additional correction A1 (found by the researcher, not flagged in round 1).** r1 L207 gave the F1
    ceilings as "n<=4 (2D) / n<=3 (3D, 4D)". The script's loop is
    `for wit, N in ((W2C, 4), (W2Q, 4), (W3, 3), (W4, 4))` (L919) and the persisted output line 90 reads
    `F1[4D off-default]  theta_0^{ab} d_a d_b s_n^mu = 0, n <= 4`. Corrected to "n<=4 (2D and 4D) /
    n<=3 (3D)". The correction strengthens the recorded coverage to what the script actually does; it
    adds no claim. Note the ceilings differ by check, not by witness family alone: A4a is n<=4 on 2D
    and n<=3 on 3D/4D (output L16-19), while F1 is n<=4 on 2D/4D and n<=3 on 3D (output L84-91).
24. **D2 is not extended to 3D/4D in round 2.** The gatekeeper recorded this as an alternative to the
    correction and as avenue 2. It is not required for closure: the extraction formula is the
    dimension-independent divergence theorem, D1 verifies the witness-dependent content on all four
    witnesses, and the gatekeeper independently closed the 2D gap by exact monomial integration
    (review-r1, Checks performed, Part D: 13/13 on W2C and 13/13 on W2Q, `GKD_EXIT=0`, `GKF_EXIT=0`).
    Per the derivation-first dispatch priority, avenue 2's plausible outcomes are "more coverage" or "a
    dimension-dependent bookkeeping error", not a new derivation step, so it is recorded and not
    proposed as the next package while any positive-aimed avenue is open (avenue 1: the momenta and
    state ingredients).
25. **Round-2 record form.** `proposal-r2.md` is a complete revision of the proposal record (the 340
    precedent), not a delta: the integrator and the gatekeeper work from one document. Sections whose
    content the gatekeeper found sound are carried forward verbatim; the only substantive changes are
    the five F1 corrections, the A1 correction and the payload block.
26. **The gatekeeper's part-C Addendum is recorded and requires no action.** `review-r1.md` grew
    during this round (27,039 B, sha1 `54d640f5...` -> 31,184 B, sha1 `8226293d...`) by the
    addition of `## Addendum to review-r1 (post-submission completion of my independent part C)`
    at L177-193. Read in full; the round-2 record now discloses it in Source reading. It resolves
    the gatekeeper's own part-C FAIL as an index scramble in its temporary script, confirms route
    B's Jacobi step independently, adds a third integration route, and states that no finding
    against the proposal arises and that Findings 1-3 stand as written. It changes no verdict,
    adds no finding, and touches none of the six supplied snippets (all fenced blocks sit at
    L126-169, before the heading at L177). Rejected alternative: treating the Addendum as a new
    review round requiring a `proposal-r3.md` - rejected because the gatekeeper's own text says
    the verdict and the three findings are unchanged, so there is nothing new to revise.
27. **Snippet 2 restored to verbatim contiguity; the researcher's re-wording withdrawn.** In the
    first round-2 draft the supplied L196-198 snippet was split: its first sentence was applied
    verbatim at the r1 location and its second sentence was re-worded ("the symbol formula
    (A1-A4)" for the supplied "(A4a/A4b)", plus a "So:" lead-in) and moved into the
    block-coverage map after the table. That was a third, undocumented deviation from the
    supplied text, and it widened a coverage claim beyond what was supplied, in the very finding
    that exists to remove over-claimed coverage. Corrected: snippet 2 now appears contiguously
    and verbatim at the r1 L196-198 location with exactly the W1 substitution of Decision 21,
    and the block-coverage table's lead-out is a pointer to it rather than a restatement. The
    table itself is kept - the dispatch requires the record to "state explicitly which blocks
    the 3D and 4D witnesses DO and DO NOT cover", and a line-referenced table does that better
    than prose. `verify_344_r2_prose.py` P1f/P7d test the contiguity directly, so a re-split
    cannot pass silently.
28. **Cosmetic re-wrap after the surgery, proved content-neutral, and its exact extent.** A
    re-wrap of two short wrapped lines was applied after the surgery: the `The table above ...`
    lead-out **was** re-wrapped to the house column width; the item-4 `G1a-G1c ...` continuation
    **was not** (it still carries the surgery's original wrapping, with one short line). The edit
    was applied only after asserting that the whitespace-normalized text of `proposal-r2.md` is
    byte-for-byte unchanged by it, and the file size was identical before and after (74,195 B), so
    no check outcome, byte-accounting pin or claim depends on it. Wrapping is not load-bearing by
    construction: every prose check in `verify_344_r2_prose.py` that touches these sentences
    (P1f, P1g, P1h, P1i, P7d) compares whitespace-normalized text, and the surgery script's mode
    detection uses two wrapping-free content marks. Recorded because it moved the file sha1 from
    `728c53186e714374af2dea91788ab6e591160bd2` to `9d4cb8d38ae91b817a4772ae1b0c5413076c9835`.

## Milestone assessment

**Routine.** No MILESTONE.md trigger applies, and round 2 does not change that assessment: Problem A
stays OPEN, nothing is closed, no operator-level datum beyond first order is derived, and
`ass:dictionary` and the identification sub-problem are untouched. Round 1 was assessed "routine" and
the gatekeeper returned MILESTONE: none; round 2 changes one payload display and six prose statements,
which cannot move a trigger. The gatekeeper decides.

## Status-label recommendation

**None.** No label, priority or completion classification changes anywhere, in round 1 or round 2. The
payload closer restates Problem A's existing labels verbatim (appH L16-17: OPEN / CRITICAL PATH for the
matrix-derived label / PROGRAMME CONDITIONAL), and the round-2 edit does not touch the closer.
Critical-path list, as re-derived from current sources in round 1 and unchanged: the full-GR /
matrix-derived scope of Chapter 17 (`sec:ch17-done`, ch17-agenda L711) requires A, B, C, D1, E, F,
G-derived and N; H, I, J remain optional within their stated scopes. The affected edge
`A.beyond-first-order-algebra-all-orders` stays attempted-open pending pathfinder re-ranking; this
package records progress on it, not a state change.

**For the ledger writer (not a label change).** The 344 ledger record must state the D2 coverage as
**two 2D witnesses (W2C, W2Q) by two regions (disc, square), k<=3, verified exactly**, and must state
that the 3D and 4D witnesses are covered by D1 (the induction) and by A/B/F but **not** by the
end-to-end extraction D2, whose region helpers are 2D. Round 1's "four witnesses x two regions" for D2
was wrong and must not be carried into the record.

## Author decision needed

None. The round-1 RESEARCHER-DECISION flag (Finding 2) is resolved in Decisions Taken 19 in favour of
the NAMCG derivation record: the payload now carries the coefficient-wise statement the package derives,
and drops text already in the tree. The two snippet deviations (W1, W2) are researcher wording/accuracy
choices recorded in Decisions Taken 21-22; W1 is not revertible without reintroducing a false coverage
statement, W2 is revertible on the gatekeeper's instruction.

## Remaining open step

To close the original Problem A target, still required (appH L3927-3956): route (a) a derivation of
`ass:dictionary` from the matrix model (Hilbert space, Weyl map, continuum limit, per-order \(\Theta\)
error, Presentation-A carrier of \(\Phi^I{}_A\) with left action `eq:Dmu-Phi`); or route (b)
re-derivation of the dependent chains, whose Presentation-A-algebra sub-problems are (i) construction
of the algebra on nonconstant backgrounds with slice, canonical momenta, state and centre beyond first
order, and (ii) the error-controlled identification with \(H_D\) or \(U_{\mathrm{ent}}\) for the general
non-quadratic matrix model. Concretely, what this package leaves open on its own edge: actual
existence/convergence/self-adjointness of the formal series (the draft's section-2 smoothness
assumption); the order-\(\epsilon^3\) and beyond symbols as operator data (the 341 degree-regime
analysis bounds the second-order closed form; no analogous operator-level statement is derived here);
momenta, state and centre beyond first order; and the identification sub-problem. The every-order cut
extraction is a formal datum of the slice/cut ingredient; upstream of the identification sub-problem,
no transfer beyond the recorded corroboration at \(k\le2\) is claimed.

**Verification-side open items, ranked (derivation-first).**

1. **Carry the same every-order machinery to the momenta and state ingredients** (items (iii)-(v) of
   the constant-block lift, appH L3589-3616). Most promising for the mission: the symbol formula now
   gives \(s_n\) at every order and the recursion gives \(V_m\) at every order, so the binding
   constraint on the identification sub-problem has moved from "no every-order symbol" to "no
   every-order momenta/state". This is avenue (2) of the ledger's list at L11092-11094, of which this
   package completes only the symbol half. Positive-aimed: its success criterion is a new derivation.
2. **Extend D2/D2r to 3D and 4D** (ball/sphere and 4D ball/sphere boundary helpers). Closes the
   round-1 coverage gap for real. Not derivation-grade for Problem A: the extraction formula is the
   dimension-independent divergence theorem, so the plausible outcomes are "more coverage" or "a
   dimension-dependent bookkeeping error". Recorded, deprioritized per the derivation-first directive.
3. **Push the extraction to k=4 and the symbol to n>=5** on at least one witness, guarded by the
   \((j+1)\) factor and the Reynolds oracle. Tests whether k=3 correctness was structural or lucky.
4. **Verify route B's intermediate steps at higher order** (mod \(\epsilon^3\)) and record route B in
   the corpus as the second derivation of the \(Q[F]\) identity; currently only route A is in the
   payload.
5. **Promote \(u_3\) (and \(u_4\)) to a corpus record** next to the 342 inverse-map coefficients,
   giving the every-order continuation a second anchor beyond the substitution solve.

## Special instructions for the gatekeeper

- **What round 2 changed, exhaustively**: (i) five prose statements (F1), (ii) one prose statement
  (A1, the F1 ceilings at r1 L207), (iii) one payload display (F2, option (a)), (iv) the new round-2
  files and their hashes, (v) the coverage table in Research and reasoning item 4. Everything else is
  carried forward from round 1 verbatim. **No mathematics, derivation, formal caveat, scope statement
  or closing sentence changed.**
- **Check the two deviations first** (Decisions Taken 21-22). W1: confirm from
  `verify_344_r1.py` L631-636 and `output_verify_344_r1.txt` L46-48 that C1 has no 3D instance, and
  rule on whether the corrected sentence is acceptable in place of the supplied one. W2: rule on the
  five-word qualifier; revert to verbatim if preferred, it changes no fact.
- **The payload is now round 2.** Splice `payload_src_344_r2.tex` / `appH-spliced-344-r2.tex`
  (sha1 `30f44f5f...`, 1,847,715 B), **not** the round-1 files, which are preserved for the diff.
  Superseded sha1s are in Decisions Taken 20.
- **Verify the Finding-2 edit is the only payload difference.** `apply_344_r2_payload_edit.py` does
  this mechanically (X1a byte accounting 6016 - 195 + 81 = 5902; X1d slice recomputation; X2b-X2d
  duplication detector with both controls; X5a-X5c escape survival with 7/7 teeth). A diff of
  `payload_src_344_r1.tex` against `payload_src_344_r2.tex` must show exactly the L73-74 -> L73 change.
- **The five F1 corrections must be verbatim** apart from W1/W2. `verify_344_r2_prose.py` asserts each
  corrected sentence occurs exactly once and each superseded round-1 sentence zero times, with positive
  controls on both directions.
- **Right margin**: the round-2 certificate reports `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` -
  identical to the round-1 certificate, the 342 baseline and the 343 certificate. Zero boxes above 2pt.
  Pages 722 (unchanged); the PDF is 112 B smaller than round 1, consistent with the shorter payload.
- **Scope limits, unchanged**: the payload is a formal continuation. It must not be read as asserting
  existence, convergence or self-adjointness of any operator; the caveat appears in the notation
  paragraph and the scope paragraph - verify both survive. It closes nothing; Problem A's labels are
  restated, not changed. No identification with \(H_D\) or \(U_{\mathrm{ent}}\) is made or implied.
  `ass:dictionary` is not derived.
- **The k=3 issue was my bug, not the draft's**: the draft's eqs. (7)-(8) are correct as
  literal-partial-derivative series identities; the \((j+1)\) factor enters at coefficient-extraction
  time. If you re-derive D2, extract \([\epsilon^j]\partial_\epsilon Z_k=(j+1)(Z_k)_{j+1}\) and the
  Reynolds oracle \(\int_R(F^{(k)}(0)-k!c_k)=0\) will confirm it.
- **D2 is the key end-to-end check** (recursion vs exact pullback integration, \(k=1,2,3\), the two
  2D witnesses \(\times\) disc/square). To re-run it off default you must add a witness to the loop
  at `verify_344_r1.py` L789 and, for a 3D/4D witness, ball/sphere region helpers; the square region
  is already in the default pair. The teeth A4t1-3, B2t, C1t, C2t, D3t, D4t, E1t, F3t must fire
  (variants fail), and G1a checks both closed forms against sympy polar integrals.
- **Do not state or imply that the end-to-end extraction is verified in 3D or 4D.** It is not. D1 (the
  induction) is verified on all four witnesses; the extraction is not.
- **D5t confirms the fixed-f scope is load-bearing**: naive \(f_\epsilon\)-substitution into the
  \(Z\)-extraction gives a different \(\epsilon^2\) coefficient (difference \(-5\pi/16\)). Do not accept
  any payload wording that drops \(\partial_\epsilon f=0\) or states the split as an every-order
  recursion.
- **Corrections 12-15 must still be present in the payload**: the attribution phrase "the paragraph on
  the operator identity of the dressed coordinate" (NOT orbit-covariance), "on polynomial symbols each
  \(s_n\) is a finite polynomial", "for \(k\ge1\)" on the induction, "commuting tuple \(J^Y\)". The
  round-2 certificate's third probe re-confirms the attribution phrase (found: 1).
- **Payload mechanics**: `closer_token` `formal continuation leaves` must occur exactly once; the
  closer guard pins the final bytes `PROGRAMME CONDITIONAL.\r\n\r\n`; `allow_inline_split=False` means
  every line's `\(...\)` must balance (max inline body 78 B < 90, unchanged by the Finding-2 edit).
- **Anchors**: PRE pin `a6488e6fc6a06fc63c1ee5874bcf66b7e50eee2d` / 1,841,813 B was re-hashed live at
  the start of round 2 and is unchanged (`chapters/` clean at HEAD `a3ed08d`); if the tree has moved
  (any integration), re-pin before splicing. The two-line anchor is mandatory (the stem occurs nine
  times). The anchor is preceded by a CRLF blank line (asserted).
- **Never run `verify_A_cut.py`**: it is absent from this repository by design; all verification is
  `verify_344_r1.py` (self-contained, no file reads, sympy only).
- **Re-check list**: the \(B=W_{342}\) term-by-term identity (D4a) and the \(v_2\)-sign tooth (D4t,
  difference \(2\mu h\)); the item (ii) first-order transport (D3b, L3583-3587); the 343 correspondence
  F1/F2 (F2 is implied by A1/A2 teeth + F1, documented in-script, not independent evidence); the
  inverse-map \(u_3\) (derived here, matched against the substitution solve in F3 - not a corpus
  record).
- **The corroboration paragraph still exceeds the import review's "one sentence" guidance** (Decision
  16); the round-1 review did not rule on strictness and round 2 does not change the paragraph's
  sentence count. Rule on strictness if you consider it blocking.