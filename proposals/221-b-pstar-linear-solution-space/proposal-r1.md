# Proposal 221-b-pstar-linear-solution-space, round 1

Target: frontier head edge `B.nonblock-h2-pstar-linear-solution-space-nullspace` (Problem B, chain-3
head, rank 7) with rider edge `B.nonblock-h2-pstar-ghost-operators-uniqueness-scope` (rank 9).
Round 1. Branch `local/gpu` (checked out; no git write commands run). Work date 2026-12-15.

## Result

The solution space of the **linear** \(P_\ast\)-system on the rotation-invariant one-form class has been
computed by exact rational-arithmetic null-space analysis with degree control, and the ghost-operator
scope question has been answered.

Let the setting be that of appH L2690-2699 (Poisson limit, Gaussian order, \(n_D=0\), \(\alpha=1\),
first order in \(\varepsilon\) about a constant block \(\bar\Theta\) with \(\bar\Theta^{12}=\theta_1\),
\(\bar\Theta^{34}=\theta_2\), rotation-invariant
\(\varpi=A(x^1\mathrm dx^2-x^2\mathrm dx^1)+C(x^1\mathrm dx^1+x^2\mathrm dx^2)+B_\beta\mathrm dx^\beta\),
\(A,C,B_3,B_4\) functions of \((r^2,x^3,x^4)\)). The \(P_\ast\)-system is the conjunction of
\(\delta\rho=0\), the two metric conditions (appH L2702-2705) and the 24-generator \(P_\ast\)-coupling
conditions (item-220 `pstar_conditions.py` C4). It is **linear** in the jet variables of
\(A,C,B_\beta\): \(\delta\Theta=-\bar\Theta\,(\mathrm d\varpi)\,\bar\Theta\) is linear in the second
jets of \(\varpi\) and every generator has degree \(\le1\) in the jet atoms (item-220 review-r1
Finding 1; the former "quadratic" wording was FALSE and corrected verbatim, so no nonlinear machinery
is used).

**Established (polynomial class).** Restricting \(A,C,B_3,B_4\) to polynomials in \((r^2,x^3,x^4)\) of
total degree \(\le d\), the null space of the full residual system is, at five rational pairs
\((\theta_1,\theta_2)\in\{(1,3),(1,1),(1,-1),(5/2,1/7),(-2/3,9/4)\}\) and \(d=2,3\) (and at
\((1,3)\) for \(d=4\)):
\[
  \mathrm{Null}\;=\;\operatorname{span}\{\text{constant relative rescaling}\}\ \oplus\
  \{\varpi:\mathrm d\varpi=0\},\qquad \dim\mathrm{Null}=1+\dim\{\mathrm d\varpi=0\}.
\]
Concretely \(\dim\mathrm{Null}=20,35,56\) and \(\dim\{\mathrm d\varpi=0\}=19,34,55\) at \(d=2,3,4\)
(\(\theta=(1,3)\)); the rescaling part is one-dimensional and degree-independent, the closed-gauge part
grows with \(d\). Every solution has \(\mathrm d\varpi\) constant **and** \(A\) constant. Hence the
\(P_\ast\)-uniqueness analogue of the recorded \(P\)-uniqueness consequence (appH L2706) **holds in this
class**: modulo the closed-gauge modes, the only first-order \(\delta\rho=0\) direction for which the
scalar, connection and ghost operators are all \(P_\ast\)-invariant is the constant relative rescaling of
the two blocks. A \(P\)-system control (same machinery, \(L=P\)) reproduces the recorded \(P\)-uniqueness.

**Established (structural mechanism).** The same conclusion follows from the structure of the conditions
on smooth profiles: the \(P_\ast\) coupling forces \(\partial_\beta A=0\) and the two relations
\(2\partial_sB_\beta=\partial_\beta C\); cross-derivative symmetry of \(C\) then gives
\(\partial_s(\delta\omega_{34})=0\); differentiating \(\delta\rho=0\) forces \(\partial_s^2(r^2A)=0\), so
\(r^2A\) is affine and \(A\) is constant by regularity at \(r=0\). (The algebraic steps are established;
the smooth-class version of "the coupling forces the reduced conditions" is the natural reading of the
generator extraction verified at five pairs, not a separate theorem — see Claim classification.)

