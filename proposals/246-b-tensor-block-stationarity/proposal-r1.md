# Proposal 246-b-tensor-block-stationarity, round K=1

## Result

**The tensor-block stationarity condition \(\delta S_D=0\) is NOT derived.**
The target remains open. What this package establishes instead is a
**localisation and a sharp algebraic criterion** for the missing step, plus a
**counted deformation space** for the datum the manuscript itself names as
missing. Four results, all machine-checked:

1. **(New) The all-block tip-operator criterion.** In the Gaussian
   conical-contact class of `chapters/appH-microscopic-proofs.tex` L2949--2953,
   the replica response
   \(\partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P)-\tfrac12\operatorname{Tr}(G_1B)\)
   vanishes for *every* traceless symmetric block deformation \(B\) **iff**
   the traceless part of \(Y:=2G_1PG_1-G_1\) vanishes, i.e. \(Y=\lambda\,\mathbb I\).
   Since \(G_1=A_1^{-1}\) is invertible this is *exactly* the one-parameter
   family \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\), \(\lambda\in\mathbb R\), and it
   imposes \(N(N+1)/2-1\) independent conditions on the pair \((G_1,P)\).
   The manuscript records only the per-\(B\) hyperplane
   \(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\); the all-\(B\) criterion and
   its complete solution set are new (verified: no expression of the form
   \(G_1PG_1\) occurs anywhere in `chapters/`).

2. **(New) The solution family is incompatible in shape with the recorded \(P\).**
   The criterion forces \(P\) to be a *polynomial in the background block
   operator* \(A_1\). The manuscript records \(P\) as "supported at the branch
   locus (the same \(n\)-dependence as the flat-cone coefficient of the
   paragraph on the replica cone coefficient)" (appH L2949) and does **not**
   give its explicit form in this class. So either the indicated branch-locus
   \(P\) fails the all-block criterion, or the criterion must be re-derived in
   the operator (not matrix-trace) sense. This is recorded as an open fork, not
   as a proof of failure.

