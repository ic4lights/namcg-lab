# Proposal 315-a-tree-four-leg-reflected-form, round 2

Addresses `review-r1.md` (VERDICT: ACCEPT WITH REQUIRED REVISIONS). Every finding is answered below.
Finding 1 is **rejected on the merits**, with the derivation and a machine witness; the remaining findings are
accepted and fixed. No manuscript file is touched by this round; all writes are inside this proposal folder.

## Result

**What round 2 establishes.** The r1 mathematics is unchanged and re-verified by an independent engine:

1. For the constant block, two real scalar components `u,v` outside the connection sector, a component-diagonal
   Gaussian (`C_uv = 0`) and first order in `V = A Σ_x W(x)²` with `W(x) = Σ_{y,z}B_x(y,z)u(y)v(z)`, the
   **connected** first-order four-point response splits exactly as
   `⟨V O⟩_G = D_c + ⟨V⟩_G⟨O⟩_G`, where `D_c` is the sum of the two-propagator classes and
   `⟨V⟩_G = A Σ_x tr(C_u K_x)` with `K_x = B_x C_v B_xᵀ`.
2. `⟨V⟩_G` is **not zero**. This is the substance of round 2 and it is the opposite of review-r1 Finding 1.
3. The `u`-channel connected response is exactly `2A Σ_x Σ_{six two-subsets}(C_uf_i)ᵀK_x(C_uf_j)C_u(f_k,f_l)`,
   and the mixed-channel connected response is exactly the four displayed terms.
4. Hence the connected first-order correction to the four-point function of `u` alone carries no irreducible
   four-leg term, and `V`'s genuine four-leg content sits in the mixed sector.

**What round 2 changes relative to r1.** Findings 2, 4, 5 and 8 are accepted and fixed. Findings 3, 6 and 7 are
record-level corrections, made here. Finding 1 is rejected: its premise `⟨V⟩_G = 0` is false, and adopting the
review's recommended snippet would have inserted the false sentence
`Since the covariance between \(u\) and \(v\) vanishes, \(\langle V\rangle_G=0\), so subtracting
\(\langle V\rangle_G\langle O\rangle_G\) removes nothing` into the manuscript. The r1 payload's *definition* and
*display* were correct; its L15 *wording* was ambiguous and invited exactly that misreading. Round 2 removes the
ambiguity by stating the closed form and the non-vanishing explicitly, and by adding a check that the
disconnected class is **accounted for** rather than dropped.

**What is still open.** Problem A is not advanced. Nothing here derives Assumption~\ref{ass:dictionary}, decides
a sign, restricts to the strict time-zero class, or treats the connection exchange.

## Target and status

- Problem: **Problem A: infrared dictionary**, `chapters/appH-microscopic-proofs.tex` L12-24, label `sec:status-A`.
- Ledger label, quoted verbatim from the problem-ledger appendix, L16-17:
  `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`
- Original target (`sec:ch17-done`, Problem A item 1): "Assumption~\ref{ass:dictionary} is derived, or the chains
  of the other items are re-derived without invoking it."
- Dependencies: package 311 (C10), recorded `AWAITING AUTHOR`, gates applicability to the physical
  transverse-scalar form. Upstream, route (b) sub-problem 2 (appH L3418-3422) requires the identification to hold
  "for the general (non-quadratic) matrix model before the composite metric is defined".
- This package attacks item 225's ranked avenue (1), "tree four-leg reflected form at `g²` on the strict
  time-zero class" (`reports/ledger.md`, "Open avenues (ranked)" line of the item-225 entry).
- Classification of the package as a whole: **PROGRAMME-CONDITIONAL** for anything physical; the identities
  themselves are **DERIVED** within their stated hypotheses.
- **No status, priority or completion label is changed, added or removed.** The generator asserts that all 17
  `Status:`/`Priority:`/`Completion:` lines are byte-identical PRE to POST.

Current critical-path list re-derived from `chapters/ch17-agenda.tex` and the problem-ledger appendix:
A, B, C, D1, E, F, G-derived, N required; H, I, J optional in their stated scopes. No discrepancy between the two
sources was found on the passages this package touches.

## Source reading

**Digest + targeted reads.** No full scan performed, and I do not claim one. Trigger 3(c) does not fire: this
round changes no existing definition, assumption, scope statement or status passage; it adds one self-contained
paragraph and the generator proves the 17 status lines byte-identical.

Read in full this round: `review-r1.md` (all 176 lines); `payload_src_r1.tex`; `verify_315.py` (in particular
`response()` L125-126, `_k2`/`reduction_u` L130-147, check B3 L193-203); `proposal-r1.md` L36-48 and
L310-340; `chapters/appH-microscopic-proofs.tex` L3405 anchor and its preceding paragraph, L3219 (`D` as the
resummed-propagator denominator), L3248 and L3289 (the "not treated" lists naming the connection exchange),
L7939-7952 (`\mathbb D_c`); `reports/ledger.md` L9828-9840 (the item-225 entry and its ranked avenues);
`scripts/payload_kit.py` (guards, `positive_controls`, `escape_survival`, `splice_before`, `compile_cert`).
Not read: the remainder of `chapters/`.

Pins re-hashed before use, not taken from any report: `chapters/appH-microscopic-proofs.tex` =
`de01b9aa30a04c9910d97ea5278af3b7749d3a50` / 1784406 B, matching the PRE pin the review used, so the tree has
not moved since r1.

## Research and reasoning

### R1. The disconnected class, by hand

`V = A Σ_x W(x)²` with `W(x) = Σ_{y,z}B_x(y,z)u(y)v(z)`. Then

    ⟨W(x)²⟩_G = Σ_{y,z} Σ_{y',z'} B_x(y,z) B_x(y',z') ⟨u(y)v(z)u(y')v(z')⟩_G .

