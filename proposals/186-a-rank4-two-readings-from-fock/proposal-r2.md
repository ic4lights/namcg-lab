# Proposal 186-a-rank4-two-readings-from-fock, round 2

Edge: `A.map.rank4-k0-two-readings-from-fock` (frontier rank 2, chain-4 head, state `untried`).
Round K = 2. Prior round: r1 verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: none | PROGRESS: first | OPEN: 1/0` (review-r1.md). The only required change was
**M1**: the uniqueness justification was a non-sequitur as written. This round fixes M1 and
touches nothing else in the mathematics.

## Result

The mathematics is unchanged from r1 except for the corrected justification of the uniqueness
step. Two of the five items that appH L1449 declares as **inputs** are addressed.

**Reading (i), first half — DERIVED and UNIQUE.** The item-182 transport relation (appH L1346)
gives `Y^-1 delta_k Y = X_k (x) 1`; the commutator is bilinear, so the transport extends by
linearity and Jacobi to the whole real span `L = span_R{X_0,...,X_3}`; and Jacobi gives
`[delta_k, delta_l] = ad_{i Theta_kl}`. If any constant-coefficient array `B_kl = sum_m b_kl^m
X_m` defines the same commutator map, then `C := B_kl - i Theta_kl` satisfies `ad_C = 0` on the
fluctuations; **applied to the Hilbert--Schmidt operator `Y(psi (x) e)`, the vanishing derivation
and the transport relation extended by bilinearity give `Y(C psi (x) e) = 0`, and injectivity of
`Y` with `e != 0` forces `C psi = 0` on the domain of `C`** — the smooth compactly supported
functions in `zeta != 0` (appH L1405). The coefficient collection then forces `C = 0`, and linear
independence of `{X_m}` gives `b_kl^m = i ell c_kl{}^m`, i.e. `B_kl = i Theta_kl` coefficientwise.
The coefficient matrix **is** `Theta`, and it is unique. The bolded step is the M1 fix: it is the
one extra step the r1 text compressed.

**Reading (i), second half — bounded negative, gap located** (unchanged from r1). The inverse
step "the inverse of the coefficient matrix is `Theta^{-1} (x) 1`" (appH L1433) does not follow:
the transport is a Lie-algebra homomorphism carrying no information outside `L`, while
`Theta^{-1}_{02} = zeta_1/(ell^2|zeta|^2)` and `Theta^{-1}_{13} = -zeta_1/(ell^2|zeta|^2)` are not
polynomials, and the multiplication part of any element of `L` has degree at most 1. The single
datum that supplies the step is the factorwise joint functional calculus; the payload names it and
does **not** adopt it as a theorem.

**Reading (ii) — form forced, content not, and two traces excluded** (unchanged from r1). The
form `-i K_0 = dGamma_F(one-particle operator)` is forced by the comparison requirement; the
content is not forced by the Fock structure (the charge is independent of `upsilon |-> e_upsilon`,
appH L1469 — the isometry data does not gate this edge); the HS trace and the `d = 2` Fock trace
diverge; `dGamma_F` is not multiplicative, so a product-based Fock charge would need an ordering
datum beyond `o` and `S`.

**Nothing is closed.** Problem A stays OPEN. No label is changed.

## Changes from round 1 (the required revision M1)

**The finding (review-r1, M1, major).** Payload r1 line 11 said: "If `B_kl=...` defines the same
commutator map, then `ad_{B_kl-iTheta-hat_kl}=0`, **so** the combination `sum_m(b-i ell c)X_m`
vanishes on smooth functions of compact support in `zeta != 0`." `ad_C = 0` does **not** imply
`C f = 0` (counterexample pattern `C = c*1`: `ad_C = 0` but `C f = c f != 0`). The conclusion
`B_kl = i Theta-hat_kl` was already verified correct; the valid chain needs one extra step.

**Route chosen: (b), the Y-side route, at the vector level.** The gatekeeper offered two routes.
I chose (b) for three reasons:

1. It uses only material already established in the package: the transport relation appH L1346
   (verified by the r1 gatekeeper from the kernel formula), bilinearity of the commutator in its
   first argument (over C, no new hypothesis), injectivity of `Y` and `e != 0`. No new theorem.
2. It keeps the r1 hypothesis statement verbatim (`ad_C = 0` on the fluctuations) and supplies
   exactly the missing step, instead of re-reading the hypothesis.
3. It keeps payload line 13 (the coefficient collection) verbatim. Route (a) would additionally
   invoke the commutant of HS(H) in B(H) for an **unbounded** differential operator `C` (a
   rank-one/domain mini-lemma) and rewrite line 13's final equation (`C = c*1` instead of
   `C f = 0`); it is valid but larger, and route (b) is the smaller edit the review asks for.

**Inserted sentences (quoted, replacing the second half of r1 line 11; r1 line 12 is unchanged
and becomes r2 line 13):**

```latex
If \(B_{kl}=\sum_mb_{kl}^mX_m\) with constant \(b_{kl}^m\) defines the same commutator map, then \(\mathrm{ad}_{B_{kl}-\mathrm i\hat\Theta_{kl}}=0\) on the fluctuations; applied to the Hilbert--Schmidt operator \(\mathcal Y(\psi\otimes\mathsf e)\), this gives \([C,\mathcal Y(\psi\otimes\mathsf e)]=0\) with \(C=B_{kl}-\mathrm i\hat\Theta_{kl}\).
The transport relation, extended by bilinearity to \(C\), rewrites this commutator as \(\mathcal Y(C\psi\otimes\mathsf e)\); its vanishing and the injectivity of \(\mathcal Y\) with \(\mathsf e\neq0\) then force \(C\psi=0\) for every \(\psi\) in the domain of \(C\), the smooth functions of compact support in \(\zeta\neq0\).
```

**Section-2 step-4 alignment.** The proposal's section 2 step 4 (below) carried the same
compression and is revised to the same chain.

**Optional H3 cleanup (applied, recorded).** The H3 check in `s186_fock.py` had a redundant `or`
branch always true given the first conjunct. Cleaned to
`(n=1 term == Tr h) and (truncated Fock trace at N=20 != Tr h)`. The check name, the PASS count
(22) and all four controls are unchanged; the r2 output is byte-identical to the r1 output.
The original condition is quoted in Decisions Taken item 10.

**What did NOT change.** Every other payload line is byte-identical to r1 (verified by line
diff: r2 = r1 with line 11 replaced by the two lines above). No claim, classification, anchor,
label, bibliography entry or scope statement changed. The r1 artifacts (`payload_src_r1.tex`,
`appH-spliced-r1.tex`, `make186_r1.py`, `proposal-r1.md`, `review-r1.md`, `cert-r1.txt`,
`splice-r1.txt`, `verify-*-r1.txt`) are byte-untouched; all r2 artifacts have new filenames.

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

The frontier's `closable_now` condition is **not** met and is not claimed to be: no fluctuation
Fock structure *beyond* the item-182 `Y` is stated.

## Source reading

**digest + targeted reads.** The tree is permanently dirty, so `make_digest --check` is not
evidence of freshness; the pin was re-hashed directly instead.

**PRE pin re-verified BEFORE splicing** (this round's dispatch requirement):
`chapters/appH-microscopic-proofs.tex` is still sha1 `1dbd2a67bee8e43e82f7d1898491659d78e2a50b`,
1,138,995 B, 5,813 lines — the tree has not moved since r1; no re-anchoring was needed. The
generator's `pk.read(..., sha1=..., length=...)` asserts this on every run.

Read in full or over the stated ranges (carried from r1, re-checked at the anchor):

- `chapters/appH-microscopic-proofs.tex` — L10-30 (Problem A ledger label); L1320-1399 (item 182:
  quadratic fluctuations, `Y`, `K`, `h_fl`, `e`, the isometries, the standard subspace, Schur);
  L1396-1451 (item 183: `Theta`, `Theta^{-1}`, the six orders, the spread formula, the transfer
  identity, the input list at L1449); L1453-1479 (item 185 and the Missing step at L1474-1475,
  the anchor).
- `reports/graph/frontier.yaml` — the edge entry (r1).
- `proposals/185-a-rank4-hquad-specification/review-r2.md` — the ranked avenues (r1).
- `scripts/payload_kit.py` — `read`, `to_crlf_payload`, `escape_survival`, `GuardConfig`,
  `guards`, `positive_controls`, `check_payload`, `splice_before`, `splice_report`,
  `compile_cert` (re-read in full this round).
- `proposals/186-.../review-r1.md` — in full this round (the M1 finding and the two routes).

No file was unreadable. No full scan is claimed.

## Research and reasoning

### 1. The algebra, the bivector and the realization (unchanged from r1)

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

### 2. Reading (i), first half: uniqueness — established (step 4 REVISED in r2, per M1)

1. appH L1346 gives `[X_k, Y(psi (x) e)] = Y(X_k psi (x) e)`. On the fluctuations the matrices act
   by `delta_k = [X_k, .]`, so `Y^{-1} delta_k Y = X_k (x) 1`.
2. The commutator is bilinear, so for `B = sum_k a_k X_k` in `L`,
   `Y^{-1} ad_B Y = (sum_k a_k X_k) (x) 1 = B (x) 1`. **No density argument is needed** — this is
   pure bilinearity, which is why the step is exact rather than domain-limited.
3. Jacobi: `[delta_k, delta_l] = ad_{[X_k,X_l]} = ad_{i Theta_kl}`, and `Theta_kl in L`, so the
   transported commutator map is `i Theta_kl (x) 1`. This is appH L1433's first clause; it is
   derivable, and the derivation is step 2.
4. **Uniqueness (new in r1, justification corrected in r2).** Suppose
   `B_kl = sum_m b_kl^m X_m` with constant `b_kl^m` defines the same commutator map. Then
   `C := B_kl - i Theta_kl = sum_m (b_kl^m - i ell c_kl{}^m) X_m` satisfies `ad_C = 0` on the
   fluctuations: the derivation `ad_C` is the zero map on the Hermitian HS operators. Applied to
   the Hilbert--Schmidt operator `Y(psi (x) e)` (which lies in HS(H) because `Y` is unitary onto
   HS(H), appH L1342), this gives `[C, Y(psi (x) e)] = 0`. The transport relation, extended by
   bilinearity to `C` — the commutator is linear in its first argument over C and `Y` is linear in
   its first factor — rewrites it:
   `[C, Y(psi (x) e)] = sum_m a_m [X_m, Y(psi (x) e)] = sum_m a_m Y(X_m psi (x) e)
   = Y((sum_m a_m X_m psi) (x) e) = Y(C psi (x) e)`.
   Hence `Y(C psi (x) e) = 0`; since `Y` is injective and `e != 0` (a unit vector),
   `C psi = 0` for every `psi` in the domain of `C` — the smooth compactly supported functions in
   `zeta != 0`, the domain appH L1405 states is invariant under every `X_k`. Writing the
   realization out, the coefficients of `d_1 f` and `d_2 f` are `i ell (a_0 zeta_1 + a_1 zeta_2)`
   and `i ell (a_0 zeta_2 - a_1 zeta_1)` up to a common factor; since `f`, `d_1 f`, `d_2 f` take
   arbitrary independent jet values at any point of `zeta != 0`, all polynomial coefficients
   vanish: `a_0 = a_1 = 0` from the first two; then the coefficient of `f`,
   `-ell (a_2 zeta_1 + a_3 zeta_2)`, forces `a_2 = a_3 = 0`. Hence `C = 0` as an operator, and
   linear independence of `{X_m}` gives `b_kl^m = i ell c_kl{}^m` coefficientwise, i.e.
   `B_kl = i Theta_kl`.

Verified two ways in `s186_core.py`: block C collects the coefficients of `d_1 f`, `d_2 f`, `f` as
polynomials in `(zeta_1, zeta_2)` with **constant** coefficients and solves, finding only `c = 0`
(teeth: the single test function `g = 1` leaves `c_1` free, so the control fires); block D compares
`B_kl = sum_m b_m X_m` to `i Theta_kl` **coefficientwise in the basis `{X_m}`**, never by symbolic
`solve` (an earlier version used `solve` and produced spurious families, because `solve` treats the
`X_m` as invertible commutative symbols).

**Why route (b) and not route (a).** Route (a) (commutant) needs the fact that `C` commuting with
all of HS(H) forces `C = c*1` — true, but for an **unbounded** differential operator `C` this
requires a rank-one/domain mini-lemma the package does not currently state (the commutator must be
evaluated on `dom(C)` with the rank-one operators built from domain vectors), and it changes
payload line 13's final equation (`C = c*1` instead of `C f = 0`). Route (b) uses only appH
L1346, bilinearity, injectivity of `Y` and `e != 0`; it keeps the r1 hypothesis statement and
payload line 13 verbatim. Both routes are valid; (b) is the smaller, theorem-free edit.

### 3. Reading (i), second half: the inverse — bounded negative (unchanged from r1)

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

**Avenues explored, ranked (derivation-first, author directive 2026-11-20; unchanged from r1):**

1. **Adopt the factorwise joint functional calculus** `f(X_2,X_3) |-> f(X_2,X_3) (x) 1`. Success
   criterion: reading (i) becomes fully derived, and appH L1437 / L1440 become unconditional within
   the rank-4 construction. The only avenue whose expected output is a positive derivation-grade
   result for a named missing step. The r1 gatekeeper ruled its adoption is **inside the
   researcher's Decisions-Taken authority** (a scope clarification of the item-182 structure; no
   label change; spacetime emergent) and need not be queued for the author. **This payload does
   not adopt it** (posture kept per the r2 dispatch); adoption may be pursued in a later package.
2. **Prove the transport extends to the von Neumann algebra generated by `{X_2, X_3}`.** Would
   subsume avenue 1 but needs a domain/boundedness argument the manuscript does not currently make.
   Ranked below 1.
3. **Select the isometry data.** EXPLORED AND CLOSED (r1): appH L1469 records that the charge is
   independent of `upsilon |-> e_upsilon`. The isometry data does not gate this edge.
4. **A regulated trace.** appH L1450 already lists a regulated trace as not treated. Expected
   output: a consistency check, not a derivation. On the record at the bottom; not proposed.

### 4. Reading (ii): form forced, content not — established / conditional (unchanged from r1)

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

### 5. The two trace candidates — established (exact / model) (unchanged from r1)

- **Hilbert--Schmidt.** `Tr_HS(A (x) 1_K) = Tr_H(A) . dim K` (block G1, verified for finite
  matrix models with `dim K` up to 1000). The transferred charge `Y(K_0[H] (x) 1) Y^*` has
  `K`-factor the identity (appH L1437), so its HS trace is `Tr(K_0[H]) dim K` and `dim K = infinity`
  because `K = L^2(C, d^2 q)` (appH L1337). **Diverges — exact.** Teeth: a traceless `A` gives 0 at
  every `dim K` (G2-ctrl fires).
- **Fock.** On a `d`-dimensional one-particle model, the eigenvalues of `dGamma_F(h)` on `Sym^n`
  are `(n-k) a + k b` for `d = 2`, `k = 0..n`, so `Tr_{Sym^n} dGamma_F(h) = n(n+1)/2 Tr h`
  (block H1, checked `n = 1..6`). The sum over `n` diverges (H2); the `n = 1` term is `Tr h` (H3,
  cleaned this round — see Decisions Taken 10), so the Fock trace is **not** the one-particle
  trace. **This is a model computation, not a claim about the infinite-dimensional `h_fl`**; the
  payload labels it as such.
- **Non-multiplicativity.** `dGamma_F(a) dGamma_F(b) - dGamma_F(ab) = (a (x) b + b (x) a)|_{Sym^n}`
  (block I1, exact matrix identity, verified on `Sym^2` and `Sym^3`). It vanishes on `Sym^1`
  (I2-ctrl fires), so it is a genuine multi-particle effect, and it is present even for **scalar**
  operators because `dGamma_F(1) = N` (I4). A Fock-space charge built from products of lifted
  operators would need a **new** ordering datum beyond `o` and `S`.

### 6. Comparison with the original target (unchanged from r1)

The edge asked what the fluctuation Fock structure *forces or canonically selects* about the two
readings, or an honest bounded negative that *genuinely redirects*. Delivered:

- reading (i) first half: **derived and unique** (positive, derivation-grade; justification
  completed in r2);
- reading (i) second half: **bounded negative** with the hypothesis class named, the obstruction
  located (outside the Lie span), and the single missing datum identified (factorwise calculus);
- reading (ii): **form derived**, content shown not gated by the Fock structure or the isometry
  data (a redirection of the item-185 review's top avenue), two traces excluded by divergence, and
  a new ordering datum identified as the obstruction to a product-based Fock charge.

## Claim classification

**Unchanged from r1** (the M1 fix completes a justification; it changes no classification).

**Established (exact derivation / identity).**
- `[delta_k, delta_l] = ad_{i Theta_kl}` (Jacobi) and its transport `i Theta_kl (x) 1`, given
  appH L1346 and `Theta_kl in L`.
- Uniqueness of the coefficient matrix `B_kl = i Theta_kl` (faithfulness of the realization);
  the justification is now complete (r2 step 4 above).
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

One insertion, no deletion, no replacement of existing text. **Unchanged in structure from r1;
the payload source is the new file `payload_src_r2.tex`.**

**File.** `chapters/appH-microscopic-proofs.tex`

**Anchor (verified unique, count 1).** The two-line form

```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