3. **(New) A counted, nonempty deformation space.** In the rotation-invariant
   class about a constant background, the traceless deformations
   \(\delta G_{ij}=a(t)\delta_{ij}+b(t)x_ix_j\), \(\delta G_{\hat a\hat b}=c(t)\delta_{\hat a\hat b}\),
   \(\delta G_{i\hat a}=0\), \(c=-a-\tfrac t2 b\) (with \(t=r^2\)) have identically
   vanishing trace in the two profiles \(a,b\). Imposing transversality reduces
   the family to the single ODE \(2(a+tb)'+b=0\), whose general solution is
   \(a=-tB(t)-\int^t\tfrac12 B\) for arbitrary \(B\): **one free function**. This
   is a partial specification of the datum named at appH L2672--2679 ("a
   specified source or background deformation representing that block in the
   replica action").

4. **(Bounded no-go) Fixed volume cannot be the source of tensor-block
   stationarity**, with its exact hypothesis class recorded in
   "Research and reasoning" below. This route is closed *within* that class
   only; it does not close the target.

Result 1 is the derivation-grade payload: it converts the vague missing datum
into a sharp algebraic target with a known solution set. It is **not** a
derivation of \(\delta S_D=0\), because \(P\) is an input of the replica
prescription, not something derived from the matrix dynamics; selecting \(P\)
to make stationarity hold would be a fit.

## Target and status

- **Frontier edge:** `B.missing-step-tensor-block-stationarity`
  (`reports/graph/frontier.yaml`, `state: untried`, `prior_attempts: []`,
  rank 10, chain 3). The dispatch identifies it as the derivation-first
  UPSTREAM GATING missing step for Problem B's DERIVED status.
- **Manuscript status (re-verified live).** `chapters/appH-microscopic-proofs.tex`
  L2202--2205: Problem B is `OPEN`, `CRITICAL PATH`, `PROGRAMME CONDITIONAL`.
  L2225--2234 states the missing step verbatim: "Derive from the microscopic
  dynamics the entanglement-stationarity condition \(\delta S_D=0\) for the
  allowed fixed-volume variations, and establish the area contribution and its
  relation to the *emergent* metric without presupposing that metric or the
  fluctuation split of Chapter 5. ... Problem B therefore remains open, although
  the fixed-algebra first-law identity is established."
- **Original target:** derive \(\delta S_D=0\) at fixed volume from the
  microscopic (matrix) dynamics, *and* establish the area contribution and its
  relation to the emergent metric. Both halves are required; this package
  addresses only the stationarity half.
- **Dependencies.** Problem A gates only the DERIVED *classification* of B
  (`chapters/ch17-agenda.tex` L671--676; author-parked). Problem F gates only the
  area-term \(G_{\mathrm{eff}}\) identification (appH L2631--2634). Neither gates
  the stationarity half, which is therefore attackable now.
- **Classification:** `PROGRAMME-CONDITIONAL`, `OPEN`, `CRITICAL PATH`. Unchanged.

**Discrepancy flagged (not resolved silently).** The dispatch calls this edge
"rank 1"; `frontier.yaml` records `rank: 10`. I took the edge identity, not the
rank, as authoritative, and re-derived the target from appH L2202--2205 and
L2225--2234 rather than from the frontier record.

## Source reading

**Digest + targeted reads.** Digest head `42afc5f3908b5b6b9bc351e010399a9d1b0fa4c4`,
`dirty-chapters: yes`, so `make_digest --check` printing `DIGEST CURRENT` is weak
evidence of freshness; I re-pinned every anchor against the live tree instead.

**Re-pin record (all verified against the live tree at the time of writing).**

| file | sha1 | bytes | CRLF | bare LF | lines |
|---|---|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `160d9fbb9f18f592a39de3f4d9dd7f572bae869e` | 1391233 | 7162 | 0 | 7162 |
| `chapters/ch17-agenda.tex` | `76e2d8bfbb938631eae3295fa3caef30097e6e34` | 39763 | 793 | 0 | 793 |
| `chapters/ch06-entanglement-equilibrium.tex` | `b16db838b69c2a9f1a163b7308db940ad5c42a3d` | 20384 | 461 | 0 | 461 |
| `chapters/ch07-massless-tensor.tex` | `70e4b582fa14882cfe4321b7791684ac94a2b48d` | 20136 | 475 | 0 | 475 |
| `chapters/ch05-lorentz-decomposition.tex` | `eec2510729985aae7fc48614a434c466c6b485a9` | 16243 | 418 | 0 | 418 |
| `reports/graph/frontier.yaml` | `e33a887653e4402e8b74326264bb0a2f6f15bf9c` | 4004208 | 0 | 8778 | 8778 |

**Read in full (relevant ranges).** appH L2190--2198, L2196--2315 (Problem B
ledger entry), L2371--2410, L2595--2619 (item-245 payload closer), L2618--2687
(replica insertion identity, incl. L2672--2679), L2700--2725, L2929--2978
(Schwinger--Dyson / null directions / measure Jacobians, incl. L2949--2953),
L3055--3095 (rotation-covariant \(\delta\rho=0\) directions, incl. L3083--3085
and the L3094 collapse). ch17 L120--140, L650--739. ch06 L28--50, L95--118,
L210--250, L255--292, L380--400, L415--425. ch07 L150--200, L195--245,
L238--258. ch05 L25--60, L250--340. appB-modular L120--214.
`reports/ledger.md` `## 245`. `reports/graph/frontier.yaml` L4495--4570.
`proposals/245-b-pair-sum-analytic-proof/review-r3.md` L35--60.

**Not read.** `reports/sme-scout-20261220-2316.md` routes R1/R2/R4. The frontier
edge's own RULE 6 note records that the scout "routes the pair-sum line, NOT
this edge", so no scout support exists for this target; I did not treat the
scout as evidence here. **No full scan is claimed.**

**Item 245 is a fresh independent attack, confirmed.** Its payload closer
(appH L2595--2619) records that the pair-sum result "supplies no clause of the
stationarity, the area response or the map of the Problem B missing step".

## Research and reasoning

### (a) The exact equivalent criteria for \(\delta S_D=0\)

From appH L2660--2682 (replica insertion identity) and L2963--2968 (measure
Jacobians): with \(W_n(\varepsilon)=\ln Z_n-n\ln Z_1\), \(c_n=\partial_\varepsilon\ln Z_n\),

\[
  \partial_\varepsilon S_D=c_1-\partial_nc_n\big|_{n=1}
  =-\partial_n\bigl(c_n-nc_1\bigr)\big|_{n=1}.
\]

So \(\delta S_D=0\) is equivalent to each of: \(c_1=\partial_nc_n|_{n=1}\);
\(c_n=nc_1\) to first order in \(\varepsilon\); \(\partial_n\langle\mathcal I_n\rangle_n|_{n=1}=\langle\mathcal I_1\rangle_1\).
These are **established identities** reproduced by checks T1--T2. They are
*not* new: appH L2968 states the third form explicitly.

### (b) The fixed-algebra first law carries no stationarity information (T5)

With \(H_D^{(0)}=-\ln\rho_D^{(0)}\) and a path \(\rho_\epsilon\), set
\(\Sigma(\epsilon)=-S(\rho_\epsilon)+\langle H_D^{(0)}\rangle_\epsilon\). Then
\(\Sigma(\epsilon)=S(\rho_\epsilon\|\rho_D^{(0)})\) is the relative entropy, so
\(\Sigma(0)=0\) and \(\Sigma'(0)=0\) **identically**, while \(\Sigma''(0)\neq0\) in
general and \(\Sigma\ge0\). Verified numerically in T5 (4x4, exact rational
eigen-decomposition avoided; \(\Sigma'(0)\) matched by a centred difference to
the printed precision).

**Consequence (established):** the fixed-algebra first law
\(\delta S_D=\operatorname{Tr}(\delta\rho_D H_D^{(0)})\) of appH L2207--2223 is the
automatic stationarity of a nonnegative functional. It therefore carries **no**
stationarity information, and \(\delta S_D=0\) is exactly the *additional*
condition \(\delta\langle H_D^{(0)}\rangle=0\). This localises the missing step
sharply: it is not a statement about \(\rho\) alone, and no amount of work on
the first law can supply it.

**Scope limit.** T5 is an identity for a smooth path of density matrices with
\(S\) the von Neumann entropy; it does not assert that the matrix model's
\(S_D\) equals a von Neumann entropy of a reduced state, nor that
\(H_D^{(0)}\) is the modular Hamiltonian of the emergent algebra. appB-modular
records that the diamond modular Hamiltonian working formula is only an
operator-product approximation and that the book claims no
Bisognano--Wichmann theorem for the full matrix potential.

### (c) Linear rigidity: the allowed class must be a proper subspace (T4)

\(\operatorname{Tr}(\delta\rho\,H_D^{(0)})=0\) for every traceless symmetric
\(\delta\rho\) **iff** \(H_D^{(0)}\) is a multiple of the identity (trace-pairing
non-degeneracy on symmetric matrices). Verified in T4 with an injected
positive control.

**Consequence (established):** \(\delta S_D=0\) cannot hold on the whole space
of state variations. The missing step is therefore exactly the identification
of a proper constrained subspace on which the dual of \(H_D^{(0)}\) vanishes,
together with the vanishing itself. This sharpens, but does not restate,
ch06 L285--287 ("If a variation supported only on \(T_{\mu\nu}\) violates
eq:first-law-zero unless \(m_T=0\), that is a constraint on the tensor block
alone"), which is a conditional statement about one variation class; T4 is an
iff about the whole traceless sector.

### (d) The all-block tip-operator criterion (T3) — the new result

In the class of appH L2949--2953: \(A_n=A_1+(\tfrac1n-n)P+\varepsilon B\),
\(G_n=A_n^{-1}\), \(c_n=-\tfrac12\operatorname{Tr}(G_nB)\). Exact symbolic
differentiation in \(n\) (not a finite difference) gives
\(\partial_nc_n|_{n=1}=-\operatorname{Tr}(G_1PG_1B)\) and hence
\(\partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P)-\tfrac12\operatorname{Tr}(G_1B)\),
reproducing appH L2951 exactly (T1, checked for \(N=3,4\) symbolically and
\(N=4,6,8\) numerically with a 4th-order stencil).

Write the response as a trace pairing:

\[
  \partial_\varepsilon S_D
  =\operatorname{Tr}\!\Bigl(B\,\bigl(2G_1PG_1-G_1\bigr)\Bigr)\cdot\tfrac12\cdot 2
  \quad\text{i.e.}\quad
  2\,\partial_\varepsilon S_D=\operatorname{Tr}\bigl(B\,Y\bigr),\qquad
  Y:=2G_1PG_1-G_1 .
\]

The trace pairing \(\langle X,Y\rangle=\operatorname{Tr}(XY)\) is non-degenerate on
symmetric matrices, and its orthogonal complement inside the symmetric matrices
is the scalars. Hence:

> \(\partial_\varepsilon S_D=0\) for **every** traceless symmetric \(B\)
> \(\iff\) \(Y\) is orthogonal to the traceless sector
> \(\iff\) \(Y=\lambda\,\mathbb I\) for some \(\lambda\in\mathbb R\).

This imposes \(\dim(\mathrm{Sym}_N)-\dim(\mathrm{scalars})=N(N+1)/2-1\)
independent conditions on \((G_1,P)\). Solving: \(2G_1PG_1=G_1+\lambda\mathbb I\),
multiply left and right by \(G_1^{-1}=A_1\),

\[
  2P=A_1G_1A_1+\lambda A_1^2=A_1+\lambda A_1^2,
  \qquad\text{so}\qquad
  P=\tfrac12A_1(\mathbb I+\lambda A_1).
\]

Because \(G_1\) is invertible (as \(A_1\) is positive definite), \(P\mapsto
2G_1PG_1-G_1\) is a bijection, so this one-parameter family is the **complete**
solution set. Verified constructively in T3: \(P_2=\tfrac12A_1(\mathbb I+\lambda
A_1)\) gives \(2G_1P_2G_1-G_1=\lambda\,\mathbb I\) exactly, hence the response
vanishes identically on the traceless block.

**Why the manuscript's per-\(B\) statement is not this.** appH L2953 records
that the response "vanishes only on the codimension-one hyperplane
\(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\)" — a condition on \(B\)
for a *given* \(P\). The all-\(B\) statement is a condition on \(P\) for a *given*
class of \(B\), and it is a different (much stronger) requirement. Verified
novel: the strings `2G_{1}PG_{1}`, `G_{1}PG_{1}`, `2GPG` occur zero times in
`chapters/`.

**Honest reading (conditional, not a derivation).** The criterion tells us
*which tip operator would make the conical-contact response stationary on the
whole fixed-volume tensor block*. It does not derive that \(P\) has this form.
\(P\) is a datum of the replica prescription. Choosing \(\lambda\) to make
stationarity hold would be a fit, not a derivation, and is not claimed.

### (e) Shape mismatch with the recorded \(P\) — an open fork, not a no-go

appH L2949 records \(P\) as "supported at the branch locus (the same
\(n\)-dependence as the flat-cone coefficient of the paragraph on the replica
cone coefficient)". A targeted scan found **no explicit form of \(P\) in this
class** anywhere in `chapters/`. The criterion's solution set
\(\{\tfrac12A_1(\mathbb I+\lambda A_1)\}\) consists of *polynomials in the
background block operator*, which are bulk operators, whereas a branch-locus
contact is delta-supported at the tip.

I do **not** claim this proves the indicated \(P\) fails the criterion. Two
reasons it may not: (i) the matrix traces in appH L2951 may be a reduction of
an operator trace in which a tip-supported \(P\) contributes through the
restriction of \(G_1\) to the branch locus, in which case the algebra above is
the wrong algebra; (ii) \(A_1\) itself may degenerate at the branch locus, in
which case \(\tfrac12A_1(\mathbb I+\lambda A_1)\) need not be bulk. Both are
recorded as open relaxations below. **The criterion is stated exactly in the
matrix-trace class in which appH L2951 is stated, and nowhere else.**

### (f) The counted deformation space (T6, T7)

appH L2672--2679 names the missing datum for the replica route: "Applying the
identity to non-conformal tensor-block variations still requires a specified
source or background deformation representing that block in the replica
action, together with the map from the auxiliary scaffold \(g^{(0)}\) to the
emergent metric and the corresponding area variation."

A targeted scan of appH L2900--3130 found that **no such traceless
tensor-block replica deformation is computed anywhere in the current text**: the
only computed \(\delta\rho=0\) class is the rotation-covariant \(\delta\varpi\)
class of appH L3074--3094, which collapses at L3094 to "the constant relative
rescaling of the two blocks" under \(P\)-invariance of all operators.

T6 constructs, in the rotation-invariant class about a constant background with
\(t=r^2=(x^1)^2+(x^2)^2\), \(i,j\in\{1,2\}\), \(\hat a,\hat b\in\{3,4\}\):

\[
  \delta G_{ij}=a(t)\,\delta_{ij}+b(t)\,x_ix_j,\qquad
  \delta G_{\hat a\hat b}=c(t)\,\delta_{\hat a\hat b},\qquad
  \delta G_{i\hat a}=0,\qquad c=-a-\tfrac t2\,b,
\]

with trace identically zero in the two free profiles \(a,b\) (verified
symbolically, with a positive control showing an unconstrained 34-block is not
traceless). appH L3084 records first-order \(\delta\rho=0\) as "\(\delta G\) is
traceless", so this is the fixed-volume channel.

T7 adds the gauge condition. Transversality \(\partial^\mu\delta G_{\mu\nu}=0\)
(a gauge fixing permitted by `def:allowed` condition 3) is computed
symbolically for general \(a,b\):

- the \(\nu=3,4\) divergences vanish identically;
- the \(\nu=1,2\) divergences are \(x^i\) times a common profile factor;
- that factor is exactly \(2a'+2tb'+3b\);
- equivalently the condition is the first integral \(2(a+tb)'+b=0\);
- the integrated family \(a=-tB(t)-\int^t\tfrac12B\) solves it for arbitrary
  \(B\) (verified symbolically).

So the fixed-volume, transverse, rotation-invariant tensor-block deformation
space is **one free function**, not two. Positive control: a constant 34-block
profile is not transverse (the check fires).

**Scope limits on (f), stated explicitly.** The construction is for the
four-dimensional Euclidean metric, first order, the rotation-invariant
block class with vanishing mixed \(12\)--\(34\) components and profiles in
\(t=r^2\) alone, about a constant background. It is a *sub*class of the appH
L3074 rotation-covariant class; I do not claim it exhausts that class, and I do
not claim the appH \(\delta\varpi\) parametrisation and my \(\delta G\)
parametrisation are the same object. It specifies *a* candidate deformation,
which is what appH L2672--2679 asks for; it does not show that candidate is the
one the replica action uses.

### (g) Bounded no-go: fixed volume cannot source tensor-block stationarity

**Claim.** Within the stated class, the implication "fixed volume
\(\Rightarrow\) \(\delta S_D=0\)" is unavailable.

**Exact hypothesis class of the no-go.**
(i) The variation is first order about a constant background \(\bar\Theta\);
(ii) the deformation lies in the tensor block, i.e. is traceless after the
Chapter 5 algebraic split;
(iii) the fixed-volume constraint is the one of `ass:EE` / `eq:vol-exp`, i.e.
\(\delta V(D)=0\).

**Why it holds (established, from the manuscript's own text).**
- ch07 L245--246, inside the proof of `lem:arbitrary`: "Fixed volume constrains
  the trace sector, which has already been projected out." Gauge fixing removes
  \(\psi\)-mixing and \(\omega\)-mixing but "does not constrain the nine
  components of \(T_{\mu\nu}\) beyond smoothness and compact support".
- ch06 L109--117: "Fixed volume" in `ass:EE` means \(\delta V(D)=0\); its
  geometric meaning is that "a conformal breathing of the diamond is not counted
  as an independent entanglement variation". The constraint lives in the
  conformal/trace channel.
- appH L3083--3085 and L3094: the only computed \(\delta\rho=0\) class with all
  operators \(P\)-invariant collapses to constant relative rescalings of the
  two blocks.

**What the no-go does NOT say.** It does not say \(\delta S_D=0\) fails; it says
the *fixed-volume hypothesis* cannot be its source. It does not exclude
stationarity arising from the dynamics of the block (the route in (d)/(e)),
from a different constraint, from edge modes, from fermions, from a non-constant
background, or beyond Gaussian order. It is bounded by (i)--(iii) above.

### (h) Routes already tried and rejected in the current text

Recorded so this package does not repeat them:
- **Diffeomorphism / change-of-variables null directions** (appH L2955--2974):
  if \(w_{n,\varepsilon}\) is the pullback of \(w_{n,0}\) by a diffeomorphism
  then \(c_n=0\) and \(\partial_\varepsilon S_D=0\). These are the *gauge*
  directions only; the physical tensor block is transverse to them.
- **Dilation** \(X\mapsto e^\varepsilon X\): gives \(\delta S_D=0\) but is the
  virial identity, i.e. conformal. ch17 L134--137: "A conformal-only derivation
  is a sub-case and leaves B OPEN."
- **Schwinger--Dyson / loop equations**: appH L2953 states explicitly that in
  this class "\(\delta S_D=0\) ... [is] not a consequence of any Schwinger--Dyson
  identity".
- **The \(\Lambda_{\mathrm{UV}}^2\) part**: appH L3072 records that its vanishing
  "is an identity of the class, since these variations do not move \(\Sigma\) in
  \(G\); it is not a stationarity condition derived from the dynamics".
- **The \(G_T=G_A\) route**: appH L2717/L2719 require both \(m_T=0\) and
  \(G_T=G_A\); in the computed Poisson-limit class \(c_T=N_{\mathrm{tot}}/6-4\)
  vs \(c_A=N_{\mathrm{tot}}/6\), so \(G_T\neq G_A\).

### (i) Ranked open avenues (derivation-first, 2026-11-20 directive)

Ranked by whether exploration could yield **positive derivation-grade data**
for a named missing step. Avenues whose only plausible outcome is the same
no-go in a further named class are at the bottom and are **not** proposed as
the next package while anything positive-aimed is open.

| # | Avenue | Positive output it could yield | Rank |
|---|---|---|---|
| 1 | **Compute \(\langle\mathcal I_n\rangle_n\) for the T6/T7 deformation** (\(a=-tB-\int\tfrac12B\)) in the conical-contact class, and evaluate \(\partial_\varepsilon S_D\) | A concrete nonzero (or zero) value of \(\partial_\varepsilon S_D\) on an explicitly specified traceless deformation — the first actual computation on the named missing datum | **1** |
| 2 | **Derive the explicit branch-locus \(P\)** from the replica cone coefficient of appH, then test it against the T3 criterion \(2G_1PG_1-G_1=\lambda\mathbb I\) | Either a derivation of \(P\) (positive) or an exact obstruction in the operator sense (sharp) | **2** |
| 3 | **Re-derive the T3 criterion in the operator sense** for a tip-supported \(P\), replacing matrix traces by the operator trace with \(G_1\) restricted to the branch locus | Removes the shape mismatch of (e) by correcting the algebra, not the physics; could turn (e) into a positive | **3** |
| 4 | **Compute \(\delta\langle H_D^{(0)}\rangle\)** on the T6/T7 deformation, using (b) to see that this is *exactly* the missing condition | Direct data on the localised missing step \(\delta\langle H_D^{(0)}\rangle=0\) | **4** |
| 5 | **Non-constant backgrounds / higher order**: relax hypothesis (i) of the (g) no-go | Could produce stationarity where the constant-background Gaussian class cannot | 5 |
| 6 | **Edge modes / fermions / other sectors**: relax the sector hypothesis of (g) | Same | 6 |
| 7 | **Extend the (g) no-go to a wider class** (e.g. non-constant \(\bar\Theta\), Moyal corrections) | Only the same no-go, in a wider named class | **bottom — not proposed** |

Avenue 1 is the natural next package: it consumes the deformation space this
package specifies and produces the first number on the missing step. It is
gated on nothing in Problems A or F.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | \(c_1=\partial_nc_n|_{n=1}\iff\delta S_D=0\); \(\partial_\varepsilon S_D=c_1-\partial_nc_n|_{n=1}\) | **established identity** (appH L2660--2682, L2963--2968; reproduced by T1--T2) |
| 2 | \(\partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P)-\tfrac12\operatorname{Tr}(G_1B)\) in the conical-contact class | **established identity** (appH L2951; reproduced exactly by T1) |
| 3 | All-block stationarity \(\iff 2G_1PG_1-G_1=\lambda\mathbb I\); complete solution set \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\); \(N(N+1)/2-1\) conditions | **established** (new; T3, symbolic + numeric, with positive control) |
| 4 | The solution set consists of polynomials in \(A_1\), whereas \(P\) is recorded as branch-locus-supported | **established** (the first half, T3) + **unresolved** (whether the indicated \(P\) lies in the family; \(P\)'s explicit form is not in the text) |
| 5 | \(\Sigma(0)=\Sigma'(0)=0\) identically; the first law is automatic stationarity of the relative entropy | **established identity** (T5, numeric) |
| 6 | \(\operatorname{Tr}(\delta\rho H_D^{(0)})=0\) for all traceless \(\delta\rho\) \(\iff H_D^{(0)}\) scalar | **established** (T4, with positive control) |
| 7 | The T6/T7 deformation space: traceless in \((a,b)\); transversality \(\iff 2(a+tb)'+b=0\); one free function | **established** (T6, T7, symbolic, with positive controls); **scope-limited** to the stated rotation-invariant Euclidean class |
| 8 | No traceless tensor-block replica deformation is computed in the current text | **established by targeted scan** (appH L2900--3130); not a full scan |
| 9 | Fixed volume cannot source tensor-block stationarity | **bounded no-go**, hypotheses (i)--(iii) of (g); rests on manuscript statements (ch07 L245--246, ch06 L109--117, appH L3094) which I verified in place |
| 10 | Avenue 1 would produce the first computation on the named datum | **conjecture / plan**, not a result |

**Nothing in this package is a fit, a toy model, or a consistency check
presented as a derivation.** No citation was added; no number appears that is
not either derived here or sourced to a verified manuscript line.

## Proposed changes

One insertion. No existing sentence is removed or replaced.

**File:** `chapters/appH-microscopic-proofs.tex`

**Anchor (verified to occur exactly once):**
`open, although the fixed-algebra first-law identity is established.`
(appH L2234, the last sentence of the `\paragraph{Missing step.}` block.)

**Insertion point:** immediately after that sentence and its following blank
line, immediately before the blank line preceding
`\paragraph{The interface-deformed cone operator (model classification; not
closure).}` (appH L2236, verified to occur exactly once). This places the new
block inside the Problem B ledger section, next to its missing-step statement,
per the manuscript convention for new conditional paragraphs.

**What is kept:** the entire `\paragraph{Missing step.}` block (appH
L2225--2234) is unchanged, as is everything after L2236.

**Payload** (CRLF; no new `\label`; four verified `\ref`s only):

```latex
\paragraph{Stationarity of the tensor block: an exact criterion and a counted deformation space (conditional; not closure).}
The missing step above asks for \(\delta S_D=0\) on the allowed fixed-volume
variations. Two exact facts localise it. Write \(H_D^{(0)}=-\ln\rho_D^{(0)}\)
and, for a path \(\rho_\epsilon\) of states,
\(\Sigma(\epsilon)=-S(\rho_\epsilon)+\langle H_D^{(0)}\rangle_\epsilon\). Then
\(\Sigma(0)=0\) and \(\Sigma'(0)=0\) identically, \(\Sigma\) being the relative
entropy \(S(\rho_\epsilon\|\rho_D^{(0)})\): the fixed-algebra first law above is
the automatic stationarity of a nonnegative functional, carries no
stationarity information, and \(\delta S_D=0\) is exactly the additional
condition \(\delta\langle H_D^{(0)}\rangle=0\). Nor can \(\delta S_D=0\) hold on
all state variations, since \(\operatorname{Tr}(\delta\rho\,H_D^{(0)})=0\) for
every traceless symmetric \(\delta\rho\) if and only if \(H_D^{(0)}\) is a
multiple of the identity. The allowed class of Assumption~\ref{ass:EE} is
therefore a proper subspace on which the dual of \(H_D^{(0)}\) vanishes.

In the Gaussian conical-contact class of the paragraph on the
Schwinger--Dyson insertion, pairing the response
\(\partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P)-\tfrac12\operatorname{Tr}(G_1B)\)
with a traceless symmetric \(B\) gives
\(\operatorname{Tr}\bigl(B\,Y\bigr)/2\) with \(Y:=2G_1PG_1-G_1\). The response
then vanishes for every such \(B\) if and only if \(Y=\lambda\,\mathbb I\) for
some scalar \(\lambda\), because the trace pairing is non-degenerate on
symmetric matrices with scalars as its orthogonal complement in the
traceless sector. This is \(N(N+1)/2-1\) independent conditions on
\((G_1,P)\), and \(G_1=A_1^{-1}\) invertible makes the solution set exactly
the one-parameter family
\[
  P=\tfrac12\,A_1\bigl(\mathbb I+\lambda A_1\bigr),\qquad\lambda\in\mathbb R .
\]
The hyperplane recorded in that paragraph is the pairing of \(B\) with \(Y\);
the statement for all \(B\) is the scalar-ness of \(Y\). The family consists of
polynomials in the background block operator, whereas \(P\) is recorded there as
supported at the branch locus and its explicit form in this class is not given,
so whether the indicated \(P\) lies in the family is not determined here.

The deformation representing the block in the replica action is nonempty and
countable. In the rotation-invariant class about a constant background, with
\(t=r^2=(x^1)^2+(x^2)^2\), \(i,j\in\{1,2\}\) and
\(\hat a,\hat b\in\{3,4\}\), the deformations
\[
  \delta G_{ij}=a(t)\,\delta_{ij}+b(t)\,x_ix_j,\qquad
  \delta G_{\hat a\hat b}=c(t)\,\delta_{\hat a\hat b},\qquad
  \delta G_{i\hat a}=0,\qquad c=-a-\tfrac{t}{2}\,b
\]
have vanishing trace identically in the two profiles \(a,b\), and the paragraph
on rotation-covariant directions records first-order \(\delta\rho=0\) as
\(\delta G\) traceless. Imposing transversality, which the gauge fixing of
Definition~\ref{def:allowed} permits, gives the single equation
\[
  2\bigl(a+tb\bigr)^{\prime}+b=0,
\]
whose general solution is \(a=-tB(t)-\int^{t}\tfrac12 B\) for arbitrary \(B\);
the fixed-volume, transverse, rotation-invariant tensor-block deformation space
is one free function.

The fixed-volume hypothesis is not the source of tensor-block stationarity. In
the proof of Lemma~\ref{lem:arbitrary} the fixed-volume constraint acts on the
trace sector, which the Chapter~5 split has already projected out, so it
constrains \(T_{\mu\nu}\) not at all, and the same collapse is recorded
microscopically, where about \(\bar\Theta\) the only first-order direction with
\(\delta\rho=0\) for which the scalar, connection and ghost operators are all
\(P\)-invariant is the constant relative rescaling of the two blocks. These
statements are for finite \(N\), the Gaussian conical-contact class, the
rotation-invariant block class about a constant background with vanishing mixed
components and profiles in \(t=r^2\) alone, first order in the deformation, the
flat matrix measure of Equation~\eqref{eq:Smatrix} and the fixed-geometry,
fixed-measure replica prescription. They do not compute
\(\langle\mathcal I_n\rangle_n\) for any deformation above, do not give the
explicit branch-locus \(P\), do not establish fixed-volume stationarity of the
tensor block, and do not derive Assumption~\ref{ass:EE}. Problem~B remains open
and PROGRAMME CONDITIONAL.
```

**Verified `\ref` targets** (each defined exactly once in `chapters/`):
`ass:EE` (ch06), `def:allowed` (ch06), `lem:arbitrary` (ch07),
`eq:Smatrix` (ch03). No duplicate labels introduced; no new label defined.

**Stale passages elsewhere:** none. The new block does not contradict or
supersede any existing sentence. It *adds* the all-\(B\) criterion beside the
existing per-\(B\) hyperplane at appH L2953, which remains correct as stated.

**Right-margin discipline.** Every formula above 60 characters is a display;
the longest inline expression is
\(\operatorname{Tr}(G_1BG_1P)-\tfrac12\operatorname{Tr}(G_1B)\), which is the
same expression already set inline at appH L2951 and so fits. Paragraph
prose lines are wrapped at roughly 78 columns in the source. **A scratch compile
certificate is required before integration** (see "Special instructions"); I
have not built inside the repository.

## Verification scripts

**Path:** `proposals/246-b-tensor-block-stationarity/verify246.py`
**Saved output:** `proposals/246-b-tensor-block-stationarity/verify246_output.txt`

**Reproduction pack.**

```
cd C:/Users/redgi/Projects/namcg-lab@gpu/proposals/246-b-tensor-block-stationarity
python -I verify246.py
```

Expected invariant output (last line, and exit code):

```
checks run: 50 ; failures: 0 []
exit=0
```

`-I` is required: the script is run with the interpreter's isolated mode so no
module is loaded from the working directory.

**What each check block covers** (every block carries an injected positive
control that must fire):

| block | checks | what it verifies |
|---|---|---|
| T1 | 8 | reproduces appH L2951 by **exact symbolic** differentiation in \(n\) for \(N=3,4\), and by a 4th-order stencil for \(N=4,6,8\) |
| T2 | 4 | bulk/branch decomposition \(b_n=c_n-c_1\), \(\partial_\varepsilon S_D=c_1-b'(1)\), \(b'(1)=-\operatorname{Tr}(G_1PG_1B)\) |
| T3 | 8 | the tip-operator criterion: traceless-part vanishing \(\iff\) \(Y\) scalar; the \(N(N+1)/2-1\) count; the constructive control \(P_2=\tfrac12A_1(\mathbb I+\lambda A_1)\Rightarrow Y=\lambda\mathbb I\) |
| T4 | 4 | linear rigidity: \(\operatorname{Tr}(\delta\rho H)=0\) for all traceless \(\delta\rho\) \(\iff H\) scalar |
| T5 | 6 | relative-entropy identity: \(\Sigma(0)=0\), \(\Sigma'(0)=0\) automatically, \(\Sigma''(0)\neq0\), \(\Sigma\ge0\) |
| T6 | 3 | existence of rotation-invariant traceless deformations; trace vanishes identically in \((a,b)\) |
| T7 | 6 | transversality: 34-divergences vanish; common profile factor; factor \(=2a'+2tb'+3b\); first integral \(2(a+tb)'+b=0\); integrated family solves for arbitrary \(B\) |

Total: **50 checks, 0 failures, exit 0** (as of the run saved in
`verify246_output.txt`).

**Parameter coverage note (item-117 lesson).** T1 is checked at three matrix
sizes and two of them symbolically; T3 at \(N=3,4\) symbolically; T7 for
*arbitrary* profiles \(a,b\) symbolically, not for sampled ones. T5 is a single
4x4 numeric instance and is the weakest check in the pack — it verifies an
identity at one point, not for all paths. The gatekeeper should treat T5 as
illustrative and T1/T3/T7 as load-bearing.

**Corrections made during development, recorded so the gatekeeper need not
re-discover them.**
- An early T1 compared the analytic \(\partial_nc_n|_1\) against a 2nd-order
  finite difference with \(h=1/64\); a plain FD only approximates the derivative
  to \(O(h^2)\), so exact rationals disagreed. Replaced by exact symbolic
  differentiation, with the numeric cross-check kept at 4th order.
- An early T3 control set \(P_2=\tfrac12(\mathbb I+\lambda A_1)\) and claimed
  \(2G_1P_2G_1=G_1+\lambda\mathbb I\). That is wrong, because
  \(G_1\mathbb I G_1=G_1^2\neq G_1\). The correct control is
  \(P_2=\tfrac12A_1(\mathbb I+\lambda A_1)\), using \(G_1A_1=\mathbb I\).
- T5 initially omitted the logarithm in \(H^{(0)}\), giving \(\Sigma(0)=-1.40341\)
  instead of 0, and carried a sign error in \(dS/de\). Both fixed; after the fix
  the numerical and exact derivatives agree at 1.47373.
- T7 initially treated \(t=r^2\) as an independent symbol, so the chain rule
  never fired and the derivative terms dropped, leaving the factor \(3b\) only.
  Fixed by building the profiles as functions of a symbol \(t\) and substituting
  \(t\mapsto x_1^2+x_2^2\) before differentiating.
- T7's "equivalent form" check initially asserted \(f_1=2\,\mathrm{integ}\);
  the correct relation is \(f_1=\mathrm{integ}\) (both equal \(2a'+2tb'+3b\)).

## Decisions Taken

1. **Headline is the criterion + counted deformation space, not a derivation
   claim.** The dispatch's success criterion was "a derivation-grade positive
   result that supplies a clause of the tensor-block stationarity". I could not
   derive \(\delta S_D=0\); the strongest honest positive is the T3 criterion,
   which specifies exactly which tip operator would give all-block
   stationarity. Presenting it as a derivation would be an "assumed target
   inserted into a calculation". **Rejected alternative:** claiming the
   one-parameter family \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\) *is* the
   stationarity condition. Rejected because \(P\) is an input datum, and
   selecting it to force stationarity is a fit.

2. **Dropped "the fixed-volume constraint is vacuous on the tensor block" as a
   new result.** ch07 L245--246 already records exactly this inside the proof
   of `lem:arbitrary`. The package cites it instead of claiming it. This was a
   self-correction during research, not a gatekeeper finding.

3. **Dropped the \(c_n\) identity, the \(m_T\iff\)stationarity link and the
   \(\Lambda_{\mathrm{UV}}^2\) vanishing as new.** All three are already in the
   text (appH L2968, ch07, appH L3072). They appear in "Research and reasoning"
   as *routes already tried*, so the gatekeeper can see they were considered
   and not re-proposed.

4. **Included T5 and T4 despite being clarifying rather than load-bearing**,
   because together they convert the missing step into the single condition
   \(\delta\langle H_D^{(0)}\rangle=0\) on a proper subspace, which is what the
   manuscript-update plan records. They are labelled as the weakest checks.

5. **Kept the (g) no-go but bounded it to hypotheses (i)--(iii)** and ranked its
   extension to wider classes at the bottom of the fork list, per the
   2026-11-20 derivation-first directive. **Rejected alternative:** proposing
   "extend the no-go to non-constant backgrounds" as the next package. That
   avenue's only plausible outcome is the same no-go in a wider class.

6. **Chose avenue 1 (compute \(\langle\mathcal I_n\rangle_n\) on the T6/T7
   deformation) as the recommended next package.** It consumes this package's
   output and produces the first number on the named missing datum. It is not
   gated on Problems A or F.

7. **No label, priority or completion-classification change is proposed
   anywhere.** The payload's closer restates the existing status
   ("Problem~B remains open and PROGRAMME CONDITIONAL"), matching the vocabulary
   used at appH L2285--2286, L2306--2307, L2328, L2370, L2399.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. Nothing is derived that closes
or advances a critical-path problem to a new classification; the package
localises a missing step and specifies a datum. The T3 criterion is a real new
algebraic fact about the conical-contact class, but it does not derive
\(\delta S_D=0\), does not close Problem B, and does not change any status.

## Status-label recommendation

**None.** Re-derived from the current sources: appH L2202--2205 gives Problem B
`OPEN` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`; ch17 L664--665 and
L707--710 give the same. The critical-path set at the current full-GR /
matrix-derived scope is A, B, C, D1, E, F, G-derived, N. **No label is affected
by this package.** The package does not close, narrow or condition any problem.

## Author decision needed

**None.** Every choice in this package was routine (which result to headline,
which routes to cite as already-tried, how to bound the no-go, which avenue to
rank first) and was resolved in "Decisions Taken" in favour of the NAMCG
infrared / full-GR derivation. No structural change to the NAMCG core is
proposed, and no option requiring a fundamental, non-emergent spacetime was
considered.

## Remaining open step

To close the original target, the following are still needed, in order:

1. **The explicit branch-locus \(P\)** of the replica cone coefficient, in the
   class of appH L2949--2953. Without it the T3 criterion cannot be tested
   against the physics.
2. **A computation of \(\partial_\varepsilon S_D\) (equivalently
   \(\langle\mathcal I_n\rangle_n\)) on an explicitly specified traceless
   tensor-block deformation** — the T6/T7 family is the candidate. This is the
   first datum the missing step has never had.
3. **The map from the auxiliary scaffold \(g^{(0)}\) to the emergent metric and
   the corresponding area variation** (appH L2672--2679, second clause). Untouched
   here; gated on Problem F for the \(G_{\mathrm{eff}}\) identification only.
4. **The derivation of \(\delta S_D=0\) itself**, which (1)--(2) feed.

Steps 1 and 2 are within the core and are the recommended next package. Step 3
is a separate target. Step 4 is the target itself.

## Special instructions for the gatekeeper

**Scope limits — what must NOT be asserted if this package is integrated.**
- The payload must not be read as deriving \(\delta S_D=0\). Its closer says so
  explicitly; do not let a later edit remove that clause.
- The T3 criterion is stated **only** in the matrix-trace class of appH
  L2951. Do not extend it to a tip-supported operator \(P\) without the
  operator-trace re-derivation of avenue 3.
- The T6/T7 deformation space is stated only in the rotation-invariant,
  \(P\)-even, block class with vanishing mixed \(12\)--\(34\) components and
  profiles in \(t=r^2\) alone. Do not present it as exhausting the appH L3074
  class, and do not equate my \(\delta G\) parametrisation with the appH
  \(\delta\varpi\) parametrisation.
- The (g) no-go is bounded by hypotheses (i)--(iii). Do not present it as
  closing the "fixed volume" direction beyond that class, and do not present it
  as evidence that \(\delta S_D=0\) fails.
- T5 is one numeric instance. Do not promote it to a general theorem.

**What to re-check.**
- The T3 algebra end to end, in particular the claim that
  \(P\mapsto2G_1PG_1-G_1\) is a bijection and hence that
  \(\{\tfrac12A_1(\mathbb I+\lambda A_1)\}\) is the *complete* solution set.
  This is the load-bearing step; if it is wrong the headline weakens to
  "a sufficient family", not "the criterion".
- The dimension count \(N(N+1)/2-1\).
- The T7 divergence computation, especially the claim that the \(\nu=3,4\)
  divergences vanish identically (they do, because \(c\) depends on \(t=r^2\)
  alone and the mixed components are zero — confirm this is not an artefact of
  the Euclidean signature convention I used).
- Whether \(\delta G_{i\hat a}=0\) (vanishing mixed components) is consistent
  with the appH L3074 class, or whether imposing it silently excludes directions
  the manuscript keeps.
- The anchor uniqueness and the four `\ref` targets, against the live tree at
  integration time (another chain may have moved the text).

**Required before integration.** A scratch compile certificate for the spliced
`chapters/appH-microscopic-proofs.tex`, built **outside** the repository, with
no Overfull \hbox above 2pt added. I have not built inside the repository and
cannot certify the payload compiles; the integrator must run
`scripts/payload_kit.py cert` on an out-of-repo copy.

**Re-run command for the whole pack.**
`cd C:/Users/redgi/Projects/namcg-lab@gpu/proposals/246-b-tensor-block-stationarity && python -I verify246.py`
— expected `checks run: 50 ; failures: 0 []`, exit 0.