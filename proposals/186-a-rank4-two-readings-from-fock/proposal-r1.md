# Proposal 186-a-rank4-two-readings-from-fock, round 1

Edge: `A.map.rank4-k0-two-readings-from-fock` (frontier rank 2, chain-4 head, state `untried`).
Round K = 1. No prior review.

## Result

Two of the five items that appH L1449 declares as **inputs** are addressed. The outcome is
mixed and is reported as such.

**Reading (i), first half — DERIVED and UNIQUE.** "The commutator matrix of the derivations as
the bivector on the fluctuations" is not a free choice. The item-182 transport relation
(appH L1346) gives `Y^-1 delta_k Y = X_k (x) 1`; the commutator is bilinear, so the transport
extends by linearity and Jacobi to the whole real span `L = span_R{X_0,...,X_3}`; and Jacobi
gives `[delta_k, delta_l] = ad_{i Theta_kl}`. If any constant-coefficient array
`B_kl = sum_m b_kl^m X_m` defines the same commutator map, then `ad_{B_kl - i Theta_kl} = 0`,
and faithfulness of the A_{4,12} realization on smooth compactly supported functions in
`zeta != 0` forces `b_kl^m = i ell c_kl{}^m`, i.e. `B_kl = i Theta_kl` coefficientwise. So the
coefficient matrix **is** `Theta`, and it is unique. This converts the first half of one declared
input into a derivation.

**Reading (i), second half — bounded negative, gap located.** "The inverse of the coefficient
matrix of this commutator map is `Theta^{-1} (x) 1`" (appH L1433) does **not** follow. The
Y-transport is a Lie-algebra homomorphism: determined on the generators, extended by bilinearity
and Jacobi to all of `L`, and carrying **no information outside `L`**. But `Theta^{-1}` is outside
`L`: its entries `Theta^{-1}_{02} = zeta_1/(ell^2|zeta|^2)` and `Theta^{-1}_{13} =
-zeta_1/(ell^2|zeta|^2)` are not polynomials in `(zeta_1, zeta_2)`, while the multiplication part
of any element of `L` is a polynomial of degree at most 1. This is the reason behind appH L1434's
assertion "The commutator with `Theta^{-1}` is not of this form", which the manuscript states
without a reason. The **single** datum that supplies the step is the factorwise joint functional
calculus `f(X_2,X_3) |-> f(X_2,X_3) (x) 1` — the calculus already used at appH L1399 to *define*
`Theta^{-1}` on `H`. Adopting it on `H (x) K` extends the transport; it does not follow from it.

**Reading (ii) — form forced, content not, and two traces excluded.** The comparison requirement
`2 pi (-i K_0) = -ln Delta_M` (appH L1456) forces the **form** `-i K_0 = dGamma_F(one-particle
operator)`, since for `M` with modular group `Gamma_F(Delta_E^{it})` the integrated modular theory
gives `-ln Delta_M = dGamma_F(-ln Delta_E)`; with `ln Delta_{M_0} = (2pi/ell) dGamma_F(X_0)` this
is `-i K_0 = dGamma_F(k)` at the upper sign and `gamma_2 = gamma_3 = 0`. The **content** is not
forced by the Fock structure: neither `h_fl`, nor `e`, nor the isometries singles out the
one-particle operator, and appH L1469 records that the charge is independent of the measurable
field `upsilon |-> e_upsilon`. **This redirects the avenue the item-185 review ranked first**: the
isometry data does *not* gate this edge. Two traces the phrase could denote are excluded by
divergence — the Hilbert--Schmidt trace on the fluctuations factorizes as `Tr(A) dim K` with
`dim K = infinity` (exact), and the Fock trace on a `d = 2` one-particle model is
`n(n+1)/2 Tr h`, whose sum over the particle number diverges and whose `n = 1` term is `Tr h`.
Finally `dGamma_F` is **not multiplicative**: `dGamma_F(a) dGamma_F(b) - dGamma_F(ab) =
(a(x)b + b(x)a)|_{Sym^n}`, vanishing only at `n = 1` and present even for scalar operators because
`dGamma_F(1) = N`. A Fock-space charge assembled from products of lifted operators would therefore
need an ordering datum **in addition to** `o` and `S`; lifting the one-particle charge directly, as
the input states, avoids this.

**Nothing is closed.** Problem A stays OPEN. No label is changed. The package does not claim that
the matrix dynamics or the Fock structure selects `H_quad` within the admissible class.

## Target and status

| field | value |
|---|---|
| Problem | **A** — matrix-to-modular map (`sec:status-A`, appH L12) |
| Ledger label (appH L15-17, quoted) | "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." |
| Edge | `A.map.rank4-k0-two-readings-from-fock`, rank 2, chain-4 head, `state: untried` |
| Original target (frontier `lead_for_researcher`) | state the fluctuation Fock structure with src; state what is **derived** rather than assumed about the trace reading; a negative is reported honestly with its hypothesis class |
| `closable_now` (frontier) | "conditional: closable only if a fluctuation Fock structure beyond the item-182 Y is stated with src; none is named, so it is not closable as it stands" |
| Dependencies | item 182 (Y, `h_fl`, `e`, isometries, appH L1323-1394); item 183 (`K_0`, `Theta`, spread formula, appH L1396-1451); item 185 (`H_quad` class, appH L1453-1472) |
| Classification | **PROGRAMME-CONDITIONAL** |

