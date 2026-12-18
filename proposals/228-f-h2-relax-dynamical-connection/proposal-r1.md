# Proposal 228-f-h2-relax-dynamical-connection, round 1

## Result

**The H2-relaxed computation was carried out and it yields the BOUNDED-NO-GO branch.**
With the internal connection `A_mu` dynamical rather than frozen, the one-loop action of the
condensate sector gains **no** term containing a derivative of the condensate with an
`LUV^4`, `LUV^2` or `ln LUV` coefficient, and **no** new curvature term of either the scaffold
`g^(0)` or the composite metric `g`. The reason is exact and structural, not an estimate:

1. `eq:Smicro` (ch03 L220-228) contains **no kinetic term for `A_mu`**. `A` enters only through
   `D_mu Phi = d_mu Phi - i A_mu Phi` (ch03 L214-217), and it enters **algebraically**. Its
   "equation of motion" is the current-conservation identity `eq:gauge-eom` (ch03 L317-327), a
   Noether second-theorem identity, not a wave equation. appH L5095 itself calls `A_mu`
   **auxiliary**. Hence "integrating out `A`" is an **exact Gaussian (Schur-complement)
   elimination**, not an independent heat-kernel sector.
2. Expanding `Phi = Phibar + P`, `A = Abar + a` with `Phibar = (v+sigma) I`, the quadratic
   action splits into blocks (Section B, verified symbolically):
   - `O_a = r^2 * Tr(a^dag a)` with `r = v + sigma` — **derivative-free, curvature-free, two
     powers of `Phibar`**;
   - the `a`-(d `phi`) mixing block carries **exactly one power** of `Phibar`, i.e. `B ~ r * (d phi)`;
   - the `phi`-block is the **baseline** operator `-g^(0)munu Dbar_mu Dbar_nu + E(Phibar)`.
3. The Schur complement `B^T O_a^{-1} B ~ r^2 / r^2` is therefore **independent of `v` and of
   `sigma` identically** (checks B4, B5, F1). The condensate dependence cancels exactly between
   the mixing block (1 power) and the `a`-block (2 powers).
4. The `a`-determinant itself, `(1/2) Tr ln O_a` with `O_a = r(x)^2 * 1`, has **no principal
   symbol**: its proper-time integral is `ln(1/a) + F(b, m^2) + o(1)` with `F` finite, so the
   only `LUV`-growing piece is a `ln LUV` **volume** (`a_0`) term whose coefficient is
   `m^2`-independent, hence `sigma`-independent (Section C). No `(d sigma)^2` can appear at any
   order in `s`.

**Consequence for the named missing step.** Relaxing H2 does **not** discharge
`ass:emergent-op` and does not supply a replacement ingredient: the object the elimination
produces is a canonical kinetic renormalisation of `phi` **on the scaffold metric `g^(0)`**,
with a coefficient that carries **no `LUV`** and **no `1/v^2`**. The induced Einstein--Hilbert
term that `ass:emergent-op` would supply is `N_0 LUV^2 (d sigma)^2/(32 pi^2 v^2)`
(appH L4975-4977, re-derived here in Section E2/E3). The two differ by the `LUV^2` **and** by
the `1/v^2`, and the `v`-cancellation in (3) is precisely what forbids the auxiliary-field
elimination from generating the `1/v^2` enhancement.

**Two positive derivation-grade by-products** (both reproduced by script, not asserted):

- **(P1)** `tr E(sigma) = 16 lambda (v^2 + 4 v sigma + 2 sigma^2)` is **derived from `eq:V`
  alone** by exact 4x4 symbolic algebra (Section A, check A1). This reproduces the coefficient
  quoted at appH L4972 from the microscopic action, with no hand reduction and with the
  32-component normalisation of appH L4927-4930 fixed by `Tr(d Phi^dag d Phi) = sum_ij |d Phi_ij|^2`.
- **(P2)** The conformal identity behind appH L4969 is verified as an **exact** identity,
  `sqrt(g) R[g] = 6 (d sigma)^2/v^2 + div( -6 d(sigma)/v - (6/v^2) sigma d(sigma) )`
  (Section E1), and the induced coefficient arithmetic
  `(1/(16 pi G_eff)) * 6 (d sigma)^2/v^2 = N_0 LUV^2 (d sigma)^2/(32 pi^2 v^2)`
  is verified for general `N_0` and at `N_0 = 32` (E2, E3; the factor is `192/6 = 32`).