Counts re-verified this round on the pinned file: the heading `\paragraph{Missing step.}` occurs
**9** times; the two-line form occurs **1** time. The generator asserts `pre.count(ANCHOR) == 1`
and `post.count(ANCHOR) == 1`, and this round adds an injected control proving the uniqueness
assertion fires on a duplicated anchor.

**Position.** The payload is inserted immediately **before** the anchor, after the item-185
paragraph's closer (appH L1472) and the blank line (L1473). `splice_before` asserts the anchor is
preceded by a CRLF blank line; this round adds an injected control proving that assertion fires
when the blank line is removed.

**Byte accounting** (`splice-r2.txt`).

```
PRE   sha1 1dbd2a67bee8e43e82f7d1898491659d78e2a50b  1138995 B
INS   sha1 4edbe0f1787f9512741c8ff45dd2fa6a891d754d  6882 B  CRLF=49
POST  sha1 115134448629be2e85bfa6c69df589a1913951b2  1145877 B
anchor PRE line 1474, POST line 1523
payload POST lines 1474-1522
```

`POST = PRE + 6882 B` exactly; asserted in the generator. The r2 payload is 385 B larger than the
r1 payload (6882 vs 6497), the M1 insertion.

**What is kept.** appH L1448-1451 (the item-183 status chain and input list) and L1453-1472 (the
item-185 paragraph) stay **verbatim**. The new paragraph records what is now derived *from* them
without editing them.