**Ghost-operator scope (rider).** The ghost conditions add **no independent condition**: the ghost
operator is \(D_\mu D^\mu=-\mathcal O_s\) (appH L5113-5114), the scalar and ghost fields carry no index
of the block and the three pairings agree on them (appH L2961), and the metric residual is
pairing-independent (item-220 C2), so the ghost invariance conditions coincide with the two metric
conditions already in the system. The solution-space computation therefore covers the full appH L2706
scope (scalar, connection **and** ghost operators).

**What is NOT claimed.** This is a scoped derivation package; it closes nothing. It does **not** address
the Problem B Missing step (deriving \(\delta S_D=0\) from the microscopic dynamics and its area /
emergent-metric relation, appH L2225-2234). It does **not** establish fixed-volume stationarity of the
tensor block, does not treat second order, Dirac fields, edge modes or the measure of the matrix
integral, and does not derive Assumption~\ref{ass:EE}. The computations are input-free mathematics; their
reading as a statement about the reduced density matrix takes as hypothesis the selection of \(P_\ast\) by
the Osterwalder-Schrader reconstruction (input (I)). Problem~B remains open and PROGRAMME CONDITIONAL.

## Target and status

- **Problem:** B (replica Ward identity / fixed-volume tensor-block stationarity), ledger label
  `sec:status-B` (appH L2200).
- **Current status (appH L2203-2205, re-read this session):** Status **OPEN**, Priority **CRITICAL
  PATH**, Completion **PROGRAMME CONDITIONAL**. Unchanged by this package.
- **Original target of the edge:** the corrected open step of item 220 — "the solution space of the
  linear \(P_\ast\)-system must be computed — a linear jet-space / polynomial-profile null-space analysis
  decides whether the constant relative rescaling is the unique \(P_\ast\)-invariant \(\delta\rho=0\)
  direction (the \(P_\ast\)-uniqueness analogue)" (frontier `named_as`, ledger ## 220 Open step;
  item-220 review-r1 Relaxations item 1 as corrected by Finding 1). Rider: whether the ghost operators add
  independent conditions (review-r1 avenue 4; appH L2706 ranges over scalar, connection AND ghost).
- **This package's relation to the Problem B Missing step:** the Missing step (appH L2225-2234) is the
  derivation of \(\delta S_D=0\) and the area/emergent-metric relation. This package characterises the
  \(P_\ast\)-invariant \(\delta\rho=0\) directions; it is a sub-result on the invariant sector, **not**
  the Missing step. It therefore closes nothing and changes no label.
- **Classification:** PROGRAMME-CONDITIONAL. ch17 L671-676 (re-read): "A derivation of B or F that still
  invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." This result lives in the
  Poisson-limit chart, which uses `ass:dictionary`, so it stays PROGRAMME-CONDITIONAL; Problem A's Missing
  step (appH L2190) remains unroutable, so nothing lifts this.

## Source reading

**digest + targeted reads.** `scratch/digest.md` was read for navigation; the tree is permanently dirty
(`chapters/appH-microscopic-proofs.tex` modified by earlier chains), so `make_digest --check` is not
relied on for freshness (memory: vacuous when dirty); the load-bearing passages were instead re-read in
full against the live file and the PRE pin re-verified by hash. No unreadable files.

Read in full this session:
- `chapters/appH-microscopic-proofs.tex` L2199-2248 (Problem B ledger: label, status, Missing step),
  L2688-2724 (rotation-covariant directions with \(\delta\rho=0\); the recorded \(P\)-uniqueness
  consequence at L2706; the Dirichlet-to-Neumann paragraph), L2725-2731 (the item-220 paragraph and its
  limitation clause at L2730), L2957-2963 (the \(P_\ast\) selection and the scalar/ghost no-block-index
  statement at L2961), L5110-5117 (the ghost operator \(D_\mu D^\mu=-\mathcal O_s\) at L5113-5114).
- `chapters/ch17-agenda.tex` L665-678 (the Problem A/B gating at L671-676).
- `reports/graph/frontier.yaml` L3895-3932 (the head and rider edge records, incl. `requires_symbols`,
  `closable_now` anchor-pin note).