**Not claimed:** that `ass:emergent-op` is discharged; that Problem F or Problem B moved; that
any status label changed; that an induced-action functional exists. Any result here stays
**PROGRAMME CONDITIONAL** while `ass:dictionary` is invoked (ch17 L671-676).

## Target and status

- **Edge:** `F.h2-relax-dynamical-connection`, gap F / chain 5, `state: untried`, `rank: 22`
  in `reports/graph/frontier.yaml` (sha1 `0e020cd1b9c157f8af011384a21c334f91e14254`,
  3,017,438 B — pin confirmed this task).
- **Problem:** F. **Status/priority in the manuscript:** OPEN / CRITICAL PATH for the
  matrix-derived label (appH L5098: "Problems~B, C, D and~F remain open."; the digest's
  status-line list gives appH L4556 `Status: OPEN. Priority: CRITICAL PATH.` for the
  `sec:status-F` region).
- **Original target:** the induced `LUV^2` curvature coefficient of the composite metric with
  a derived coefficient, i.e. discharging `ass:emergent-op` or replacing it by another derived
  ingredient (appH L5092-5095).
- **Dependencies:** the A gate — ch17 L671-676, verbatim: *"A derivation of B or F that still
  invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."* So any positive
  F result is **PROGRAMME-CONDITIONAL**, i.e. `PROGRAMME-CONDITIONAL` not `DERIVED`.
  Chain 4 stays PARKED.
- **Classification of this package:** the headline is a **bounded no-go**; it does **not** close
  anything. Problem F stays **OPEN / CRITICAL PATH**.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` (6,323 B) is compact and `make_digest --check`
printed `DIGEST CURRENT`, but `dirty-chapters: yes` in the digest header, so per the standing
rule the digest was treated as non-authoritative for line numbers and **every anchor below was
re-read against live bytes**. Files read: `chapters/ch03-matrix-action.tex` (L205-254, L305-339),
`chapters/ch08-heat-kernel.tex` (L275-339, L368-412), `chapters/appH-microscopic-proofs.tex`
(L4918-4979, L5034-5075, L5075-5098, L5206-5218, L5246-5263), `chapters/ch17-agenda.tex`
(L668-679), `chapters/ch04-vierbein-emergence.tex` (L22-31), `reports/ledger.md` (`## 227`,
L6967 header, L7014-7024), `reports/graph/frontier.yaml` (the `recommended_next_target_post227`
block and the `F.h2-relax-dynamical-connection` edge entry, both in full), and
`reports/sme-scout-20261215-1733.md` (section headers + a targeted grep). No file was unread
that this package relies on. **No full scan is claimed.**
## Research and reasoning

### 1. What "relaxing H2" means inside the stated action

The hypothesis table being relaxed is item-227 `proposal-r2.md` L280-288, with
H2 = "internal connection **held at a background value and not integrated**". The relaxation
is therefore: let the connection sector fluctuate and be integrated.

The first thing the live sources settle is *what kind of object* `A_mu` is here. `eq:Smicro`
(ch03 L220-228) is

```
S_micro[Phi,A] = int d^4x sqrt(-g^(0)) Tr( -g^(0)munu (D_mu Phi)^dagger D^nu Phi - V(Phi^dag Phi) ),
D_mu Phi = d_mu Phi - i A_mu Phi                       (eq:Dmu-Phi, ch03 L214-217)
```

There is **no `F_mu nu F^mu nu` term and no other `A`-kinetic term**. `A` appears only inside
`D_mu Phi`, and only algebraically. Three independent live confirmations:

- ch03 L317-327: "Varying with respect to `A_mu` produces a matrix current conservation law
  `D_mu( Phi(D^mu Phi)^dagger - (D^mu Phi)Phi^dagger ) = 0`" — a conservation **identity**, the
  Noether second-theorem consequence of the gauge symmetry, not an equation determining `A`.
- appH L5095-5096: "Not covered here: integration of the **auxiliary** `A_mu` in the first
  result" — the manuscript itself names `A_mu` auxiliary and names exactly this integration as
  uncovered.
- appH L5039-5040 (the `Q_p = 0` no-go): "with the connections set to zero or **eliminated at
  quadratic order**".