The frontier's `closable_now` condition is **not** met by this package and is not claimed to be:
no fluctuation Fock structure *beyond* the item-182 `Y` is stated. What is shown is that the
item-182 structure already forces more than the manuscript records about reading (i), and that the
residual gap is one named datum, not a missing structure.

## Source reading

**digest + targeted reads.** The tree is permanently dirty, so `make_digest --check` is not
evidence of freshness (memory: *make-digest-check-vacuous-when-dirty*); the pin was re-hashed
directly instead.

Read in full or over the stated ranges:

- `chapters/appH-microscopic-proofs.tex` — L10-30 (Problem A ledger label, free/Poisson lemma);
  L1320-1399 (item 182: quadratic fluctuations, `Y`, `K`, `h_fl`, `e`, the isometries, the
  standard subspace, Schur); L1396-1451 (item 183: `Theta`, `Theta^{-1}`, the six orders, the
  spread formula, the transfer identity, the input list at L1449); L1453-1479 (item 185 and the
  Missing step).
- `reports/graph/frontier.yaml` — the edge entry.
- `proposals/185-a-rank4-hquad-specification/review-r2.md` — the ranked avenues.
- `scripts/payload_kit.py` — `GuardConfig`, `guards`, `positive_controls`, `check_payload`,
  `splice_before`, `splice_report`, `compile_cert`.

No file was unreadable. No full scan is claimed.

## Research and reasoning

### 1. The algebra, the bivector and the realization

`A_{4,12}`: `[E_0,E_2]=E_2`, `[E_0,E_3]=E_3`, `[E_1,E_2]=E_3`, `[E_1,E_3]=-E_2`, all other
brackets zero. With `X_k = i ell E_k` on `L^2(R^2)`,

```
X_0 = i ell (zeta . grad + 1),   X_1 = i ell (zeta_2 d_1 - zeta_1 d_2),
X_2 = -ell zeta_1,              X_3 = -ell zeta_2 .
```

`[X_k,X_l] = i Theta_kl` with `Theta_kl = ell c_kl{}^m X_m`, nonzero entries `+- ell X_2`,
`+- ell X_3` (appH L1398). Then `Pf Theta = ell^2 (X_2^2 + X_3^2) = ell^4 |zeta|^2`,
`Theta^2 = -Pf Theta . 1` and `Theta^{-1} = -Theta/Pf = -C^2 Theta/(4 pi^2 ell^4)` (appH L1401).
All verified symbolically (`s186_core.py` blocks A, B).

### 2. Reading (i), first half: uniqueness — established

1. appH L1346 gives `[X_k, Y(psi (x) e)] = Y(X_k psi (x) e)`. On the fluctuations the matrices act
   by `delta_k = [X_k, .]`, so `Y^{-1} delta_k Y = X_k (x) 1`.
2. The commutator is bilinear, so for `B = sum_k a_k X_k` in `L`,
   `Y^{-1} ad_B Y = (sum_k a_k X_k) (x) 1 = B (x) 1`. **No density argument is needed** — this is
   pure bilinearity, which is why the step is exact rather than domain-limited.
3. Jacobi: `[delta_k, delta_l] = ad_{[X_k,X_l]} = ad_{i Theta_kl}`, and `Theta_kl in L`, so the
   transported commutator map is `i Theta_kl (x) 1`. This is appH L1433's first clause; it is
   derivable, and the derivation is step 2.
4. **Uniqueness (new).** Suppose `B_kl = sum_m b_kl^m X_m` with constant `b_kl^m` defines the same
   commutator map. Then `C := B_kl - i Theta_kl = sum_m (b_kl^m - i ell c_kl{}^m) X_m` satisfies
   `ad_C = 0`, so `C` vanishes on the smooth compactly supported functions in `zeta != 0` (the
   domain appH L1405 states is invariant under every `X_k`). Writing the realization out, the
   coefficients of `d_1 f` and `d_2 f` are `i ell (a_0 zeta_1 + a_1 zeta_2)` and
   `i ell (a_0 zeta_2 - a_1 zeta_1)`. Since `f`, `d_1 f`, `d_2 f` are independent, both vanish;
   multiplying the first by `zeta_1`, the second by `zeta_2` and adding gives `a_0 |zeta|^2 = 0`,
   so `a_0 = a_1 = 0`. The coefficient of `f` is then `-ell (a_2 zeta_1 + a_3 zeta_2) = 0` for all
   `zeta`, so `a_2 = a_3 = 0`. Hence `B_kl = i Theta_kl`.

Verified two ways in `s186_core.py`: block C collects the coefficients of `d_1 f`, `d_2 f`, `f` as
polynomials in `(zeta_1, zeta_2)` with **constant** coefficients and solves, finding only `c = 0`
(teeth: the single test function `g = 1` leaves `c_1` free, so the control fires); block D compares
`B_kl = sum_m b_m X_m` to `i Theta_kl` **coefficientwise in the basis `{X_m}`**, never by symbolic
`solve` (an earlier version used `solve` and produced spurious families, because `solve` treats the
`X_m` as invertible commutative symbols).