**Stale passages elsewhere.** None identified (unchanged from r1). The new paragraph does not
contradict appH L1449 or L1471; it narrows them.

**Payload source.** `proposals/186-a-rank4-two-readings-from-fock/payload_src_r2.tex` (6878 B
CRLF, 48 lines; sha1 `ac0fab52be59fd97fc36a4e26e936e676101eda1`), byte-identical to
`payload_src_r1.tex` except that r1 line 11 is replaced by the two M1 sentences quoted under
"Changes from round 1". The changed region (r2 payload lines 10-13):

```latex
The coefficient matrix is therefore not a choice.
If \(B_{kl}=\sum_mb_{kl}^mX_m\) with constant \(b_{kl}^m\) defines the same commutator map, then \(\mathrm{ad}_{B_{kl}-\mathrm i\hat\Theta_{kl}}=0\) on the fluctuations; applied to the Hilbert--Schmidt operator \(\mathcal Y(\psi\otimes\mathsf e)\), this gives \([C,\mathcal Y(\psi\otimes\mathsf e)]=0\) with \(C=B_{kl}-\mathrm i\hat\Theta_{kl}\).
The transport relation, extended by bilinearity to \(C\), rewrites this commutator as \(\mathcal Y(C\psi\otimes\mathsf e)\); its vanishing and the injectivity of \(\mathcal Y\) with \(\mathsf e\neq0\) then force \(C\psi=0\) for every \(\psi\) in the domain of \(C\), the smooth functions of compact support in \(\zeta\neq0\).
Writing the realization out, the coefficients of \(\partial_1f\) and of \(\partial_2f\) are \(a_0\zeta_1+a_1\zeta_2\) and \(a_0\zeta_2-a_1\zeta_1\) up to a common factor, and the first two force \(a_0=a_1=0\); the coefficient of \(f\) is then \(-\ell(a_2\zeta_1+a_3\zeta_2)\), which forces \(a_2=a_3=0\). The coordinates are linearly independent, so \(B_{kl}=\mathrm i\hat\Theta_{kl}\).
```

