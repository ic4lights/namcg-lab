# Proposal 223-b-pstar-smooth-class-claim8, round 1

## Result

The smooth-class coupling step (Claim 8) is **proved** as a scoped derivation, with a counterexample
teeth establishing that its regularity hypothesis is essential, and a clearly-scoped full-system
corollary giving the \(P_\ast\)-uniqueness analogue of the recorded appH L2706 general-class result.

**Smooth-class coupling step (main theorem).** Let \(A,C,B_3,B_4\) be smooth functions of
\((r^2,x^3,x^4)\) on the chart, regular at \(r^2=0\) (the recorded rotation-invariant class, appH
L2695, together with regularity at the origin), and let \(\bar\Theta\) be the constant block with
\(\det\bar\Theta=\theta_1^2\theta_2^2\), so \(\theta_1\theta_2\neq0\). If the \(64\) \(P_\ast\)-coupling
residuals vanish **pointwise** on the chart (with \(r^2\) substituted into the profiles before
differentiating), then the four reduced conditions hold:
\(\partial_3A=0\), \(\partial_4A=0\), \(2\partial_sB_3=\partial_3C\), \(2\partial_sB_4=\partial_4C\)
(\(\partial_s=\partial/\partial(r^2)\)). This is established by four explicit residuals of the uniform
form \(\mathrm{Res}=(\text{nonzero multiple})\cdot[R_i+c\,\partial_sR_i]\); \(R_1,R_2\) are forced by a
regularity/Taylor step and \(R_3,R_4\) by slice/axis evaluation. Every identity is verified exactly by
symbolic computation at symbolic \(\theta\) (`verify_smooth.py` V1, V2, V3: ALL PASS).

**Teeth (regularity is essential).** The profile \(A=x^3/r^2\), smooth on \(r^2>0\) and singular at
\(r^2=0\), satisfies **all 64** coupling residuals pointwise on \(r^2>0\) yet violates
\(\partial_3A=0\) (`verify_smooth.py` V4: 0 nonzero residuals, \(R_1\neq0\)). Within the family
\(A=x^3/(r^2)^a\), \(a=1\) is the unique sampled exponent with all residuals vanishing and
\(\partial_3A\neq0\) (V4-b). So the conclusion fails without regularity at \(r^2=0\); the
regularity hypothesis is not removable.

**Scoped full-system corollary.** With the cross-derivative-symmetry, \(\delta\rho\)-differentiation
and regularity steps of the item-221 record already exact identities, the coupling step licensed for
the smooth class gives: modulo the closed-gauge modes with \(\mathrm d\varpi=0\), every smooth
solution of the full \(P_\ast\) system with \(\delta\rho=0\) differs from the constant relative
rescaling of the two blocks by a closed-gauge mode, and \(A\) is constant. This is the
\(P_\ast\)-uniqueness analogue of the recorded appH L2706 consequence, **within the smooth class with
the regularity hypothesis**. It does **not** restate the per-degree null-space decomposition (which
remains at the computed degrees of polynomial profiles) or the formal-profile clause-(1) extraction
(which remains scoped to formal profiles); neither record is stated unconditionally.

**What is NOT claimed.** Problem B remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. This package
establishes a scoped sub-step of the Problem B passage (the coupling step of the \(P_\ast\) system);
it does not derive the entanglement-stationarity condition \(\delta S_D=0\), does not close any
problem, and takes as hypothesis the selection of \(P_\ast\) by the Osterwalder-Schrader reconstruction
wherever the result is read as a statement about the reduced density matrix.

## Target and status

- **Target.** Frontier chain-3 head edge `B.nonblock-h2-pstar-smooth-class-claim8` (rank 7, untried,
  not gated upstream): the smooth-class extension (Claim 8) — "prove the coupling step for general
  smooth profiles (the formal-\(r^2\) extraction subtlety), giving the full \(P_\ast\)-uniqueness
  analogue of the recorded appH L2706 general-class result" (review-222-r1 relaxation 1; ledger ## 222
  Open step; appH live L2747 bound clause).