### 3. Reading (i), second half: the inverse — bounded negative

appH L1433's second clause asserts that the inverse of the coefficient matrix is
`Theta^{-1} (x) 1`. The transport of step 2 is a Lie-algebra homomorphism on `L` and says nothing
at an element outside `L`. The explicit entries are

```
Theta^{-1}_{02} =  zeta_1 / (ell^2 |zeta|^2),
Theta^{-1}_{13} = -zeta_1 / (ell^2 |zeta|^2) .
```

The multiplication part of any element of `L` is `i ell a_0 - ell (a_2 zeta_1 + a_3 zeta_2)`, a
polynomial of degree at most 1 in `(zeta_1, zeta_2)`; `Theta^{-1}_{02}` is not a polynomial
(`sympy.is_polynomial` returns `False`). Hence `Theta^{-1} not in L`.

**Hypothesis class of this negative** (stated so it cannot be over-read): {the item-182 transport
relation appH L1346 for the generators; faithfulness of the `A_{4,12}` realization on the smooth
compactly supported functions in `zeta != 0`; `Theta` as defined at appH L1398; `L` the real span
of the coordinates with **constant** coefficients}. Within this class the inverse step is not
derivable. It is *not* a claim that `Theta^{-1} (x) 1` is wrong, nor that the transfer identity
appH L1437 fails.

**Avenues explored, ranked (author directive 2026-11-20, derivation-first):**

1. **Adopt the factorwise joint functional calculus** `f(X_2,X_3) |-> f(X_2,X_3) (x) 1`. Success
   criterion: reading (i) becomes fully derived, and appH L1437 / L1440 become unconditional within
   the rank-4 construction. This is the only avenue on the list whose expected output is a positive
   derivation-grade result for a named missing step. It is a one-line extension of a structure the
   manuscript already uses at appH L1399. **Flagged for the author, not proposed** (it changes the
   stated reach of the item-182 Fock structure). See *Author decision needed*.
2. **Prove the transport extends to the von Neumann algebra generated by `{X_2, X_3}`.** This would
   subsume avenue 1 but needs a domain/boundedness argument the manuscript does not currently make
   even for `Theta^{-1}` on `H` (appH L1404 discusses only the domain of `Theta^{-1}` on `H`).
   Expected output: the same datum, harder. Ranked below 1.
3. **Select the isometry data.** EXPLORED AND CLOSED: appH L1469 records that the charge is
   independent of `upsilon |-> e_upsilon` "because the transfer above carries `K_0` through `Y`
   acting on the `H` factor alone". The isometry data does not gate this edge. This is the
   redirection: the item-185 review's avenue (1) conflated "isometry data" with "Fock structure";
   the Fock structure does force reading (i)'s first half, and the isometry data forces nothing.
4. **A regulated trace.** appH L1450 already lists a regulated trace as not treated. Expected output:
   a consistency check, not a derivation. On the record at the bottom; not proposed.

### 4. Reading (ii): form forced, content not — established / conditional

appH L1456 requires `2 pi (-i K_0) = -ln Delta_M`. For `M` with modular group
`Gamma_F(Delta_E^{it})` (appH L1191) the integrated modular theory gives
`-ln Delta_M = dGamma_F(-ln Delta_E)`, and appH L1205 gives `ln Delta_{M_0} = (2pi/ell)
dGamma_F(X_0)`. Chaining: `-i K_0 = dGamma_F(-X_0/ell) = dGamma_F(k)` at the upper sign and
`gamma_2 = gamma_3 = 0`, matching appH L1441. Verified in `s186_fock.py` block J. **The form is
forced; this part is established.**

The **content** is not forced by the Fock structure. Neither `h_fl`, `e`, nor the isometries
singles out the one-particle operator. The content is supplied elsewhere — appH L1443 and L1461
derive `-i K_0[H] = k` exactly for `H = 2k + c . 1` — so it is an item-183/185 result, not a
Fock-structure result. The input status at appH L1449 therefore concerns the **lifting rule**
(`K_0` on the fluctuation Fock space is `dGamma_F` of the one-particle `K_0`), not the one-particle
value. This is a narrowing of what the input asserts.

### 5. The two trace candidates — established (exact / model)

- **Hilbert--Schmidt.** `Tr_HS(A (x) 1_K) = Tr_H(A) . dim K` (block G1, verified for finite
  matrix models with `dim K` up to 1000). The transferred charge `Y(K_0[H] (x) 1) Y^*` has
  `K`-factor the identity (appH L1437), so its HS trace is `Tr(K_0[H]) dim K` and `dim K = infinity`
  because `K = L^2(C, d^2 q)` (appH L1337). **Diverges — exact.** Teeth: a traceless `A` gives 0 at
  every `dim K` (G2-ctrl fires).
- **Fock.** On a `d`-dimensional one-particle model, the eigenvalues of `dGamma_F(h)` on `Sym^n`
  are `(n-k) a + k b` for `d = 2`, `k = 0..n`, so `Tr_{Sym^n} dGamma_F(h) = n(n+1)/2 Tr h`
  (block H1, checked `n = 1..6`). The sum over `n` diverges (H2); the `n = 1` term is `Tr h` (H3),
  so the Fock trace is **not** the one-particle trace. **This is a model computation, not a claim
  about the infinite-dimensional `h_fl`**; the payload labels it as such.
