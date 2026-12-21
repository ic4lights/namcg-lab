# Proposal 247-b-stationarity-first-number, round 1

## Result

Two results, both at chart level, neither of which closes anything.

**(1) A correction to the fixed-volume constraint recorded in the counted tensor-block family.**
The counted rotation-invariant family of the problem-ledger payload (live appH
`chapters/appH-microscopic-proofs.tex` L2274-2293, file sha1
`df10164ac15ceef5e7312fb83f1a888a0dc78a45`) is constrained by
\(c=-a-\tfrac{t}{2}b\), which is the vanishing of the *ordinary coordinate trace* of
\(\delta G\). The sentence that follows it identifies that condition with the first-order
\(\delta\rho=0\) directions "recorded ... as the variations at fixed \(G\)-volume density, on
which \(\delta G\) is traceless". On the block class these are two different linear conditions.
With \(G=\operatorname{diag}(\theta_1^{-2},\theta_1^{-2},\theta_2^{-2},\theta_2^{-2})\) the
fixed-volume condition on the displayed family is

\[
\operatorname{Tr}\bigl(G^{-1}\delta G\bigr)=\theta_1^2\bigl(2a+tb\bigr)+2\theta_2^2\,c=0,
\qquad\text{i.e.}\qquad
c=-\frac{\theta_1^2}{\theta_2^2}\Bigl(a+\frac{t}{2}\,b\Bigr),
\]

and the two conditions coincide as equations exactly on the isotropic locus
\(\theta_1^2=\theta_2^2\). The identification is independently corroborated by a formula the
manuscript already integrates: at \(\delta\rho=0\) the first-order metric variation is
\(\delta G=2\phi\,(G_\perp-G_\parallel)\) (live appH L3381), which on the radial block
background has \(\operatorname{Tr}(G^{-1}\delta G)=0\) and ordinary trace
\(4\phi\,(F^2-\beta^2)\), vanishing only when \(F=\beta\).

Consequence for the constant mode: transversality \(2(a+tb)'+b=0\) does not involve
\(\theta_1,\theta_2\), so the structure of the solution space is unchanged (one free function
plus one constant mode), but the constant mode of the fixed-volume condition is
\((a,b,c)=(C,\,0,\,-(\theta_1^2/\theta_2^2)C)\), with direction proportional to
\(\operatorname{diag}(1,1,-\theta_1^2/\theta_2^2,-\theta_1^2/\theta_2^2)\). That direction is
the constant relative rescaling of the two blocks for every \(\theta_1\theta_2\neq 0\); the mode
\((C,0,-C)\) recorded at L2293 is the same direction exactly when \(\theta_1^2=\theta_2^2\).

**(2) The dispatch's primary route is not attainable from the manuscript's own objects, and the
reason is reproducible.** The \(\varepsilon\)-response
\(\partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P)-\tfrac12\operatorname{Tr}(G_1B)\) is
built from \(A_n,B,P,G_n\), which act on the matrix and fluctuation space. The counted family is
a four-dimensional chart deformation. A byte-level scan of all 30 `chapters/*.tex` files (17,092
CRLF lines) finds **0** lines carrying both an object-1 string and an object-2 string, and
exactly **3** "bridge" lines where a replica quantity co-occurs with a chart quantity
(appH L3053, L3097, L3424); all three are specializations (\(\Theta^{34}=1\), or the radial
block background \(\Theta^{12}=1/F(r^2)\), \(\Theta^{34}=1/b\)) and none introduces the
deformation \(B\) or the conical operator \(P\). Producing a number for \(\partial_\varepsilon S_D\)
on the corrected family would therefore require *assuming* a chart-to-matrix-space dictionary,
which is precisely the input the named missing datum (live appH L2745-2758) records as not
supplied. This relocates the binding obstruction upstream of item 246's named "explicit
branch-locus \(P\)".

**What this does NOT do.** It does not supply the deformation \(B\) representing the block in the
replica action, the map from the auxiliary scaffold \(g^{(0)}\) to the emergent metric, or the
area variation. It does not determine whether
\(P=\tfrac12 A_1(\mathbb I+\lambda A_1)\) lies in the solution set. It does not evaluate
\(\partial_\varepsilon S_D\) for any nontrivial deformation. It does not change the
transversality equation, the dimension of the solution space, the count
\(N(N+1)/2-1\), or the bounded no-go at L2295-2310. It does not touch any status, priority or
completion label. Problem~B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

Edge `B.missing-step-tensor-block-stationarity`, chain-3 head, rank 10 in
`reports/graph/frontier.yaml` (POST-246 pass; the frontier records it as moving
untried -> attempted-open and keeping rank 10, with the pin
`chapters/appH-microscopic-proofs.tex sha1 df10164ac15ceef5e7312fb83f1a888a0dc78a45 /
1,396,124`, which I re-measured live and it matches).

Live ledger label, `chapters/appH-microscopic-proofs.tex` L2202-2205:

> Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived.

Chapter 17 item, `chapters/ch17-agenda.tex` L664-665 (sha1
`76e2d8bfbb938631eae3295fa3caef30097e6e34`):

> Problem~B: derive the fixed-volume tensor-block stationarity \(\delta S_D=0\) from the microscopic action, not only for conformal variations.

**Original target:** derive \(\delta S_D=0\) for fixed-volume tensor-block variations from the
microscopic matrix action. **Dependencies:** `ass:dictionary` (defined `ch03-matrix-action.tex`),
`ass:emergent-op` (defined `ch08-heat-kernel.tex`), plus the upstream gating problem A.
**Classification of this package:** PROGRAMME-CONDITIONAL. No dependency of the original target
is discharged.

### PLAN-HAZARD 1 adjudication (gating), settled from live bytes first