So within Presentation B the H2 relaxation is an **exact Gaussian elimination of an auxiliary
field**, i.e. a Schur complement on the quadratic form, plus a field-dependent determinant
prefactor. It is *not* the addition of a new propagating sector with its own heat-kernel
expansion. This is the single fact that decides the outcome.

*(Classification note: this is an **established reading of the manuscript text**, not a new
physical postulate. It is bounded by the scope of `eq:Smicro`; see the avenue analysis for
where a genuine `A`-kinetic term could come from.)*

### 2. The block structure (Section B of the script)

Write `Phi = Phibar + P` with `Phibar = (v+sigma) I` (appH L4967), `A = Abar + a`, `Abar = 0`
(as appH L4966 takes it for the composite-metric comparison), and `ds = d sigma`. Then, in the
Euclidean section with one Lorentz slot and the canonical normalisation of appH L4929-4930,

```
D Phi = ds*I + dP  -  i*r*a  -  i*a*P ,        r := v + sigma .
```

Setting `a -> eps*a` and `(ds*I + dP) -> delta*(ds*I + dP)` and expanding `Tr(W^dag W)` as a
polynomial in `(eps, delta)` (this is how the script extracts the blocks, avoiding
matrix-symbol differentiation) gives, exactly:

| block | value | powers of `Phibar` | derivatives |
|---|---|---|---|
| `a`-block (`eps^2 delta^0`) | `r^2 * Tr(a^dag a)` | 2 | **none** (not even of `a`) |
| `a`-`C` mixing (`eps^1 delta^1`) | `~ i r (a^dag C - C^dag a)` | **1** | first order in `d phi`, `d sigma` |
| `C`-block (`eps^0 delta^2`) | `Tr(C^dag C)` | 0 | the baseline kinetic term |

Checks: **B1** (`a` enters algebraically), **B2** (`a`-block `= r^2 Tr(a^dag a)`, no derivative
symbols), **B2b** (no `d a` anywhere), **B3** (mixing degree 1 in `(v, sigma)` vs degree 2 for
the `a`-block).

### 3. The exact cancellation

Integrating out `a` gives the Schur-complement correction to the `phi`-operator

```
delta O  =  B^T O_a^{-1} B  ~  (c_B r)^2 / (c_A r^2)  =  c_B^2 / c_A ,
```

**independent of `v`, of `sigma`, and of `LUV`.** Checks **B4** (the full symbolic Schur
expression is `v`- and `sigma`-free), **B5** (the structural scalar), **F1** (the cancellation
holds over `v in {0.3, 1, 1.3, 7.5, 100}` and `sigma/v in {-0.9, -0.1, 0, 0.31, 3}`, exact
rationals, both signs of `sigma`). Controls **B-CTRL1/2/3** fire for `O_a ~ r^1`, `B ~ r^2` and
`B ~ r^0` respectively, i.e. the cancellation is sensitive to each power.

The `a`-determinant prefactor contributes `(1/2) Tr ln O_a` with `O_a = r(x)^2 * 1`. Term by
term in the proper time (Section C),

```
I(m) = int_{LUV^-2}^{mu^-2} ds/s e^{-s m^2}
     = log(1/a) + sum_{k>=1} (-1)^k m^{2k} (b^k - a^k)/(k k!) ,   a = LUV^-2, b = mu^-2 ,
```

so `I - log(1/a)` has a **finite** `a -> 0` limit (check **C2**), and the coefficient of
`log(1/a) = 2 log LUV` is **`m^2`-independent** (check **C1**) — it is the `a_0` volume term.
Since `O_a` has no principal symbol, **no `(d sigma)^2` appears at any order in `s`** (check
**C3**). The `sigma`-dependence of the determinant is entirely in the finite, `LUV`-independent
part.

### 4. Why this cannot supply the induced Einstein--Hilbert term

The term the elimination produces is a canonical kinetic renormalisation of `phi` **built from
the scaffold `g^(0)`**, with an `LUV`-independent, `v`-independent coefficient. The object
`ass:emergent-op` would supply is the curvature of the **composite** metric with coefficient
`1/(16 pi G_eff) = N_0 LUV^2/(192 pi^2)` (appH L4976-4977). On the flat scaffold
`g = (1+sigma/v)^2 eta` (appH L4968) and `sqrt(g) R[g] = 6 (d sigma)^2/v^2` up to a total
derivative (appH L4969), giving