**Labels used.** `\ref{def:rhoD}` and `\ref{def:Uent}` (both confirmed with
`python scripts/label_index.py` in r1; the r2 cert re-confirms 0 undefined references and
0 multiply-defined). No new `\label`. No duplicate labels.

**Bibliography.** No new entry. The payload cites nothing.

## Verification scripts

All under `proposals/186-a-rank4-two-readings-from-fock/`. Run with `PYTHONIOENCODING=utf-8`.

| script | what it checks | result (r2) |
|---|---|---|
| `s186_core.py` | blocks A-F: structure constants, `Theta`, `Pf`, `Theta^{-1}`; the realization and commutator table; linear independence of `{X_0..X_3}`; uniqueness of the coefficient matrix (coefficientwise); the functional-calculus gap; the transport algebra with numpy | **26 PASS, 0 FAIL, 9 controls fired, 0 dead** (output byte-identical to r1) |
| `s186_fock.py` | blocks G-K: HS trace factorization and divergence; the Fock trace and its divergence; non-multiplicativity of `dGamma_F`; the modular normalization; the spread-formula consequences | **22 PASS, 0 FAIL, 4 controls fired, 0 dead** (output byte-identical to r1 after the H3 cleanup) |
| `patch_payload_r2.py` | builds `payload_src_r2.tex` from `payload_src_r1.tex`: asserts the r1 line 11 exactly once, asserts the new lines introduce no process words and no inline body over 90 B, writes CRLF/UTF-8/no BOM | ran clean |
| `make186_r2.py` | generator: PRE pin, payload load, escape-survival guard + injected control, M1 content pins, kit guards + 22 positive controls, anchor-uniqueness control, blank-line-join control, canonical splice, byte accounting, output content pin, splice report | all green (see reproduction pack) |
| `appH-spliced-r2.tex` | the spliced candidate (1145877 B) | — |
| `splice-r2.txt`, `cert-r2.txt`, `verify-core-r2.txt`, `verify-fock-r2.txt` | captured outputs | — |