With `C_uv = 0` the only non-vanishing Wick pairing of four fields is the two same-component one, so

    ⟨u(y)v(z)u(y')v(z')⟩_G = C_u(y,y') C_v(z,z') ,

and therefore

    ⟨W(x)²⟩_G = Σ_{y,y'} C_u(y,y') Σ_{z,z'} B_x(y,z) C_v(z,z') B_x(y',z')
              = Σ_{y,y'} C_u(y,y') (B_x C_v B_xᵀ)_{y y'}
              = tr(C_u K_x) ,

with `K_x = B_xC_vB_xᵀ` exactly as the payload defines it. Hence

    ⟨V⟩_G = A Σ_x tr(C_u K_x) ,

which is not zero in general. This is an elementary consequence of the payload's own hypotheses; no new input
is used.

The review's computation was

    A Σ_x Σ_{y,z} B_x(y,z) C_uv(y,z) ,

which is `⟨W(x)⟩_G`, not `⟨W(x)²⟩_G`. That expression *is* zero under `C_uv = 0` — the review computed it
correctly and then attached it to the wrong object. `V` is quadratic in `W`, so its Gaussian mean is the mean of
`W²`, i.e. a two-point contraction of `u` with `u` and of `v` with `v`, not a mixed `u`-`v` contraction.

### R2. Three independent confirmations that `⟨V⟩_G ≠ 0`

**(a) Enumeration, engine 1 (`verify_315_r2.py`, Section G).** All 105 perfect matchings of the eight fields are
enumerated with tagged slots and a four-way per-leg classification. Default system (`nu=3, nv=2, nx=2`, seed 61):

| check | value | relative error |
|---|---|---|
| G1 `⟨V⟩_G` enumerated vs `A Σ_x tr(C_uK_x)` | 3.9185498231e+01 = 3.9185498231e+01 | 1.81e-16 |
| G2 disconnected class vs `⟨V⟩_G⟨O⟩_G` | 6.2937402571e+03 = 6.2937402571e+03 | 5.06e-15 |
| G3 connected classes vs `2A·S6` | −2.8226759529e+03 = −2.8226759529e+03 | 5.48e-15 |
| G4 `⟨VO⟩_G − ⟨V⟩_G⟨O⟩_G` vs connected | 3.4710643041e+03 − 6.2937402571e+03 = −2.8226759529e+03 | exact |
| G6 disconnected share | `disc/⟨VO⟩_G = 1.8132` | — |
| G7 vertex self-pairings that are nonzero | 1 of 3 | — |

Off-default (`nu=3, nv=3, nx=1`, seed 62) gives G1 4.8970523537e+01 (rel 5.80e-16), G3 rel 1.36e-14,
`disc/⟨VO⟩_G = 0.4166`. In both systems `⟨V⟩_G` is an order-one nonzero number.

**(b) Enumeration, engine 2 (`diag_315_r2.py`).** A second, independently written engine (tagged-slot monomial
tables for `V` and for `O`, explicit `itertools`-free matching enumeration) reproduces the same three facts on
three further systems: `⟨V⟩_G` enumerated equals `A Σ_x tr(C_uK_x)` to rel 0.0 / 1.18e-16 / 7.06e-16 for
`(nu,nv,nx) = (2,2,1)`, `(3,3,1)`, `(3,2,2)` with values 8.4096829505, 60.103809004, 12.578462763; the
disconnected class equals `⟨V⟩_G⟨O⟩_G` to rel ≤ 3.83e-15; and `D_naive = ⟨VO⟩_G − ⟨V⟩_G⟨O⟩_G` equals the
enumerated connected part exactly.

**(c) The review's own measurement.** Review-r1 L43 reports that the self-contraction class equals
`A·(Σ_x tr(C_uK_x))·⟨O⟩_G` with rel err **0.0**. That expression *is* `⟨V⟩_G⟨O⟩_G`. The review simultaneously
asserts `⟨V⟩_G = 0`. Its own number refutes its conclusion.

**(d) r1's own code.** `verify_315.py` L125-126 defines `response(G,V,O) = ⟨VO⟩_G − ⟨V⟩_G⟨O⟩_G` and check B3
(L193-203) compares it against `reduction_u`, which already loops over `itertools.combinations(range(4),2)` —
**six** pairs. B3 passed at 1e-10 on three fresh leg sets. The naive subtraction can equal the six-pairing
connected formula only if the subtraction actually removes the disconnected class, i.e. only if `⟨V⟩_G ≠ 0`
(or the class vanishes, which the review measured at 11.5% of `⟨VO⟩_G` in its own run and which both engines
here measure at 0.42-16.5). So the r1 pack already contained the evidence against Finding 1.

**(e) Mutation witness.** `verify_315_r2.py --mutate` probe **M5** implements the review-r1 claim
`⟨V⟩_G = 0` literally: it sets the subtracted product to zero and asks whether `D_c` still equals the
enumerated connected part. It fails by rel **4.697e+00** (default) and **2.889e-01** (off-default) — the check
that the review's premise would break. Probe **M6** applies the closed form `A Σ_x tr(C_uK_x)` in a system with
`C_uv ≠ 0`, where it is invalid; it fails by rel 1.716e-03 / 4.846e-04, which localises the failure to the
premise `C_uv = 0` rather than to the algebra.

### R3. Consequence for the payload's definition and headline

Because `⟨V⟩_G ≠ 0`, the r1 definition `D := ⟨VO⟩_G − ⟨V⟩_G⟨O⟩_G` **is** the connected response, and the r1
display **does** equal the object it is defined to be. The review's blocking objection ("the display therefore
does not equal the object it is defined to be") does not hold. What was wrong in r1 was only L15: the clause
"the contraction class in which the two `u` legs of the vertex contract with each other is the class contributing
`⟨V⟩_G⟨O⟩_G`, which cancels" is (i) imprecise about *which* class (it is the class in which the two `u` legs
contract with each other **and** the two `v` legs with each other, and of the three self-pairings exactly one is
nonzero — check G7), and (ii) the word "cancels" invites the reading `⟨V⟩_G = 0`, which is false and which the
review took.