```
(1/(16 pi G_eff)) * 6 (d sigma)^2 / v^2  =  N_0 LUV^2 (d sigma)^2 / (32 pi^2 v^2) ,
```

verified for general `N_0` and at `N_0 = 32` (checks **E2**, **E3**; the arithmetic is
`192/6 = 32`). The H2-relaxed term differs from this by **both** the `LUV^2` **and** the
`1/v^2`. The `v`-cancellation of Section 3 is exactly the obstruction to the `1/v^2`: an
auxiliary-field elimination cannot manufacture a `1/v^2` because the mixing block and the
`a`-block carry `1` and `2` powers of `Phibar` respectively, forced by the single `A`-vertex
in `D_mu Phi` and the two `Phibar`-vertices in `Tr(Phibar^dag a^dag a Phibar)`.

### 5. Baseline-reduction consistency check (required by the dispatch)

Freezing the connection again (`a = 0`, not integrated) drops the `a`-block and the mixing
block identically, leaving exactly the appH L4935 operator

```
O_Phibar = -g^(0)munu Dbar_mu Dbar_nu + E(Phibar) ,
```

with `E` one half of the Hessian of `V` and containing no derivative of `Phibar`
(check **D1**, structural). The `LUV^2` coefficient then reduces to appH L4950-4951,
`LUV^2/(32 pi^2) int tr((1/6)R[g^(0)] - E)`, whose `E`-part is `tr E(sigma)` and contains no
`(d sigma)^2` (check **D2**), and the composite-metric comparison at appH L4965-4979 is
reproduced by checks **E1**-**E3**. Finally **(P1)**: `tr E(sigma) = 16 lambda (v^2+4v sigma+2
sigma^2)` is **derived from `eq:V`** by exact 4x4 algebra (check **A1**), which fixes the
32-component normalisation of appH L4927-4930 independently and confirms the value quoted at
appH L4972.

### 6. Relation to the recorded connection-sector signature

appH L5213-5214 records that "for the connection sector alone, `rho^2 X` has the opposite sign
and dominates". That statement is about a **Maxwell-kernel coefficient on transverse-traceless
modes in a Poisson-limit matrix gauge sector about a constant background** (appH L5249-5257),
and appH L5215-5218 states explicitly that it "do[es] not fix `G_eff`". It is a *different*
object from the auxiliary `A_mu` of `eq:Smicro`: the former lives in a matrix gauge sector with
a Maxwell kernel built from `Theta`, the latter is the internal-bundle connection of
Presentation B with no kinetic term. appH L5254 separately lists "the mixing of `Phi` with
`a^mu`" as **not treated** in that computation — which is precisely the object Section 2 of
this package computes. No contradiction arises, and the appH L5213-5214 record is **not**
used as evidence for or against the H2 relaxation.

## Claim classification