### Reproduction pack

Run from the repository root.

```
set PYTHONIOENCODING=utf-8

python proposals/186-a-rank4-two-readings-from-fock/s186_core.py
  expect: "==== 26 PASS, 0 FAIL ===="  and  "controls: 9 fired, 0 dead"

python proposals/186-a-rank4-two-readings-from-fock/s186_fock.py
  expect: "==== 22 PASS, 0 FAIL ===="  and  "controls: 4 fired, 0 dead"

python proposals/186-a-rank4-two-readings-from-fock/make186_r2.py
  expect: "PRE    sha1 1dbd2a67bee8e43e82f7d1898491659d78e2a50b  1138995 B"
          "PAYLOAD source 6878 B -> CRLF 6882 B"
          "GUARD  escape survival: identical command multiset"
          "CTRL   escape-survival guard fires on a removed backslash"
          "GUARD  M1 content pins: fix present once, r1 fragment absent"
          "payload guards: CLEAN"
          22 lines "CTRL-FIRED ...", zero "CTRL-DEAD"
          "CTRL   anchor-uniqueness control fires on a duplicated anchor"
          "CTRL   blank-line-join control fires when the anchor loses its blank line"
          "POST   sha1 115134448629be2e85bfa6c69df589a1913951b2  1145877 B  (PRE + 6882 B)"
          "GUARD  anchor unique after splice"
          "GUARD  written spliced file matches POST and contains payload + anchor once"

python scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/gk186cert-r2" ^
  "chapters/appH-microscopic-proofs.tex=proposals/186-a-rank4-two-readings-from-fock/appH-spliced-r2.tex" ^
  --probe "applied to the Hilbert" ^
  --probe "rewrites this commutator as" ^
  --probe "The coefficient matrix is therefore not a choice"
  expect: "CERT PASS"
          "Overfull hbox: total 0, > 2.0pt 0, max 0.000pt"
          "undefined citations: 0, undefined references: 0, multiply defined: 0"
          each probe ": 1"
          "control (trailing space injected): git diff --check rc=2 -> FIRED"
```