- **Problem.** B (replica Ward identity / entanglement equilibrium).
- **Exact current status (problem-ledger appendix, appH L2203-2205).** Status: **OPEN**. Priority:
  **CRITICAL PATH**. Completion: **PROGRAMME CONDITIONAL**. Chapter 17 (`ch17-agenda.tex`, Problem B
  paragraph) agrees: "CRITICAL PATH; OPEN. The fixed-algebra first-law identity is established, but
  not the required stationarity."
- **Original target (Missing step, appH L2225-2233).** Derive from the microscopic dynamics the
  entanglement-stationarity condition \(\delta S_D=0\) for the allowed fixed-volume variations, and
  establish the area contribution and its relation to the **emergent** metric.
- **Dependencies.** The item-222 clause-(1) theorem (formal profiles, appH L2742-2751); the item-221
  licensing record (clauses (2)-(4) as exact identities, appH L2732-2741, bound clause L2736); the
  recorded framework and recorded \(P\)-uniqueness consequence (appH L2690-2706). Input (I) (the
  Osterwalder-Schrader reconstruction selecting \(P_\ast\)) is a stated hypothesis. Problem A
  (`ass:dictionary`) gates the PROGRAMME CONDITIONAL classification.
- **Classification of this package.** PROGRAMME-CONDITIONAL. The result is a scoped derivation of a
  Problem B sub-step; read as an RDM statement it inherits input (I) and stays PROGRAMME CONDITIONAL
  until Problem A. It is **not** DERIVED closure of Problem B.

## Source reading

**Targeted reads** (not a full scan). Read in full this round: appH L2688-2760 (the Problem B
\(P_\ast\) passage: recorded framework L2690-2699, recorded forms L2697, conditions L2702-2705,
\(P\)-uniqueness consequence L2706, item-220 paragraph L2725-2730, item-221 paragraph L2732-2741,
item-222 paragraph L2742-2751, anchor L2752); appH L2198-2233 (Problem B ledger entry and Missing
step); `chapters/ch17-agenda.tex` Problem B paragraph; `reports/graph/frontier.yaml` head edge
(named_as, requires_symbols, available_from, closable_now); `reports/ledger.md` ## 221/## 222 (prior
round); `reports/sme-scout-20261215-1733.md` Task 2 (prior round); item-222 `proposal-r1.md` /
`review-r1.md` and item-221 `proposal-r2.md` / `licensing_r2.py` / `pstar_nullspace.py` (prior
round). `make_digest.py --check` printed `DIGEST CURRENT` (caveat: the tree is dirty, so this is weak
evidence of freshness; the anchor-critical pins were re-hashed directly, below). No file was
unreadable. The package adds a scoped conditional paragraph and a one-clause coherence fix; it changes
no definition, no assumption, no status/priority/completion label, and no fundamental scope statement,
so a full scan was not triggered (flagged for the gatekeeper under "Special instructions").

## Research and reasoning

**The recorded subtlety (formal-\(r^2\) extraction).** For the formal-profile clause-(1) theorem
(item-222), the hypothesis is the vanishing of every \((x^1,x^2)\)-monomial coefficient of the coupling
residuals, with \(r^2\) kept as a formal variable and an \(S\)-aware total derivative
\(D_x(e,i)=\partial_i e+2x_i\,\partial_S e\). That hypothesis is well defined only in the
formal-polynomial setting. For a **smooth** (non-polynomial) profile the monomial-coefficient
extraction is not available; the coupling conditions instead assert the **pointwise** vanishing of the
\(64\) residuals on the chart, with \(r^2=x_1^2+x_2^2\) substituted into the profiles before
differentiating (the "Method A" convention of `pstar_nullspace.py`). The smooth-class statement
therefore replaces the monomial-coefficient hypothesis by pointwise vanishing, and the formal
constant-coefficient step by an analytic regularity/Taylor step.