The two sources say different things and both are correct about different objects.

- `chapters/ch17-agenda.tex` L671-676 gates the **classification**, not the computation:
  "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only
  after Problem~A is." Problem A is author-parked with no routable edge.
- `chapters/appH-microscopic-proofs.tex` L3148: "The wedge is a region of the chart of the
  Poisson limit, which uses Assumption~\ref{ass:dictionary}"; L3183: "its identification with a
  region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}". The counted family at
  L2274-2293 is stated in exactly that chart setting (\(\delta G_{ij}\), \(\delta G_{\hat a\hat
  b}\), \(t=r^2\), \(\rho\)).

**Adjudication.** The counted family and its constraint live in the Poisson-limit chart, so every
statement in this package invokes `ass:dictionary`. The *computation* is therefore not blocked
and may be recorded now; any *derivation of B* built on it is DERIVED only after Problem A. Item
246's `review-r1.md` L68 ("gated on nothing in Problems A or F for the stationarity half") is
true of the computation and of the frontier planner's explicit non-adjudication, and is not a
statement that a result would be classified DERIVED. This package is structured accordingly: its
most favourable outcome is record-level and derivation-grade data, and its payload carries the
status line `Problem~B remains open and PROGRAMME CONDITIONAL.`

### PLAN-HAZARD 2 (line drift) and PLAN-HAZARD 3 (shape fork)

PLAN-HAZARD 2: every line number quoted here was re-measured against live bytes this session;
the frontier's own pin for appH matches. No frontier line citation is relied on.

PLAN-HAZARD 3: the payload states explicitly that the polynomial-in-\(A_1\) family and the
branch-locus-supported \(P\) are alternative presentations of the solution family and that
neither is excluded. No implication that branch-locus \(P\) is impossible.

## Source reading

**Digest + targeted reads.** No full scan is claimed. Files read in full or in the quoted ranges
this session, all against live bytes:

| file | sha1 | what was read |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `df10164ac15ceef5e7312fb83f1a888a0dc78a45`, 1,396,124 B, 7,239 CRLF-split lines | L2196-2215, L2250-2315, L2745-2758, L3020-3042, L3052-3069, L3094-3100, L3148-3186, L3194-3227, L3375-3441 |
| `chapters/ch17-agenda.tex` | `76e2d8bfbb938631eae3295fa3caef30097e6e34`, 793 lines | L664-680 |
| `chapters/ch03-matrix-action.tex` | `97f4fd9c3ea626606767870ccb8d7a672147d0ac` | L100-159 (`eq:Smatrix`, `ass:dictionary`) |
| `reports/graph/frontier.yaml` | (read-only) | POST-246 head entry, `lead_for_researcher_post246`, the B edge record |
| `scripts/payload_kit.py` | (read-only) | `GuardConfig`, `guards`, `check_payload`, `replace_once`, `splice_before`, `to_crlf_payload`, `splice_report` |

Label existence verified against live bytes across all 30 chapter files: `ass:dictionary`
(defined `ch03-matrix-action.tex`), `ass:emergent-op` (defined `ch08-heat-kernel.tex`),
`def:allowed` (defined `ch06-entanglement-equilibrium.tex`); zero duplicate labels repository-wide.
No `\ref` is added by this package beyond none — the payload introduces no `\ref` at all.

Not read: the remaining 26 chapter files, `bib/`, `code/`, `figs/`, `MILESTONE.md`,
`reports/ledger.md`. `scratch/digest.md` was not re-hashed; the anchor-critical pins above were
measured directly instead.

## Research and reasoning

### (a) The two trace functionals on the counted ansatz

The counted family (appH L2278-2282) is

\[
\delta G_{ij}=a(t)\,\delta_{ij}+b(t)\,x_ix_j,\qquad
\delta G_{\hat a\hat b}=c(t)\,\delta_{\hat a\hat b},\qquad
\delta G_{i\hat a}=0,\qquad c=-a-\tfrac{t}{2}\,b ,
\]

with \(i,j\in\{1,2\}\), \(\hat a,\hat b\in\{3,4\}\), \(t=r^2=(x^1)^2+(x^2)^2\). Its ordinary
coordinate trace is \(2a+tb+2c\), which vanishes identically in \(a,b\) under the stated
constraint. The fixed-\(G\)-volume-density condition is the vanishing of the \(G\)-trace, since
\(\sqrt{\det G}=\rho^2\) and \(\delta\ln\sqrt{\det G}=\tfrac12\operatorname{Tr}(G^{-1}\delta G)\).
On the block class \(G^{-1}=K=\operatorname{diag}(\theta_1^2,\theta_1^2,\theta_2^2,\theta_2^2)\),
so

\[
\operatorname{Tr}(G^{-1}\delta G)=\theta_1^2\,(2a+tb)+2\theta_2^2\,c .
\]

Imposing the ordinary condition \(c=-(a+\tfrac t2 b)\) in place of this one selects the different
subspace \(\{2a+tb=0,\ c=0\}\) off the isotropic locus. The two constraint equations coincide iff
\(\theta_1^2=\theta_2^2\); on the ordinary-trace-constrained family they differ by
\((\theta_1^2-\theta_2^2)(2a+tb)\).

This is an **established derivation** given the dictionary \(K^{11}=K^{22}=\theta_1^2\),
\(K^{33}=K^{44}=\theta_2^2\), \(\rho=(\theta_1\theta_2)^{-1}\), which the manuscript states and
which `verify247.py` C1/C2 re-derive, including \(\operatorname{Tr}(G^{-1}\delta G)=4\,\delta\ln\rho\)
for a *general* antisymmetric \(\delta\Theta\).

### (b) Independent corroboration from an already-integrated formula

