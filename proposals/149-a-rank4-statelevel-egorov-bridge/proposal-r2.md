# Proposal 149-a-rank4-statelevel-egorov-bridge, round 2

## Round-1 review response (review-r1.md: ACCEPT WITH REQUIRED REVISIONS)

- Finding 1 (required, payload): clause replaced in `payload_src_r2.tex` exactly as directed -
  "These are exact symbolic identities verified by symbolic computations," replacing
  "These are exact symbolic identities with firing positive controls for every check,"; rest of the
  sentence unchanged; no other payload byte changes. Guards, escape_survival and STAR controls re-run and
  re-fired; new pins below; certificate re-run on the new bytes.
- Finding 2 (proposal text): "Proposed changes" boundary description corrected (the quoted "These two
  paragraphs..." sentence is at appH L174; the paragraph preceding the anchor ends "These three
  paragraphs..." at L208). Splice is anchor-based; nothing mechanical changed.
- Finding 3 (proposal text): Result summary now states the extension correctly: the printed L182 identity
  already holds for all compactly supported smooth symbols; the increment is dropping compact support
  (polynomial growth), not extending a smaller stated class.
- Finding 4 (note, no action): acknowledged; the check-history paragraph already records why the payload's
  generic translation vector is correct for either vector, and the payload text was not changed for this.
- Nothing else changed: core battery (mathematics), anchor, guards, closer and claim tiers are unchanged
  from r1 as accepted by the review.

## Result

On the integrated rank-4 \(A_{4,12}\) stationary point, the dictionary commutator remainder vanishes
**identically at every order** in the noncommutativity parameter \(\ell\) on the Weyl symbol algebra of
the background. Concretely: (i) the Moyal commutator of the quadratic symbols \(x_k\) with any symbol
truncates exactly to the Poisson bracket (order-2 term symmetric and cancelling; orders \(\ge3\) carry
\(\partial^3 x_k=0\)); (ii) the printed pair identity \([X_k,Q_{\alpha,n}(f)]=\mathrm i\,Q_{\alpha,n}(\Theta_{kl}\partial_l f)\)
(matrix-trace paragraph, appH L182) already holds for every compactly supported smooth symbol on
\(\Omega\); the increment here is the drop of compact support: the identity continues, with no remainder and
no asymptotics, for every smooth symbol of polynomial growth on \(\Omega\); (iii) the step iterates, \((\mathrm i^{-1}\operatorname{ad}X_k)^mQ(f)=Q(D_k^mf)\),
because \(D_k\) lowers the \(x\)-degree; (iv) integrating the verified operator ODE along the complete
linear flows \(\Phi_{k,t}\) gives the exact finite-time Egorov identity
\(e^{\mathrm itX_k}Q_{\alpha,n}(f)e^{-\mathrm itX_k}=Q_{\alpha,n}(f\circ\Phi_{k,-t})\). Freezing \(\Theta\)
to a constant \(\Theta(x_*)\) restores a nonzero remainder (control fires), the quantity measured by the
integrated local \(s/r_*\) bound, so the identity and the bound concern different dictionaries.
Tier: derived symbolic operator identities on the integrated representation data; this closes nothing —
Problem A stays OPEN (the missing step is the matrix-model continuum limit and dictionary derivation, not
the per-order remainder of this algebra). No status, priority or completion text is touched.

## Target and status

- Problem A (ledger, `sec:status-A`, read in full): "Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- Original target (ch17, eq:dict-again passage, L390-392 verbatim): "A derivation must specify the Hilbert
  space, Weyl map, continuum limit, and error at each order in \(\Theta\)".
- This package attacks exactly the **"error at each order" clause** for the explicit \(A_{4,12}\)
  representation (frontier chain 4 head, edge `A.map.rank4-statelevel-egorov-bridge`, SME-scout route 2).
  It derives the clause on the Weyl algebra: the per-order remainder is exactly zero.
- Dependencies: none new. Inputs are the integrated appH data (items 142/143/145) used read-only:
  \(E_0=\zeta\cdot\nabla+1,E_1=\zeta_2\partial_1-\zeta_1\partial_2,E_2=\mathrm i\zeta_1,E_3=\mathrm i\zeta_2\);
  \(X_k=\mathrm i\ell E_k\); symbols \(x_k\); \(\Theta_{kl}(x)=\ell c_{kl}{}^mx_m\); \(\Omega=\{r^2>0\}\);
  \(\rho=\ell^{-2}r^{-2}\); Weyl pairs \(U_{\alpha,n}\).
- Classification: PROGRAMME CONDITIONAL (unchanged); the package is a derived sub-lemma of the A clause,
  not a closure. Nothing is marked solved; Problem A remains OPEN / CRITICAL PATH.
- Proposal 147 (parked noncentral reading) is neither presupposed nor quoted; only the integrated
  142/143/145 appH text is used. `ass:dictionary` is untouched.

## Source reading

digest + targeted reads (scratch/digest.md was noted; targeted reads were used because no definition,
assumption, scope or status statement is changed, so a rule-3(c) full scan is not triggered). Read in
full: `chapters/appH-microscopic-proofs.tex` L146-211 (the whole Problem A block, including the five
paragraphs and the Missing step); the eq:dict-again passage of `chapters/ch17-agenda.tex` (L380-395);
`scripts/payload_kit.py` (guard and splice semantics); `reports/sme-scout-20261201-0209.md`.
`python -I scripts/label_index.py eq:dict-again` -> defined once at `chapters/ch17-agenda.tex:385`, no
other use site; the payload adds the only use. No unreadable files.

## Research and reasoning

**Setting (integrated input).** \(E_k\) on \(L^2(\mathbb R^2)\), \(X_k=\mathrm i\ell E_k\),
\([X_k,X_l]=\mathrm i\ell c_{kl}{}^mX_m\) with \(c_{02}{}^2=c_{03}{}^3=c_{12}{}^3=1,\ c_{13}{}^2=-1\);
symbols \(x_0=-\ell(\zeta_1p_1+\zeta_2p_2),x_1=\ell(\zeta_1p_2-\zeta_2p_1),x_2=-\ell\zeta_1,x_3=-\ell\zeta_2\)
(degree \(\le2\) in \((\zeta,p)\)); \(D_k=\Theta_{kl}(x)\partial_l\).

**Step 1 - exact Moyal truncation (C3).** For \(b\) quadratic and any \(g\),
\(x_k\star g=\sum_n(\mathrm i/2)^n\Lambda_P^n(x_k,g)/n!\): the \(n=0\) term is symmetric and cancels in the
commutator, \(n=1\) gives \(\mathrm i\{x_k,g\}\), \(n=2\) is symmetric and cancels in the commutator,
\(n\ge3\) carries \(\partial^3x_k=0\). Hence \([x_k,g]_\star=\mathrm i\{x_k,g\}\) exactly. Checked
symbolically against the pairing-operator series to order 6 for every polynomial \(g\) of degree \(\le4\)
and all \(k\); a cubic input fails it (control fires), so truncation is a property of the quadratic-symbol
input, not of the test class. Third derivatives of each \(x_k\) vanish identically (C3b).

**Step 2 - quantization (C2, C2c, C5k).** Weyl full-symmetrization \(W\) of symbols polynomial in
\(p\) (recursion over slots; constants \(W(z_1p_1)=z_1(-\mathrm i\partial_1)-\mathrm i/2\),
\(W(\zeta\cdot p)=-\mathrm i(\zeta\cdot\nabla+1)\) verified) reproduces \(X_k=W(x_k)\).

**Step 3 - all-order commutator step (C6).** \([X_k,W(f\circ x)\,\cdot]=\mathrm i\,W((D_kf)\circ x)\,\cdot\)
verified symbolically for all 35 monomials \(f\) of degree \(\le3\) in the \(x\)-labels and every \(k\)
(as operator actions on a Schwartz test symbol), i.e. the exact statement that every higher-derivative
correction of eq:dict-again is zero. A symmetrization-constant control fires (dropping the \(O(1)\) terms
breaks it). By the exact truncation of Step 1 this is not merely checked but mechanistically necessary for
every smooth symbol of polynomial growth; the extension uses the standard Weyl calculus
\(\operatorname{Op}(a)\operatorname{Op}(b)=\operatorname{Op}(a\star b)\) on polynomial symbols (established theory).
**Step 3b - iteration (C9 + corollary).** \(D_k\) lowers \(x\)-degree by one, so Step 3 applied to
\(D_k^mf\) (still in the checked class) gives \((\mathrm i^{-1}\operatorname{ad}X_k)^mW(f\circ x)=W(D_k^mf\circ x)\)
for all \(m\ge1\), deg \(f\le3\); an independent m=1..3 spot check on four deg-3 monomials, all \(k\), passes.

**Step 4 - geometry (C5).** \(D_k\) are the linear fields \((0,0,\ell x_2,\ell x_3)\),
\((0,0,\ell x_3,-\ell x_2)\), \((-\ell x_2,-\ell x_3,0,0)\), \((-\ell x_3,\ell x_2,0,0)\);
\([D_k,D_l]=\ell c_{kl}{}^mD_m\) (the field realization of \(A_{4,12}\)); \(\operatorname{tr}M_0=2\ell\)
(non-unimodular; trace density \(\rho\) still invariant, Liouville checked, control fires); \(\Omega\) is
flow-invariant; flows are the coadjoint dilation \(e^{\ell t}\), the rotation \(\ell t\) and the two
shears, complete with group law (C5h), and commute with the \((x_0,x_1)\)-translations
\(x\mapsto x+(v_0,v_1,0,0)\) (C5l).

**Step 5 - finite-time Egorov (C7 + integration).** With the flow pullback substituted simultaneously,
\(W\bigl(\partial_t(f\circ\Phi_{k,-t})\bigr)=\mathrm i[X_k,W(f\circ\Phi_{k,-t})]\) is verified symbolically
in \(t\) for six \(f\) (including the cross monomials \(x_0x_3,x_1x_2\)) and all \(k\). The operator
equation integrates: both sides of \(e^{\mathrm itX_k}W(f\circ x)e^{-\mathrm itX_k}=W(f\circ\Phi_{k,-t})\)
are Schwartz-valued strongly continuous one-parameter families (the printed self-adjointness statement:
\(\mathrm iE_k\) essentially self-adjoint on Schwartz, Schwartz-preserving group), so the Heisenberg ODE
with the same initial datum has one solution on that core. For the pairs,
\(Q_{\alpha,n}=U_{\alpha,n}W(\cdot)U_{\alpha,n}^{\dagger}\) and \(U_{\alpha,n}^{\dagger}X_0U_{\alpha,n}=X_0-\ell\alpha\),
\(U^{\dagger}X_1U=X_1+\ell n\), \(U^{\dagger}X_{2,3}U=X_{2,3}\) (C8b): the scalar shifts commute with
\(X_k\), so conjugation carries the Q00 identity to \(Q_{\alpha,n}\) unchanged.

**Step 6 - frozen-bivector contrast (C7-CTRL).** Freezing \(\Theta\) to \(\Theta(x_*)\) leaves a nonzero
remainder for \(f=x_0\) (control fires): the printed local \(s/r_*\) bound measures a different
(frozen-chart) dictionary deviation; identity and bound neither supersede nor imply each other.

**Step 7 - pair shear (C8, C8c, C8d, C8e).** \(U=e^{\mathrm i(\alpha\ln|\zeta|+n\theta)}\): exact
\(U^{\dagger}pU=p+\nabla\Lambda\); the pair-level exactness \([X_k,Q_{\alpha,n}(f)]=\mathrm iQ_{\alpha,n}(D_kf)\)
for deg \(f\le2\) (C8c) is the printed identity re-derived with \((\alpha,n)\) present; the symbol shear
\(U W(f\circ x)U^{\dagger}=W(f\circ y)\), \(y=x+(\ell\alpha,-\ell n,0,0)\) (C8d) — the sign follows from
\(\zeta\cdot\nabla\Lambda=\alpha\), \(\zeta_1\partial_2\Lambda-\zeta_2\partial_1\Lambda=+n\) together with the conjugation pullback \(p\mapsto p-\nabla\Lambda\) and \(X_k=\mathrm i\ell E_k\); re-conjugating reproduces C8b (\(U^\dagger X_0U=X_0-\ell\alpha\), \(U^\dagger X_1U=X_1+\ell n\));
a cubic \(U\)-phase breaks it (C8-CTRL fires).

**Check-history honesty (verification-side fixes found during round 1).** (a) A flow-pullback written as an ordinary dict `subs` is
sequential: \(x_3\) inside the just-substituted value of \(x_2\) got re-substituted, which made C7 fail;
fixed with `simultaneous=True` (C5i/C5j/C7/C8d/C5l), C7 then passes. (b) C6 was a 16-monomial sample while
its label said "all monomials deg<=3"; the full 35-monomial space is now checked, so the payload's "every
test symbol of degree \(\le3\)" is literal. (c) C8d failed twice, for two reasons, before its
math was right: first its rhs built \(W(f\circ y)\) from \(y\) still written in the \(x\)-labels, without the
substitution into \((\zeta,p)\), so the Weyl symmetrizer treated \(x_0,\dots,x_3\) as \(p\)-constant and every
test failed for either candidate sign; second, an intermediate "fix" flipped the shift sign, which was itself
wrong and was reverted after re-deriving the conjugation pullback (Step 7 above: the true shear is
\(+\ell\alpha\) in \(x_0\), \(-\ell n\) in \(x_1\)). C8-CTRL additionally had an algebra slip (fixed to the
lhs-minus-target form). After these fixes C8d passes and C8-CTRL fires. All controls re-verified firing. The
payload carried one deliberate edit in round 1: the commuting translation vector now reads
\(\ell(\alpha,-n,0,0)\), the true pair-shear vector, replacing \(\ell(-\alpha,n,0,0)\) written before the shear
sign was re-derived; the statement is true for every constant \((v_0,v_1)\) (C5l, generic), so nothing beyond
this one vector symbol changed.

**Comparison with the original target.** ch17 demands four items (Hilbert space, Weyl map, continuum limit,
error at each order). This package derives the fourth, on the Weyl algebra, conditionally on the integrated
representation data. It does not derive the dictionary from the matrix integral, does not select \((\alpha,n)\)
or the ordering datum, and does not give an \(N\to\infty\) statement: the error at each order is zero only
once the Weyl map is the one printed; the selection and limit remain the missing step. Literature context
(SME-scout route 2 records verified): no published error-control theorem for a matrix-to-Poisson dictionary
exists (Rieffel's convergence theorems are compact-orbit; Barmeier-Schmitt is a strict quantization of
polynomial Poisson structures without a matrix-model state trace; Borot-Guionnet is asymptotic); this
package writes the exact-remainder statement directly on the explicit representation, as the scout advises.
Not independently verified beyond record level: the scout's citation set itself.

## Claim classification

- Steps 1-4 identities and all CTRL firings: established symbolic derivations (scripts re-runnable),
  conditional on the integrated \(A_{4,12}\) representation data (input, read-only).
- Extension "every smooth symbol of polynomial growth" (Step 3) and the Moyal-composition use in Step 2:
  established mechanism (truncation for arbitrary smooth \(g\)) plus standard Weyl calculus; conditional on
  that standard theory being applicable to the printed symbols (polynomial, so yes within its hypotheses).
- Step 5 integration of the Heisenberg ODE and the unitary functional-calculus chain to \(Q_{\alpha,n}\):
  derived from the verified infinitesimal identities plus standard operator theory (essentially-adjoint
  generator with invariant Schwartz core; unitary conjugation of \(C^*\)-functions).
- Frozen-\(\Theta\) remainder nonzero: established (control).
- "Error at each order in \(\Theta\) is exactly zero on the Weyl algebra": derived statement, scoped as
  above; NOT a derivation of the dictionary, the continuum limit, or the pair selection (unresolved steps
  of Problem A).

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`, under `sec:status-A` (Problem A block), inserted
immediately before the Missing-step paragraph. Nothing is removed or reworded; no status/priority/
completion text is touched; no new labels; no bib change; Problem A stays OPEN/CRITICAL PATH/PROGRAMME
CONDITIONAL by omission of any closure language (the payload closes with an explicit scope sentence).

- Boundary (end of the paragraph immediately preceding the anchor, appH L208, exactly once):
  `...These three paragraphs therefore do not derive the dictionary assumption and do not close Problem~A.`
  (r2 correction of the r1 description: the sentence `These two paragraphs therefore do not derive the
  dictionary assumption and do not close Problem~A.` is real and unique but sits at appH L174 inside the
  Weyl-pair paragraph, not at the splice boundary. The splice is anchor-based; the anchor is unchanged.)
- Anchor (unique, kept): `\paragraph{Missing step.}` + newline + `An error-controlled identification of the algebraic inclusion`
- Generator: `make_payload_r2.py` splices before that anchor (identical to the accepted `make_payload.py`
  except the source/output filenames). PRE `d342a745b1e42e695d76efa70a7d30d6b8c7ec2e`
  / 979674 B; INS `ff6ea542a2e60e20cd2c7ddd729d23bd5a943050` / 2980 B (CRLF, ends closer+CRLF CRLF);
  POST `5d7f55f9ff82b8c96331b7d6ce1efe58e801b020` / 982654 B; anchor PRE line 210; payload occupies POST
  lines 210-219; POST independently recomputed by slicing (SLICE-CHECK OK).
- Spliced file for review: `appH-spliced-r2.tex`; payload only: `insert-r2.tex` (both byte-identical to
  the pins above).
- Payload text (file `payload_src_r2.tex`, sha1 `7d758c52aab221ec1c94aa2ac49c405fa049d288`):

```latex
\paragraph{Per-order vanishing of the dictionary remainder on the Weyl algebra of the rank-\(4\) point.} Keep the background, the symbols \(x_k\), the Weyl pairs and the trace of the preceding paragraphs. Each \(x_k\) has degree at most \(2\) in \((\zeta,p)\). For a constant Poisson structure the second term of the Moyal commutator series is symmetric in the two factors and cancels in the commutator, and every term of order three and higher carries three derivatives of \(x_k\) and vanishes; the identity \([x_k,g]_\star=\mathrm i\{x_k,g\}\) was checked against the pairing-operator series to order \(6\) for every polynomial \(g\) of degree \(\le4\), and a cubic symbol in place of \(x_k\) fails it, so the truncation is a property of the quadratic-symbol input, not of the test class. Hence the commutator identity of the paragraph on the matrix trace,
\[
[X_k,Q_{\alpha,n}(f)]=\mathrm i\,Q_{\alpha,n}(\Theta_{kl}\partial_lf),
\]
extends from the symbol class stated there to every smooth symbol \(f\) of polynomial growth on \(\Omega\), as an operator identity on the Schwartz space and, for the pairs, on compactly supported smooth functions of \(\zeta\neq0\), and the higher-derivative corrections of Equation~\eqref{eq:dict-again} vanish on this class identically at every order in \(\ell\). The step is stable under iteration: \((\mathrm i^{-1}\operatorname{ad}X_k)^mQ(f)=Q(D_k^mf)\) for every \(m\ge1\), with \(D_k=\Theta_{kl}(x)\partial_l\), verified for all test symbols of degree \(\le3\) in the \(x\)-labels and every \(k\). The fields \(D_k\) are complete, preserve \(\Omega\), close under \([D_k,D_l]=\ell\,c_{kl}{}^mD_m\), and have for flows the coadjoint dilation, the rotation and the two shears, each of which commutes with the \((x_0,x_1)\)-translations \(x\mapsto x+\ell\,(\alpha,-n,0,0)\); integrating the operator equation along the flow gives the exact finite-time Egorov identity
\[
e^{\mathrm itX_k}\,Q_{\alpha,n}(f)\,e^{-\mathrm itX_k}=Q_{\alpha,n}\bigl(f\circ\Phi_{k,-t}\bigr),
\]
where \(Q=Q_{0,0}\) and \(\Phi_{k,t}\) is the flow of \(D_k\). Every matrix element of the dictionary commutator between states in the invariant domain therefore equals that of the Poisson symbol with zero remainder: on the Weyl algebra of this background the error at each order in \(\Theta\) is exactly zero. Freezing \(\Theta(x)\) to \(\Theta(x_*)\) restores a nonzero remainder of size \(s/r_*\), which is the quantity bounded in the paragraph on the local constant-\(\Theta\) form, so the bound and the identity concern different dictionaries and neither supersedes the other. These are exact symbolic identities verified by symbolic computations, and they do not supply a continuum limit of the matrix model, select the Weyl pair or the ordering datum, treat products of two general symbols, fluctuations, or the identification demanded in the missing step below; this paragraph does not derive the dictionary assumption and does not close Problem~A.
```

- Stale passages elsewhere: none. The payload adds no label and changes no equation; `eq:dict-again`
  acquires exactly one use site.

## Verification scripts

Folder: `proposals/149-a-rank4-statelevel-egorov-bridge/`.

1. `s149_egorov_core.py` (sha1 `d5ff6f942001642687fc890d06e18294995b6e9c`) - C1..C9 operator battery,
   every central identity in this proposal. Re-run from the repo root:
   `python -I proposals/149-a-rank4-statelevel-egorov-bridge/s149_egorov_core.py`
   Expected invariants: all PASS lines fire (including `C6 ... ALL 35 monomials deg<=3`, `C7 exact Egorov
   ODE ...`, `C9 iteration spot ...`, `C8d U W(f o x) U^dag = W(f o y), y = x + (l a, -l n, 0, 0), deg f<=2`), every `CTRL` control line reports FIRING, final lines
   `PASS: 38, FAIL: 0` then `ALL CHECKS PASSED`; exit 0.
   Recorded run of this exact script hash (bc6cwhci1, exit 0): 38 PASS / 0 FAIL, all CTRL controls FIRING, `ALL CHECKS PASSED`; includes `PASS C8d U W(f o x) U^dag = W(f o y), y = x + (l a, -l n, 0, 0), deg f<=2`.
2. `make_payload_r2.py` (`c8e4c9e78a30d16aa93967715a1555d93c794fa7`; the accepted `make_payload.py` (`aca3eecd1814711e8fda8b3387dff2fd8ad3bfeb`) with only the source/output filenames changed) - guards + splice + byte pins. Re-run:
   `python -I proposals/149-a-rank4-statelevel-egorov-bridge/make_payload_r2.py` (from repo root; rewrites
   the two output files byte-identically). Expected: `payload guards: CLEAN`; 23 `CTRL-FIRED` lines;
   `escape_survival: CLEAN` + its control `CTRL-FIRED escape_survival (backslash-Theta -> Theta)`;
   `STAR guard: CLEAN` + `CTRL-FIRED STAR (backslash-star -> star)`;
   `PRE d342a745b1e42e695d76efa70a7d30d6b8c7ec2e / 979674 B`; `INS ff6ea542a2e60e20cd2c7ddd729d23bd5a943050 / 2980 B`;
   `POST 5d7f55f9ff82b8c96331b7d6ce1efe58e801b020 / 982654 B`; `SLICE-CHECK OK`; `anchor line 210 (PRE)`;
   `payload POST lines 210-219`. (Re-run live in round 2 after the clause edit: guards CLEAN, all controls FIRING, new INS/POST reproduced.)
3. `make_cert_r2.py` (`df8437acb70cda5e5198da054e856255c0a770ca`) - out-of-repo compile certificate of the
   spliced appH. Re-run: `python -I proposals/149-a-rank4-statelevel-egorov-bridge/make_cert_r2.py`.
   Expected: `CERT-EXIT PASS`, `rc=[0, 0, 0, 0]`, undefined citations 0, undefined references 0, multiply
   defined 0, Overfull hbox > 2.0pt count 0, probes `Egorov`, `Per-order vanishing`,
   `exact finite-time Egorov identity` each 1; scratch in %TEMP% removed at exit. Recorded certificate
   for exactly these payload bytes (POST `5d7f55f9ff82b8c96331b7d6ce1efe58e801b020`): `CERT PASS` /
   `CERT-EXIT PASS`, `rc=[0, 0, 0, 0]`, undefined citations 0, undefined references 0, multiply defined 0,
   `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`, probes
   `Egorov` / `Per-order vanishing` / `exact finite-time Egorov identity` each 1. Round-2 live run b057n0glb (exit 0): 477 pages / 3472031 bytes; bibtex warnings 0; throwaway `git diff --check` rc=0 with the injected trailing-space control FIRED; scratch trees removed. The round-2 generator run re-verified PRE = current working-tree appH (`d342a745b1e42e695d76efa70a7d30d6b8c7ec2e` / 979674 B) by its hash+length assert.

## Decisions Taken

- Round 2 applied only the three mandated revisions (gatekeeper wording fix in the payload; two
  proposal-text corrections). Chose versioned r2 artifacts (`payload_src_r2.tex`, `insert-r2.tex`,
  `appH-spliced-r2.tex`, `make_payload_r2.py`, `make_cert_r2.py`) and left the r1 bytes in the folder as
  the auditable superseded pair (both hash pairs recorded); rejected in-place editing of the pinned r1
  files (pinned-file supersession rule). The core battery was NOT touched in round 2 - the review found
  no mathematics error, so re-certification covers text mechanics only.
- Fixed the verification-side defects ((a) sequential subs, (b) C6 coverage, (c) C8d missing
  label substitution in the rhs plus an intermediate wrong-sign detour, (d) C8-CTRL algebra slip) rather than
  weakening the payload claims: in each case the claim was true and the check, not the claim, was wrong; every
  fix was followed by a full battery re-run with controls re-firing. Rejected: narrowing C6/C7 to the sample
  class (would understate a verifiable fact), and keeping the guessed \((-\ell\alpha,+\ell n)\) shear after
  the re-derivation showed \(p\mapsto p-\nabla\Lambda\) gives \((+\ell\alpha,-\ell n)\).
- Extended C6 to the full 35-monomial deg-<=3 space so the payload's "all test symbols of degree <=3"
  wording (single step and its iteration) is literally checked; the iteration for the full class is a
  degree-descent corollary of C6 plus an independent C9 spot check.
- Kept the finite-time Egorov display for \(Q_{\alpha,n}\) and recorded exactly which links are standard
  operator theory (ODE integration on the Schwartz core; unitary functional calculus) versus symbolically
  checked (infinitesimal identities, pair conjugation C8b/C8c).
- Edited the payload's commuting-translation vector to the true pair-shear \(\ell(\alpha,-n,0,0)\)
  (the claim is C5l-generic, so no other sentence depends on it), re-ran the guards/splice for new pins, and
  re-ran the compile certificate on the new bytes; `make_cert.py` ships so the gatekeeper regenerates it.
- Targeted reads sufficed (no definition/assumption/scope/status edit); no rule-3(c) full scan triggered.

## Milestone assessment

Routine. No milestone trigger: no critical-path step is closed (Problem A remains OPEN; the missing step
is untouched), no status change, no new assumption.

## Status-label recommendation

Derived from the current ledger (`sec:status-A`) and ch17 criterion: A = OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL. This package changes no label for A or any other problem. No label edits proposed.

## Author decision needed

None. (No core change, no scope change, no label change; spacetime remains emergent - all objects are
matrix-data operators on the given representation.)

## Remaining open step

To close Problem A one still needs, from the matrix side: (1) the continuum/large-\(N\) limit of the
matrix model on this background with the state trace, with error control; (2) a derivation (selection) of
the Weyl pair family \((\alpha,n)\) and the ordering datum instead of the printed choice; (3) the
identification of the algebraic inclusion generated by \(K_0\) demanded by the Missing-step paragraph;
(4) treatment beyond single commutators: products of two general symbols beyond the checked class,
fluctuations, and any state-level estimate whose inputs are matrix, not Weyl, objects. The derived
per-order vanishing removes the remainder obstruction only after (2) fixes the Weyl map.

## Special instructions for the gatekeeper

- Re-run scripts 1-3 (commands and invariants above); script 1 is the mathematics. Re-derive at least:
  one C6 instance with \(f=x_0x_3\) (a monomial deliberately outside the old 16-sample, now inside the 35);
  the C7 ODE at a generic time symbol; the C8d shear sign \((+\ell\alpha,-\ell n)\) from \(\zeta\cdot\nabla\Lambda=\alpha\),
  \(\zeta_1\partial_2\Lambda-\zeta_2\partial_1\Lambda=+n\), the pullback \(p\mapsto p-\nabla\Lambda\), and
  \(X_0=+\mathrm i\ell(\zeta\cdot\nabla+1)\); confirm `simultaneous=True` is used at the five composition
  sites and that C8d's rhs applies `.subs(subx)` to \(f\circ y\) before Weyl symmetrization.
- Check the splice byte-for-byte against the pins; the payload must not be interpreted as claiming any
  closure: the status sentence in the ledger paragraph is the only A status statement and it is unchanged.
- Two links are standard-theory, not recomputed here: Moyal composition \(\operatorname{Op}\operatorname{Op}
  =\operatorname{Op}(\star)\) for polynomial symbols, and Heisenberg-ODE uniqueness on the Schwartz core /
  unitary functional calculus for the pairs. Verify applicability to the printed data; they do not supply
  a matrix-model limit and must not be cited as doing so.
- The payload must not be described as deriving the dictionary assumption, selecting \((\alpha,n)\), or
  supplying a continuum limit; and the \(s/r_*\) paragraph must not be read as superseded by the identity
  (different dictionaries).