**Method-A/B agreement (extended to the smooth class).** For polynomial profiles, Method
B with \(S:=x_1^2+x_2^2\) coincides with Method A component-by-component (the item-221 N4 control).
`explore_smooth.py` E1 extends this agreement to **general smooth function-valued profiles**: for all
64 residuals, the Method-B residual with \(S\) substituted equals the Method-A residual. So the
pointwise hypothesis is the coherent smooth-class reading of the coupling conditions.

**The four forcing identities (established, exact).** At symbolic \(\theta\) and for general smooth
profiles, `verify_smooth.py` V1 verifies the following Method-A identities exactly (residual
component labels are 0-based in the script; the structural form and multiples are convention-free):

\[
\mathrm{Res} = (\text{multiple})\cdot\big[R_i + c\,\partial_sR_i\big],\qquad
\begin{array}{ll}
R_1=\partial_3A: & \text{multiple } \pm4\theta_1^2\theta_2,\quad c=r^2,\\
R_2=\partial_4A: & \text{multiple } \mp4\theta_1^2\theta_2,\quad c=r^2,\\
R_3=2\partial_sB_3-\partial_3C: & \text{multiple } \pm2\theta_1^2\theta_2,\quad c=2(x^2)^2,\\
R_4=2\partial_sB_4-\partial_4C: & \text{multiple } \mp2\theta_1^2\theta_2,\quad c=2(x^2)^2.
\end{array}
\]

The multiples \(\pm2\theta_1^2\theta_2\), \(\pm4\theta_1^2\theta_2\) agree with the item-222 record
(L2745), and V1-b re-derives the item-222 Method-B constant coefficients from the same identities, so
the smooth-class identities reduce to the recorded formal-profile theorem when the profiles are
polynomial.

**The regularity/Taylor step (replaces the formal constant-coefficient step).** For \(R_1\) (and
likewise \(R_2\)), vanishing gives \(R_1+r^2\partial_sR_1=0\), i.e. \(\partial_s(r^2R_1)=0\), hence
\(r^2R_1=f(x^3,x^4)\) for a function \(f\) independent of \(r^2\). Regularity at \(r^2=0\) (the
profile is smooth in \(x^1,x^2\) through the origin, so \(R_1=\partial_3A\) is bounded near
\(r^2=0\)) forces \(f=0\), hence \(R_1=0\). This is the analytic step the scout (Task 2) identified as
replacing the formal one; V2 verifies \(\partial_s(s\,u)=0\) has general solution \(u=f/s\), the
singular branch \(f/s\) is unbounded as \(s\to0^+\), and \(f=0\) gives the regular solution \(u=0\).

**The slice/axis evaluation (for \(R_3,R_4\), no regularity needed).** At \(x^2=0\) the chart function
\(c=2(x^2)^2\) vanishes, so the residual gives \(2\theta_1^2\theta_2R_i=0\), hence \(R_i=0\) on the
slice; since \(R_i\) is a function of \(r^2\) alone and the identity holds at every chart point, the
evaluation at \(x^1=0\) (where \(c=2r^2\)) gives \(R_i+2r^2\partial_sR_i=0\), and together \(R_i=0\)
and \(\partial_sR_i=0\) on the chart domain. V3 verifies the \(x^2=0\) evaluation is an exact nonzero
forcing. (The chart-domain reachability of the two axis evaluations is flagged for the gatekeeper.)

**The teeth.** The singular profile \(A=x^3/r^2\) satisfies all 64 Method-A residuals on \(r^2>0\) yet
violates \(R_1\); the family \(A=x^3/(r^2)^a\) isolates \(a=1\) as the unique sampled counterexample
exponent. This is the dispatch-demanded counterexample: it shows the formal conclusion fails if the
regularity step is dropped, and the verification control catches it (V4, V4-b, V7).