Round 2 therefore **keeps** the r1 definition and display and rewrites L15-L17 to state, in three sentences:
which self-pairing survives; that the resulting class is `⟨V⟩_G⟨O⟩_G`; that
`⟨V⟩_G = A Σ_x tr(C_uK_x)`; and that it is **not zero**, so the subtraction is doing real work. The headline is
stated about the connected response throughout ("Every **connected** surviving term …", "the **connected**
first-order correction …"), and the cancellation is nowhere asserted away.

**The reviewer's recommended snippet was not used.** Both the "smaller version" (review L156) and the
closed-form version (review L162) open with "Since the covariance between `u` and `v` vanishes,
`⟨V⟩_G = 0`, so subtracting `⟨V⟩_G⟨O⟩_G` removes nothing". The first clause is true, the second is false, and
the conclusion drawn from it is false. The dispatch asked me to decide between recording the closed form and
stating only that passing to the connected part removes it; I record the closed form **and** the non-vanishing,
because the "smaller version" as written cannot be used at all — it asserts something the engines refute at
1e-16. The generator carries a hard FORBID guard on `⟨V⟩_G = 0` with a control that fires, so the false
sentence cannot re-enter through this route.

### R4. Finding 2 (three vs six) — accepted, confirmed, fixed

The sum runs over the **six** choices of the two-subset `{i,j}` attached to `K_x`. Confirmed independently:
`2A·S3` (one attachment per three-partition) is off by rel 1.056e+00 / 1.751e+00 / 4.404e-01 in the three
`diag_315_r2.py` systems, and by 6.94e-01 / 6.64e-01 in `verify_315_r2.py` G5. `S6 ≠ 2·S3`: measured
`S6/S3 = −17.74`, `0.363`, `1.787`. r1's *code* was already six (`itertools.combinations(range(4),2)`); only
the prose said three. Fixed at L14.

### R5. Finding 5 (the coupling `A`) — accepted, fixed

`A` is nowhere tied to `g_YM²` or to a Hilbert-Schmidt normalisation, and with the manuscript's Moyal phase
`[e_p,e_k] = −2i sin((p∧k)/2)e_{p+k}` the kernel `B_x` is imaginary, so `A` is not `1/(2g_YM²) > 0`. r1's
"(exact)" attached to `V = AΣ_xW(x)²` invited that reading. Fixed by naming `A` as the constant relating `V` to
`Σ_xW(x)²` and stating that neither identity uses its value or sign, since it factors out of both. The "(exact)"
tags on the two *identities* (L14, L28) are kept — they are exact there. Guard `no-exact-on-A` forbids the r1
phrasing with a firing control.

### R6. Finding 4 (RESEARCHER-DECISION, the symbol `D`) — decided: rename to `D_c`

`D` is used at least three ways in appH L3140-3450: the resummed propagator denominator (defined L3219), `D_N`
(L3264, L3273-3274), and the spacetime dimension (L3294, L3309, L3314, L3356). The payload invokes the very
paragraph that defines the first. **Decision: `D_c`.** Reasons, in order:

1. It removes a fourth meaning of a bare `D` from the same range at zero semantic cost.
2. The subscript carries exactly the information Finding 1 was about — the object is *connected* — so the rename
   and the Finding-1 fix reinforce each other rather than being independent edits.
3. The alternatives collide: `R` and `R_a` are used in appH L3140-3450, the same range; `\mathcal{D}` is the
   manuscript's covariant derivative (`\mathcal{D}_\mu` at appH L7475-7476 and `ch10` L63).
4. `D^{(1)}_c` is redundant: "first-order" already appears in the defining sentence, and the superscript adds a
   second subscript-like decoration next to `_c`.
5. Plain `D_c` has no exact use in `chapters/**` or `frontmatter/**`. The single near-miss is `\mathbb D_c` at
   appH L7939-7952 (a gauge-covariant derivative, ~4500 lines away, in a different formalism, typographically
   distinct blackboard bold). This is recorded here so the gatekeeper can check it rather than discover it.

Applied consistently at L06, L08, L12, L16, L17, L18, L21, L28. The generator carries a symbol guard: **no bare
`D`** may occur in the payload (regex `(?<![A-Za-z\\])D(?![A-Za-z_{])`, matched zero times in the shipped
payload) and `D_c` must occur at least four times; both have firing controls.

### R7. Findings 3, 6, 7 — record-level, corrected here

**Finding 3 (the redirect).** Corrected. `reports/ledger.md`'s item-225 "Open avenues (ranked)" line reads:
"(1) tree four-leg reflected form at g^2 on the strict time-zero class; (2) four-linear form of Gamma^(4) with
two R_pi-reflected legs at g^4 (Widder per-q); (3) connection-fluctuation quartic term (delta(-Box) != 0);
(4) finite-N common regulator; (5) rho Hermiticity density step (no-go only)." So avenue (3) is the
connection-fluctuation **quartic** term with `δ(−□) ≠ 0`, not the connection exchange. The connection exchange —
the cubic scalar-connection coupling — is what items 220 and 221 name as **not treated** (appH L3248 and L3289,
both read this round) and is not on item 225's ranked list at all. The r1 sentence "which this package locates
but does not compute" is dropped: the package computes neither. The corrected wording is in "Remaining open
step" below and is aligned with it (Finding 6).

**Finding 6 (internal inconsistency).** The r1 "Redirection" paragraph named the mixed-channel sign and the
connection exchange; "Remaining open step" item 2 also named the `u`-channel sign bound. Both now name the same
three objects in the same order: the connection exchange, the restriction to the strict time-zero class, and the
sign question (both channels).

**Finding 7 (`M_x` vs `\mathcal M_x`).** Corrected. r1 Decision 4 said "`M_x` and `N_x` … are already taken at
appH L1990-1995 and L2659-2661". `N_x` is taken at L1990-1995; at L2659-2661 the symbol is `\mathcal M_x`, not
`M_x`. Immaterial to the payload, which uses neither. The corrected statement is carried in the r2 record.

**Finding 8 (dead code).** `verify_315.py` was **not** edited in place. A new file `verify_315_r2.py` was
written; its `_k2` is the single live branch `B[x] @ G.C[G.nu:, G.nu:] @ B[x].T` with the `if False else`
debris removed. The r1 docstring "the 3 complementary pairings" in `reduction_u` was also wrong (the loop is
over six) and is corrected to "SIX two-subsets"; a separate function `reduction_u_three` now implements the
wrong reading so that mutation M3 has a real target instead of a comment.

### R8. Comparison with the original target

The original target is the derivation of Assumption~\ref{ass:dictionary}, or the re-derivation of the other
chains without it. This package does neither. What it establishes is a structural fact about one object on
item 225's avenue (1): the first-order four-point response of the commutator-squared vertex, in the
single-component channel, is reducible — a sum of two-propagator products with the `v` loop closed at the
vertex — and its genuinely four-leg content is in the mixed channel. Avenue (1) is therefore **not** closed by
computing "the four-leg term of `V`" in the transverse-scalar channel; the avenue survives, re-scoped. The
review reached the same disposition ("Avenue (1) of item 225 survives, re-scoped") and I concur.

What round 2 adds to that disposition is one correction the review got wrong and one it did not have: the
disconnected class is `⟨V⟩_G⟨O⟩_G` with `⟨V⟩_G = A Σ_x tr(C_uK_x) ≠ 0`, so (i) the subtraction in the
definition is load-bearing, and (ii) avenue (5) on the review's list — whether that term is absorbed into a
renormalised `C_u` — is a real question with a concrete object, not a formality.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | `⟨V⟩_G = A Σ_x tr(C_uK_x)` under `C_uv = 0`, `V = AΣ_xW(x)²`, `W` bilinear | **established** (hand derivation R1 + two enumeration engines, rel ≤ 7.1e-16) |
| 2 | `⟨V⟩_G` is not zero in general | **established** as a statement about the closed form; **unresolved** whether it vanishes for the physical `C_u`, `B_x` |
| 3 | `⟨VO⟩_G = D_c + ⟨V⟩_G⟨O⟩_G`, `D_c` = the two-propagator classes | **established** (exact enumeration, 105 matchings; rel ≤ 5.5e-15) |
| 4 | `u`-channel `D_c = 2A Σ_x Σ_{six}(C_uf_i)ᵀK_x(C_uf_j)C_u(f_k,f_l)` | **established** (rel 5.48e-15 default, 1.36e-14 off-default; coefficient 2 fitted independently to 14 digits) |
| 5 | Mixed-channel `D_c` = the four displayed terms | **established** (rel 1.02e-14 default, 1.78e-14 off-default) |
| 6 | No irreducible four-leg term in the `u` channel at this order; `V`'s four-leg content is mixed | **established** within the stated hypotheses (constant block, two components, `C_uv=0`, first order) |
| 7 | `C_uv = 0` is required; the identities fail otherwise | **established** as a tooth (rel 9.9e-03 default, 2.9e-03 off-default under mutation M4) |
| 8 | Sign, positivity, restriction to the strict time-zero class | **not claimed** — the payload's scope sentence says so explicitly |
| 9 | Applicability to the physical transverse-scalar four-point function | **PROGRAMME-CONDITIONAL** on package 311 |
| 10 | The connection exchange produces / does not produce a four-leg term | **unresolved** — not computed here |
| 11 | Whether `A(Σ_x tr C_uK_x)⟨O⟩_G` is absorbed into a renormalised `C_u` | **unresolved** |
| 12 | Review-r1 Finding 1's premise `⟨V⟩_G = 0` | **false** (R1, R2a-e) |

No citation is used anywhere in the payload; `scripts/citecheck.py` was not run and no `.bib` file is touched.
No literature was consulted this round.

## Proposed changes

One file, one insertion. **No existing sentence, equation, definition or label is changed or removed.**

### `chapters/appH-microscopic-proofs.tex`

**Anchor** (occurs once, verified by the generator; PRE line 3405):

```
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

The payload is spliced **before** it, i.e. immediately after the item-225 paragraph, whose last two lines
(`...beyond the two-point function the reconstruction remains an input.` / `They do not derive
Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.`) the generator pins as the
preceding-paragraph provenance. The Missing-step paragraph and everything after it are **kept unchanged**.

**Supersession.** The r1 payload block was never integrated (`three complementary pairings` and the r1 opening
sentence both occur 0 times in the current `appH`; `which cancels` occurs twice, in unrelated paragraphs). The
r2 payload supersedes it in full. The sentence-level diff r1 -> r2 is: L04 (the `A` convention, Finding 5),
L06/L08/L10/L12/L21 (`D` -> `D_c`, Finding 4), L14 (six, Finding 2), L15-L16 split and rewritten (Finding 1,
in the direction R3 above), L16 (scoped to the connected part), L28 (the mixed-channel disconnected class named),
L30 (`and the class decomposition` added to the scope sentence). L01-L03, L05, L07-L09, L11, L13, L17-L20,
L22-L27, L29, L31-L32 of r2 are the r1 lines, modulo the `D_c` rename.

```latex
\paragraph{The first-order four-point response of the commutator-squared vertex at the constant block (exact reduction; not closure).}
Keep the setting of the paragraph on the rotation positivity of the one-loop two-point function on the time-zero fields: two real scalar components \(u\) and \(v\) outside the connection sector, each with the weight \(\mathrm e^{-S_2}\) and the same \(m\), and the vertex \(V\) there.
Each component carries that weight with no cross term, so the Gaussian covariance is component diagonal and the covariance between \(u\) and \(v\) vanishes.
The Moyal product is bilinear, so \(W(x)\) is bilinear in \(u\) and \(v\); write \(W(x)=\sum_{y,z}B_x(y,z)\,u(y)v(z)\) for the vertex slice at \(x\), and let \(A\) be the constant relating \(V\) to \(\sum_xW(x)^2\), so that \(V=A\sum_xW(x)^2\); the value and the sign of \(A\) depend on the normalisation chosen for the vertex, and neither identity below uses them, since \(A\) factors out of both.
The vertex carries exactly two legs of \(u\) and two of \(v\), so in every contraction of \(V\) with a product of \(u\) fields the two \(v\) legs close into a loop and the vertex reaches the external legs only through its two \(u\) legs.
With \(C_u\) the covariance of \(u\), the \(v\) loop closed at the vertex and \(D_c\) the connected first-order response,
\[
K_x=B_x\,C_v\,B_x^{\mathsf T},\qquad D_c:=\langle V\,O\rangle_G-\langle V\rangle_G\langle O\rangle_G ,
\]
and for four smeared \(u\) fields \(O=u(f_1)u(f_2)u(f_3)u(f_4)\) the connected response is
\[
D_c=2A\sum_x\sum_{\{i,j\}\mid\{k,l\}}(C_uf_i)^{\mathsf T}K_x(C_uf_j)\,C_u(f_k,f_l) ,
\]
the inner sum over the six choices of the pair \(\{i,j\}\) attached to \(K_x\), its complement being \(\{k,l\}\); this is an identity and not an approximation (exact).
The factor \(2\) is the two orderings of the two factors of \(W^2\).
Of the three ways of pairing the four legs of the vertex among themselves, the two that pair a \(u\) leg with a \(v\) leg vanish, and the remaining one leaves the vertex disconnected from the external legs; that class is \(\langle V\rangle_G\langle O\rangle_G\), and the second term of \(D_c\) is exactly its removal.
Here \(\langle V\rangle_G=A\sum_x\operatorname{tr}\left(C_uK_x\right)\), which is not zero, so the subtraction is what makes \(D_c\) the connected response and not a restatement of \(\langle V\,O\rangle_G\).
Every connected surviving term is a product of exactly two propagators of \(u\) with a \(v\) loop closed at the vertex, and \(D_c\) is linear in \(C_v\), so the connected first-order correction to the four-point function of \(u\) alone carries no irreducible four-leg term.
Of the four-point functions of \(u\) and \(v\), the channel with two legs of each is the only one in which all four legs of \(V\) reach external legs.
With \(P_x(f,g)=(C_uf)^{\mathsf T}B_x(C_vg)\) and \(O=u(f_1)u(f_2)v(g_1)v(g_2)\),
\[
\begin{aligned}
D_c=2A\sum_x\Bigl[\,&P_x(f_1,g_1)P_x(f_2,g_2)+P_x(f_1,g_2)P_x(f_2,g_1)\\
&+C_u(f_1,f_2)\,(C_vg_1)^{\mathsf T}B_x^{\mathsf T}C_uB_x\,(C_vg_2)\\
&+C_v(g_1,g_2)\,(C_uf_1)^{\mathsf T}K_x\,(C_uf_2)\Bigr] ,
\end{aligned}
\]
again an identity (exact); here the single disconnected class is again \(\langle V\rangle_G\langle O\rangle_G\), with \(\langle V\rangle_G\) as above and \(\langle O\rangle_G=C_u(f_1,f_2)C_v(g_1,g_2)\), the Gaussian part of that mixed four-point function being its single same-component pairing, since the covariance between \(u\) and \(v\) vanishes.
So at this order the commutator-squared term enters the single-component four-point reflected form only through products of two propagators of \(u\), and its genuine four-leg content sits in the mixed sector.
These statements are for the constant block, the two scalar components, the component-diagonal Gaussian, and first order in \(V\), with both identities and the class decomposition checked by exact enumeration of the Wick pairings.
They do not determine the sign of either response, do not restrict the four legs to the time-zero fields of the half-space, and do not treat the connection exchange, the higher chaoses or the interacting measure.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

The only `\ref` is `ass:dictionary`, verified present in `payload_kit.chapter_labels()`. No `\label`, no `\cite`.

**Stale passages elsewhere.** None. The r1 payload was never integrated, and no other manuscript passage states
anything this paragraph contradicts: appH L3248 and L3289 list "the four-leg term of `V` on the time-zero
fields" as not treated, which this paragraph narrows (the `u`-channel term is reducible) without contradicting
(the connection exchange and the time-zero restriction remain untreated, as the scope sentence says).

**Ledger wording for the integrator**, with Findings 1 and 3 corrected against the review's version:

> Item 226, package 315. Problem A, avenue (1) of item 225 (`reports/ledger.md`, "Open avenues" line).
> Established (DERIVED; constant block, two scalar components outside the connection sector, component-diagonal
> Gaussian, first order in `V = A Σ_x W(x)²`): the **connected** first-order four-point response of the
> commutator-squared vertex is, in the single-component channel, exactly `2A Σ_x Σ_{six two-subsets}
> (C_uf_i)ᵀK_x(C_uf_j)C_u(f_k,f_l)` with `K_x = B_xC_vB_xᵀ`, and its genuine four-leg content sits in the mixed
> channel. The single disconnected class is `⟨V⟩_G⟨O⟩_G` with **`⟨V⟩_G = A Σ_x tr(C_uK_x) ≠ 0`** (verified to
> 7.1e-16 by two enumeration engines), so the subtraction in `D_c := ⟨VO⟩_G − ⟨V⟩_G⟨O⟩_G` is load-bearing and
> the disconnected part is removed, not negligible; it is a constant times the free four-point form, i.e. a
> first-order renormalisation of the Gaussian four-point coupling, not an irreducible four-leg structure. No
> sign, no positivity, no restriction to the strict time-zero class, no connection exchange. Applicability to
> the physical transverse-scalar form is PROGRAMME-CONDITIONAL on package 311. Problem A remains
> OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; no label changed.

(The review's version of this entry says "Because `⟨V⟩_G = 0`, the object `⟨VO⟩_G − ⟨V⟩_G⟨O⟩_G` retains the
disconnected class … it … is removed by passing to the connected part." The first clause is false and the last
is backwards: the class is removed **by** that subtraction. Do not carry the review's wording forward.)

## Verification scripts

All scripts live in `proposals/315-a-tree-four-leg-reflected-form/` and run from the repository root with `-I`.
Saved outputs are in the same folder.

| script | sha1 (before this round's last edits) | checks |
|---|---|---|
| `verify_315_r2.py` | `b88270ae2815c27b5fbd02c8506e3b0ed2f322e3` | A-F carried from r1 with `_k2` debris removed and docstrings corrected; new Section G (G1-G11) on the class decomposition; `--mutate` mode M1-M6 |
| `diag_315_r2.py` | `aedea6c3e82ebe0228334b3e58638c1dd0445656` | independent second engine: tagged-slot monomial enumeration, three systems |
| `make_payload_r2.py` | `29dc661c58f0e7eaa209c1739739d2a778ffe238` | PRE pin, anchor uniqueness + provenance, payload_kit guards + controls, escape survival, splice, 8 custom guards each with a firing control, 17 REQUIRE strings, 11 FORBID regexes, ref resolution |
| `cert_r2.py` | `d24b421d8f8f1eca93447a542762593d72a35e62` | two out-of-repo builds (PRE baseline and POST) via `payload_kit.compile_cert`, overfull census, probes |
| `payload_src_r2.tex` | `9ff40cbc9242f4e2ebf0296b48c03dd127bb5036` | the payload source (LF; the generator converts to CRLF) |
| `appH-spliced-r2.tex` | `bffa15351cd70cd655228fd6c3235da0253a1972` | the POST file, 1788675 B |

`payload_src_r1.tex` (`3a29c33513b6cd7e2789f79509b7d7b8fd85f882`), `proposal-r1.md`
(`e3dc99801e14cb6490a37d3da7cced04b9f39839`), `verify_315.py`
(`18cffb7ca2af44c31acaff80687e7e23aa550926`) and `make_payload_r1.py`
(`d97f05de0c93969649492f080d9bd98df3123c41`) were **not** edited in place; their hashes above are the
post-round hashes and are unchanged from r1.

### Reproduction pack

```
cd <repo root>
python -I scripts/payload_kit.py selftest
python -I proposals/315-a-tree-four-leg-reflected-form/verify_315_r2.py
python -I proposals/315-a-tree-four-leg-reflected-form/verify_315_r2.py --offdef
python -I proposals/315-a-tree-four-leg-reflected-form/verify_315_r2.py --mutate
python -I proposals/315-a-tree-four-leg-reflected-form/verify_315_r2.py --mutate --offdef
python -I proposals/315-a-tree-four-leg-reflected-form/diag_315_r2.py
python -I proposals/315-a-tree-four-leg-reflected-form/make_payload_r2.py
python -I proposals/315-a-tree-four-leg-reflected-form/cert_r2.py
```

Expected invariant output (saved copies: `out-verify-r2-default.txt`, `out-verify-r2-offdef.txt`,
`out-mutate-r2.txt`, `out-mutate-r2-offdef.txt`, `out-diag-r2.txt`, `out-generator-r2.txt`, `cert_r2.out`):

```
selftest                          SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
verify default                    ALL PASS (33/33)
verify offdef                     ALL PASS (33/33)
mutate default                    MUTATIONS ALL CAUGHT (6/6)   rc=0
mutate offdef                     MUTATIONS ALL CAUGHT (6/6)   rc=0
diag                              <V>_G enumerated == A sum_x tr(Cu Kx), rel 0.000e+00 / 1.182e-16 / 7.061e-16
                                  2A*S6 == D_conn, rel 5.648e-15 / 1.094e-14 / 1.433e-14
                                  2A*S3 off by rel 1.056e+00 / 1.751e+00 / 4.404e-01
```

Key numeric invariants, default system (`nu=3, nv=2, nx=2`, seed 61) and off-default (`nu=3, nv=3, nx=1`, seed 62):

```
G1  <V>_G enumerated == A sum_x tr(Cu Kx)     3.9185498231e+01  rel 1.81e-16   |  4.8970523537e+01  rel 5.80e-16
G2  disc class == <V>_G <O>_G                 6.2937402571e+03  rel 5.06e-15   | -3.8265915095e+04  rel 1.90e-15
G3  conn classes == 2A*S6                     -2.8226759529e+03 rel 5.48e-15   | -5.3597878394e+04  rel 1.36e-14
G5  tooth 2A*S3 != conn                       rel 6.94e-01                  |  rel 6.64e-01
G7  tooth exactly one of three self-pairings  1 of 3                       |  1 of 3
G9  mixed conn == four-term display           rel 1.02e-14                  |  rel 1.78e-14
G10 mixed disc == <V>_G <O>_G                 rel 1.65e-15                  |  rel 2.33e-15
B2  fitted coefficient                        2.00000000000000             |  2.00000000000002
M3  three partitions instead of six           rel 1.999e+00                |  rel 1.582e-01
M4  premise violated, C_uv != 0               rel 9.931e-03                |  rel 2.932e-03
M5  review-r1 claim <V>_G = 0                 rel 4.697e+00                |  rel 2.889e-01
M6  <V>_G closed form with C_uv != 0          rel 1.716e-03                |  rel 4.846e-04
```

Generator output (`out-generator-r2.txt`):

```
payload guards: CLEAN   (+ 22 kit CTRL-FIRED lines, escape-tail and inline-split among them)
escape survival: OK (47 backslash commands)
PRE   chapters/appH-microscopic-proofs.tex sha1 de01b9aa30a04c9910d97ea5278af3b7749d3a50  1784406 B
anchor count 1, PRE line 3405, preceded by the item-225 paragraph (PRE line 3370)
anchor PRE line 3405, POST line 3438; payload POST lines 3405-3437
GUARD status=True crlf=True nolabel=True closer=True accounting=True slice=True scope=True symbol=True
21 further CTRL-FIRED lines: 8 custom guards (status-line, bare-lf, new-label, single-closer,
  byte-accounting, slice, bare-D, symbol-count), the 11 FORBID regexes, and require-count(17)
  plus require-presence(17).  43 CTRL-FIRED lines in total, all firing.
status lines byte-identical PRE to POST: 17
refs resolved: ['ass:dictionary']      cites: []
INS   sha1 53e6f226d77e5a751f79245955e269060e68a03b  4269 B  CRLF=33
POST  chapters/appH-microscopic-proofs.tex sha1 bffa15351cd70cd655228fd6c3235da0253a1972  1788675 B
GENERATOR OK
```

Compile certificate (`cert_r2.out`), both builds out-of-repo at `%TEMP%\namcg-315-r2-scratch`, scratch removed:

```
PRE  (unmodified appH)  rc=[0,0,0,0]  0 undefined cit, 0 undefined ref, 0 multiply defined
                        0 bibtex Warning--   Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
                        Output written: 704 pages   CERT PASS
POST (spliced appH bffa1535..., 1788675 B)  rc=[0,0,0,0]
                        0 undefined cit, 0 undefined ref, 0 multiply defined
                        0 bibtex Warning--   Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
                        Output written: 706 pages   CERT PASS
right margin: Overfull >2pt PRE 0, POST 0, added 0        <-- the specific check the review asked for
throwaway repo: git diff --check rc=0, control (trailing space injected) rc=2 -> FIRED
probe 'exact reduction; not closure': 1
probe 'the six choices of the pair': 1
probe 'which is not zero': 2
probe 'checked by exact enumeration of the Wick pairings': 1
probe 'do not restrict the four legs': 1
CERT-R2 PASS
```

The right margin is checked by building the *whole* book twice out of repo, so the census covers every page,
not only the new paragraph: **0 Overfull \hbox above 2pt in both builds**, i.e. the longer corrected clause adds
none. `git diff --check` runs in a throwaway repository outside `namcg-lab@gpu` (`payload_kit.compile_cert`
initialises it there); no git write command touches the manuscript repository.

## Decisions Taken

1. **Finding 1: rejected, not accommodated.** The review's premise `⟨V⟩_G = 0` is false. Reasons: hand
   derivation R1; two enumeration engines; the review's own `A(Σ_x tr C_uK_x)⟨O⟩_G` measurement; r1's own
   passing check B3. Rejected alternative: following the recommended snippet. It would insert a false sentence
   into the manuscript, and the dispatch's instruction not to "assert the cancellation away" cuts both ways —
   asserting a *non*-cancellation that is equally false would be the same error. The payload instead records the
   closed form and the non-vanishing.
2. **Finding 1 sub-decision: record the closed form, not just "removed by passing to the connected part".** The
   dispatch offered the reviewer's smaller version as the recommendation; that version asserts `⟨V⟩_G = 0` and
   cannot be used. The closed form is verified to 7.1e-16 by two engines, so recording it costs nothing and
   closes avenue (5) as a concrete object.
3. **Finding 4: rename `D` -> `D_c`** (reasons R6). Rejected: keeping `D` with a clause (a fourth meaning in the
   same range, and the payload opens by invoking that very paragraph); `R` (collides with `R`/`R_a` at
   appH L3140-3450); `\mathcal{D}` (the manuscript's covariant derivative); `D^{(1)}_c` (redundant with the
   words "first-order" in the same sentence).
4. **Finding 8: new file, not an in-place edit.** `verify_315_r2.py` replaces `verify_315.py`; both hashes
   recorded. Same discipline applied to `payload_src_r2.tex`, `make_payload_r2.py`, `proposal-r2.md`.
5. **The r1 check "the disconnected part is accounted for rather than silently dropped" is implemented as G4**
   (`⟨VO⟩_G − ⟨V⟩_G⟨O⟩_G` equals the enumerated connected part *and* the subtracted term equals the enumerated
   disconnected part, separately), plus G6 (the disconnected share is reported, not hidden) and mutation M5 (the
   review's "removes nothing" reading fails the check).
6. **G8 was narrowed after a first draft over-claimed it.** `disc == ⟨V⟩_G⟨O⟩_G` is a tautology given how the
   class is defined: it still holds at rel 1.33e-14 with `C_uv ≠ 0`. G8 therefore tests only the two
   premise-sensitive claims — the `⟨V⟩_G` closed form (rel 5.15e-05 under `C_uv ≠ 0`) and the six-subset
   identity (rel 9.59e-04) — and says in its own label that G2 stays exact by construction. Mutation M6 was
   likewise re-aimed: the first version compared two quantities both taken at `C_uv = 0` and so missed; it now
   compares the closed form against the enumerated mean at `C_uv ≠ 0` and fires.
7. **Ledger wording is supplied corrected, not copied.** The review's entry repeats `⟨V⟩_G = 0` and reverses
   which object removes the class; both are fixed in the entry above.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. Nothing is derived that closes a critical-path problem; the
payload adds one paragraph of exact algebra inside a stated scope; no status, priority or completion label
changes; no dependency is made optional (M5 does not fire); no definition or assumption of the core is altered,
so this is not a `STRUCTURAL` package.

## Status-label recommendation

Critical-path list re-derived from `chapters/ch17-agenda.tex` and the problem-ledger appendix: **A, B, C, D1, E,
F, G-derived, N** required; H, I, J optional. This package touches only Problem A.

**No label change is recommended.** Problem A remains
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` The
payload states no closure and the generator proves all 17 status lines byte-identical PRE to POST.

## Author decision needed

**None.** Finding 4 was a RESEARCHER-DECISION and is resolved in "Decisions Taken" 3. The remaining choices
(which avenue to attack next, whether to pursue the connection exchange) are dispatch-level and are ranked below;
none changes a label, a scope statement or a core assumption.

## Remaining open step

To close avenue (1) of item 225 **as originally stated** — the tree-level four-leg reflected form at order
`g_YM²` on the strict time-zero class — and, beyond it, the original Problem A target, the following are still
needed. Ranked derivation-first, per the author directive of 2026-11-20: avenues whose success criterion is
positive derivation-grade data for a named missing step come first.

1. **The connection exchange** — the cubic scalar-connection coupling, named as not treated at appH L3248 and
   L3289. On this package's own argument it is the *only* tree-level source at order `g²` that can produce an
   irreducible four-leg term in the single-component channel, so it is the one avenue whose success criterion is
   a positive output for the named gap ("the four-leg term of `V` on the time-zero fields"). **Not** ledger
   avenue (3); see R7.
2. **Restrict both identities to the strict time-zero class of `R_a`.** The identities are stated for
   unrestricted legs. On that class the `u`-channel correction becomes a quartic form in reflected and
   unreflected two-point kernels with the `K_x` insertion. Needed to close avenue (1) as stated; the output is a
   derived formula, not a bound.
3. **Decide the signs.** `u` channel: bound the two-propagator sum by the Gaussian four-point form (a
   relative-bound question of the type of item 220's "h2 proper"). Mixed channel: compare
   `C_u(f_1,f_2)C_v(g_1,g_2)` against the four displayed terms — this is where `V`'s genuine four-leg content
   lives.
4. **The disconnected term as a coupling renormalisation.** Whether `A(Σ_x tr C_uK_x)⟨O⟩_G` is absorbed into a
   renormalised `C_u` decides how the reflected form is compared at this order. The object is now explicit, so
   this is a well-posed question rather than a formality.
5. *(record only, not proposed as the next package while 1-4 are open)* Higher order in `V`, higher chaoses,
   the interacting measure. Outside this package's scope by construction, and none of them can return a positive
   four-leg term for the order-`g²` single-component channel without first passing through 1.

Upstream gating: route (b) sub-problem 2 (appH L3418-3422) requires the identification to hold "for the general
(non-quadratic) matrix model before the composite metric is defined". What transfers from this package there is
structural — which sector to test first: the first non-Gaussian four-point object in the transverse-scalar sector
is reducible in the single-component channel and genuinely four-leg in the mixed sector. The identification
itself is not advanced.

## Special instructions for the gatekeeper

- **Re-derive `⟨V⟩_G` before anything else.** It is the one place where this round contradicts an accepted
  review. The claim is a two-line Wick computation (R1); the engines are corroborating, not load-bearing. If the
  hand derivation is wrong, the whole round is wrong and should be rejected.
- **Do not restore the review's snippet.** The string `⟨V⟩_G = 0` is forbidden by the generator with a firing
  control; if it appears in any accepted text, the payload has been corrupted.
- **Scope limits.** The payload must not be read as a positivity result, a sign result, a closure, a treatment
  of the strict time-zero class, or a computation of the connection exchange. Its scope sentence says so; check
  that no sentence contradicts it. In particular `⟨V⟩_G ≠ 0` is a statement about the closed form in general,
  **not** a claim that it is nonzero for the physical covariance.
- **Re-check the `D_c` collision scan.** I found no exact use of `D_c` in `chapters/**` or `frontmatter/**`; the
  near-miss is `\mathbb D_c` at appH L7939-7952. Confirm, or reject the rename.
- **Re-run the certificate.** `cert_r2.py` builds the book twice (PRE baseline and POST) so the 0-Overfull
  result is a comparison, not an absolute. The POST hash must be `bffa15351cd70cd655228fd6c3235da0253a1972` /
  1788675 B against a PRE of `de01b9aa30a04c9910d97ea5278af3b7749d3a50` / 1784406 B; if the tree has moved,
  re-anchor on the two-line Missing-step opener and expect a different POST.
- **Not verified, stated plainly.** `scripts/build_check.py` was not run (it writes to the repository and
  restores the tracked PDF); the out-of-repo certificate is the substitute. `scripts/citecheck.py` was not run:
  no `.bib` file is touched and the payload contains no `\cite`. `scripts/label_index.py` was not run: the
  single `\ref{ass:dictionary}` was resolved against `payload_kit.chapter_labels()`. No literature was consulted
  and no citation is made. I did not perform a full scan of `chapters/` and do not claim one.
- One deviation to note: the FORBID guard for the false `⟨V⟩_G = 0` reading is the regex
  `\\langle V\\rangle_G=0`, which is specific to the LaTeX form; a differently spaced rendering of the same
  claim would not be caught by that guard alone, though the REQUIRE guard on
  `which is not zero, so the subtraction is what makes \(D_c\) the connected response` would fail if the
  sentence were replaced.