appH L3381 states: "With \(\delta\rho=0\) the first-order metric is
\(\delta G=2\phi\,(G_\perp-G_\parallel)\) plus mixed components, where \(\phi=\delta\omega_{34}/b\)
and \(G_\perp\), \(G_\parallel\) are the blocks of the background along \((x^1,x^2)\) and
\((x^3,x^4)\)." On the radial block background \(\Theta^{12}=1/F(r^2)\), \(\Theta^{34}=1/\beta\)
(\(\beta\) the background scale, not the profile \(b(t)\)), \(G=\operatorname{diag}(F^2,F^2,\beta^2,\beta^2)\)
and the displayed \(\delta G\) is \(2\phi\operatorname{diag}(F^2,F^2,-\beta^2,-\beta^2)\). Hence
\(\operatorname{Tr}(G^{-1}\delta G)=0\) while the ordinary trace is \(4\phi(F^2-\beta^2)\). A
genuine \(\delta\rho=0\) direction that is *not* ordinarily traceless therefore exists in the
manuscript, so "traceless" at L2283-2285 cannot denote the ordinary coordinate trace. This is a
consistency check against text the manuscript already integrates, not a new input.

### (c) The corrected constant mode and its identification

Transversality, \(2(a+tb)'+b=0\), is \(\theta\)-independent; its general solution is
\(b=B\), \(a=-tB-\int\tfrac{B}{2}+C\), reproducing item 246's family. Substituting into the
fixed-volume constraint gives the constant mode \((a,b,c)=(C,0,-(\theta_1^2/\theta_2^2)C)\).

The microscopic constant relative rescaling profile is appH L3225:
\(r=(A,C,B_3,B_4)=(-\theta_2/(2\theta_1),0,0,x^3)\), \(d\varpi=2A\,dx^1\wedge dx^2+dx^3\wedge dx^4\).
First order in its bookkeeping parameter, \(\delta\theta_1=-\theta_2\theta_1\) and
\(\delta\theta_2=\theta_2^2\) in the convention \(\theta_i\) of (a), giving block metric
variations \(dg_1=2\theta_2/\theta_1^2\) and \(dg_2=-2/\theta_2\), hence
\(dg_2/dg_1=-\theta_1^2/\theta_2^2\). The corrected mode has exactly this block ratio; the mode
\((C,0,-C)\) has ratio \(-1\) and coincides with it only on the isotropic locus. Both facts are
checked symbolically (`verify247b.py` C12, C12b, C12d) with a teeth case at
\((\theta_1,\theta_2)=(1,2)\) where the cross product is \(-3C\).

**Effect on the bounded no-go (appH L2295-2310).** The no-go's conclusion names the *direction*
("the only first-order direction with \(\delta\rho=0\) for which the scalar, connection and ghost
operators are all \(P\)-invariant is the constant relative rescaling of the two blocks", L2299-2301).
It does not name coordinates, so the correction changes the representative \((a,b,c)\) of that
direction and leaves the no-go's statement and its hypothesis class (L2302-2306) intact. No
extension of the no-go to a wider class is claimed.

**Conditional consequence for the stationarity criterion.** The conditional lemma of
`verify247.py` C8 states that if the deformation is generated by a metric variation,
\(B=-A_1(\delta G)A_1\) with \(A_1=G^{-1}\), which is what \(G_n=A_n^{-1}\) forces, then
\(\operatorname{Tr}(G_1B)=-\operatorname{Tr}(G^{-1}\delta G)\). Hence *fixed volume is
equivalent to* \(\operatorname{Tr}(G_1B)=0\), and the response reduces to
\(\partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P)\). The correction therefore changes the
admissible set of \(B\) in the stationarity criterion: off the isotropic locus, a \(B\) generated
by an ordinarily-traceless chart deformation does **not** satisfy \(\operatorname{Tr}(G_1B)=0\),
and the reduced form of the response is unavailable for it. This consequence is **conditional** on
the lemma hypothesis, i.e. on the very chart-to-matrix map that the object-level gap of (d) finds
not supplied; it is recorded as a consequence, not as a derivation of anything about \(B\).

### (d) The object-level gap (negative result, reproducible)

`gapscan247.py` scans every line of all 30 chapter files. Results on the pinned tree:

- object 1 (`A_n`, `G_n`, `G_1=A_1^{-1}`, "block quadratic form", "conical-contact", `G_1BG_1P`):
  3, 1, 2, 1, 5, 3 occurrences, **all** in `appH-microscopic-proofs.tex`. `A_n` at L3025, L3042
  and L6416, where L6416 is an unrelated non-centred moment object
  \(A_n=\mathbb E((\operatorname{Im}\alpha)^n)\).
- lines carrying both an object-1 and an object-2 string: **0**.
- bridge lines (a replica quantity \(c_n\), \(Z_n\), \(S_{E,n}\) *and* a chart quantity on the
  same line): **3** — appH L3053, L3097, L3424. None contains `A_n`, `G_n`, `G_1BG_1P` or
  "block quadratic form", and none states a realization map.

Conclusion: within the manuscript there is no object through which the counted chart deformation
could be fed into \(\operatorname{Tr}(G_1BG_1P)\). Computing a number would require importing an
assumed dictionary, which the rules exclude ("an assumed target inserted into a calculation is not
a derived output") and which appH L2745-2758 already records as not supplied:

> "Applying the identity to non-conformal tensor-block variations still requires a specified source or background deformation representing that block in the replica action, together with the map from the auxiliary scaffold \(g^{(0)}\) to the emergent metric and the corresponding area variation. Those inputs are not supplied by the displayed microscopic action."

This is a **reproducible obstruction**, classified as an unresolved step, not a proof that no such
map can exist. Its hypothesis class is: the current 30 chapter files at sha1 `df10164a...`; the
six object-1 strings and four object-2 strings listed above; line-local co-occurrence (a map
stated across two paragraphs would not be caught by the bridge-line test, though the 0-hit
intersection result is line-independent for the listed strings).

### (e) Hypotheses the obstruction depends on, and the relaxations explored

For the object-level gap:

| hypothesis | relaxation explored | outcome |
|---|---|---|
| the matrix operators and the chart deformation are different objects | other sector / other field content: appH L3052-3069 ("Replica built from the matrix algebra and the tip regulated by the algebra") and L3094-3100 ("Rényi trace of the constant-\(\Theta\) state") | both are bridge lines; both specialize \(\Theta^{34}=1\) or a constant \(\Theta\); neither introduces \(B\) or \(P\) |
| same | other background: the radial block background of appH L3423-3441 | gives an explicit mixed-component \(\delta\rho=0\) direction (L3437) but again no \(B\), no \(P\) |
| same | gauge choice / presentation: the \(P_*\) null space, appH L3194-3196, L3218, L3225-3227 | chart-side only; dimension \(\binom{d+4}{3}\), span\(\{r\}\oplus\) closed-gauge modes; does not produce the conical operator |
| same | tree-level vs loop; first order vs subleading | the counted family is first order; no second-order datum exists in the text to test |
| same | edge modes / contact terms (measure Jacobian) | the flat matrix measure of `eq:Smatrix` is a hypothesis of the no-go (L2305); no Jacobian datum is given |
| same | line-local co-occurrence may miss a two-paragraph map | the 0-hit intersection over the six object-1 strings is line-independent, so a map would have to avoid all six strings; none of the 30 files contains "block quadratic form" more than once |

For the bounded no-go (appH L2295-2310), the manuscript's own hypothesis list at L2302-2306 is:
finite \(N\); the Gaussian conical-contact class; the rotation-invariant block class about a
constant background with vanishing mixed components and profiles in \(t=r^2\) alone; first order
in the deformation; the flat matrix measure of `eq:Smatrix`; the fixed-geometry, fixed-measure
replica prescription. This package relaxes **none** of them and extends the no-go to **no**
wider class.

### (f) Ranked open avenues (derivation-first, 2026-11-20 directive)

1. **The explicit branch-locus \(P\) in the conical-contact class.** The no-go itself names this
   as missing (L2308: "do not give the explicit branch-locus \(P\)"). If \(P\) is produced and is
   polynomial in \(A_1\), the criterion \(Y=\lambda I\iff P=\tfrac12A_1(\mathbb I+\lambda A_1)\)
   (appH L2262-2267) can be tested and a chart-level number for \(\partial_\varepsilon S_D\)
   follows. Positive-aimed: the success criterion is a derivation-grade datum consumed by the
   missing step. Still gated for DERIVED status by `ass:dictionary`.
2. **A map from the counted chart deformation to the matrix-space operator \(B\).** This is the
   binding obstruction found here. Positive-aimed in principle, but no evidence for such a map
   exists in the manuscript, so constructing one would introduce a new core assumption. That is an
   author decision, not a researcher decision; I do not propose it.
3. **Mixed-component extension of the counted family.** appH L3159 records that a \(\delta\omega_{34}\)
   depending on \(r\), or a \(\delta\omega_{12}\) depending on \(x^3,x^4\), needs mixed components,
   and L3437 gives one such direction. This *extends the deformation space* and its only plausible
   outcome is the same no-go in a further named class. Recorded at the bottom per the directive;
   **not** proposed as the next package while (1) is open.
4. **Non-scalar-ness of \(H_D^{(0)}\)** (relaxation 2 of `lead_for_researcher_post246`). Untouched
   by this package; nothing here transfers to it.

Avenue (1) is gated on nothing in Problems A or F for the *computation*, per the PLAN-HAZARD 1
adjudication above.

## Claim classification

| claim | class |
|---|---|
| \(\operatorname{Tr}(G^{-1}\delta G)=\theta_1^2(2a+tb)+2\theta_2^2c\) on the counted ansatz | established derivation (script C5, C11a) |
| \(\operatorname{Tr}(G^{-1}\delta G)=4\,\delta\ln\rho\) for general antisymmetric \(\delta\Theta\) | established derivation (script C2) |
| the ordinary-trace and fixed-volume constraints coincide iff \(\theta_1^2=\theta_2^2\) | established derivation (script C5c, C11c) |
| the L3381 \(\delta G\) is \(G\)-traceless with ordinary trace \(4\phi(F^2-\beta^2)\) | established derivation (script C10, C10b) |
| transversality is \(\theta\)-independent; solution space unchanged | established derivation (script C6, C11d) |
| the fixed-volume constant mode is \((C,0,-(\theta_1^2/\theta_2^2)C)\) | established derivation (script C11e) |
| that mode is the microscopic constant relative rescaling for all \(\theta_1\theta_2\neq0\) | established derivation (script C4, C7, C12, C12d) |
| appH L2281/L2293 record the ordinary-trace representative, not the fixed-volume one | established (script C5, C11e) + corroborated by L3381 |
| the bounded no-go's statement and hypothesis class are unaffected | established, by inspection of L2299-2306 (the no-go names a direction, not coordinates) |
| fixed volume is equivalent to \(\operatorname{Tr}(G_1B)=0\) when \(B\) is generated by a metric variation, so the corrected constraint changes the admissible \(B\) | **conditional** result (verify247.py C8), conditional on the unsupplied chart-to-matrix map |
| no chart-to-matrix-space map for \(B\), \(P\) exists in the current 30 chapter files | reproducible obstruction over a stated hypothesis class (gapscan247.py); **not** a proof of impossibility |
| the explicit branch-locus \(P\) exists and is polynomial in \(A_1\) | **unresolved**; the shape fork is open (PLAN-HAZARD 3) |
| a derivation of B invoking `ass:dictionary` becomes DERIVED only after Problem A | established, quoted from ch17 L674-676 |
| the four ranked relaxations of `lead_for_researcher_post246` | input (frontier record); their ordering is **not** re-derived here |

No phenomenological input, no fit, no conjecture is used. No citation is added; `citecheck.py`
was not run because the payload introduces no `\cite`.

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`. Three edits, applied in this order by
`make_payload247r1.py`; the anchor of edit 3 moves from live line 2312 to 2314 because edits 1
and 2 add two source lines.

### Edit 1 (in-line correction, replaces two sentences)

Anchor: the sentence beginning `have vanishing trace identically in the two profiles` at live
L2283 and ending `is traceless.` at live L2285. Occurs exactly once (asserted by
`pk.replace_once`).

Replaced (exactly, CRLF-joined):

```latex
have vanishing trace identically in the two profiles \(a,b\), and the paragraph on rotation-covariant directions records the first-order
\(\delta\rho=0\) directions as the variations at fixed \(G\)-volume density, on
which \(\delta G\) is traceless.
```

Replacement:

```latex
have vanishing ordinary trace identically in the two profiles \(a,b\). The paragraph on rotation-covariant directions records the first-order
\(\delta\rho=0\) directions as the variations at fixed \(G\)-volume density, on which the
\(G\)-trace of \(\delta G\) vanishes.
```

**Kept unchanged:** the display at L2278-2282 (including `c=-a-\tfrac{t}{2}\,b`, which is not
removed); the sentence beginning `Imposing transversality, which the gauge fixing of` at L2285
and everything after it; the whole paragraph L2274-2301.

### Edit 2 (in-line correction, replaces one sentence)

Anchor: live L2293. Occurs exactly once.

Replaced:

```latex
mode \(a=C,\ b=0\) \((c=-C)\), the constant relative rescaling of the two blocks.
```

Replacement:

```latex
mode \(a=C,\ b=0\) \(\bigl(c=-\theta_1^2\theta_2^{-2}C\bigr)\), the constant relative
rescaling of the two blocks; on the isotropic locus
\(\theta_1^2=\theta_2^2\) this is \(c=-C\).
```

**Kept unchanged:** the preceding sentence at L2292 (`deformation space is one free function
together with the one-parameter constant`); the bounded no-go paragraph L2295-2310 in full,
including L2301, which names the direction and not coordinates and is therefore still correct.

### Edit 3 (insertion before a unique anchor)

Anchor, quoted verbatim and confirmed to occur exactly once at live L2312:

```latex
\paragraph{The interface-deformed cone operator (model classification; not closure).}
```

`payload_r1.tex` (3,779 B, 57 CRLF) is inserted immediately before it, preserving the CRLF blank
line join. Everything from L2312 onward is byte-identical. Payload:

```latex
\paragraph{The fixed-volume condition on the counted tensor-block family (correction; not closure).}
The counted family displayed above constrains the two block profiles by
\(c=-a-\tfrac{t}{2}\,b\), the vanishing of the ordinary coordinate trace of \(\delta G\).
That condition is not the first-order \(\delta\rho=0\) condition recorded elsewhere as the
variations at fixed \(G\)-volume density; on the block class the two are different conditions.
With \(G=\operatorname{diag}(g_1,g_1,g_2,g_2)\), \(g_1=\theta_1^{-2}\) and
\(g_2=\theta_2^{-2}\), the fixed-volume condition on the displayed family is the vanishing of
the \(G\)-trace
\[
\operatorname{Tr}\bigl(G^{-1}\delta G\bigr)
=\theta_1^2\bigl(2a+tb\bigr)+2\theta_2^2\,c ,
\]
so that the condition reads
\[
c=-\frac{\theta_1^2}{\theta_2^2}\Bigl(a+\frac{t}{2}\,b\Bigr),
\]
whereas the ordinary-trace condition is \(c=-a-\tfrac{t}{2}\,b\). The two are different linear
conditions on the profiles and coincide as equations exactly on the isotropic locus
\(\theta_1^2=\theta_2^2\); off it, imposing the ordinary condition in place of the fixed-volume
condition selects a different subspace of deformations.
The distinction is corroborated by the first-order metric data recorded elsewhere in this
appendix, where at \(\delta\rho=0\) the metric variation takes the block form
\(\delta G=2\phi\,(G_\perp-G_\parallel)\). On the radial block background
\(\Theta^{12}=1/F(r^2)\) and \(\Theta^{34}=1/\beta\), with \(\beta\) the background scale and
not the profile \(b(t)\), that variation has
\(\operatorname{Tr}(G^{-1}\delta G)=0\) and ordinary trace \(4\phi\,(F^2-\beta^2)\), which
vanishes only when \(F=\beta\). A fixed-volume variation is therefore one with vanishing
\(G\)-trace, and the ordinary trace is not the fixed-volume condition off the isotropic locus.
The transversality equation \(2(a+tb)^\prime+b=0\) does not involve \(\theta_1\) or
\(\theta_2\), so replacing the ordinary trace by the \(G\)-trace leaves the structure of the
solution space unchanged: one free function together with one constant mode. The constant mode
of the fixed-volume condition is
\[
a=C,\qquad b=0,\qquad c=-\frac{\theta_1^2}{\theta_2^2}\,C ,
\]
whose direction is proportional to
\[
\operatorname{diag}\Bigl(1,\,1,\,-\theta_1^2/\theta_2^2,\,-\theta_1^2/\theta_2^2\Bigr).
\]
This is the constant relative rescaling of the two blocks for every \(\theta_1\theta_2\neq 0\),
not only on the isotropic locus. The mode \((a,b,c)=(C,0,-C)\) is the same direction exactly
when \(\theta_1^2=\theta_2^2\).
Three limits on what this records. First, it supplies no deformation representing the block in
the replica action, no map from the auxiliary scaffold to the emergent metric, and no area
variation; those inputs remain the ones recorded above as not supplied. Second, it does not
determine whether the one-parameter family
\(P=\tfrac12\,A_1\bigl(\mathbb{I}+\lambda A_1\bigr)\) lies in the solution set, because the
explicit form of \(P\) supported at the branch locus in this class is not given. The polynomial
family and the branch-locus support are alternative presentations of the solution family and
neither is excluded here. Third, it does not evaluate the stationarity response for any
nontrivial deformation: the operators \(A_n\), \(B\), \(P\) and \(G_n\) act on the matrix and
fluctuation space, while the counted family is a four-dimensional chart deformation, and no map
between the two is given in this appendix. The correction changes the constraint recorded in
the counted family and the constant mode; it does not change the transversality equation, the
dimension of the solution space, or the bounded no-go recorded above.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

Scope of the inserted paragraph: it claims nothing about the replica action, the area term, the
branch-locus \(P\), the shape fork, or Problem B's status beyond the closing line.

### Stale passages elsewhere, recorded but NOT edited here

- appH L3159: "Since \(\sqrt G=\rho^2\), these are the variations at fixed \(G\)-volume density,
  and \(\delta G\) is traceless." Under the \(G\)-trace reading justified by the preceding clause
  this is correct, and L3381 exhibits a \(\delta\rho=0\) direction that is \(G\)-traceless. I
  therefore do **not** propose changing it. The conflation is at L2283-2285, which attaches
  "traceless" to the ordinarily-traceless family.
- appH L2745-2758 (the named missing datum) is unchanged and remains the correct statement of
  what is missing.
- appH L2262-2267 and L2269-2272 (the item-246 criterion and the shape fork) are unchanged.

## Verification scripts

All under `proposals/247-b-stationarity-first-number/`. Run with `python -I` from that folder.
Symbolic output is a check, not a proof; every check ships an injected positive control that must
fire, and a dead control aborts the run.

| script | re-run command | expected invariant output |
|---|---|---|
| `verify247.py` | `python -I verify247.py` | last line `checks: 34   positive controls: 14   failures: 0`; exit 0 |
| `verify247b.py` | `python -I verify247b.py` | last line `checks: 17   positive controls: 5   failures: 0`; exit 0 |
| `gapscan247.py` | `python -I gapscan247.py` | `distinct bridge lines: 3`; `lines carrying BOTH an object-1 and an object-2 string: 0`; last line `invariants: ALL HOLD`; exit 0 |
| `make_payload247r1.py` | run from the repo root: `python -I proposals/247-b-stationarity-first-number/make_payload247r1.py` | `payload guards: CLEAN`; 21 kit `CTRL-*` lines all `FIRED`; 9 own `CTRL-*` lines all `FIRED`; exit 0 |
| compile certificate | `python -I scripts/payload_kit.py cert <dir-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/247-b-stationarity-first-number/appH-spliced-r1.tex --probe "ordinary coordinate trace" --probe "constant relative rescaling"` | `CERT PASS`, exit 0 |

Saved outputs: `verify247-output.txt`, `verify247b-output.txt`, `gapscan247-output.txt`,
`guard-run-r1.txt`, `splice-report-r1.txt`, `appH-spliced-r1.tex`.

### What each script checks

`verify247.py` (34 checks / 14 controls): C1 the dictionary \(K\), \(G\), \(\mathrm{Pf}\,\Theta\),
\(\rho\); C2 \(\operatorname{Tr}(G^{-1}\delta G)=4\,\delta\ln\rho\) for general antisymmetric
\(\delta\Theta\); C3 the appH L3159 \(\delta\rho=0\) criterion at first order, with a control that
the second-order term does *not* vanish; C4 the L3225 rescaling profile; C5 ordinary vs \(G\)-trace
on the counted ansatz and their separation; C6 the \(\theta\)-independent transversality and its
general solution; C7 the corrected constant mode and its identification with the microscopic
rescaling, with a teeth case at \((\theta_1,\theta_2)=(1,2)\); C8 the conditional lemma
\(B=-A_1(\delta G)A_1\Rightarrow\operatorname{Tr}(G_1B)=-\operatorname{Tr}(G^{-1}\delta G)\) and
the response reduction \(\partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P)\), tested on exact
rational trials plus a deterministic off-slice probe \(\delta G=A_1\) and a symbolic
block-diagonal case; C9 the item-246 criterion \(Y=\lambda I\iff P=\tfrac12A_1(\mathbb I+\lambda
A_1)\) with a teeth case.

`verify247b.py` (17 checks / 5 controls): C10 the L3381 corroboration; C11 the two equivalent
forms of the fixed-volume constraint, their difference on the ordinary-trace family, the
\(\theta\)-independence of transversality, and the corrected constant mode; C12 the identification
of the corrected mode with the microscopic rescaling direction, with teeth at
\((\theta_1,\theta_2)=(1,2)\) (cross \(=-3C\)) and the isotropic coincidence.

`gapscan247.py`: the object-level scan of (d). Its four invariants are (1) every tensor-block
object occurrence lies in `appH-microscopic-proofs.tex`; (2) "block quadratic form" occurs exactly
once; (3) the seven occurrence counts match the pinned tree (`A_n` 3, `G_n` 1, `G_1=A_1^{-1}` 2,
"block quadratic form" 1, "conical-contact" 5, `G_1BG_1P` 3, `\delta G_` 5) — a count change means
the anchor passages moved and the scan must be re-read; (4) no bridge line carries a tensor-block
object and no intersection line states a realization map.

### Reproduction pack (kit lines, pasted verbatim)

```
PRE   sha1 df10164ac15ceef5e7312fb83f1a888a0dc78a45  1396124 B
payload guards: CLEAN
CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws /
label:no-such-label-kit / display-balance / inline-balance / brace-balance / long-inline /
non-ascii / start / closer / closer-count / closure-claim / process-language / new-label /
escape-tail / inline-split / double-backslash-cmd / orphan-name        (21 controls, all FIRED)
R1   old occurs 1 time(s) in the running text
R1   applied; running sha1 5c5b0b7c072f6bbd2d1bd7feae6907dc01e059e1  1396144 B
R2   old occurs 1 time(s) in the running text
R2   applied; running sha1 c42957d832a5a65fbd61beee0e5d498085207950  1396246 B
PRE   sha1 c42957d832a5a65fbd61beee0e5d498085207950  1396246 B
INS   sha1 5715701335236295be213b2f8ea0591b44775972  3779 B  CRLF=57
POST  sha1 b3da3240d50fd40fc838d7b28456ec4c7b500d70  1400025 B
anchor PRE line 2314, POST line 2371
payload POST lines 2314-2370
CTRL-FIRED R1 exactly-once guard rejects a duplicated anchor
CTRL-FIRED R2 exactly-once guard rejects a duplicated anchor
CTRL-FIRED R1 correction is not the identity on PRE
CTRL-FIRED R2 correction is not the identity on PRE
CTRL-FIRED anchor uniqueness rejects a duplicated anchor
CTRL-FIRED splice rejects a PRE already containing the payload
CTRL-FIRED splice rejects a payload without the closer blank line
CTRL-escape-survival FIRED (10 backslash tokens present in payload and POST)
CTRL-FIRED escape-survival guard rejects a payload with one backslash removed
CTRL-backslash-accounting FIRED (75532 backslashes in POST = 75382 + 150)
CTRL-FIRED backslash accounting rejects a POST missing one backslash
```

Byte accounting: POST \(=\) 1,400,025 B \(=\) 1,396,246 B (post-correction PRE) \(+\) 3,779 B
(payload). The corrections add \(+20\) B (R1) and \(+102\) B (R2) to the file PRE of 1,396,124 B.

```
compile certificate (cert): out-of-repo copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphics
b3da3240d50fd40fc838d7b28456ec4c7b500d70 chapters/appH-microscopic-proofs.tex (1400025 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 589 pages, 4179780 bytes
probe 'ordinary coordinate trace': 1
probe 'constant relative rescaling': 9
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

Right-margin discipline: the certificate reports **0** Overfull \(\hbox\) in total and **0** above
2.0 pt, so the payload adds no right-margin breach.

## Decisions Taken

1. **PLAN-HAZARD 1 resolved in favour of computing and recording, with the classification gate
   left intact.** Rejected alternative: refusing to produce any chart-level datum until Problem A
   is discharged. Reason: ch17 L674-676 gates the *DERIVED label*, not the computation, and the
   directive ranks avenues whose success criterion is a positive derivation-grade datum above
   avenues that only restate a gate. The payload carries the status line and the paragraph is
   scoped to chart-level claims only.
2. **Headline chosen as the constraint correction, not the \(\varepsilon\)-response number.** The
   dispatch's primary route (a number for \(\partial_\varepsilon S_D\) on the corrected family) is
   not attainable from the manuscript's own objects; forcing it would require assuming a
   chart-to-matrix-space dictionary. Rejected alternative: assuming such a dictionary to produce a
   number anyway. Reason: "an assumed target inserted into a calculation is not a derived output",
   and appH L2745-2758 records the map as not supplied. The correction is a real, script-verified,
   corroborated result and it changes a recorded equation's interpretation, so it is the
   derivation-grade output this package can honestly deliver.
3. **Two in-line corrections bundled with the insertion.** Rejected alternative: insertion only,
   leaving L2283-2285 and L2293 unamended. Reason: leaving "on which \(\delta G\) is traceless"
   attached to the ordinarily-traceless family, and leaving \((c=-C)\) as the fixed-volume constant
   mode, would leave the manuscript asserting the conflation this package refutes. Both edits are
   minimal, exactly-once anchored, and keep every existing display.
4. **No third edit at appH L3159.** Rejected alternative: also clarifying "and \(\delta G\) is
   traceless" there. Reason: under the \(G\)-trace reading justified by its own preceding clause
   (\(\sqrt G=\rho^2\)) it is correct, and L3381 exhibits a \(G\)-traceless, non-ordinarily-traceless
   \(\delta\rho=0\) direction. Editing it would over-correct.
5. **The object-level gap is reported as a bounded obstruction with its hypothesis class, never as
   impossibility.** Rejected alternative: stating that no realization map can exist. Reason: the
   scan is line-local over six chosen strings in 30 files at one sha1; that bounds the claim, not
   the mathematics.
6. **Avenue (3) (mixed-component extension) ranked last and not proposed.** Rejected alternative:
   proposing it as the follow-up. Reason: the 2026-11-20 directive puts avenues whose only plausible
   outcome is the same no-go in a further named class at the bottom while anything positive-aimed
   is open; avenue (1) is positive-aimed.
7. **Symbol \(\beta\) for the radial background scale** rather than the manuscript's \(b\), because
   \(b(t)\) is already the counted profile. The payload states the disambiguation explicitly.
   Rejected alternative: reusing \(b\) and adding a note. Reason: a note would be longer text and
   the collision is a real reading hazard.
8. **No `RESEARCHER-DECISION` items were outstanding** in this folder at round 1.

## Milestone assessment

**Routine.** No milestone trigger is believed to apply. This package closes no problem, resolves
no critical-path dependency, introduces no new core object, changes no status, priority or
completion label, and its headline is a correction to an already-integrated constraint plus a
bounded object-level gap. The correction is material (it changes a recorded equation's
interpretation and the coordinate representative of the no-go's constant mode) but it is not a
critical-path step derived from the matrix theory, and it does not close a missing link. I did not
read `MILESTONE.md` this session, so this assessment is based on the package's content against the
trigger types named in the dispatch, not on a re-read of the trigger list.

## Status-label recommendation

Critical-path list re-derived from `chapters/ch17-agenda.tex` L664-669 and the live ledger label at
appH L2202-2205: Chapter 17's stated sequence includes Problem B (L664-665) and Problem G
(L666-668); Problems A and E are explicitly outside the sequence (L671-676). The ledger records
Problem B as OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Affected labels: none.** No status, priority or completion classification is changed or
recommended for change. The inserted paragraph ends with `Problem~B remains open and PROGRAMME
CONDITIONAL.`, matching the ledger. The kit's `closure-claim` guard fired on its positive control
and did not fire on the payload.

## Author decision needed

None. The one item that would require an author decision — constructing a map from the counted
chart deformation to the matrix-space operator \(B\) — is a potential core change; per the ranking
above I do not propose it and flag it only as avenue (2), which stays open and unrouted.

## Remaining open step

To close the original target (derive \(\delta S_D=0\) for fixed-volume tensor-block variations from
the microscopic matrix action), all of the following are still missing:

1. the specified source or background deformation \(B\) representing the tensor block in the
   replica action (appH L2745-2758);
2. the map from the auxiliary scaffold \(g^{(0)}\) to the emergent metric, and the corresponding
   area variation (same passage);
3. the explicit branch-locus \(P\) in the Gaussian conical-contact class (appH L2308), and hence
   a resolution of the shape fork between the polynomial family
   \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\) and branch-locus-supported \(P\);
4. discharge of Problem A, without which any derivation of B invoking `ass:dictionary` is not
   DERIVED (ch17 L674-676);
5. derivation of \(\langle\mathcal I_n\rangle_n\) for a deformation above, and of
   `ass:EE` (appH L2306-2309).

This package removes none of (1)-(5). It corrects the constraint and the constant-mode
representative that (3) and (5) would be expressed in.

## Special instructions for the gatekeeper

1. **Scope limits.** The package claims a correction to a recorded constraint and a bounded
   object-level gap. It must not be read as supplying \(B\), the scaffold map, the area variation,
   the branch-locus \(P\), or any value of \(\partial_\varepsilon S_D\). It must not be read as
   extending the bounded no-go of appH L2295-2310 to any wider class, and it must not be read as
   touching its hypothesis class.
2. **Re-check first.** `verify247.py` C5 and `verify247b.py` C11a/C11b are the load-bearing
   computations for edits 1 and 2; re-derive \(\operatorname{Tr}(G^{-1}\delta G)=\theta_1^2(2a+tb)
   +2\theta_2^2c\) independently of the scripts before accepting the correction. The scripts check
   algebra, not the choice of \(G^{-1}=K=\operatorname{diag}(\theta_1^2,\theta_1^2,\theta_2^2,\theta_2^2)\)
   as the fixed-volume functional; that choice rests on appH L3159 (\(\sqrt G=\rho^2\)) and on
   \(\operatorname{Tr}(G^{-1}\delta G)=4\delta\ln\rho\) (verify247.py C2).
3. **Convention check.** \(\theta_1,\theta_2\) are defined here by
   \(G=\operatorname{diag}(\theta_1^{-2},\theta_1^{-2},\theta_2^{-2},\theta_2^{-2})\), equivalently
   \(\mathrm{Pf}\,\Theta=\theta_1\theta_2\) and \(\rho=(\theta_1\theta_2)^{-1}\). Verify this
   matches the block class at appH L3151-3157 before accepting the payload's displays. In
   particular verify that the L3381 background \(\Theta^{12}=1/F\), \(\Theta^{34}=1/b\) gives
   \(G=\operatorname{diag}(F^2,F^2,b^2,b^2)\) (verify247b.py C10 asserts it) and not the reciprocal.
4. **Symbol \(\beta\).** The payload introduces \(\beta\) for the radial background scale purely to
   avoid a collision with the profile \(b(t)\). Check that this is not read as introducing a new
   background; if it is, the alternative is to reuse \(b\) with an explicit disambiguation.
5. **Gap-scan hypothesis class.** `gapscan247.py` is line-local over six object-1 and four
   object-2 strings. Do not accept a claim stronger than "no occurrence of the listed strings
   co-occurs, and the three bridge lines introduce neither \(B\) nor \(P\)". The 0-hit intersection
   over the listed strings is line-independent; the bridge-line test is not.
6. **Anchors.** Edit 1 and edit 2 anchors were verified exactly once against sha1
   `df10164ac15ceef5e7312fb83f1a888a0dc78a45`. If another chain has since integrated into
   appH L2274-2301, re-pin before splicing; `pk.replace_once` will raise on drift rather than
   mis-splice.
7. **What must not be asserted in integration:** that the fixed-volume condition was previously
   *wrong* as a matter of the manuscript's intent (the text at L2283-2285 asserts an identification
   that L3381 contradicts; the correction removes the conflation, it does not accuse); that the
   no-go is weakened or strengthened; that Problem B is any closer to closure than the ledger
   records.
8. **Build.** The certificate above was produced out-of-repo and its scratch trees were removed by
   the kit. `scripts/build_check.py` was **not** run, because it restores the tracked PDF and
   writes into the repository; the integrator owns that step.