| # | claim | class |
|---|---|---|
| C-a | `eq:Smicro` contains no kinetic term for `A_mu`; `A` enters only through `D_mu Phi`, algebraically | **established** (direct reading of ch03 L220-228, L214-217; corroborated by ch03 L317-327 and appH L5095) |
| C-b | The `A_mu` equation of motion is the current-conservation identity `eq:gauge-eom`, not a wave equation | **established** (ch03 L317-327) |
| C-c | `a`-block `= r^2 Tr(a^dag a)`: derivative-free, curvature-free, 2 powers of `Phibar` | **established** (script B2, B2b; exact symbolic) |
| C-d | `a`-(d `phi`) mixing carries exactly 1 power of `Phibar` | **established** (script B3; exact symbolic) |
| C-e | The Schur complement `B^T O_a^{-1}B` is independent of `v` and `sigma` | **established** for the pure-trace class (script B4, B5, F1); **conditional** for a general `Phibar`, where vertex counting gives homogeneity of degree zero in `Phibar` (derivation in the avenue analysis, not separately machine-checked) |
| C-f | The `a`-determinant produces only a `ln LUV` volume term with an `m^2`-independent coefficient; no `(d sigma)^2` at any order in `s` | **established** (script C1, C2, C3; term-by-term proper-time series) |
| C-g | **No `LUV^4`/`LUV^2`/`ln LUV` term with a condensate derivative is produced by relaxing H2** | **established** within the field content and class of `eq:Smicro` (follows from C-a..C-f) |
| C-h | The H2 relaxation does **not** discharge `ass:emergent-op` and supplies no replacement ingredient | **established** (given C-g and the E-section arithmetic); **bounded** by the class below |
| C-i | `tr E(sigma) = 16 lambda (v^2+4v sigma+2 sigma^2)` derived from `eq:V` | **established** (script A1; exact 4x4 algebra, no hand reduction) |
| C-j | `sqrt(g)R[g] = 6(d sigma)^2/v^2 + div(...)` exactly, for `g=(1+sigma/v)^2 eta` in D=4 Euclidean | **established** (script E1) |
| C-k | `(1/(16 pi G_eff)) 6(d sigma)^2/v^2 = N_0 LUV^2 (d sigma)^2/(32 pi^2 v^2)`, and `= LUV^2(d sigma)^2/(pi^2 v^2)` at `N_0=32` | **established** arithmetic (script E2, E3), reproducing appH L4975-4977 |
| C-l | Freezing `a` recovers the appH L4935 operator and the appH L4950-4951 `LUV^2` coefficient | **established** (structural, D1/D2) |
| C-m | The vertex-counting statement "the Schur correction is homogeneous of degree zero in `Phibar`" for a non-pure-trace condensate | **derived** by vertex counting from `eq:Smicro`; **not machine-checked** this round |
| C-n | A propagating connection sector (a genuine `A` kinetic term) would change the outcome | **conjecture / mechanism** — stated as the ranked avenue, **not** asserted; no computation of such a sector is supplied |
| C-o | Any F-side result is `DERIVED` only after Problem A while `ass:dictionary` is invoked | **established** (ch17 L671-676) |

### Exact hypothesis class of the no-go

The bounded no-go **C-g/C-h** holds in the following class, and only in it:

> The Presentation-B action `eq:Smicro` (ch03 L220-228) with the potential `eq:V`
> (ch03 L240-245), on a **flat scaffold** `g^(0)` satisfying `ass:aux-metric`, expanded about
> a smooth pure-trace background `Phibar = (v+sigma) I` with `Abar = 0`, to **quadratic order
> in the fluctuations** `(P, a)`, with the internal connection `a_mu` **integrated exactly**
> (Gaussian, since it is auxiliary), at **one loop**, with a **proper-time regulator** of the
> form used at appH L4940-4945 and a gauge fixing and regulator that preserve scaffold
> rotations.

Hypotheses **H1** (operator built from `g^(0)`), **H3** (pure-trace condensate), **H4** (flat
scaffold) and **H5** (one loop) of the item-227 table are **all still open**; this package
relaxes **H2 only**, and relaxing H2 inside the field content of `eq:Smicro` does not discharge
any of them. In particular **H3 is not helped by this route**: see the avenue analysis, where
vertex counting shows the cancellation is a statement about the *number of `Phibar` vertices*,
not about tracelessness.

## Ranked open avenues after this package (derivation-first)

Per the author directive of 2026-11-20, avenues whose success could yield positive
derivation-grade data for a named missing step are ranked above avenues whose only plausible
outcome is the same no-go in a further named class.