The scratch dir must be outside the repository; `compile_cert` asserts this.

**Invariant outputs the gatekeeper should check first:** the 26/22 PASS counts with 0 dead
controls; `POST = PRE + 6882`; `Overfull hbox: total 0`; the three probes at 1; the two new
generator controls fired; the M1 content pin (`so the combination` absent from the payload).

## Decisions Taken

1. **Anchor: the two-line form** (unchanged from r1). `\paragraph{Missing step.}` occurs 9 times;
   the two-line form is unique (count 1). Rejected: the single-line sentence; appending to the
   item-183 paragraph; the Problem A ledger section (carries the status label).
2. **Scope of the payload** (unchanged from r1). Record the derived uniqueness, the located gap,
   the forced form, the trace obstructions and the new ordering datum. No label change; no claim
   that the Fock structure or the matrix dynamics selects `H_quad`.
3. **The factorwise functional calculus is not adopted** (posture kept in r2). The payload records
   it as the missing datum and says explicitly "do not adopt the factorwise functional calculus as
   a theorem". The r1 gatekeeper ruled its adoption is inside Decisions-Taken authority, not an
   AUTHOR-DECISION; the r2 dispatch directs keeping the non-adoption posture and deferring adoption
   to a later package. Rejected alternative: adopting it here, which would expand scope.