- **Non-multiplicativity.** `dGamma_F(a) dGamma_F(b) - dGamma_F(ab) = (a (x) b + b (x) a)|_{Sym^n}`
  (block I1, exact matrix identity, verified on `Sym^2` and `Sym^3`). It vanishes on `Sym^1`
  (I2-ctrl fires), so it is a genuine multi-particle effect, and it is present even for **scalar**
  operators because `dGamma_F(1) = N` (I4). A Fock-space charge built from products of lifted
  operators would need a **new** ordering datum beyond `o` and `S`.

### 6. Comparison with the original target

The edge asked what the fluctuation Fock structure *forces or canonically selects* about the two
readings, or an honest bounded negative that *genuinely redirects*. Delivered:

- reading (i) first half: **derived and unique** (positive, derivation-grade);
- reading (i) second half: **bounded negative** with the hypothesis class named, the obstruction
  located (outside the Lie span), and the single missing datum identified (factorwise calculus);
- reading (ii): **form derived**, content shown not gated by the Fock structure or the isometry
  data (a redirection of the item-185 review's top avenue), two traces excluded by divergence, and
  a new ordering datum identified as the obstruction to a product-based Fock charge.

## Claim classification

**Established (exact derivation / identity).**
- `[delta_k, delta_l] = ad_{i Theta_kl}` (Jacobi) and its transport `i Theta_kl (x) 1`, given
  appH L1346 and `Theta_kl in L`.
- Uniqueness of the coefficient matrix `B_kl = i Theta_kl` (faithfulness of the realization).
- `Pf Theta = ell^4 |zeta|^2`; `Theta^2 = -Pf Theta . 1`; `Theta^{-1} = -Theta/Pf`;
  `Theta^{-1}_{02} = zeta_1/(ell^2|zeta|^2)`, `Theta^{-1}_{13} = -zeta_1/(ell^2|zeta|^2)`.
- `Theta^{-1}` is not in the real constant-coefficient span of `{X_0,...,X_3}` (polynomial-degree
  obstruction).
- `Tr_HS(A (x) 1_K) = Tr_H(A) dim K`.
- `Tr_{Sym^n} dGamma_F(h) = n(n+1)/2 Tr h` for a `d = 2` one-particle model; the `n = 1` term is
  `Tr h`.
- `dGamma_F(a) dGamma_F(b) - dGamma_F(ab) = (a (x) b + b (x) a)|_{Sym^n}`; multiplicative at
  `n = 1`; `dGamma_F(1) = N`.

**Conditional.**
- "`-i K_0 = dGamma_F(k)` is forced in form" — conditional on appH L1191, L1205 and L1456 as stated.
- "the factorwise joint functional calculus is the single datum that supplies the inverse step" —
  conditional on the hypothesis class listed in section 3.
- "the one-particle sector is the only finite reading" — conditional on the phrase denoting a trace;
  if it denotes something else the divergence arguments do not apply.

**Phenomenological input / as-stated in the manuscript (not re-derived here).** The Weyl map `Q`,
the ordering datum `S`, the field `epsilon`, the class `Q`, the subspace `H_-`, the charge `k`, the
Fock data, the realization of `A_{4,12}` on `L^2(R^2)`.

**Conjecture / mechanism.** None asserted.

**Unresolved.** The content of the one-particle operator *as a Fock-structure output*; a regulated
trace; whether the transport extends beyond `L` by a domain argument; the Missing step at appH
L1474 (untouched).

## Proposed changes

One insertion, no deletion, no replacement of existing text.

**File.** `chapters/appH-microscopic-proofs.tex`

**Anchor (verified unique, count 1).** The two-line form

```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

Counts verified by search on the pinned file: the heading `\paragraph{Missing step.}` occurs
**9** times (nine "Missing step" paragraphs in the file), so the heading alone is not an anchor;
the sentence `An error-controlled identification of the algebraic inclusion generated` occurs
**1** time; the two-line form above occurs **1** time. The two-line form is used because it is the
most specific of the two unique candidates.

**Working-tree note.** `chapters/appH-microscopic-proofs.tex` was already modified relative to
`HEAD` when this session started (pre-existing, uncommitted item-183 work: 85 insertions,
7 deletions). It is **byte-identical to the pin** `1dbd2a67bee8e43e82f7d1898491659d78e2a50b`,
1138995 B, both before and after this package; the generator's `pk.read(..., sha1=..., length=...)`
asserts it. This package wrote nothing to `chapters/`.

**Position.** The payload is inserted immediately **before** the anchor, i.e. after the item-185
paragraph's closer (appH L1472) and the blank line (L1473). `splice_before` asserts the anchor is
preceded by a CRLF blank line, which holds.

**Byte accounting** (`splice-r1.txt`).

```
PRE   sha1 1dbd2a67bee8e43e82f7d1898491659d78e2a50b  1138995 B
INS   sha1 9ec0d8f96cb041a59a031afadebd821f15257189  6497 B  CRLF=48
POST  sha1 c779a5b6cfd56cc67a48b0c6aa6276b58ee1b134  1145492 B
anchor PRE line 1474, POST line 1522
payload POST lines 1474-1521
```

`POST = PRE + 6497 B` exactly; asserted in the generator.

**What is kept.** appH L1448-1451 (the item-183 status chain and input list) and L1453-1472 (the
item-185 paragraph) stay **verbatim**. The new paragraph records what is now derived *from* them
without editing them, so no existing claim is weakened or strengthened.

**Stale passages elsewhere.** None identified. The new paragraph does not contradict appH L1449 or
L1471; it narrows them (two of the five inputs are now shown derived or partially derived). Amending
L1449 to point at the new paragraph would be a larger edit and is **not** proposed.

**Payload source.** `proposals/186-a-rank4-two-readings-from-fock/payload_src_r1.tex` (6447 B LF,
6497 B CRLF). Reproduced here verbatim:

```latex
\paragraph{The two readings of the input list, from the fluctuation Fock structure.}
Keep the background with its signs \(w_k\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\), the one-particle space \(\mathfrak h_{\mathrm{fl}}\), the vector \(\mathsf e\), the isometries of the paragraph on quadratic fluctuations, the coordinates \(X_k\) and the bivector \(\hat\Theta\) of the paragraph on the charge \(K_0\), and the two readings that the paragraph on the specification of \(H_{\mathrm{quad}}\) lists as inputs.
On the fluctuations the matrices act by the derivations \(\delta_k=[X_k,\cdot\,]\), and the transport relation \([X_k,\mathcal Y(\psi\otimes\mathsf e)]=\mathcal Y(X_k\psi\otimes\mathsf e)\) gives \(\mathcal Y^{-1}\delta_k\mathcal Y=X_k\otimes1\).
Since the commutator is bilinear, the transport extends by linearity and by Jacobi to every constant-coefficient combination, so \(\mathcal Y^{-1}\mathrm{ad}_B\mathcal Y=B\otimes1\) for every \(B\) in the real span \(L=\mathrm{span}_{\mathbb R}\{X_0,X_1,X_2,X_3\}\).
By Jacobi the commutator of two derivations is
\[
[\delta_k,\delta_l]=\mathrm i\,\mathrm{ad}_{[X_k,X_l]}=\mathrm i\,\mathrm{ad}_{\hat\Theta_{kl}},
\]
and \(\hat\Theta_{kl}=\ell c_{kl}{}^mX_m\) lies in \(L\), so the transported commutator map is \(\mathrm i\hat\Theta_{kl}\otimes1\).
The coefficient matrix is therefore not a choice.
If \(B_{kl}=\sum_mb_{kl}^mX_m\) with constant \(b_{kl}^m\) defines the same commutator map, then \(\mathrm{ad}_{B_{kl}-\mathrm i\hat\Theta_{kl}}=0\), so the combination \(\sum_m(b_{kl}^m-\mathrm i\ell c_{kl}{}^m)X_m\) vanishes on the smooth functions of compact support in \(\zeta\neq0\).
Writing the realization out, the coefficients of \(\partial_1f\) and of \(\partial_2f\) are \(a_0\zeta_1+a_1\zeta_2\) and \(a_0\zeta_2-a_1\zeta_1\) up to a common factor, and the first two force \(a_0=a_1=0\); the coefficient of \(f\) is then \(-\ell(a_2\zeta_1+a_3\zeta_2)\), which forces \(a_2=a_3=0\). The coordinates are linearly independent, so \(B_{kl}=\mathrm i\hat\Theta_{kl}\).
The first reading of the input list, the commutator matrix of the derivations as the bivector on the fluctuations, is thus derived from the transport relation and the faithfulness of the realization, and it is unique.
Its inverse is a further step, and it is the only step the Fock structure does not supply.
The transport is a Lie-algebra homomorphism, determined on the generators and extended by linearity and Jacobi to all of \(L\), so it carries no information at an element outside \(L\); but \(\hat\Theta^{-1}\) is outside \(L\), because the multiplication part of any element of \(L\) is a polynomial of degree at most \(1\) in \((\zeta_1,\zeta_2)\), while
\[
\hat\Theta^{-1}_{02}=\frac{\zeta_1}{\ell^2|\zeta|^2},
\qquad
\hat\Theta^{-1}_{13}=-\frac{\zeta_1}{\ell^2|\zeta|^2},
\]
which is not a polynomial.
The single datum that supplies the step is the factorwise joint functional calculus \(f(X_2,X_3)\mapsto f(X_2,X_3)\otimes1\), the calculus already used to define \(\hat\Theta^{-1}\) on \(\mathcal H\).
Adopting it on \(\mathcal H\otimes\mathfrak K\) extends the transport rather than following from it, and with it the transfer identity and the vanishing of \(K_0\) on the multiplicity operators hold as stated.
The second reading, the one-particle reading of the trace, splits the same way.
Its form is forced: the comparison requires \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\), and for \(\mathcal M\) whose modular group is \(\Gamma_{\mathrm F}(\Delta_E^{\mathrm it})\) the integrated modular theory gives \(-\ln\Delta_{\mathcal M}=\mathrm d\Gamma_{\mathrm F}(-\ln\Delta_E)\), so \(-\mathrm iK_0\) must be \(\mathrm d\Gamma_{\mathrm F}\) of a one-particle operator, and with \(\ln\Delta_{\mathcal M_0}=(2\pi/\ell)\,\mathrm d\Gamma_{\mathrm F}(X_0)\) this is \(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\) at the upper sign and \(\gamma_2=\gamma_3=0\).
Its content is not forced: neither \(\mathfrak h_{\mathrm{fl}}\), nor \(\mathsf e\), nor the isometries singles out the one-particle operator, and the charge is independent of the measurable field \(\upsilon\mapsto\mathsf e_\upsilon\), so no isometry data supplies it.
Two traces that the phrase could denote are excluded by divergence.
The Hilbert--Schmidt trace on the fluctuations factorizes,
\[
\operatorname{Tr}_{\mathrm{HS}}\bigl(\mathcal Y(A\otimes1)\mathcal Y^*\bigr)=\operatorname{Tr}(A)\,\dim\mathfrak K,
\]
and \(\dim\mathfrak K=\infty\), so the trace of the transferred charge diverges.
The Fock trace is
\[
\operatorname{Tr}_{\mathrm{Sym}^n}\mathrm d\Gamma_{\mathrm F}(\mathsf h)=\tfrac{n(n+1)}2\operatorname{Tr}\mathsf h,
\qquad
d=2,
\]
computed on a \(d\)-dimensional one-particle model with \(d=2\); its sum over the particle number diverges and its one-particle term is \(\operatorname{Tr}\mathsf h\), so the finite reading is the one-particle sector alone, which is also the sector the comparison uses, that comparison being the one-particle operator identity.
Finally \(\mathrm d\Gamma_{\mathrm F}\) is not multiplicative,
\[
\mathrm d\Gamma_{\mathrm F}(\mathsf a)\,\mathrm d\Gamma_{\mathrm F}(\mathsf b)-\mathrm d\Gamma_{\mathrm F}(\mathsf{ab})
=\bigl(\mathsf a\otimes\mathsf b+\mathsf b\otimes\mathsf a\bigr)\big|_{\mathrm{Sym}^n},
\]
which vanishes only at \(n=1\), so a charge on Fock space assembled from products of lifted operators would need an ordering datum in addition to \(\mathsf o\) and \(S\); lifting the one-particle charge directly avoids this and is what makes the one-particle reading the only finite one.
These are an exact derivation of the uniqueness of the commutator matrix from the transport relation and the faithfulness of the realization, an exact obstruction locating the functional-calculus step outside the Lie span, an application of the integrated modular theory to the form of the charge, and exact finite-matrix computations of the two traces and of the product rule.
They do not derive the content of the one-particle operator, do not adopt the factorwise functional calculus as a theorem, treat a regulated trace, interactions or symbols of higher degree, select \(\mathsf o\) or the vacuum, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Labels used.** `\ref{def:rhoD}` (defined `chapters/ch06-entanglement-equilibrium.tex:133`) and
`\ref{def:Uent}` (defined `chapters/ch06-entanglement-equilibrium.tex:293`), both confirmed with
`python scripts/label_index.py`. No new `\label` is introduced. No duplicate labels.