**The scoped full-system corollary.** The coupling step gives \(R_1=R_2=R_3=R_4=0\), so
\(\partial_\beta A=0\) (\(A=A(r^2)\)) and the metric conditions are implied. The item-221 recorded
chain (exact identities, not re-proved here) then gives \(\partial_s(\delta\omega_{34})=0\) and
\(\partial_s^2(r^2A)=0\); \(\delta\rho=0\) equates \(2\theta_1\partial_s(r^2A)\) (a function of
\(r^2\) alone) with \(-\theta_2\delta\omega_{34}\) (a function of \(x^3,x^4\) alone), so both are
constant, and regularity at \(r^2=0\) makes \(A\) constant — the appH L2706 mechanism, now licensed
for the smooth class. V5 verifies the decomposition algebra (the difference from the rescaling
\(\lambda=-2\theta_1\beta/\theta_2\) has \(\mathrm d\varpi=0\) under the constraints), V5-b that the
rescaling is a full-system solution and not gauge, and V5-c that closed-gauge modes are solutions.

**Comparison with the original target.** The recorded appH L2706 consequence is the \(P\)-invariant
general-class result ("regularity at \(r=0\) makes \(A\) constant ... the only first-order direction
... is the constant relative rescaling"). This package supplies its \(P_\ast\) analogue for the smooth
class. It is a genuine derivation-grade extension of the item-222 formal-profile theorem, but it is
scoped to the smooth class with regularity and does not reach the full Problem B missing step
(\(\delta S_D=0\)).

## Claim classification

| Claim | Classification |
|---|---|
| Method-A/B agreement for smooth profiles (E1) | established identity (exact, `explore_smooth.py`) |
| Four smooth forcing identities (V1) | established derivation (exact, symbolic \(\theta\)) |
| Reduction to the item-222 Method-B record (V1-b) | established identity (exact cross-check) |
| Regularity/Taylor step \(\partial_s(sR)=0\Rightarrow R=0\) under regularity (V2) | established derivation |
| Slice/axis evaluation forcing \(R_3=R_4=0\) (V3) | established derivation |
| Teeth: \(A=x^3/r^2\) satisfies all 64 residuals, violates \(R_1\) (V4, V4-b) | established (exact counterexample) |
| Smooth-class coupling step (main theorem) | established derivation, **conditional on regularity at \(r^2=0\)** |
| Scoped full-system corollary (\(P_\ast\)-uniqueness analogue) | **conditional** (uses the item-221 recorded chain + \(\delta\rho=0\) + regularity; smooth class only) |
| Per-degree null-space decomposition | record (item-221, computed degrees) — **not restated unconditionally** |
| Formal-profile clause-(1) extraction | record (item-222) — **not restated unconditionally** |
| Selection of \(P_\ast\) by the OS reconstruction (input (I)) | **stated hypothesis** (not derived) |
| Reading as a statement about \(\rho_D\) | **conditional** on input (I); PROGRAMME CONDITIONAL until Problem A |
| Derivation of \(\delta S_D=0\) (Problem B missing step) | **unresolved** (not addressed by this package) |

## Proposed changes

All changes are in `chapters/appH-microscopic-proofs.tex`. PRE pin: sha1
`b6d697076f51e6e6b81398ef95b9e05788fb112e`, 1,342,909 B, 6,748 CRLF lines, 0 bare LF, no BOM. The
insert-only payload is `payload_src_r1.tex` (INS sha1 `24ea986760d271fc83bcd8d4bc24321f2479f35f`,
4,282 B, 11 CRLF). The spliced file is `appH-spliced-r1.tex` (POST sha1
`1851ca8cbc1c96be79f3a033964c0fc5c5a8a167`, 1,347,220 B). Status-sentence count 19 -> 20.

### Change 1 (primary, insert-only): the smooth-class coupling-step paragraph

Insert the following paragraph immediately **after** the item-222 paragraph (which ends with the
status sentence at appH L2750, followed by the blank line L2751) and immediately **before** the unique
anchor paragraph `\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the
Gauss-law edge sector of the connection sector (conditional; not closure).}` (appH L2752; the anchor
string occurs exactly once, asserted by `splice223_r1.py`). Everything else is kept unchanged.

```latex
\paragraph{The coupling step for general smooth profiles and the \(P_\ast\)-uniqueness analogue of the rotation-covariant-directions paragraph (conditional; not closure).}
Keep the setting of the preceding paragraph: the Poisson limit, the Gaussian order, \(n_D=0\), \(\alpha=1\), first order in \(\varepsilon\) about the constant block \(\bar\Theta\), and the rotation-invariant \(\varpi\), with \(\bar\Theta\) invertible, \(\det\bar\Theta=\theta_1^2\theta_2^2\), so that \(\theta_1\theta_2\neq0\). The \(P_\ast\) coupling conditions are the \(64\) residual invariance conditions of the paragraph on the pairing \(P_\ast\), linear in the jets of \(A\), \(C\), \(B_3\), \(B_4\).
For profiles \(A\), \(C\), \(B_3\), \(B_4\) that are smooth functions of \((r^2,x^3,x^4)\) on the chart and regular at \(r^2=0\), the hypothesis of the coupling conditions is the pointwise vanishing of these \(64\) residuals on the chart, with \(r^2\) substituted into the profiles before differentiating; the \((x^1,x^2)\)-monomial-coefficient hypothesis of the preceding paragraph is well defined only in the formal-polynomial setting and is replaced here by this pointwise condition.
The pointwise vanishing of the \(64\) residuals forces the four reduced conditions \(\partial_3A=0\), \(\partial_4A=0\), \(2\partial_sB_3=\partial_3C\) and \(2\partial_sB_4=\partial_4C\). The mechanism is four explicit residuals, each an exact nonzero constant multiple of an expression of the form \(R_i+c\,\partial_sR_i\), with \(R_1=\partial_3A\), \(R_2=\partial_4A\), \(R_3=2\partial_sB_3-\partial_3C\), \(R_4=2\partial_sB_4-\partial_4C\) and a chart function \(c\): for \(R_1\) and \(R_2\) the multiple is \(\pm4\theta_1^2\theta_2\) and \(c=r^2\), and for \(R_3\) and \(R_4\) the multiple is \(\pm2\theta_1^2\theta_2\) and \(c=2(x^2)^2\).
For \(R_1\) and \(R_2\) the vanishing gives \(\partial_s(r^2R_i)=0\), hence \(r^2R_i=f(x^3,x^4)\); regularity at \(r^2=0\) bounds \(R_i\) near \(r^2=0\), forcing \(f=0\) and \(R_i=0\). This regularity step replaces the formal constant-coefficient step of the preceding paragraph. For \(R_3\) and \(R_4\) the evaluation at \(x^2=0\), where \(c=2(x^2)^2\) vanishes, gives \(2\theta_1^2\theta_2R_i=0\), hence \(R_i=0\) on the slice; since \(R_i\) is a function of \(r^2\) alone and the residual identity holds at every point of the chart, the evaluation at \(x^1=0\) gives \(R_i+2r^2\,\partial_sR_i=0\), and together these force \(R_i=0\) on the chart domain. No regularity step is needed for \(R_3\) and \(R_4\).
The regularity hypothesis is essential: the profile \(A=x^3/r^2\), smooth on \(r^2>0\) and singular at \(r^2=0\), satisfies all \(64\) coupling residuals pointwise on \(r^2>0\) yet violates \(\partial_3A=0\), so the conclusion fails without regularity at \(r^2=0\); within the family \(A=x^3/(r^2)^a\) the sampled exponents \(a=1/2,1,2,3\) leave \(a=1\) as the unique one with all residuals vanishing and \(\partial_3A\neq0\).
With the cross-derivative-symmetry, \(\delta\rho\)-differentiation and regularity steps of the paragraph on the solution space already exact identities, the coupling step licensed for general smooth profiles gives the \(P_\ast\)-uniqueness analogue of the rotation-covariant-directions paragraph within this smooth class: modulo the closed-gauge modes with \(\mathrm d\varpi=0\), every smooth solution of the full \(P_\ast\) system with \(\delta\rho=0\) differs from the constant relative rescaling of the two blocks by a closed-gauge mode, and \(A\) is constant. This is a statement for the smooth class with the regularity hypothesis; the null-space decomposition of the paragraph on the solution space remains a statement at the computed degrees of polynomial profiles, and the extraction of the preceding paragraph remains scoped to formal profiles, and neither is restated here unconditionally.
These computations are input-free mathematics; their reading as a statement about the reduced density matrix takes as hypothesis the selection of \(P_\ast\) by the Osterwalder-Schrader reconstruction, as in the preceding paragraphs.
They do not treat second order, Dirac fields, edge modes or the measure of the matrix integral, and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

### Change 2 (secondary, coherence fix — flagged for the gatekeeper): the stale item-222 clause

The item-222 paragraph's bound clause (appH L2747) ends "...; the extension of the coupling step to
general smooth profiles remains open." Change 1 establishes that extension, rendering this clause
stale. Minimal one-clause replacement (the rest of L2747 and the whole item-222 paragraph are kept):

- OLD (occurs exactly once, asserted): `the extension of the coupling step to general smooth profiles remains open`
- NEW: `the extension of the coupling step to general smooth profiles is established in the following paragraph`

This is a missing-step/coherence update, **not** a status/priority/completion label change and **not**
a scope change: Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and the item-221
bound clause L2736 ("not established here") is left unchanged (it remains true — the extension is not
established *in that paragraph*). If the gatekeeper prefers strict insert-only, Change 2 can be
dropped; Change 1 then stands alone and the stale L2747 clause should be handled in a follow-up.

### Stale passages elsewhere

None identified beyond Change 2. The item-221 clause L2736 and the item-220/221/222 established
results are quotable record and are not re-proved or altered.

## Verification scripts

All scripts are in `proposals/223-b-pstar-smooth-class-claim8/` and re-runnable from the repository
root. Exact rational/symbolic arithmetic; every positive control has teeth.

| Script | What it checks |
|---|---|
| `explore_smooth.py` | E0 recorded-form checks (Method-A PASS; the formal-S Method-B comparison is an artifact - review-r1 Finding 3a); E1 Method-A/B agreement on smooth profiles (all 64 residuals); E2 residual census (zero-test artifact - review-r1 Finding 3b; accepted record 40 nonzero / 24 zero) |\n| `explore_smooth2.py` | E0 recorded-form avatars; T1 24 zero / 40 nonzero residuals; T2 the \(A=x^3/S\) teeth; T3 the \(a\)-family; T4 the \((2,3)\)-residual structure (final T4 collect diagnostic crashes after the main result - review-r1 Finding 3c) |
| `verify_smooth.py` | **V1-V7, ALL PASS** — the main verification (below) |
| `splice223_r1.py` | payload guards + 29 positive controls; the two edits; PRE/POST pins; byte accounting; status 19->20; CRLF additive; writes `appH-spliced-r1.tex` |
| `cert223_r1.py` | out-of-repo pdflatex certificate; NEW/CTRL/ABSENT PDF probes; absent-bytes teeth |
| `fix_verify_r1.py`, `fix_verify_r1b.py`, `fix_verify_r1c.py` | byte-surgery fixes to `verify_smooth.py` (V3 \(S\)-substitution, V5 report close, `rescale` re-add), each with post-edit count asserts |
| `fix_splice_anchor.py` | robust anchor location in `splice223_r1.py` |

**Reproduction pack.**

1. Main verification:
   `python proposals/223-b-pstar-smooth-class-claim8/verify_smooth.py`
   Expected invariant output: final line `ALL PASS`; specifically `PASS V1` (four identities == 0),
   `PASS V1-b` (item-222 record reproduced), `PASS V2` (regularity step), `PASS V3` (slice forcing),
   `PASS V4` (0 nonzero residuals for \(A=x^3/S\), \(R_1\neq0\)), `PASS V4-b` (\(a=1\) unique),
   `PASS V5/V5-b/V5-c` (decomposition), `PASS V6` (8 random rational \(\theta\)), `PASS V7` (controls
   fire). Saved output: `verify_output_r1.txt`.
2. Splice:
   `python proposals/223-b-pstar-smooth-class-claim8/splice223_r1.py`
   Expected: `payload guards: CLEAN`; 29 `FIRED`/`FIRED` control lines; `PRE sha1
   b6d697076f51e6e6b81398ef95b9e05788fb112e 1342909 B`; `POST sha1
   1851ca8cbc1c96be79f3a033964c0fc5c5a8a167 1347220 B`; `INS ... 4282 B CRLF=11`; byte accounting
   1342909+4282+29=1347220; `SPlice223_r1 OK`.
3. Compile certificate (scratch dir must be **outside** the repository):
   `python proposals/223-b-pstar-smooth-class-claim8/cert223_r1.py <scratch-outside-repo>`
   Expected: `rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined references: 0, multiply defined: 0`;
   `Overfull hbox: total 0, > 2.0pt 0`; `Output written: 575 pages`; 9/9 NEW probes present; 2/2 CTRL
   present; 7/7 ABSENT absent; 7/7 injection-teeth True; `git diff --check rc=0` + control `FIRED`;
   `CERT223R1 PASS`. (Run this round against scratch `C:/Users/redgi/cert223r1-cert`; PASS.)
4. Right-margin discipline: the certificate reports `Overfull hbox > 2.0pt: 0` (max 0.000pt), so the
   payload adds no overfull box above the 2pt fail threshold.

## Decisions Taken

1. **Smoothness class.** Adopted: \(A,C,B_3,B_4\) smooth functions of \((r^2,x^3,x^4)\) on the chart,
   **regular at \(r^2=0\)** (the recorded class appH L2695 plus regularity at the origin). Reason: the
   regularity/Taylor step requires \(R_i\) bounded near \(r^2=0\); the teeth \(A=x^3/r^2\) show the
   conclusion fails without it. Rejected: "smooth on \(r^2>0\) only" (admits the counterexample).
2. **Hypothesis reformulation.** Adopted: pointwise vanishing of the 64 residuals (Method A, \(r^2\)
   substituted) replaces the monomial-coefficient hypothesis, which is well defined only in the
   formal-polynomial setting. Reason: the dispatch requires the payload to say exactly what replaces
   it; Method A is the coherent smooth-class reading (E1 agreement). Rejected: keeping the formal
   \(S\)-variable (ill-defined for non-polynomial profiles).
3. **Scope: include the full-system corollary.** Adopted: the scoped \(P_\ast\)-uniqueness corollary
   is included, because the head edge's named motivation is "the full \(P_\ast\)-uniqueness analogue of
   the recorded appH L2706 general-class result" and the dispatch allows folding in the second
   continuation when "naturally delivered ... within the stated class" — the coupling step + the
   recorded chain + \(\delta\rho=0\) + regularity deliver it. The per-degree and formal-profile records
   are preserved by explicit scoping. Rejected: omitting the corollary (would undershoot the named
   target).
4. **Change 2 (coherence fix).** Adopted as a clearly-marked secondary edit, because Change 1 renders
   the item-222 L2747 clause stale and leaving it would put a contradiction in the manuscript. The
   replace_once is minimal (one clause), asserted exactly-once, and does not touch any label or scope.
   Rejected: silent omission (contradiction); rewriting the whole item-222 paragraph (not minimal).
5. **LINEAR framing.** The coupling conditions are described as "linear in the jets" (item-220
   corrected framing, permanent); no "quadratic"/"nonlinear" wording is used.
6. **Chart-domain reachability.** The \(R_3,R_4\) argument uses the slice (\(x^2=0\)) and axis
   (\(x^1=0\)) evaluations; the payload states the conclusion "on the chart domain". Flagged for the
   gatekeeper rather than over-claiming a global statement.

## Milestone assessment

**Routine** — no MILESTONE.md trigger is fired by this package. It establishes a scoped derivation of
a named critical-path sub-step (the smooth-class coupling step, Claim 8, the exact downstream
continuation of item-222), which is a derivation-grade upgrade to the Problem B passage; but Problem B
remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL and the full entanglement-stationarity missing
step (\(\delta S_D=0\)) is not derived. The gatekeeper decides whether closing a named critical-path
continuation carries milestone weight; this package does not itself claim one.

## Status-label recommendation

**None.** The current critical-path list (Chapter 17 `sec:ch17-bearing`/`sec:ch17-done`; problem-ledger
appendix) includes A, B, C, D1, E, F, G-derived, N. Problem B remains **OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL** (appH L2203-2205; ch17 Problem B paragraph). This package changes no status,
priority or completion classification. The status-sentence count moves 19 -> 20 solely because the
inserted paragraph carries the one scoped closer `Problem~B remains open and PROGRAMME CONDITIONAL.`

## Author decision needed

**None.** All routine choices (smoothness class, hypothesis reformulation, corollary scope, the
coherence fix, LINEAR framing) were decided above in favour of the NAMCG infrared / full-GR derivation.
The coherence fix (Change 2) is flagged for the gatekeeper, not the author: it is a minimal missing-step
update, not a label or core change.

## Remaining open step

To close the original Problem B target, still required (not addressed here):
1. Derive the entanglement-stationarity condition \(\delta S_D=0\) for the allowed fixed-volume
   variations from the microscopic dynamics (the Missing step, appH L2225).
2. Establish the area contribution and its relation to the **emergent** metric without presupposing the
   metric or the Chapter 5 fluctuation split.
3. Within the \(P_\ast\)-system passage specifically: extend the smooth-class result beyond the
   rescaling + closed-gauge description if a finer smooth-class null-space statement is wanted (the
   named second continuation — the null-space decomposition beyond the computed degrees — remains
   open and was **not** folded in except as the scoped corollary above).
4. Resolve input (I) (the OS reconstruction selecting \(P_\ast\)) or keep it a stated hypothesis; and
   Problem A (`ass:dictionary`) for the PROGRAMME CONDITIONAL classification.

## Special instructions for the gatekeeper

1. **Scope limits.** The main theorem is conditional on regularity at \(r^2=0\); do not accept any
   phrasing that states the coupling step for profiles without regularity (the teeth \(A=x^3/r^2\)
   refute it). The corollary is scoped to the smooth class; do not accept it as a restatement of the
   per-degree decomposition or the formal-profile clause-(1) theorem.
2. **Must NOT be asserted.** That Problem B is closed/solved/derived; that the per-degree null-space
   decomposition holds beyond the computed degrees; that the clause-(1) extraction holds for smooth
   profiles unconditionally; that input (I) is derived; that \(\delta S_D=0\) is derived.
3. **Re-check.** The four forcing identities (V1) and their reduction to the item-222 record (V1-b);
   the regularity/Taylor step (V2); the teeth (V4, V4-b — confirm the control fires when regularity is
   dropped); the decomposition algebra (V5). Re-run `verify_smooth.py` and `splice223_r1.py`; re-run
   `cert223_r1.py` against a fresh out-of-repo scratch.
4. **Change 2 (coherence fix).** Confirm the replace_once OLD string occurs exactly once and that the
   replacement does not alter any status/priority/completion label or the item-221 bound clause L2736.
   If you prefer strict insert-only, drop Change 2 and flag the stale L2747 clause for a follow-up.
5. **Chart-domain precision.** The \(R_3,R_4\) slice/axis argument concludes "on the chart domain";
   verify the chart reachability of the two axis evaluations, or narrow the statement.
6. **Source-reading protocol 3(c).** The package adds a scoped conditional paragraph and a one-clause
   coherence fix; it changes no definition, assumption, status label or fundamental scope statement, so
   a full scan was not run (targeted reads only). If you judge Change 2 to be a scope/status-passage
   change, request a full scan before ACCEPT.
7. **Pins.** PRE `b6d697076f51e6e6b81398ef95b9e05788fb112e` / 1,342,909 B; INS `24ea986760d271fc83bcd8d4bc24321f2479f35f` /
   4,282 B; POST `1851ca8cbc1c96be79f3a033964c0fc5c5a8a167` / 1,347,220 B; status 19 -> 20; anchor PRE
   L2752 / POST L2763; payload POST L2752-2762. Re-hash before relying on line numbers (the tree is
   dirty; `make_digest --check` is weak evidence).