- `proposals/220-b-pstar-connection-conditions-dtn/pstar_conditions.py` (sha1 `cf243072...`; the C1-C5
  checks and `sys_diffs`, which is byte-identical in structure to this package's residual system),
  `splice220_r1.py`, `payload_src_r1.tex`, `cert220_r1.py`.
- `scripts/payload_kit.py` (`splice_before`, `compile_cert`, the guard set and positive controls).

PRE pin re-verified this session: `chapters/appH-microscopic-proofs.tex` sha1
`3f7c099ffbae130675450651a73239d2b54e95ff`, 1337535 B, 6728 CRLF content lines, 0 bare LF, no BOM;
insert-before anchor occurs once (POST-220 at L2732); the scoped status sentence
`Problem~B remains open and PROGRAMME CONDITIONAL.` occurs 17 times; the item-220 limitation clause
`do not determine the full solution space` occurs once (L2730).

## Research and reasoning

### The system and its linearity

The \(P_\ast\)-system is \(\delta\rho=0\) together with the metric and coupling covariance conditions.
With \(\Theta=\bar\Theta+\varepsilon\,\delta\Theta\), \(\delta\Theta=-\bar\Theta\,(\mathrm d\varpi)\,
\bar\Theta\), so \(\delta\Theta\) is linear in the second jets of \(\varpi\); the metric fluctuation
\(\delta G\) and the coupling coefficient \(N^c_{\ nm}=\bar\Theta^{ab}\partial_a\delta\Theta^{nm}\) are
then linear in the jets, and the invariance residuals
\(\delta G^{ab}-P_aP_b\,\delta G^{ab}(\sigma x)\) and
\(N^c_{\ n'm'}-P_cL_{n'}L_{m'}N^c_{\ n'm'}(\sigma y)\) are linear in the jet variables. This is the
Finding-1 correction of item-220 review-r1: the system is linear, and the obstruction to transferring the
recorded \(P\)-uniqueness is that the \(P_\ast\)-coupling conditions are **different equations**
(sign-reversed on mixed components, item-220 L2730), not that the system is nonlinear.

### Extraction conventions and the degree-controlled null space

Two extraction conventions are run and shown to agree (check N4):
- **Method A (pointwise).** \(S:=x_1^2+x_2^2\) is substituted into the profiles, plain partial
  derivatives are used, and the residual polynomials in \((x_1,x_2,x_3,x_4)\) must vanish identically.
- **Method B (recorded, items 144/220).** \(S\) is kept symbolic, the \(S\)-aware total derivative
  \(D_x(e,i)=\partial_i e+2x_i\partial_S e\) (\(i<2\)) is used, and the \((x_1,x_2)\)-monomial
  coefficients (functions of \((S,x_3,x_4)\)) must vanish.

N4 verifies component-by-component that the Method-B residual with \(S\) substituted equals the
Method-A residual (both pairings, two \(\theta\) pairs, random degree-2 profiles), so Method B implies
Method A and the two computations describe the same solution set. Profiles are spanned by the monomials
\(S^i x_3^j x_4^k\) with \(i+j+k\le d\); the residual system (one \(\delta\rho\) component, the metric
residuals and the coupling residuals) is expanded in monomials and its null space computed in exact
rational arithmetic.

### Tie-in: the computed system is the target system

`metric_pde_tie.py` verifies on this package's own machinery that the residual system whose null space is
computed **is** the frontier target system, not a different encoding of it:
- **TIE-1.** The metric residual extraction is exactly the two metric PDEs
  \(\theta_1\partial_3A+\theta_2(2\partial_sB_4-\partial_4C)=0\),
  \(\theta_1\partial_4A-\theta_2(2\partial_sB_3-\partial_3C)=0\) up to \(\theta\)-multiples (mirrors
  item-220 C3, whose `build`/`first` is identical to this package's `buildB`).
- **TIE-2.** The \(L=L_\ast\) coupling residual obeys the C4 structural law
  \(d_{P_\ast}-d_P=P_c(P_nP_m-L_{\ast n}L_{\ast m})N(\sigma y)\): block components identical to the \(P\)
  condition, mixed components sign-flipped.
- **TIE-3.** The metric residual is the chart-reflection condition with the chart Jacobian \(\bar P\) (no
  fluctuation index map), with the teeth that \(\bar P\neq L_\ast\) on the mixed slot; hence the metric
  condition is pairing-independent.

### The null-space result

At every sampled degree the null space is \(\operatorname{span}\{\text{rescaling}\}\oplus\{\mathrm
d\varpi=0\}\) with \(\dim\mathrm{Null}=1+\dim\{\mathrm d\varpi=0\}\) (N1 for \(P_\ast\), N0 for the
\(P\)-control, N3 for the degree growth \(20=1+19\), \(35=1+34\), \(56=1+55\)). The constant relative
rescaling \(A=-\theta_2/(2\theta_1)\), \(B_4=x_3\), \(C=B_3=0\) lies in the system and is not a gauge mode
(its \(\mathrm d\varpi\neq0\)); every closed-gauge mode lies in the system. On the basis, \(\mathrm d\varpi\)
and \(A\) are constant. The teeth confirm the simplest metric-only direction (item-220 C5) and the
nonconstant-\(\mathrm d\varpi\) profile \(A=S\) violate the \(P_\ast\)-system, while the rescaling and a
closed-gauge mode satisfy it.

### The structural mechanism (smooth class)

N2 establishes the algebraic chain: (a) the \(C\)-conditions \(2\partial_sB_\beta=\partial_\beta C\) force
\(\partial_s(\delta\omega_{34})=\tfrac12(\partial_3\partial_4C-\partial_4\partial_3C)=0\) by
cross-derivative symmetry; (b) \(\partial_s^2(r^2A)=0\) makes \(r^2A\) affine, so \(A=c_1+c_2/r^2\) and
regularity at \(r=0\) forces \(A\) constant; (c) the \(P_\ast\)-coupling generator extraction at all five
\(\theta\) pairs contains the reduced conditions \(\partial_3A=0\), \(\partial_4A=0\),
\(2\partial_sB_3-\partial_3C=0\), \(2\partial_sB_4-\partial_4C=0\) as \(\theta\)-multiples. With
\(A=A(r^2)\), \(\delta\rho=0\) then makes \(\partial_s(r^2A)\) and \(\delta\omega_{34}\) constant and the
mixed components vanish, so \(\mathrm d\varpi\) is constant.

### The ghost rider

The ghost operator is \(D_\mu D^\mu=-\mathcal O_s\) (appH L5113-5114), i.e. the scalar operator; the
scalar and ghost fields carry no index of the block and the three pairings agree on them (appH L2961);
the metric residual carries no fluctuation index and is pairing-independent (item-220 C2; TIE-3). Hence
the ghost invariance conditions are the two metric conditions already in the system and add no independent
condition. The control in `pstar_nullspace.py` confirms the metric residual is identical for \(L=P\) and
\(L=L_\ast\).

### Comparison with the original target

The edge asked whether the constant relative rescaling is the unique \(P_\ast\)-invariant
\(\delta\rho=0\) direction (the \(P_\ast\)-uniqueness analogue of appH L2706). **Answer: yes, in the
polynomial class, modulo the closed-gauge modes** — the null space contains no direction beyond the
rescaling and the closed-gauge (trivial \(\delta\Theta=0\)) modes, and every solution has \(\mathrm d\varpi\)
constant. This fills exactly the item-220 limitation clause (appH L2730: "do not determine the full
solution space of the \(P_\ast\) system, in particular not whether \(\mathrm d\varpi\) is forced
constant"). The rider's question (do the ghost operators add independent conditions?) is answered **no**.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | The \(P_\ast\)-system is linear in the jet variables | established (item-220 review-r1 Finding 1; re-derived here) |
| 2 | Null space \(=\) rescalings \(\oplus\) closed-gauge modes, \(\dim=1+\)gauge-dim, at five \(\theta\) pairs, \(d=2,3\) (and \(d=4\) at \((1,3)\)) | established (exact rational arithmetic, N1/N3) |
| 3 | Every solution has \(\mathrm d\varpi\) constant and \(A\) constant at the computed degrees (polynomials of total degree \(\le d\): \(d=2,3\) at the five sampled \(\theta\) pairs, \(d=4\) at \((1,3)\)) | established (N1, N3) |
| 4 | The \(P_\ast\)-uniqueness analogue of appH L2706 holds within the polynomial class at the computed degrees (not for all polynomial degrees and not for smooth profiles; that extension is row 8) | established (follows from 2,3) |
| 5 | The \(P\)-system control reproduces the recorded \(P\)-uniqueness | established (N0) |
| 6 | The computed residual system is the target system (TIE-1/2/3) | established (metric_pde_tie.py) |
| 7 | Structural mechanism: algebraic steps (a),(b) and the coupling-forces-reduced-conditions extraction (c) | established (N2, at five \(\theta\) pairs); the \(\delta\rho\)-differentiation step of the chain, which no r1 check covered, by `licensing_r2.py` L3 |
| 8 | Structural mechanism extended to the full smooth class | conditional (the smooth-class PDE version of (c) is the natural reading of the polynomial generator extraction, not a separate theorem) |
| 9 | Ghost conditions add no independent condition | established (structural record argument: appH L5113-5114, L2961, item-220 C2; TIE-3 in `metric_pde_tie.py`, plus the r2 `tie_chart` / `teeth_mixed` / `ctrl_false` controls in `pstar_nullspace.py` that replace the r1 vacuous control) |
| 10 | The computation is input-free mathematics | established |
| 11 | The RDM reading of the result | conditional (input (I): the OS reconstruction selecting \(P_\ast\)) |
| 12 | Problem B closed / Missing step (\(\delta S_D=0\)) addressed | **not established** (out of scope) |

## Proposed changes

One insert-only conditional paragraph in `chapters/appH-microscopic-proofs.tex`. No existing passage is
removed or replaced; the item-220 paragraph (L2725-2730) and its limitation clause are kept verbatim (the
clause is scoped to item-220 and is now forward-addressed by the new paragraph, so it is not stale).

**Payload edit table**

| field | value |
|-------|-------|
| file | `chapters/appH-microscopic-proofs.tex` |
| operation | `splice_before` (insert-only), `require_blank_before=True` |
| anchor (quoted boundary) | `\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge sector of the connection sector (conditional; not closure).}` — occurs once; POST-220 at L2732 (the former L2725 anchor shifted +7 when item 220 integrated) |
| placement | immediately before the anchor, i.e. immediately after the item-220 paragraph |
| payload source | `payload_src_r1.tex` on disk 2760 B (LF), sha1 `217743e4366474e17628c1233453edebc670b556`; `payload_kit.to_crlf_payload` yields the spliced INS 2772 B, sha1 `64159d9fb9c97544a2d176a67d969abbddb46cc7`, CRLF=10 |
| PRE | sha1 `3f7c099ffbae130675450651a73239d2b54e95ff`, 1337535 B |
| POST | sha1 `87f99f94a9e999e3207dff3d25b769873598bcf2`, 1340307 B (delta +2772) |
| anchor line | PRE L2732 → POST L2742; payload occupies POST L2732-2741 |
| scoped status sentence | `Problem~B remains open and PROGRAMME CONDITIONAL.` (one per block; count 17 → 18) |
| kept | item-220 paragraph L2725-2730 and the Order-\(\LUV^2\) paragraph and everything after, unchanged |

The payload text (fenced; CRLF in the file, actual backslashes):

```latex
\paragraph{The solution space of the linear \(P_\ast\) system on the rotation-invariant class (conditional; not closure).}
Keep the setting of the preceding paragraph: the Poisson limit, the Gaussian order, \(n_D=0\), \(\alpha=1\), first order in \(\varepsilon\) about the constant block \(\bar\Theta\), and the rotation-invariant \(\varpi\). The \(P_\ast\) system is the conjunction of \(\delta\rho=0\), the two metric conditions and the \(P_\ast\) coupling conditions, and it is linear in the jets of \(A\), \(C\), \(B_\beta\), because \(\delta\Theta=-\bar\Theta\,(\mathrm d\varpi)\,\bar\Theta\) is linear in the second jets of \(\varpi\).
A null-space analysis of this residual system on profiles \(A\), \(C\), \(B_3\), \(B_4\) that are polynomials in \((r^2,x^3,x^4)\) of total degree at most \(d\), at five rational pairs \((\theta_1,\theta_2)\) and \(d=2,3\), gives by exact rational arithmetic that the null space is the direct sum of the one-dimensional space of constant relative rescalings of the two blocks and the space of closed-gauge modes with \(\mathrm d\varpi=0\); the rescaling part is degree-independent and the closed-gauge part grows with \(d\).
In particular every solution has \(\mathrm d\varpi\) constant and \(A\) constant, so the \(P_\ast\)-uniqueness analogue of the rotation-covariant-directions paragraph holds in this class: modulo the closed-gauge modes, the only first-order direction with \(\delta\rho=0\) for which the scalar, connection and ghost operators are all \(P_\ast\)-invariant is the constant relative rescaling of the two blocks.
The same conclusion is structural: the \(P_\ast\) coupling forces \(\partial_\beta A=0\) and \(2\partial_sB_\beta=\partial_\beta C\), the cross-derivative symmetry of \(C\) then gives \(\partial_s(\delta\omega_{34})=0\), and differentiating \(\delta\rho=0\) then forces \(\partial_s^2(r^2A)=0\), so \(r^2A\) is affine and \(A\) is constant by regularity at \(r=0\).
The ghost conditions add no independent condition: the ghost operator is \(D_\mu D^\mu=-\mathcal O_s\), the scalar and ghost fields carry no index of the block and the three pairings agree on them, and the metric conditions are pairing-independent, so the ghost conditions coincide with the two metric conditions already in the system.
These computations are input-free mathematics; their reading as a statement about the reduced density matrix takes as hypothesis the selection of \(P_\ast\) by the Osterwalder-Schrader reconstruction, as in the preceding paragraph.
They do not treat second order, Dirac fields, edge modes or the measure of the matrix integral, do not establish fixed-volume stationarity of the tensor block and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

Labels used: only `\ref{ass:EE}` (defined in `chapters/ch06`, verified present; no new `\label`; no
duplicate introduced). No new definition, assumption, scope statement or citation is added, so the package
stays protocol-3(c)-exempt (it changes no definition/assumption/scope/status passage).

**Stale passages elsewhere:** none requiring replacement. The item-220 limitation clause (appH L2730) is
scoped to item-220 and remains true; the new paragraph immediately supplies what it deferred to. No other
passage asserts the \(P_\ast\)-solution space is unknown.

## Verification scripts

All under `proposals/221-b-pstar-linear-solution-space/`. Exact sympy arithmetic; no command-line
arguments except the certificate.

| script | what it checks |
|--------|----------------|
| `pstar_nullspace.py` | the null-space computation: N4 (Method A/B lift), N0 (\(P\)-control), N1 (\(P_\ast\) headline, Method A five pairs + Method B two pairs + Method-B containment), N3 (degree growth), N2 (structural mechanism a/b/c), Teeth, Ghost-rider control. 36 checks. |
| `metric_pde_tie.py` | TIE-1/2/3: the computed residual system is the target system (metric = two PDEs, coupling = C4 law, metric pairing-independent). 3 checks. |
| `splice221_r1.py` | the insert-only splice with payload_kit guards + positive controls and POST accounting. |
| `cert221_r1.py` | out-of-repo pdflatex compile certificate of the spliced book + PDF probes. |

### Reproduction pack

Run from the repository root (`C:\Users\redgi\Projects\namcg-lab@gpu`):

1. `python proposals/221-b-pstar-linear-solution-space/pstar_nullspace.py`
   → expected: 36 `PASS`, 0 `FAIL`, last line `ALL PASS`, exit 0.
   Invariants: `N1 ... nullity=20 = 1 + gauge-dim(19)` and `nullity=35 = 1 + gauge-dim(34)`;
   `N3 ... deg=2: nullity=20, gauge-dim=19`, `deg=3: 35/34`, `deg=4: 56/55`, each
   `nullity-1-gauge-dim=0`; `N2(a)/(b)/(c) PASS`; every Teeth `PASS`; Ghost-rider `PASS`.
2. `python proposals/221-b-pstar-linear-solution-space/metric_pde_tie.py`
   → expected: `TIE-1`, `TIE-2`, `TIE-3` `PASS`, `ALL PASS`, exit 0.
3. `python proposals/221-b-pstar-linear-solution-space/splice221_r1.py`
   → expected: `PRE sha1 3f7c099f... 1337535 B`, `POST sha1 87f99f94... 1340307 B (delta +2772)`,
   `status count 17->18`, `anchor count POST 1`, all `CTRL-FIRED`, `SPLICE221 OK`.
4. `python proposals/221-b-pstar-linear-solution-space/cert221_r1.py <scratch-dir-outside-repo>`
   → expected: `CERT221 PASS`; 0 undefined references, 0 multiply-defined, 0 Overfull \hbox above 2pt;
   new-wording probes present, present-controls present, absent-probes (process language) count 0.

**Observed this session** (`cert221_output.txt`, scratch `C:/Users/redgi/cert221-scratch`, since removed):
`CERT221 PASS`, `CERT_EXIT=0`; sequence `pdflatex; bibtex; pdflatex; pdflatex` rc=[0,0,0,0]; undefined
citations 0, undefined references 0, multiply defined 0; **Overfull \hbox total 0, > 2.0pt 0, max
0.000pt** (right-margin discipline satisfied — the insert adds no overfull box); Output 573 pages; all six
new-wording probes present (the probe `the scalar, connection and ghost operators are all` counts 2, the
second occurrence being the recorded appH L2706 wording the new paragraph deliberately mirrors); both
present-controls (`do not determine the full solution space`, `sign-reversed on mixed components`) count 1;
both absent-probes (process language) count 0; throwaway-repo `git diff --check` rc=0 with the injected
trailing-space control FIRED (rc=2).

Saved outputs: `pstar_nullspace_output.txt` (36 PASS / 0 FAIL / ALL PASS),
`metric_pde_tie_output.txt` (3 PASS / ALL PASS), `splice-r1.txt`, `cert221_output.txt`.

## Decisions Taken

1. **Payload placement.** Inserted immediately before the unique Order-\(\LUV^2\) anchor (POST-220 L2732),
   i.e. immediately after the item-220 paragraph, following the frontier `closable_now` anchor-pin note
   ("the former L2725 anchor is now L2732") and the item-220 precedent (that paragraph is also not beside
   the `\section{Problem B}` ledger entry but in the rotation-covariant region whose limitation clause it
   shares). Rejected: placing it beside the ledger `\section{Problem B}` (the result refines the L2730
   clause in the rotation-covariant region, and the ledger entry is a status block, not a derivation home).
2. **System description.** The payload describes the system as "\(\delta\rho=0\), the two metric
   conditions and the \(P_\ast\) coupling conditions" (the manuscript/frontier wording) rather than the raw
   residual count (1 \(\delta\rho\) + 16 metric + 64 coupling); TIE-1/2/3 establish that this residual
   system has exactly the solution content of that description. Rejected: quoting the raw component count
   in the manuscript text (implementation detail, invites a counting dispute).
3. **Structural argument kept but bounded.** Kept as a clearly-scoped "same conclusion is structural"
   sentence with the algebraic chain; rejected an unbounded "beyond the polynomial class" claim, since the
   smooth-class version of the coupling step is the natural reading of the polynomial generator extraction
   (Claim 8, conditional).
4. **Index mapping.** The chart indices are \(X=[x_1,x_2,x_3,x_4]\) (0-based), so \(X[2]=x_3\), \(X[3]=x_4\)
   and `dal[i,j]=∂_i ϖ_j − ∂_j ϖ_i`; an earlier hand-derivation mis-mapped `dal[1,3]` and was corrected by
   direct residual computation before the script was finalised. Rejected: the mis-mapped reading.
5. **Ghost rider as record argument + control.** Answered "no independent conditions" from the recorded
   framework (appH L5113-5114, L2961, item-220 C2) plus the L-independence control, rather than re-deriving
   the ghost sector; rejected re-derivation (would re-enter recorded, independently verified material).
6. **TIE companion script.** Added `metric_pde_tie.py` rather than editing the passing `pstar_nullspace.py`,
   so the 36-check script stays byte-stable and the system tie-in is separately reproducible.
7. **No scratch/ use.** All artefacts live under the proposal folder; the compile certificate builds in an
   out-of-repo scratch directory (`C:/Users/redgi/cert221-scratch`), per the standing rule against building
   inside the repository.

## Milestone assessment

Routine. No MILESTONE.md trigger applies: the package is a scoped derivation that closes nothing (the
frontier edge records `closes nothing`), it records a named open step of Problem B without establishing the
Problem B Missing step, and it changes no status/priority/completion label. It advances a critical-path
sub-step (the \(P_\ast\)-uniqueness analogue) from "uncomputed" to "computed in the polynomial class",
which is progress under the mission rules but not a milestone.

## Status-label recommendation

None. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (appH L2203-2205); this package
changes no label. Critical-path list re-derived from ch17 L660-676 and the problem-ledger appendix:
A, B, C, D1, E, F, G-derived, N (H, I, J optional in their stated scopes); unaffected by this package.
Problem B stays PROGRAMME-CONDITIONAL on `ass:dictionary` until Problem A (ch17 L671-676).

## Author decision needed

None. No RESEARCHER-DECISION or AUTHOR-DECISION flag arises: the placement, system description and ghost
rider route were routine choices resolved in favour of the derivation (Decisions Taken); no core
definition, assumption, scope statement or label is touched.

## Remaining open step

To close the **original** Problem B target, the following remain (this package closes none of them):
1. The Problem B Missing step: derive \(\delta S_D=0\) from the microscopic dynamics for the allowed
   fixed-volume variations, and establish the area contribution and its relation to the **emergent** metric
   without presupposing that metric or the Chapter 5 fluctuation split (appH L2225-2234).
2. Lift the PROGRAMME-CONDITIONAL status by discharging the `ass:dictionary` premise via Problem A (its
   Missing step, appH L2190, is unroutable in the current edges).
3. Extend the solution-space result from the polynomial class to the smooth class (Claim 8): a PDE-level
   proof that the \(P_\ast\) coupling forces \(\partial_\beta A=0\) and the \(C\)-conditions for general
   smooth profiles, not only by polynomial generator extraction.
4. The second-order, Dirac, edge-mode and matrix-measure scopes remain untreated (as stated in the payload).

## Special instructions for the gatekeeper

- **Re-run the reproduction pack** (commands and invariants above) before re-deriving; the headline is a
  computation, so the null-space numbers must reproduce exactly.
- **Re-check TIE-1/2/3** (`metric_pde_tie.py`): the headline is only about the target system if the computed
  residual system has the solution content of "\(\delta\rho=0\) + two metric PDEs + C4 coupling". TIE-1 is
  the load-bearing tie (metric residual = two PDEs up to \(\theta\)-factors); confirm it, and confirm the
  `contains` \(\theta\)-symbol set matches the nonzero symbols (an earlier version compared against
  assumption-less `Symbol('t1')` and failed spuriously — fixed).
- **Do not assert** that Problem B is closed, that the Missing step (\(\delta S_D=0\)) is addressed, that
  the result holds beyond the polynomial class without qualification, or that the RDM reading is
  unconditional. Input (I) (OS reconstruction selecting \(P_\ast\)) must be stated as a hypothesis
  wherever the result is read as RDM-relevant; the computation itself is input-free.
- **Linearity:** confirm no "quadratic/nonlinear" wording survives anywhere in the package (the item-220
  review-r1 Finding 1 correction is mandatory).
- **Line numbers:** the payload cites no line numbers; the script docstrings cite appH L2690-2699,
  L2702-2706, L2725-2730, L2961, L5113-5114 against the PRE (pre-221) file. After integration the
  rotation-covariant region is unchanged but anything after L2731 shifts +10.
- **Compile certificate:** confirm `CERT221 PASS` with 0 Overfull \hbox above 2pt and the probes; the
  right-margin discipline requires the scan result, which is in `cert221_output.txt`.
- **Scope limit:** the package is insert-only and protocol-3(c)-exempt (no definition/assumption/scope/
  status/citation change). If the gatekeeper judges the structural sentence (Claim 8) to overstate the
  smooth-class reach, the bounded alternative is to delete that single sentence; the null-space headline
  (Claims 2-6) is independent of it.