**Bibliography.** No new entry. The payload cites nothing.

## Verification scripts

All under `proposals/186-a-rank4-two-readings-from-fock/`. Run with `PYTHONIOENCODING=utf-8`.

| script | what it checks | result |
|---|---|---|
| `s186_core.py` | blocks A-F: structure constants, `Theta`, `Pf`, `Theta^{-1}` both forms; the realization and its commutator table; linear independence of `{X_0..X_3}`; **uniqueness of the coefficient matrix** (coefficientwise in the basis); **the functional-calculus gap** (`Theta^{-1}` not a polynomial, span elements are degree <= 1); the transport algebra with numpy | **26 PASS, 0 FAIL, 9 controls fired, 0 dead** |
| `s186_fock.py` | blocks G-K: HS trace factorization and divergence; the Fock trace `n(n+1)/2 Tr h` for `n=1..6` and its divergence; **non-multiplicativity of `dGamma_F`** on `Sym^2`, `Sym^3`, the `n=1` multiplicativity teeth, and the scalar case `dGamma_F(1)=N`; the modular normalization; the spread-formula consequences | **22 PASS, 0 FAIL, 4 controls fired, 0 dead** |
| `diag_inline.py` | lists every inline math body with its byte length and the guard result (right-margin diagnostic) | longest 74 B, guards `[]` |
| `patch_payload_r1.py`, `patch_payload_r1b.py`, `patch_payload_r1c.py` | the three line patches applied to the payload source (two long inlines to displays; the `dim H = 2` model label) | each asserts exactly one hit |
| `make186_r1.py` | generator: pins PRE, loads the payload, escape-survival guard + injected control, kit guards + 22 positive controls, canonical splice, byte accounting, splice report | all green |
| `appH-spliced-r1.tex` | the spliced candidate (1145492 B) | — |
| `splice-r1.txt`, `cert-r1.txt`, `verify-core-r1.txt`, `verify-fock-r1.txt` | captured outputs | — |