1. **[GATED ON PROBLEM A — the only route that changes the outcome] A genuine kinetic term for
   the internal connection.** This is the single hypothesis the obstruction turns on: with no
   `A`-kinetic term, `O_a` has no principal symbol, so no `a_2`, no curvature and no
   `(d phi)^2` can enter through the connection sector. A propagating connection sector would
   give `O_a` a principal symbol and a genuine Seeley--DeWitt expansion (including a
   `(1/12)tr(Omega_munu Omega^munu)`-type term), and the Schur argument would no longer apply.
   **Where it could come from:** Presentation A. `eq:Smicro` is the condensate-sector reduction
   of the matrix action `eq:Smatrix` (ch03 L337: "A complete derivation from `eq:Smatrix` to
   `eq:Smicro` would ..."), and the relation between the presentations is `ass:dictionary` —
   Problem A. ch04 L24-29 records that the frame is **posited** and "No Einstein equation is
   derived here"; ch17 L671-676 gates any B/F derivation on Problem A. **This package supplies
   the transferable datum for that gated route:** the precise reason the Presentation-B
   connection sector cannot carry the ingredient (no principal symbol), and the exact power
   counting (2 vs 1 `Phibar` vertices) that any Presentation-A computation would have to defeat.
   *Classification: conjecture / mechanism (C-n). Not asserted to succeed.*
2. **[Recorded, and now shown NOT to help this question] Relaxing H3 — non-trace internal
   structure of the condensate.** Vertex counting from `eq:Smicro`: `O_a` carries two
   `Phibar` vertices (`Tr(Phibar^dag a^dag a Phibar)`), each `B` vertex carries one, and
   `B^T O_a^{-1} B` therefore carries `2 - 2 = 0` net powers of `Phibar`, i.e. it is
   **homogeneous of degree zero in `Phibar`** for any internal structure — independent of the
   condensate *magnitude* `v+sigma`, though possibly dependent on its internal *direction*.
   So relaxing H3 alone does **not** produce a condensate-magnitude-dependent kinetic term and
   does not change C-g. Ranked at the bottom per the derivation-first rule: its only plausible
   outcome is the same no-go in a further named class. *(C-m; derivation given, not
   machine-checked.)*
3. **AV-2 (item-227 companion lead, NOT minted): derive the ingredient that ties derivative
   indices to tangent indices (appH L5084-5085) from the matrix algebra.** This would discharge
   `ass:emergent-op` outright and is the direct positive aim for the named missing step. It is
   gated on Problem A on exactly the same grounds as avenue 1, and chain 4 is PARKED. No source
   names a route past the gate.
4. **H4 (non-flat scaffold) and H5 (higher loops).** Within the field content of `eq:Smicro`,
   neither creates a condensate-derivative term in the `LUV`-growing coefficients: the `a`-block
   stays derivative-free under a scaffold change, and an auxiliary field never propagates, so no
   higher-loop connection sector exists. Recorded at the bottom; not proposed.
5. **AV-4 (given-metric literature route).** EXCLUDED outright by the non-emergence hazard.
   Not proposed, not sketched.

**Upstream gating statement.** The named missing step of Problem F (appH L5092-5095) is gated
on Problem A through `ass:dictionary` for every route that would change this outcome (avenues
1 and 3). This package's transferable finding to that gating problem is item 1's: *the
Presentation-B internal connection has no principal symbol, so the missing index-tying
ingredient cannot sit in the connection sector of `eq:Smicro`.*

### SME scout

`reports/sme-scout-20261215-1733.md` was read at the section level and by targeted grep. Its
routes are: Task 1 clause-(1) coefficient extraction (Routes 1-5), Task 2 smooth-class Claim 8,
Task 3 reflection positivity, Task 4 Problem A. **Nothing in it bears on dynamical-connection
heat-kernel computations or on auxiliary-field elimination**; a grep for `connection`,
`heat-kernel`, `auxiliary` and `Schur` returns no hits in that file. This matches the
pathfinder's ruling recorded in the frontier edge (`Rule 6: none for this edge`). The scout is
**not stretched** to cover this edge.

## Proposed changes

**NO PAYLOAD this round.** Reasons, stated plainly:

1. The outcome is the **bounded-negative branch** of the two-outcome package. There is no new
   derived coefficient to insert next to the Problem-F ledger section, and the dispatch permits
   a no-payload recorded-scoped-result package (items 225/227 precedent).
2. The two positive by-products (C-i, C-j/C-k) **reproduce values already in the manuscript**
   (appH L4972, L4969, L4975-4977). They strengthen the *evidence* for those passages but do
   not change any statement, so an insert-only addition would be a routine restatement, which
   the research-value rule discourages as a standalone submission.
3. The context budget of this pass will not allow the full anchor / payload-kit / compile-
   certificate discipline a payload requires. Recording a half-verified payload would be worse
   than recording none.

**Anchor recorded for a possible follow-up** (so the work is not lost): the established
Problem-F scoped-status form in `chapters/appH-microscopic-proofs.tex` is
`Problems~B, C, D and~F remain open.` (grep: 2 lines; the appH L5098 instance is the one inside
the paragraph *What the two preceding results imply for Problem F (conditional; not closure)*),
and `Problem~F remains open` occurs on 19 lines. A follow-up payload would insert beside the
L5092-5095 missing-step statement, be labelled conditional, keep the PROGRAMME-CONDITIONAL
status while `ass:dictionary` is invoked, and add **no** new `\label` or `\cite`.

## Verification scripts

| file | what it checks |
|---|---|
| `verify228_r1.py` | Sections A-F below. Run with `python -I verify228_r1.py`. |
| `verify228_r1_output.txt` | byte-identical stdout of that run. |

**Reproduction pack.**

```
cd proposals/228-f-h2-relax-dynamical-connection
python -I verify228_r1.py > verify228_r1_output.txt 2>&1
```

Expected invariant output (last three lines):

```
SUMMARY   pass=18  fail=0  controls fired=21
```

with `grep -c '^PASS' -> 18`, `grep -c '^CTRL-FIRED' -> 21`, `grep -c '^FAIL\|^CTRL-FAILED' -> 0`.

| section | checks | controls that must fire |
|---|---|---|
| A | A1 `tr E = 16 lam(v^2+4v sigma+2 sigma^2)` from `eq:V` by exact 4x4 algebra | A-CTRL1 (order-1 piece not counted as quadratic), A-CTRL2 (factor 2 in `E = (1/2)`Hessian), A-CTRL3 (dropping `Tr(B1^2)`) |
| B | B1 `a` algebraic; B2 `a`-block `= r^2 Tr(a^dag a)`; B2b no `d a`; B3 mixing degree 1; B4/B5 Schur `v`,`sigma`-free | B-CTRL1 (`O_a ~ r^1`), B-CTRL2 (`B ~ r^2`), B-CTRL3 (`B ~ r^0`), B-CTRL4 (wrong `r` power), B-CTRL5 (a `d A` term) |
| C | C1 `ln LUV` coefficient `m^2`-independent; C2 `I - log(1/a)` finite as `a->0`; C3 no `(d sigma)^2` | C-CTRL1/2/3 |
| D | D1 frozen limit; D2 `tr E` has no condensate derivative | (structural) |
| E | E1 conformal identity; E2/E3 induced arithmetic | E-CTRL1..5 |
| F | F1 cancellation over `v in {0.3,1,1.3,7.5,100}`, `sigma/v in {-0.9,-0.1,0,0.31,3}`; F2 homogeneity | F-CTRL1/2/3 |

Every control computes a **deliberately wrong** quantity (a wrong power of `r`, a dropped
vertex, a factor 2, a wrong `\pi^2` denominator, a missing `1/v^2`) and is asserted to be
**detected**; a control that fails to fire is itself counted as a failure. Section F uses exact
`Rational` parameters, not floats, and covers both signs of `sigma` and `sigma/v` from `-0.9`
to `3`.

**Parameter-coverage caveat (item-117 lesson).** The checks are over the parameter ranges
listed in F1/F2; they are *not* a proof over all `(v, sigma, lambda)`. C-e is exact-symbolic
for the pure-trace class and vertex-counting-only outside it.

**Not done:** no `payload_kit` guards, no `label_index.py` run, no `citecheck.py` run, no
scratch compile — because no payload is proposed. No citation is added, so no BibTeX record is
introduced; **no external literature is cited or relied on anywhere in this package**, and
therefore nothing is marked "not independently verified" for want of a fetch.

## Decisions Taken

1. **Read "relax H2" as the Gaussian elimination of an auxiliary field, not as the addition of
   a new propagating sector.** Reason: `eq:Smicro` has no `A`-kinetic term (ch03 L220-228), the
   `A`-EOM is a current identity (ch03 L317-327), and appH L5095 names `A_mu` auxiliary.
   *Alternatives rejected:* (a) importing a Yang--Mills kinetic term for `A` by hand — rejected,
   that would be an unsupported input and would change the field content of the stated action;
   (b) reading "dynamical" as a background-field fluctuation of `Abar` only — rejected, that is
   still H2-fixed at the level of the integrated sector and would answer nothing.
2. **Report the bounded no-go as the headline, with the two positive by-products stated
   separately.** Reason: rule 6 (honest negative) plus the derivation-first rule (the by-products
   reproduce manuscript values, so they are evidence-strengthening, not new coefficients).
   *Alternative rejected:* presenting C-i/C-j as a "positive result" — they do not advance the
   named missing step and would overstate.
3. **No payload.** Reason given under *Proposed changes*. *Alternative rejected:* shipping a
   conditional paragraph anyway — it would be a routine restatement of already-recorded values.
4. **Do not use appH L5213-5214 as evidence either way.** Reason: it is a Maxwell-kernel
   statement about a different (Poisson-limit matrix gauge) sector about a constant background
   and appH L5215-5218 says it does not fix `G_eff`. *Alternative rejected:* reading it as
   supporting a dominant connection-sector contribution to `G_eff` — the source forbids it.
5. **Section B computed at `n = 4` internal dimension** to match the 32-component count of
   appH L4929 and the `U(4)` branch at appH L4918; the block *structure* (powers of `Phibar`,
   derivative content) is size-independent because `Phibar ∝ I` commutes with everything.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger is claimed. The package (i) does not close a
critical-path problem, (ii) does not discharge `ass:emergent-op`, (iii) proposes no label or
scope change, and (iv) is a bounded no-go plus two evidence-strengthening reproductions of
values already in the manuscript. Whether the gatekeeper regards C-i (the derivation of
`tr E(sigma)` from `eq:V`) as a breakthrough-grade sub-lemma is for the gatekeeper; this
researcher does not inflate it, since it reproduces a value the manuscript already states.

## Status-label recommendation

Re-derived from the current sources: Chapter 17 requires A, B, C, D1, E, F, G-derived and N at
the full-GR / matrix-derived scope. **Problem F stays OPEN / CRITICAL PATH**; `ass:emergent-op`
stays **assumed, not derived** (appH L5088: "it enters as Assumption~\ref{ass:emergent-op},
which is assumed, not derived"). **Proposed label changes: NONE.**

## Author decision needed

**None.** The one structural question the result raises — whether Presentation A supplies a
kinetic term for the internal connection, which would open avenue 1 — is a *research* question
gated on Problem A, not an author decision, and it is recorded as an avenue rather than
pursued. No core definition, assumption or scope statement is changed by this package.

## Remaining open step

To close the original target of Problem F, the missing step at appH L5092-5095 still requires
**discharging `ass:emergent-op`, or replacing it by another derived ingredient**. Concretely,
what is still needed is an object, derived from the matrix theory, that

1. builds the fluctuation operator from the **composite** metric `g` rather than the scaffold
   `g^(0)` (this *is* `ass:emergent-op`, i.e. hypothesis H1), and
2. supplies the **`1/v^2` enhancement and the `LUV^2` scaling** of the induced
   Einstein--Hilbert coefficient `N_0 LUV^2/(32 pi^2 v^2)` — which, by Sections 3-4 above, an
   auxiliary-field elimination of the Presentation-B internal connection **cannot** supply.

Both remain gated on Problem A through `ass:dictionary` (ch17 L671-676) on every route named
in the avenue analysis. Chain 4 stays PARKED.

## Special instructions for the gatekeeper

- **Scope limits.** C-g/C-h are bounded to the class stated under *Exact hypothesis class*.
  They must **not** be read as: a no-go for Problem F in general; a no-go for a theory with a
  propagating connection sector; a discharge or refutation of `ass:emergent-op`; or a statement
  about Presentation A.
- **Must not be asserted:** that an induced-action functional exists; that `ass:emergent-op` is
  discharged; that AV-1 "succeeds" or "fails" beyond the stated class; that Problem F or B moved;
  that any label changed; that the given-metric literature supplies anything usable.
- **Re-check first:** (i) the reading of `eq:Smicro` as having no `A`-kinetic term (ch03
  L220-228) — the whole result rests on it; (ii) check A1, that `tr E(sigma) = 16 lam(...)`
  really follows from `eq:V` with the 32-component normalisation of appH L4927-4930 and
  `E = (1/2)`Hessian (appH L4938) — if the normalisation convention differs, the *value*
  reproduced is convention-dependent even though the algebra is exact; (iii) the vertex-counting
  claim C-m, which is **not** machine-checked.
- **Do not re-quote** the item-224 r1 "16 metric residuals" negative (ruled FALSE), the
  item-220 r1 "quadratic" framing (FALSE; the LINEAR framing is permanent), or the item-226
  unqualified smooth-class direct sum (proved FALSE).
- **Control integrity.** All 21 controls compute wrong quantities and are asserted detected;
  a non-firing control increments `FAIL`. Re-run with off-default parameters in Section F if
  you want teeth beyond the ranges listed.
- **Honest limitation.** The computation is at quadratic order in the fluctuations and treats
  the Gaussian elimination of `a` exactly; the full non-linear effective action and terms
  beyond quadratic in `sigma` were **not** computed.