4. **`dim H = 2` relabelled as a model dimension** (unchanged from r1). The Fock-trace formula is
   a finite-dimensional model computation, not a claim about `h_fl`.
5. **`dGamma` convention fixed in `s186_fock.py`** (r1 Decision 5, confirmed correct by the r1
   gatekeeper — untouched in r2).
6. **The I2-ctrl premise was wrong and was replaced** (r1 Decision 6, confirmed correct by the r1
   gatekeeper — untouched in r2).
7. **Block D compares coefficientwise, never by `sp.solve`** (unchanged from r1).
8. **No `scratch/` use, no build inside the repository** (unchanged from r1). The r2 compile
   certificate ran in `C:/Users/redgi/AppData/Local/Temp/gk186cert-r2` and the kit removed the
   scratch trees.
9. **M1 route: (b), the Y-side route at the vector level** (new in r2). Chosen over (a) because it
   needs no new theorem (no commutant/irreducibility lemma for an unbounded operator), keeps the
   r1 hypothesis statement and payload line 13 verbatim, and is the smaller edit the review asks
   for. The inserted sentences are quoted under "Changes from round 1". Rejected: route (a), valid
   but larger and requiring a domain mini-lemma plus a rewrite of line 13's final equation.
10. **H3 cleanup applied** (optional, per the r2 dispatch). Before:
    `np.isclose(dGamma_diag(he, 1).sum(), tr_h) and not np.isclose(partials[0], tr_h * 1)
    or np.isclose(partials[0], tr_h)` — the `or` branch is always true given the first conjunct
    (and `partials[0] = Tr h` exactly, so the `not` conjunct was false and masked by the `or`).
    After: `np.isclose(dGamma_diag(he, 1).sum(), tr_h) and not np.isclose(partials[2], tr_h)` —
    the n=1 term is `Tr h` and the truncated Fock trace at N=20 (`210 Tr h`) is not. The check
    name, the PASS count (22) and all four controls are unchanged; the r2 output is byte-identical
    to the r1 output. Rejected: leaving the vacuous check in place (the gatekeeper called it
    cosmetic, but a check that passes for the wrong reason is a re-run hazard).