### Reproduction pack

Run from the repository root.

```
set PYTHONIOENCODING=utf-8

python proposals/186-a-rank4-two-readings-from-fock/s186_core.py
  expect: "==== 26 PASS, 0 FAIL ===="  and  "controls: 9 fired, 0 dead"

python proposals/186-a-rank4-two-readings-from-fock/s186_fock.py
  expect: "==== 22 PASS, 0 FAIL ===="  and  "controls: 4 fired, 0 dead"

python proposals/186-a-rank4-two-readings-from-fock/make186_r1.py
  expect: "PRE    sha1 1dbd2a67bee8e43e82f7d1898491659d78e2a50b  1138995 B"
          "payload guards: CLEAN"
          22 lines "CTRL-FIRED ...", zero "CTRL-DEAD"
          "POST   sha1 c779a5b6cfd56cc67a48b0c6aa6276b58ee1b134  1145492 B  (PRE + 6497 B)"

python scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/gk186cert" ^
  "chapters/appH-microscopic-proofs.tex=proposals/186-a-rank4-two-readings-from-fock/appH-spliced-r1.tex" ^
  --probe "The coefficient matrix is therefore not a choice" ^
  --probe "factorwise joint functional calculus" ^
  --probe "the finite reading is the one-particle sector alone"
  expect: "CERT PASS"
          "Overfull hbox: total 0, > 2.0pt 0, max 0.000pt"
          "undefined citations: 0, undefined references: 0, multiply defined: 0"
          each probe ": 1"
          "control (trailing space injected): git diff --check rc=2 -> FIRED"
```

The scratch dir must be outside the repository; `compile_cert` asserts this. The kit's
`selftest` (`python scripts/payload_kit.py selftest`) is not needed here but may be run.

**Invariant outputs the gatekeeper should check first:** the 26/22 PASS counts with 0 dead controls;
`POST = PRE + 6497`; `Overfull hbox: total 0`; the three probes at 1.

## Decisions Taken

1. **Anchor: the two-line form.** The string `\paragraph{Missing step.}` occurs 9 times; the
   single-line sentence is unsafe as a bare anchor. The two-line form is unique (count 1). Rejected:
   the single-line sentence; appending to the item-183 paragraph (would split the existing closer
   chain at L1448-1451); the Problem A ledger section at the top (it carries the status label, which
   must not be touched, and the result concerns the rank-4 construction).
2. **Scope of the payload.** Record the derived uniqueness, the located gap, the forced form, the
   trace obstructions and the new ordering datum. Rejected: proposing any status-label change;
   claiming the Fock structure or the matrix dynamics selects `H_quad` within the admissible class
   (item 185 disclaims this at appH L1455 and the dispatch forbids it).
3. **The factorwise functional calculus is flagged, not proposed.** Adopting it would extend the
   stated reach of the item-182 Fock structure, which is a core change. The payload records it as
   the missing datum and says explicitly "do not adopt the factorwise functional calculus as a
   theorem". Rejected alternative: silently adopting it, which would overstate the derivation.
4. **`dim H = 2` relabelled as a model dimension.** The rank-4 realization is on `L^2(R^2)`, so
   `h_fl` is infinite-dimensional and `Tr_{Sym^n} dGamma_F(h) = n(n+1)/2 Tr h` is a finite-
   dimensional model computation. The payload now says "computed on a `d`-dimensional one-particle
   model with `d = 2`". Rejected: leaving "dim H = 2", which would read as a claim about `h_fl`.
5. **`dGamma` convention fixed in `s186_fock.py`.** The first version built `dGamma_F` with the
   transpose convention (`coef = A[di,k]` instead of `A[k,di]`) and stored `sym_tensor` transposed,
   so I1 failed on random matrices while passing on the symmetric elementary pair by coincidence.
   Both fixed; the elementary check `A = |0><1|`, `B = |1><0|` now reproduces `diag(0,1,0)`
   = `(A(x)B + B(x)A)|_{Sym^2}` by hand. Also fixed: the real-dtype `np.zeros` calls that silently
   discarded imaginary parts (two ComplexWarnings).
6. **The I2-ctrl premise was wrong and was replaced.** "For `A = 1` the difference vanishes" is
   false, because `dGamma_F(1) = N` on `Sym^n`, not `Id`. Replaced by the true and meaningful teeth:
   on `Sym^1` the lift **is** multiplicative, so the difference is a genuine `n >= 2` effect. The
   scalar case is now a separate check (I4).
7. **Block D compares coefficientwise, never by `sp.solve`.** An earlier version used `solve` and
   produced spurious solution families, because `solve` treats the `X_m` as invertible commutative
   symbols. The `X_m` are a basis; coefficients are compared in that basis.
8. **No `scratch/` use, no build inside the repository.** The compile certificate ran in
   `C:/Users/redgi/AppData/Local/Temp/gk186cert` and the kit removed the scratch trees.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. Problem A's completion criterion is the
error-controlled identification with `H_D` / `U_ent` (appH L1474-1479), which this package does not
touch. No label changes are proposed. The result is a genuine narrowing of two declared inputs plus
a precisely located missing datum and one redirection of a ranked avenue — progress under rule 8,
not a milestone trigger. The gatekeeper decides.

## Status-label recommendation

Critical-path list re-derived from the current manuscript: Chapter 17 at the full-GR /
matrix-derived scope requires **A, B, C, D1, E, F, G-derived, N** (CLAUDE.md rule 1); the Problem A
ledger label at appH L15-17 reads "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
label. Completion: PROGRAMME CONDITIONAL."