11. **PRE pin re-verified before splicing** (new in r2). The tree has not moved since r1
    (`1dbd2a67...`, 1,138,995 B, 5,813 lines); no re-anchoring. The generator re-asserts the pin
    on every run.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. The r2 change is a one- or two-sentence logic
fix inside an already-accepted package; it derives no new critical-path step, proposes no label
change, is not a new no-go, and changes no core definition/assumption/scope. The gatekeeper
decides.

## Status-label recommendation

Critical-path list re-derived from the current manuscript: Chapter 17 at the full-GR /
matrix-derived scope requires **A, B, C, D1, E, F, G-derived, N** (CLAUDE.md rule 1); the Problem A
ledger label at appH L15-17 reads "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
label. Completion: PROGRAMME CONDITIONAL."

**Affected labels: none.** Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No
label edit is made in the payload.

## Author decision needed

**None.** The r1 flag on the factorwise joint functional calculus was ruled by the r1 gatekeeper
to be inside the researcher's Decisions-Taken authority (a scope clarification of the item-182
structure; no label change; spacetime emergent) and need not be queued for the author. The r2
payload keeps the non-adoption posture ("do not adopt the factorwise functional calculus as a
theorem" in the closer); adoption may be pursued in a later package under that authority.

## Remaining open step

**For reading (i):** adopt or prove the factorwise joint functional calculus. Without it, appH
L1433's "the inverse of the coefficient matrix of this commutator map is `Theta^{-1} (x) 1`"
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
  selects `H_quad` within the admissible class.
- The payload must **not** be read as closing reading (i). Only its first half is derived; the
  second half is an explicitly bounded negative.
- The payload must **not** be read as a trace computation for the actual infinite-dimensional
  `h_fl`. The Fock-trace formula is labelled as a `d = 2` model computation.
- The M1 fix must **not** be read as a new result: it completes the justification of an already
  verified conclusion.

**What to re-check.**

1. **The M1 inserted step (the changed claim).** Re-derive: `ad_C = 0` on HS(H) (hypothesis)
   implies `[C, Y(psi (x) e)] = 0` (since `Y(psi (x) e) in HS(H)`); the transport relation
   appH L1346 extended by bilinearity gives `[C, Y(psi (x) e)] = Y(C psi (x) e)` (the commutator
   is linear in its first argument over C; `Y` is linear in its first factor); injectivity of `Y`
   and `e != 0` give `C psi = 0` on the domain. Then the coefficient collection (payload line 13,
   unchanged) forces `C = 0` and linear independence gives `B_kl = i Theta_kl`. Check the domain
   hypotheses: `Y` unitary onto HS(H) (appH L1342); the domain appH L1405 invariant under every
   `X_k`; `e` a unit vector (appH L1375-1376).
2. **The route choice.** Route (b) was chosen over (a); confirm no step of (b) silently uses a
   property of route (a) (no commutant theorem is invoked).
3. **The H3 change.** Before/after conditions quoted in Decisions Taken 10; the r2 output is
   byte-identical to r1 (22 PASS, 4 controls). Confirm the cleaned condition is true and has
   teeth.
4. **The probes.** The three probe strings are exact sentences from the payload (`applied to the
   Hilbert` is a prefix of `applied to the Hilbert--Schmidt operator`, chosen to avoid the en-dash
   rendering); if the integrator reflows the payload the probes must be updated.
5. **The anchor.** If another chain integrates into appH before this one, the two-line anchor may
   move. Re-verify `pre.count(ANCHOR) == 1` against the current tree; the generator asserts it.
6. **Byte accounting.** `POST = PRE + 6882`; the r2 payload is 385 B larger than r1 (the M1
   insertion); the r1 artifacts are byte-untouched.

**Files this package touches:** only `proposals/186-a-rank4-two-readings-from-fock/` (new r2
files; `s186_fock.py` edited per the recorded H3 cleanup). No file outside that folder was
created, modified, staged or committed. No git write command was run.