**Affected labels: none.** Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The new
paragraph records derived sub-results *inside* A; it does not close A, does not make any dependency
optional, and does not alter its label. No label edit is made in the payload.

## Author decision needed

One item, flagged and **not** proposed:

**Whether to adopt the factorwise joint functional calculus `f(X_2,X_3) |-> f(X_2,X_3) (x) 1` on
`H (x) K` as a stated extension of the item-182 transport relation.**

- *Why it matters.* It is the single datum that turns reading (i) from "half derived, half input"
  into "derived", and makes the transfer identity (appH L1437) and the vanishing of `K_0` on the
  multiplicity operators (appH L1440) unconditional within the rank-4 construction.
- *Why it is the author's call.* It changes the stated reach of the item-182 Fock structure, which
  is core.
- *Cost if adopted.* One sentence, in the item-182 paragraph or in the new one. No other chapter is
  affected. Spacetime stays emergent; no definition, assumption or scope statement elsewhere changes.
- *Risk.* A domain/boundedness question for `f(X_2,X_3)` on `H (x) K`. This is **not** new: appH
  L1404 already discusses the domain of `Theta^{-1}` on `H` and the logarithmic divergence at
  `zeta = 0`. Adoption inherits the existing domain question rather than creating one.
- *Falsifier.* If a continuous vector with `psi(0) != 0` is admitted, `Theta^{-1}` is not densely
  defined (appH L1404), so the adoption must be restricted to the domain appH L1405 already names.

The payload does **not** adopt it. It names it as the missing datum and its closer says "do not
adopt the factorwise functional calculus as a theorem".

## Remaining open step

**For reading (i):** adopt or prove the factorwise joint functional calculus (above). Without it,
appH L1433's "the inverse of the coefficient matrix of this commutator map is `Theta^{-1} (x) 1`"
remains an input. *This transfers to the item-182/183 chain as a one-line scope statement.*

**For reading (ii):** the content of the one-particle operator is supplied by item 183/185 (appH
L1443, L1461), not by the Fock structure. What remains open for the trace reading is (a) whether a
regulated trace is needed anywhere in the comparison, and (b) the error-controlled identification
with `H_D` / `U_ent`, which is the Missing step at appH L1474 and is untouched here.

**For Problem A:** unchanged. The general matrix-to-modular map remains unproved.

**Ranked open avenues** (derivation-first, author directive 2026-11-20):

1. Adopt/prove the factorwise joint functional calculus — positive-aimed, closes reading (i).
2. Prove the transport extends to the von Neumann algebra generated by `{X_2, X_3}` — subsumes 1,
   harder, needs a domain argument the manuscript lacks.
3. Determine whether the comparison at appH L1456 ever requires a trace at all; if not, the
   "one-particle reading of the trace" input may be restatable as a lifting rule only.
4. *(on the record, not proposed)* a regulated trace — expected output is a consistency check.
5. *(closed)* selecting the isometry data — appH L1469 shows the charge is independent of
   `upsilon |-> e_upsilon`.

## Special instructions for the gatekeeper

**Scope limits — what must not be asserted.**

- The payload must **not** be read as claiming that the matrix dynamics or the Fock structure
  selects `H_quad` within the admissible class. Item 185 disclaims this at appH L1455 ("they do not
  supply the selection within the admissible class") and the payload repeats the disclaimer.
- The payload must **not** be read as closing reading (i). Only its first half is derived; the
  second half is an explicitly bounded negative.
- The payload must **not** be read as a trace computation for the actual infinite-dimensional
  `h_fl`. The Fock-trace formula is labelled as a `d = 2` model computation.

**What to re-check.**

1. **The faithfulness domain.** The uniqueness lemma applies faithfulness on the smooth compactly
   supported functions in `zeta != 0`, the domain appH L1405 states is invariant under every `X_k`.
   Please check that `s186_core.py` blocks C and D do not silently extend it to all of `L^2(R^2)`.
2. **The meaning of "span".** `Theta^{-1} not in L` is a statement about **constant-coefficient**
   combinations of `{X_0,...,X_3}`. If "span" is read as allowing smooth function coefficients the
   statement fails. The payload introduces `L` as "the real span `L = span_R{X_0,...,X_3}`" in its
   fourth sentence and says "constant-coefficient combination" at the uniqueness step. Please check
   that this is unambiguous.
3. **The bilinearity step.** Step 2 of section 2 uses only bilinearity of the commutator, so
   `Y^{-1} ad_B Y = B (x) 1` for `B in L` needs no density or continuity argument. Please check this
   is not being read as an extension to a closure.
4. **The `dGamma_F` convention.** `s186_fock.py` was fixed mid-round (Decision 5). Please re-run it
   and check the elementary pair `A = |0><1|`, `B = |1><0|` gives `diag(0,1,0)`.
5. **The probes.** The three probe strings are exact sentences from the payload; if the integrator
   reflows the payload the probes must be updated.
6. **The anchor.** If another chain integrates into appH before this one, the two-line anchor may
   move. Re-verify `pre.count(ANCHOR) == 1` against the current tree; the generator asserts it.

**Files this package touches:** only `proposals/186-a-rank4-two-readings-from-fock/`. No file
outside that folder was created, modified, staged or committed. No git write command was run.