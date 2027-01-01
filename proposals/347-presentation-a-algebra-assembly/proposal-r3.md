# Proposal 347-presentation-a-algebra-assembly, round 3

Round 3. Gatekeeper verdict on round 2: `VERDICT: ACCEPT WITH REQUIRED REVISIONS |
MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 1/1`,
disposition **"Revise, then integrate"**. All eight findings `NEW-1`..`NEW-8` and
all three `RESEARCHER-DECISION` items `(i)`/`(ii)`/`(iii)` are addressed below,
finding by finding in "Research and reasoning" §0.

**No round-1 or round-2 artifact was modified** (verified by hash and by
`git status` at the end of this round; `review-r2.md` appears in `git status` as
untracked because the gatekeeper's copy was never committed, and its bytes are
unchanged at 49677 B / `41e1f75298dd8511d4c9ee372f7b25ad566034b5`). Every new
file carries an `r3` name. **No file outside this folder was written**: after
every run `git status --porcelain` lists only untracked files inside
`proposals/347-presentation-a-algebra-assembly/`, `git diff --check` is silent,
and `chapters/appH-microscopic-proofs.tex` is still at its pinned PRE bytes
1859491 B / `c83805d5152d5c2c58ecc1c6548cef8b57923af5`.

**Not reopened, per dispatch.** The m2 rename (ruling 3: sufficient, `\mathsf T`
= 49 = 21 transpose superscripts + 28 equivariant block, 0 residual, braced forms
0). m10 (queued for the author; neither passage edited). The identification of
the payload's slice objects with the 325 first-order lifted momenta and cut
(that is proposal 348, not started). No `review-r1.md` instruction or snippet was
inherited; in particular the round-1 m5 snippet's false identification and its
false "symmetric" claim are not used anywhere in this round.

## Result

One false operator sentence in the round-2 payload is corrected (NEW-1), one
control that could not fail is deleted (NEW-2), two over-named or
unfalsifiable controls are replaced by falsifiable ones (NEW-3, NEW-4), one
mis-stated combinatorial count is corrected and is now pinned by a check
(NEW-5), and three proposal-internal defects are corrected (NEW-6 runtime
attribution, NEW-7 route labelling, NEW-8 "gated on nothing unresolved").
**The package's mathematical content is unchanged except for the NEW-1
correction**, which removes a false identity; nothing is added to what the
package claims, and nothing is weakened.

The package remains a bounded presentation of generators and relations on the
slice one-particle space for the Presentation-A class on nonconstant
backgrounds, with seven identities reproduced from first principles.

**Derived, machine-checked, exact in `\epsilon` where stated.**

1. **Slice.** `\mathsf T_a=\partial_a+(\partial_a\Gamma_\epsilon)\partial_s`
   annihilates the graph-defining function `x^s-\Gamma_\epsilon`, commutes
   pairwise, and with `\mathsf\Pi_a=-i\mathsf T_a` gives
   `[z^a,\mathsf\Pi_b]=i\delta_{ab}` and `[\mathsf\Pi_a,\mathsf\Pi_b]=0` at
   every order in `\epsilon` with no remainder (G2, six `(d,s,N)` cases).
2. **Centre, scoped.** Against the **graph density** `\rho_\epsilon` the bulk
   term of the density-weighted adjoint is
   `B^\mu=-iX_\epsilon^{\mu\beta}\partial_\beta\log\rho_\epsilon` with
   `\mathrm{div}\,X_\epsilon^\mu=0`; `B_1=0` and
   `B_2=-(i/2)\theta_0^{\mu\beta}\partial_\beta|\nabla H_1|^2`. The
   momentum-side object controlled by the same function is the
   `\rho_\epsilon^{1/2}`-**conjugated lift**
   `\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}`, **which is the
   plain lift `-i\partial_\beta` plus the symmetrisation shift
   `-(i/2)\partial_\beta\log\rho_\epsilon`** (G10a, exact). Its formal adjoint
   for the bilinear pairing `\int u\,v\,\rho_\epsilon` is **minus itself**, with
   no residual bulk term (G10b); the plain lift **alone** leaves the residual
   `i\,\partial_\beta\log\rho_\epsilon` (G10c, as the density `i(\partial\rho)fg`,
   i.e. the multiplication operator `i\,\partial\log\rho` per unit weight); the
   reverse conjugation differs by `i\,\partial\log\rho` (G10d). This is a
   bulk-term identity, not an extension of the centre: it does not go beyond
   first order and it is density-sensitive. **No self-adjointness or
   Hermitian-ness claim is made for any operator; the skew property for the
   bilinear pairing is what is established.**
3. **Cut.** `P_\epsilon(R)=1_{\sigma_\epsilon^{-1}(R)}(J^Y)` is a
   projection-valued measure, the three PVM relations hold exactly at every
   order, and `R\mapsto P_\epsilon(R)` is the pullback of the constant-block
   projection-valued measure along `\sigma_\epsilon`, hence a **homomorphism**
   of Boolean algebras (G1). No further star product enters the relations among
   the cut projections; the whole noncommutativity is carried by
   `\sigma_\epsilon` itself, which is the star-conjugated symbol.
4. **Injectivity, stated as open.** The homomorphism is injective, hence an
   isomorphism onto its image, only if `\sigma_\epsilon` does not identify two
   regions differing on a set of positive spectral measure of `J^Y`. That
   condition is **not established**, and it fails outright when the spectral
   measure of `J^Y` is carried by a finite set (G6: positive regime 65536
   regions / 65536 distinct images; negative regime 262144 regions / 65536
   distinct images, so **196608 regions in excess of the distinct images**; every
   image class has exactly four preimages, so **393216 unordered colliding
   pairs**, each pair differing entirely off the spectral support). The
   symmetric-difference property is now checked for **every** colliding region
   against its image-class representative, not only for the first one, and the
   class structure that makes the check sufficient for all 393216 pairs is
   itself pinned.
5. **Defect, separated from the transport.** `[M_\chi,\mathsf\Pi_k]=i\,\partial_k\chi`
   exactly, for both the plain and the density-symmetrised lift, sharpening to
   a unit surface density with normal datum `-n_k`, a **covector** with free
   index `k` (G3). The recorded first-order boundary transport
   `-\int_{\partial R} \mu\,v_1\cdot n` is a **different object with a different
   datum**, a scalar density (G3b, G8). The two normal data do not coincide, so
   the defect is not the transport (G7). The round-3 strengthening: the defect
   datum is proved to have **unit norm at every `\theta`** (so it is nonzero for
   every `\theta`, not merely at one sampled value), and at each of the two G7a/G7b
   witness backgrounds the rescaling factor that would carry the transport onto
   the defect datum is computed exactly (`\tan\theta` and `\cot\theta`) and shown
   **non-constant**, by two evaluations each.
6. **`s_1=v_1=\theta_0 b`** (G3b, matching appH L3954 verbatim).
7. **The O(`\epsilon`) transport for nonconstant `v_1`** in d=2 and d=3 by two
   independent routes, explicit faces and Gauss, with the induced Jacobian
   load-bearing (G8). This closes the round-1 coverage gap m3.

**Not claimed anywhere.** No construction of the Presentation-A algebra of
`def:rhoD`; no operator algebra on the matrix Hilbert-Schmidt space; no
multiplication, closure, involution or inclusion; no `\rho_D`, `H_D` or `S_D`;
no state with a converged kernel; no existence, convergence, positivity or
self-adjointness claim; no identification of `\mathsf T_a`, `\mathsf\Pi_a`,
`P_\epsilon` or `B^\mu` with the 325 first-order lifted momenta and cut; no
centre beyond first order; no cut/momentum cross-relation; `ass:dictionary` not
derived. Problem A stays `OPEN` / `CRITICAL PATH for the matrix-derived label` /
`PROGRAMME CONDITIONAL`.

**Round-3 delta in one table.**

| quantity | round 2 | round 3 | why |
|---|---|---|---|
| payload source | 6809 B, `01dc4cfb…` | 6899 B, `9da332c8…` | NEW-1 block + decision (ii) qualifier |
| INS (CRLF payload) | 6919 B, `d2f2e595…`, 109 CRLF | 7010 B, `36f64282…`, 110 CRLF | +91 B, +1 line |
| POST spliced appH | 1866410 B, `959d93ec…` | 1866501 B, `ba6c21ac…` | PRE + INS |
| anchor POST line | 4364 | 4365 | payload gained one line |
| package guards | 34 | 43 | +9 (NEW-1, decisions (i)(ii)) |
| generator controls fired | 53, 0 dead | 63, 0 dead | +9 guards, +1 token-count control |
| verify checks | 299 | **305** | see §3 accounting |
| verify PASS / CTRL | 274 / 25 | **278 / 27** | see §3 accounting |
| verify failures | 0 | 0 | — |
| cert | PASS, 728 pp | PASS, 728 pp, 0 overfull > 2pt | unchanged |

**One deviation from the review's corrected snippet, formatting only** (§2 below):
the review's literal NEW-1 replacement places a line break inside `\(...\)`,
which trips two kit guards (`inline-split`, and `long-inline` at
`max_inline=90` because one inline body would be 119 B). The replacement is
re-wrapped so that no inline body exceeds 69 B and no inline group is split
across lines. **The mathematics of every clause is exactly the review's**, and
each clause is separately guarded.

## Target and status

**Problem.** Problem A, route (b) sub-problem 1.

**Original target, verbatim from the problem-ledger appendix** (appH L4264-4267,
re-read this round):

> For the chains that use the Presentation-A algebra of Definition~\ref{def:rhoD},
> route~(b) includes two sub-problems: constructing that algebra on nonconstant
> backgrounds, with its slice, canonical momenta, state and centre; and an
> error-controlled identification of the algebraic inclusion generated by
> `K_0` (or of `[\hat X,\Phi]`) with the modular Hamiltonian `H_D` of a causal
> diamond, or with the mutual-information functional `U_{\mathrm{ent}}[I(A:B)]`,
> that holds for the general (non-quadratic) matrix model before the composite
> metric is defined.

Chapter 17 L404-409: "For the chains that use the Presentation-A algebra of
Definition~\ref{def:rhoD}, this includes constructing that algebra on
nonconstant backgrounds and identifying its modular Hamiltonian from matrix data
(`sec:status-A`); neither step derives `ass:dictionary`."

**Current status, verbatim from the problem-ledger appendix** (appH L16-17,
re-read this round): "Status: OPEN. Priority: CRITICAL PATH for the
matrix-derived label. Completion: PROGRAMME CONDITIONAL." **Unchanged, and no
label is proposed.**

**Dependencies.** 340-345 supply the slice graph, the symbol `\sigma_\epsilon`,
the dressed flux `X_\epsilon` and the induced density; 346 supplies the state
kernel `Q_X` and its unresolved resolvent-series convergence. 325 supplies the
first-order lifted momenta and cut that this package does **not** claim to
identify with its own objects (round-1 finding B3 item 3). Proposal 348, the
identification, is queued separately and is **not** started.

**Classification: PROGRAMME-CONDITIONAL.** The package narrows route-(b)
sub-problem 1 by exhibiting an every-order presentation of generators and
relations on the slice one-particle space and by isolating four named
sub-questions (injectivity of the cut homomorphism, the cut/momentum
cross-relation, the centre beyond first order, the `Q_X` completion). It derives
none of the four and constructs none of the target.

**Critical-path list re-derived from the current sources** (ch17
`sec:ch17-done` L710-752 enumerate items 1-8 as A, B, C, D1, E, F, G-derived, N;
L705 and L764-765 mark H, I, J optional within their stated scopes; the
problem-ledger appendix at `app:status` agrees). No discrepancy with round 2.
No label change is proposed.

### Nomination verification

Re-derived from current sources, not from the frontier: appH L4264-4267 and
ch17 L404-409 both support the nomination of route-(b) sub-problem 1. The
round-1 nomination stands.

## Source reading

**Digest + targeted reads.** No full scan was performed and none is claimed.
Protocol 3(c) is **not** engaged: this round changes no definition, no
assumption, no scope statement and no status passage. Protocol 3(a): ordinal 244
is not a scan boundary; the scan debt is pinned at 238 and the next boundary is
248. The scan-mechanism question is not resolved here and is not re-opened.

Digest status: `scratch/digest.md`, 6983 B, sha1 `4bb8a3a32c82eb32e389db65652ea7ca9b742f27`;
head `14819d7dfd07b95a85f2f243c95959199769141f`, tree-hash `ecf9b244a9979c28`,
chapters-hash `8e8e175fecfbea94`, 30 files, `dirty-chapters: no`. Per the
standing memory note, `make_digest --check` printing `DIGEST CURRENT` on this
permanently-dirty tree is not treated as evidence of freshness; the pins below
were re-hashed from the live files instead.

**Targeted reads performed this round** (all read in full or over the exact
range quoted):

- `chapters/appH-microscopic-proofs.tex` L14-24 (the Problem A ledger entry,
  status/priority/completion verbatim), L3553-3566 (the Darboux-class
  first-order construction, `h` and its selection taken as inputs, `b` smooth;
  and L3560-3562), L4255-4275 (the "Missing step." paragraph: route (a) at
  L4257-4262, route (b) sub-problem 1 at L4264-4267, sub-problem 2 at
  L4268-4272, and the route-(a) obstruction at L4283-4288).
- `chapters/ch06-entanglement-equilibrium.tex` L160-175 (L162-164 denies the
  first-order construction; L165-170 records sec:status-A's content as "a
  different, selection-based first-order construction of a commuting dressing of
  the `J_\mu` and of its joint spectral projections, not of the algebra").
- `chapters/ch17-agenda.tex` L700-766 (`sec:ch17-done`: the completion
  criterion, items 1-8, and the optional H, I, J).
- `proposals/347-presentation-a-algebra-assembly/review-r2.md` in full (300
  lines): findings NEW-1..NEW-8 at L63-144, rulings at L146-159, the
  round-1 closure table at L161-183, m10 at L183, the corrected snippet at
  L254-299.
- `proposals/347-presentation-a-algebra-assembly/proposal-r2.md` (973 lines),
  the r2 artifacts, and `scripts/payload_kit.py` (517 lines).
- **Not read, deliberately:** `review-r1.md` (context only; no instruction or
  snippet taken from it), and every script under `scratch/gk347/` and
  `scratch/gk347r2/` (the gatekeeper's witnesses; not run, not imported).
  `proposals/344-every-order-dressed-symbol-cut/verify_A_cut.py` was not run,
  imported or executed. **Every check reported here is my own.**

## Research and reasoning

### §0 Disposition of every round-2 finding

| finding | class | action taken | where |
|---|---|---|---|
| **NEW-1** false operator identity + undeclared colliding symbol | MAJOR | payload L45-52 replaced; `\mathsf\Pi_\beta` dropped (decision (i)); 7 new guards; token pin `\mathsf{\Pi}` 7 → 6 | §1, §2 |
| **NEW-2** dead control `… == 1 or True` | BLOCKING | `verify_347_r2.py` L106-107 deleted, L110-112 kept; PIN tally 8/3 → 8/2; counts re-pinned to the ACTUAL 305/278/27, not the review's expected 298/274/24 | §3 |
| **NEW-3** `G7d` name overstates its check | MINOR | renamed **and** strengthened: exact all-`\theta` unit-norm identity + a control with teeth | §4 |
| **NEW-4** unfalsifiable disjunctive control at G7 | MINOR | disjunction replaced; G7a/G7b witnesses substituted; the rescaling question asked through the exact ratio; 2 `ok` + 2 `ctrl` | §4 |
| **NEW-5** "196608 colliding pairs" is not a pair count | MINOR, proposal-internal | corrected in this proposal (Result item 4); re-derived with `Fraction`; now pinned by a new G6 `ok` | §5 |
| **NEW-5 optional** symmetric-difference coverage | (optional) | extended from `coll6[0]` to every colliding region, with a non-vacuity control | §5 |
| **NEW-6** runtime attribution wrong for G2 | MINOR, proposal-internal | "G2 is ~32s and" deleted; re-measured on the r3 run | §6 |
| **NEW-7** avenue 1 mislabelled "route (a)" | MINOR, dispatch-relevant | relabelled "route (b) sub-problem 1: the identification" (decision (iii)) | §7 |
| **NEW-8** "gated on nothing unresolved" overstates | MINOR | replaced by the review's text naming the open decidable question | §7 |
| **decision (i)** drop or declare `\mathsf\Pi_\beta` | RESEARCHER-DECISION | **dropped**; the four-symbol list at payload L15-18 stays intact | §1, §8 |
| **decision (ii)** qualify the opening denial | RESEARCHER-DECISION | "as an operator algebra" added at payload L6 | §8 |
| **decision (iii)** relabel avenue 1 / item 2 | RESEARCHER-DECISION | done | §7, §8 |

Rulings 1-8 of `review-r2.md` L146-159 are honoured: ruling 1(a) (the
researcher was right, skew not symmetric) and 1(b) (the title carries no
"algebra") are unchanged; ruling 2 (C16 is the researcher's own re-derivation)
is unchanged; ruling 3 (m2 not reopened) is honoured; ruling 4 (`density-sensitive`
occurs once, at appH L3904) is unchanged; ruling 5 (G6/G7/G8/G9 close B1/B2/m3/m4;
G10 closes m5's substance) is unchanged, and m5's residual — "the sentence
carrying the pairing carries NEW-1" — is now closed by §1; ruling 6 is unchanged;
ruling 7's recommended wording improvement is taken as decision (ii); ruling 8's
sequencing and label correction are taken as decisions (iii) and NEW-8.

### §1 NEW-1 — the corrected identity, re-derived independently

**The false round-2 sentence** (`payload_src_347_r2.tex` L45-51) read:

```latex
the same function is the symmetrisation shift
\(-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\), which is
\(\mathsf{\Pi}_\beta=\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}\)
and whose formal adjoint for the bilinear pairing
\(\int u\,v\,\rho_\epsilon\) used above is minus itself, with no residual bulk
term, while the plain lift \(-i\partial_\beta\) leaves the residual
\(i\,\partial_\beta\log\rho_\epsilon\). Since
```

It puts the symmetrisation shift and the conjugated lift in apposition, so it
denotes one object by two incompatible definitions, and it attributes to that
object the skew property, which holds for the conjugated lift and **fails** for
the shift alone (a real-valued multiplication operator is symmetric).

**Independent re-derivation.** Write `S=\rho^{-1/2}(-i\partial)\rho^{1/2}` and
let `\rho=\rho_\epsilon`. For any `f`,

```
S f = \rho^{-1/2} (-i) \partial(\rho^{1/2} f)
    = (-i)\rho^{-1/2}\left[\tfrac12\rho^{-1/2}(\partial\rho)f+\rho^{1/2}\partial f\right]
    = -i\partial f - \tfrac{i}{2}\frac{\partial\rho}{\rho} f
    = (-i\partial) f + \left(-\tfrac{i}{2}\partial\log\rho\right) f .
```

So `S` **is** the plain lift plus the symmetrisation shift, and the shift alone
is the second summand only. This is exactly `G10a` in the pack, asserted as an
exact sympy identity: `Sconj(ff) - Sshift(ff) == 0` with
`Sshift(w) = -I*diff(w,xr) - I/2*dlog*w` and
`Sconj(w) = \rho^{-1/2}(-i\partial)(\rho^{1/2}w)` (`verify_347_r3.py` L888-906).
`G10a'` records that the shift is not identically zero, so the decomposition is
not vacuous.

**The skew property, for the bilinear pairing named in the payload.** With
`<w,z>_\rho = w\,z\,\rho` (pointwise density form, the convention of appH
L214/L220 and of the payload's own centre clause),

```
f\,(Sg)\,\rho + g\,(Sf)\,\rho + i\,\partial(\rho f g) = 0 ,
```

because the two first-derivative terms cancel against each other and what
removes the `i\,\rho'fg` left over is precisely the `-(i/2)\partial\log\rho`
contribution of `S`. This is `G10b`: `adj_S = 0` exactly, i.e. the formal
adjoint of `S` for this pairing is `-S`, **with no residual bulk term**. The
plain lift `P=-i\partial` leaves

```
f\,(Pg)\,\rho + g\,(Pf)\,\rho + i\,\partial(\rho fg) = i\,(\partial\rho)\,f\,g ,
```

which is `G10c` (`res_P = 0` after subtracting `i(\partial\rho)fg`), and per
unit pairing weight is the multiplication operator `i\,\partial\log\rho`. That
is the payload's "the plain lift `-i\partial_\beta` **alone** leaves the
residual `i\,\partial_\beta\log\rho_\epsilon`"; the word "alone" is new in round
3 and is required, because it is what distinguishes the two objects. `G10d`
records the reverse conjugation `\rho^{1/2}(-i\partial)\rho^{-1/2}=S+i\,\partial\log\rho`,
so the two conjugation directions are not interchangeable.

**Consequence for the pack's coverage of this sentence.** The review's
"Consequence for the pack" (L83) records that in round 2 *no* green check
covered the sentence, because the sentence was false and `G10a`/`G10b` proved
the opposite. After the correction the situation is the reverse and the coverage
is complete: the corrected sentence has four clauses and each is asserted by a
green check —

| payload clause (r3 L46-52) | pack check |
|---|---|
| "the `\rho_\epsilon^{1/2}`-conjugated lift … which is the plain lift `-i\partial_\beta` plus the symmetrisation shift `-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon`" | **G10a** (exact), non-vacuity **G10a'** |
| "Its formal adjoint for the bilinear pairing `\int u\,v\,\rho_\epsilon` … is minus itself, with no residual bulk term" | **G10b** (exact) |
| "while the plain lift `-i\partial_\beta` alone leaves the residual `i\,\partial_\beta\log\rho_\epsilon`" | **G10c** + two controls (the plain lift is not skew; the residual is nonzero) |
| the reverse direction is a different operator | **G10d** + control |

I considered adding a further control stating directly that the shift alone is
not the conjugated lift, and **rejected it as redundant**: `G10a` already
asserts the decomposition exactly, and such a control would be equivalent to
"the plain lift is not the zero operator", which `G10a'` and the two G10 controls
already cover at the level the payload needs. Adding it would change the pinned
counts without adding coverage.

**The undeclared symbol (NEW-1 secondary defect).** Decision (i) is taken as the
review recommends: **drop** `\mathsf\Pi_\beta`. The conjugated lift is named in
words ("the `\rho_\epsilon^{1/2}`-conjugated lift") and written out explicitly,
so no symbol is needed. The declared four-symbol list at payload L15-18 is
**unchanged** — `\mathsf T_a`, `\mathsf\Pi_a=-i\mathsf T_a`, `M_\chi`, and the
symmetrisation shift `-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon` — and the
corpus's `\Pi_a` for kernel momenta at appH L10253 is untouched. Token pins:
`\mathsf{\Pi}` 7 → **6**, `\mathsf{\Pi}_\beta` **0** (a new ban guard),
`\mathsf{T}` 4 (unchanged), `M_\chi` 2 (unchanged).

**Guards added for NEW-1 and decision (i)/(ii)** (all 43 package guards fire,
each with an injected positive control):

- `ban-Pi-beta` — `\mathsf{\Pi}_\beta` may not reappear.
- `req-conjugated-lift`, `req-plain-plus-shift`, `req-minus-itself`,
  `req-alone-leaves`, `ban-shift-identified` — the corrected clause block and
  the ban on re-identifying the shift with the lift.
- `ban-selfadj-claim` — regex `(?i)\b(?:is|are)\s+(?:self-adjoint|hermitian)\b`;
  no self-adjointness or Hermitian-ness claim may be introduced.
- `req-op-algebra-qual`, `req-opening-qual` — decision (ii): the opening denial
  carries the qualifier "as an operator algebra", matching the closing denial.
- `req-not-established` **widened** from `rb"is not established here"` to
  `rb"is\s+not\s+established\s+here"`, because decision (ii) rewrapped payload
  L5-9 so that "is" and "not established here" are now separated by a line
  break. Without this the guard would have gone dead.

### §2 The one formatting deviation from the review's snippet

The review's recommended variant (`review-r2.md` L260-269) cannot be pasted
verbatim. It contains

```latex
\(\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}
=-i\partial_\beta-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\), the plain lift
```

with a line break **inside** the inline group. Two kit guards fire on that:
`inline-split` (an inline group split across two lines) and `long-inline` (the
single body would be 119 B against `max_inline=90`). Both are author-directed
right-margin guards, so neither is loosened here.

The round-3 replacement carries **exactly the same clauses**, re-wrapped so that
no inline body exceeds 69 B and no inline group is split:

```latex
the same function is the \(\rho_\epsilon^{1/2}\)-conjugated lift
\(\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}\), which is the
plain lift \(-i\partial_\beta\) plus the symmetrisation shift
\(-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\). Its formal adjoint for the
bilinear pairing \(\int u\,v\,\rho_\epsilon\) used above is minus itself, with
no residual bulk term, while the plain lift \(-i\partial_\beta\) alone leaves
the residual \(i\,\partial_\beta\log\rho_\epsilon\). Since
```

Two differences of presentation, both content-neutral:

1. The review writes the identity as one equation
   `S = -i\partial_\beta-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon`; the
   payload writes it as prose "which is the plain lift … plus the symmetrisation
   shift". Same identity, and the prose form is what keeps every inline body
   under the margin limit. The identity itself is displayed nowhere in the
   payload because it is not the payload's own result — it is `G10a`, and the
   payload's job is to name the object.
2. The review's sentence begins "Its formal adjoint …"; the payload begins
   "Its formal adjoint for the bilinear pairing … is minus itself". Identical.

Every clause the review lists as verified (L271) is present: the identity
(A1/C1 = G10a); "the plain lift plus the symmetrisation shift" (C1 = G10a); the
skew property with no residual bulk term (A2/A2b = G10b); the plain-lift
residual (A4/A4b = G10c); and "alone", which the review requires because the
shift by itself is symmetric (A3/A3b). The payload's later references remain
correct: "the symmetrisation shift" at L18 and "the momentum shift likewise
begins at second order" at L59 both still denote `-(i/2)\partial_\beta\log
\rho_\epsilon`, since `\log\rho_\epsilon=O(\epsilon^2)`.

**Measured right-margin statistics for the r3 payload** (own script, not the
kit's): 109 text lines plus the trailing newline, longest line **80 B**, the
five longest lines 80/79/79/79/79 B, 51 inline bodies with longest **69 B**,
3 displays whose longest line is **59 B**, **0 lines splitting an inline
group**, 0 lines with trailing whitespace, no double blank line, ASCII only,
no BOM, LF-only before `to_crlf_payload`. The compile certificate reports
`Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` for the whole 728-page book,
so the payload adds no right-margin breach.

### §3 NEW-2 — the dead control, and the ACTUAL counts

`verify_347_r2.py` L106-107 is deleted:

```python
ctrl("anchor uniqueness is load-bearing (a one-byte edit destroys it)",
     (b[:-1] + bytes([b[-1] ^ 0x01])).count(ANCHOR) == 1 or True)
```

`X == 1 or True` is unconditionally true, so the control fired whatever the file
contained; and its name mis-describes it, because a one-byte edit at the end of
appH is some 7,300 lines after the anchor at offset 580010 and could not destroy
anchor uniqueness even if the expression were live. The live control immediately
below is **kept unchanged**:

```python
b2 = b.replace(ANCHOR, ANCHOR[:-2], 1)
ctrl("anchor count changes when the anchor is altered", b2.count(ANCHOR) == 0,
     "count unchanged; control vacuous")
```

It fires (r3 output line 12). **`ast_scan_347_r3.py`** (new this round, in this
folder) scans the *condition* argument of every `ok()`/`ctrl()` call site in all
three packs -- `args[1]`, **not** `args[0]`, which is the label string -- for an
`Or` with a truthy constant, an `And` with a falsy constant, or a bare `True`
literal:

| pack | static `ok(` | static `ctrl(` | executed PASS | executed CTRL | tautology candidates |
|---|---|---|---|---|---|
| r1 | 37 | 13 | 229 | 13 | 0 |
| r2 | 76 | 25 | 274 | 25 | **2, both at L107** |
| r3 | **80** | **27** | **278** | **27** | **0** |

The two r2 candidates are exactly review-r2 NEW-2: `('ctrl', 107, 'bare True
literal')` and `('ctrl', 107, 'Or with a truthy constant')`. **The scan
reproduces the gatekeeper's finding from the AST independently**, and the r3 pack
has none. The scan carries its own positive control, which asserts that it *does*
find the r2 defect at L107, because a scan reporting nothing on a pack known to
contain the defect cannot distinguish "clean" from "not looking". That is not a
hypothetical: my first draft of this script inspected `args[0]` and returned zero
candidates even on r2. The draft is discarded and the shipped script has the
control, plus a hash pin on each input and on the persisted r3 output.

Two structural invariants follow and are asserted by the script:

- **`ctrl` is one-to-one in all three packs** (13/13, 25/25, 27/27): no control
  sits inside a loop and none is skipped, so the static count *is* the executed
  count, and the round-3 delta of **+2 controls** is fully accounted.
- **`ok` sites do sit inside loops** (80 static against 278 executed), over the
  six `(d,s,N)` cases, the G1 relations and the G6 regions. The static delta
  **+4 `ok`** matches the executed delta **+4 PASS** exactly -- the arithmetic of
  this section read from the other direction.

Reading all **27** `ctrl(` call sites by hand finds no remaining unfalsifiable
disjunction: NEW-4's is replaced by two ratio controls, each evaluated at two
values of `\theta`. Symbolic non-vanishing tests such as `sp.simplify(x) != 0`
are deliberately **not** flagged by the AST scan. They are not syntactic
tautologies, and whether one can fail is a mathematical question answered by
reading it -- which is exactly what NEW-4 was, and why an AST scan alone would
not have caught it.

**The counts are NOT the review's expected 298 / 274 / 24.** The dispatch said
those are the expected values *if only* the NEW-2 deletion and the NEW-3 and
NEW-4 changes are made, and required that any further check be recomputed and
pinned as ACTUAL. I made further changes, so here is the complete accounting.

Baseline: r2 = **299 checks / 274 PASS / 25 CTRL / 0 FAIL** (209.9 s).

| change | checks | PASS | CTRL | running total |
|---|---|---|---|---|
| r2 baseline | — | — | — | 299 / 274 / 25 |
| NEW-2: delete the dead control | −1 | 0 | −1 | 298 / 274 / 24 ← the review's expected value |
| NEW-3: `G7d` renamed **and** strengthened — the single-`\theta` `any` is replaced by the exact unit-norm identity `defect[0]^2+defect[1]^2-1=0` (same `ok` count) **plus** a new `ctrl` with teeth (a rescaled datum has norm 4) | +1 | 0 | +1 | 299 / 274 / 25 |
| NEW-4: the disjunctive `ctrl` is replaced by 2 `ok` (G7e witness substitution, G7f the exact rescaling ratios) **plus** 2 `ctrl` (each ratio non-constant at π/6 vs π/3) | +3 | +2 | +1 | 302 / 276 / 26 |
| NEW-5 + the optional extension: a new `ok` for the all-collisions symmetric-difference property, a new `ok` pinning the image-class structure and the pair count, and a new non-vacuity `ctrl` applying the same predicate to an on-support pair | +3 | +2 | +1 | **305 / 278 / 27** |

**Pinned ACTUAL r3 invariants: 305 checks / 278 `[PASS]` / 27 `[CTRL FIRED]` /
0 `[FAIL]` / 0 `[CTRL VACUOUS]` / 0 `[CTRL DEAD]`, elapsed 206.8 s,
`RESULT: ALL CHECKS AND CONTROLS PASS`.**

Delta against the review's expected 298/274/24: **+7 checks, +4 PASS, +3 CTRL**,
accounted item by item above — entirely by the NEW-3 strengthening (+1 CTRL),
the NEW-4 strengthening (+2 PASS, +1 CTRL beyond a bare witness substitution)
and the NEW-5 image-class pin plus the optional all-collisions extension
(+2 PASS, +1 CTRL). Nothing else was added or removed.

Per-group tallies, r2 → r3 (PASS/CTRL):

| group | r2 | r3 | change |
|---|---|---|---|
| PIN | 8/3 | **8/2** | NEW-2 (−1 CTRL) |
| G1 | 120/0 | 120/0 | — |
| G1b | 54/0 | 54/0 | — |
| G1c | 1/1 | 1/1 | — |
| G1d | 1/1 | 1/1 | — |
| G6 | 13/2 | **15/3** | NEW-5 + optional (+2 PASS, +1 CTRL) |
| G2 | 24/0 | 24/0 | — |
| G2 controls | 1/2 | 1/2 | — |
| G3 | 5/2 | 5/2 | — |
| G3b | 1/0 | 1/0 | — |
| G7 | 6/5 | **8/7** | NEW-3 (+1 CTRL), NEW-4 (+2 PASS, +1 CTRL) |
| G8 | 18/0 | 18/0 | — |
| G4 | 9/1 | 9/1 | — |
| G9 | 6/2 | 6/2 | — |
| G5 | 2/3 | 2/3 | — |
| G10 | 5/3 | 5/3 | — |
| **total** | **274/25** | **278/27** | +4 PASS, +2 CTRL; plus the −1 CTRL of NEW-2 |

The PIN group is 8 PASS / 2 CTRL in both rounds because the deleted control was
a third CTRL that never counted as a real firing; the r2 PIN line reported 8/3
only because the dead control was counted as fired. The r3 PIN group is
8/2 with both controls genuinely firing.

**Generator counts.** r2: 34 package guards, 34 injected controls, 53 total
controls fired, 0 dead. r3: **43 package guards, 43 injected controls, 63 total
controls fired, 0 dead**. The breakdown of the 63: source hygiene 7, PRE pin 3,
anchor 4, escape survival 2, token-count pin 1, splice 3 (= 20 `must_fire`
controls) plus 43 package injected controls. The kit's own 23 positive controls
are counted by `pk.selftest()` and reported on the `SELFTEST PASS` line; they
are not inside the generator's 63. Same accounting in r2: 19 + 34 = 53.

The 9 new package guards are listed in §1. The new token-count control pair is
worth explaining, because it is the one place where a guard could have gone
silently dead: the kit injects a positive control for only **one** token
(`next(iter(cfg.token_counts))`, here `\mathsf{T}`), so a wrong count on any
other pin would pass unnoticed. The generator therefore carries its own
two-part control: `tokpin_fires` mutates the payload with an extra occurrence of
the **changed** token `\mathsf{\Pi}` and asserts that a token-count pin *does*
catch it (asserting `not hit`, so a live pin raises and the control is reported
FIRED, while a dead pin fails the run); and `tokpins_match_source` re-counts
every pinned token directly in the source with
`len(re.findall(re.escape(tok) + b"(?![A-Za-z])", src))` and asserts equality.
Both fire. All backslashes in that code are built as `BS = bytes([92])` so the
generator carries no fragile escape sequences of its own.

### §4 NEW-3 and NEW-4 — two controls that could not fail

**NEW-3.** Round 2 read

```python
ok("G7d  defect datum is nonzero for every th",
   any(sp.simplify(sp.expand(defect[k].subs(th_s, Q(1, 3) * sp.pi))) != 0 for k in (0, 1)))
```

The name says "for every `\theta`"; the code substitutes one value and takes an
`any` over the two components. The review offered "rename to match, or sweep
several `\theta`". I took neither literally and instead **proved the stronger
statement**, which makes the original name true rather than narrowing it: the
defect datum is `(-\cos\theta, -\sin\theta)` up to the sign convention of the
outward normal, so

```
defect[0]**2 + defect[1]**2 - 1 = 0
```

is an exact identity in `\theta` (sympy `expand` + `simplify` gives 0), and a
unit-norm vector is nonzero for **every** `\theta`. The round-3 check is

```python
ok("G7d  defect datum has unit norm, hence is nonzero for every th",
   sp.simplify(sp.expand(defect[0]**2 + defect[1]**2 - 1)) == 0, ...)
ctrl("G7d  the unit-norm identity is not vacuous (a rescaled datum has norm 4)",
     sp.simplify(sp.expand((2*defect[0])**2 + (2*defect[1])**2 - 1)) != 0, ...)
```

The control has teeth: it rescales the datum by 2, whose squared norm is 4, so
the same expression is `3 != 0` and the control can fail. The adjacent round-2
control, which tests two slots at `\theta=0` and `\theta=\pi/2`, is kept.

**NEW-4.** Round 2 read a disjunction of two symbolic non-vanishing tests with
`b0, b1, th_s` free. The first disjunct forces `b_1=-1/2, b_0=0`; the second
forces `b_1=0, b_0=1/2`; they cannot both vanish, so the control could not fail.
The review's fix was "substitute the G7a/G7b witness backgrounds … before
testing, or drop the `or` and test each disjunct at a fixed witness".

I did that, and then went one step further, because substituting the witnesses
and re-testing the same disjunction would still leave a control whose failure
mode is invisible. The rescaling question is now asked **through the ratio**:
at the G7a witness `b=(0,-1)` the transport datum is `-cos\theta` and the
`k=1` defect datum is `-sin\theta`, so the factor that would carry one onto the
other is `defect[1]/wA = \tan\theta`; at the G7b witness `b=(+1,0)` the transport
datum is `-sin\theta` and the `k=0` defect datum is `-cos\theta`, so the factor
is `defect[0]/wB = \cot\theta`. Both are computed exactly and both are shown
non-constant by two evaluations:

```python
wA = sp.expand(transport.subs({b0: Q(0), b1: Q(-1)}))    # G7a witness b=(0,-1)
wB = sp.expand(transport.subs({b0: Q(1), b1: Q(0)}))     # G7b witness b=(+1,0)
ok("G7e  witness substitution: b=(0,-1) gives -cos th, b=(+1,0) gives -sin th",
   sp.simplify(wA + sp.cos(th_s)) == 0 and sp.simplify(wB + sp.sin(th_s)) == 0, ...)
rA = sp.simplify(sp.expand(defect[1] / wA))    # k=1 defect datum over witness A
rB = sp.simplify(sp.expand(defect[0] / wB))    # k=0 defect datum over witness B
ok("G7f  the rescaling factor each witness would need is tan th / cot th",
   sp.simplify(rA - sp.tan(th_s)) == 0 and sp.simplify(rB - sp.cot(th_s)) == 0, ...)
ctrl("G7  at the G7a witness no CONSTANT rescaling gives the k=1 defect datum "
     "(the ratio tan th is not constant in th)",
     sp.simplify(rA.subs(th_s, Q(1, 6) * sp.pi) - rA.subs(th_s, Q(1, 3) * sp.pi)) != 0, ...)
ctrl("G7  at the G7b witness no CONSTANT rescaling gives the k=0 defect datum "
     "(the ratio cot th is not constant in th)",
     sp.simplify(rB.subs(th_s, Q(1, 6) * sp.pi) - rB.subs(th_s, Q(1, 3) * sp.pi)) != 0, ...)
```

Independently confirmed values: `wA = -cos(th)`, `wB = -sin(th)`,
`rA = tan(th)`, `rB = 1/tan(th)`; and
`rA(\pi/6) - rA(\pi/3) = -2\sqrt3/3`, `rB(\pi/6) - rB(\pi/3) = +2\sqrt3/3`, both
nonzero. **Each control can therefore fail**, and each states the mathematical
content it establishes: no constant rescaling carries the transport datum onto
the defect datum at either witness, which is the B2 non-coincidence in the only
form the witness can support. The two remaining round-2 G7 controls (the
covector/scalar type mismatch, the non-proportionality in `\theta`) are kept
unchanged. G7 is now 8 PASS / 7 CTRL, all firing.

**Recorded limitation, unchanged:** G7 is a witness plus a type argument, **not**
a classification over all `d` and all `b`. The covector-versus-scalar type
mismatch is general; the non-coincidence at a fixed `\theta` is witnessed, not
classified.

### §5 NEW-5 — the count, re-derived, and the coverage extension

**Re-derivation (independent of the pack, in exact `Fraction` arithmetic).**
The G6 negative regime takes `X` of size 18 over a spectral support of size 16,
so the codomain sample set is `Xneg` with `2^{18}=262144` subsets, while the
image `P_6(R, IMG6)` depends only on `R \cap IMGset6` over the 16 support points,
giving at most `2^{16}=65536` distinct images. Hence

- regions in excess of the distinct images: `262144 - 65536 = 196608`;
- every image class has exactly `262144/65536 = 4` preimages;
- unordered colliding pairs: `65536 \times \binom{4}{2} = 65536 \times 6 = 393216`.

The review's correction is right: **196608 is a region excess, not a pair
count**, and the pair count is 393216. The round-2 proposal sentence is
replaced in Result item 4 above, and the pack now pins the whole structure:

```python
cls6 = {}
for R in RG6n:
    k6 = R & IMGset6
    cls6[k6] = cls6.get(k6, 0) + 1
pairs6 = sum(n * (n - 1) // 2 for n in cls6.values())
ok("G6-NEG  image classes are uniform (four preimages each), so the unordered "
   "colliding-pair count is 6*|images| and 196608 is the region excess",
   set(cls6.values()) == {4} and len(cls6) == len(im6n)
   and pairs6 == 6 * len(im6n)
   and len(coll6) == len(RG6n) - len(im6n) and pairs6 != len(coll6), ...)
```

The last conjunct, `pairs6 != len(coll6)`, is the assertion that the two numbers
are genuinely different, so the check cannot be satisfied by conflating them.
Printed facts from the r3 run:

```
POS: |X|=16 regions=65536 images=65536
NEG: |X|=18 regions=262144 images=65536 collisions=196608
NEG sym-diff of the first colliding pair: [(Fraction(-19493, 23520), Fraction(571, 784))]
NEG image classes: 65536, all of size [4]; unordered colliding pairs 393216
NEG regions in excess of distinct images (NOT a pair count): 196608
```

**Terminology correction made inside the pack this round.** My first r3 draft
labelled the new coverage control "every one of the 196608 colliding **pairs**",
repeating exactly the confusion NEW-5 identifies. `coll6` holds **one record per
colliding region** — the first region seen with that image, and a later region
with the same image — so `len(coll6) = 196608` is the region excess. The labels
and comments are corrected in `patch_verify_347_r3.py` and the pack regenerated;
the corrected labels are

```
[PASS] G6-NEG  every one of the 196608 colliding regions differs entirely off the spectral support from its image-class representative
[CTRL FIRED] G6-NEG  the all-collisions test is not vacuous (two on-support singletons differ on-support)
```

and a post-condition in the patch script now asserts that the mislabelled form
occurs 0 times and the corrected form exactly once. **No count changed**: the
re-run gives the same 305 / 278 / 27 / 0.

**The optional extension, stated precisely.** The review (L126) notes the
symmetric-difference property *is* general but was verified for `coll6[0]` only,
and calls this "a coverage gap, not an error". Round 3 closes it as follows.
For each of the 196608 collision records `(S, R)` — `S` the class representative,
`R` a later region with the same image — the pack asserts

```python
OFF6 = set(Xneg) - IMGset6
all(((R - S) | (S - R)) <= OFF6 for R, S in coll6)
```

i.e. every colliding region differs from its representative only in the two
off-support points. The non-vacuity control applies **the same predicate** to a
pair known to differ on the support (`Pr6={Xpos[0]}`, `Ps6={Xpos[1]}`) and
asserts `not ((Pr6-Ps6)|(Ps6-Pr6)) <= OFF6`, together with `len(OFF6) < len(Xneg)`;
it therefore reports VACUOUS if either `OFF6` swallows `Xneg` or the predicate
holds of every record. It fires.

**Why this suffices for all 393216 pairs, and what is not claimed.** The class
key `R \cap IMGset6` is a faithful proxy for the image because the 16 images are
distinct (G6.0), and the check above pins `len(cls6) == len(im6n)`, i.e. the
map from class keys to images is a bijection. Hence every member of a class has
the same intersection with `IMGset6`, so for any two members `R, S` of one class
`R \cap S \supseteq` (class key) and `(R-S)\cup(S-R) \subseteq Xneg \setminus
IMGset6 = OFF6`. The per-record test against the representative establishes
exactly that common intersection, empirically, for the actual `P_6`
implementation. **The test does not enumerate the 393216 pairs**, and I do not
claim that it does; the pair count is computed and pinned separately. Per the
dispatch preference for fast witnesses over exhaustive ones, this is reported
rather than silently replaced by an enumeration. Cost: the whole G6 group went
from 32.1 s (r2) to **35.5 s** (r3), i.e. +3.4 s for the all-collisions sweep
and the 262144-region class enumeration.

**What G6 still does not say.** It is a finite model. It exhibits the two
regimes of a set-map/spectral-support pair; it says nothing about the corpus's
actual `J^Y`, whose spectral measure is not computed here. The dichotomy is
already exhibited in both directions with paired controls, so pushing to further
finite models is recorded at the bottom of "Ranked open avenues" as
negative-aimed and not proposed.

### §6 NEW-6 — runtime attribution, re-measured on the r3 run

Round 2 read "209.9s observed, dominated by G8's symbolic expansions (~175s) and
G6's `2^18`-region enumeration (~32s); **G2 is ~32s and** every other group
under 2s." The review is right that G2 is 0.1 s and that the ~32 s belongs to
G6, which the same sentence already counts, so the breakdown summed to 239 s
against a 209.9 s total. "G2 is ~32s and" is **deleted**.

Re-measured from the r3 pack's own header timings (each header prints
`time.time() - T0`, so a group's cost is the interval from its header to the
next header):

| group | r3 start | r3 cost |
|---|---|---|
| PIN, G1 | 0.0 | 0.0, 0.2 |
| G1b | 0.2 | 2.3 |
| G1c, G1d, G6 | 2.5, 2.6, 2.6 | 0.1, 0.0, — |
| **G6** | 2.6 | **35.5** |
| G2, G2-controls, G3, G3b, G7, G8 | 38.1 … 39.0 | 0.1, 0.2, 0.5, 0.0, 0.1 |
| **G8** | 39.0 | **167.5** |
| G4, G9, G5, G10 | 206.5, 206.7, 206.7, 206.8 | 0.2, 0.0, 0.0, 0.1 |
| **total** | | **206.8** |

So: **G8 = 167.5 s, G6 = 35.5 s, G2 = 0.1 s, total 206.8 s**, and G8 + G6 =
203.0 s = 98.2 % of the run. The largest group other than G8 and G6 is G1b at
2.3 s, so "every other group under 2.5 s" is the accurate form; round 2's
"under 2s" was marginally wrong for G1b in both rounds (r2: G1b = 1.6 s by the
same attribution, which *is* under 2 s — the r3 value 2.3 s is not, because
G1c's sympy setup moved into that interval on this run). The r3 sentence in the
reproduction pack therefore reads: *"206.8 s observed on this run, dominated by
G8's symbolic expansions (167.5 s) and G6's `2^18`-region enumeration (35.5 s);
G2 is 0.1 s and every other group is under 2.5 s."* Timings are
machine-load dependent and are reported as observed, not as invariants; the
invariants are the counts.

All of G6, G7 and G8 remain exact rational or exact polynomial arithmetic;
**there is no numerical tolerance anywhere in the pack**. G6 is written in
`fractions.Fraction` rather than sympy because the sympy form of the same
enumeration exhausted memory (> 6.8 GB RSS, no result in 150 s) in an earlier
round; the assertions are identical and the rewrite is a performance choice,
not a weakening.

### §7 NEW-7 and NEW-8 — labelling and the gate on the identification

**NEW-7.** In the corpus, "route (a)"/"route (b)" are used exclusively for the
two routes of the Problem A missing step (appH L4257, L4262-4265, L4283-4284,
L4287-4288; and appH L10690: "…is the first sub-problem of Problem~A
route~(b)"). Route (a) is "a derivation of `ass:dictionary` from the matrix model
that specifies the Hilbert space, the Weyl map, the continuum limit and the
error at each order in `\Theta`, and that supplies the Presentation-A carrier"
(appH L4257-4262). What avenue 1 describes — proving the payload's
`\mathsf T_a`, `\mathsf\Pi_a`, `P_\epsilon(R)`, `B^\mu` coincide with the 325
first-order lifted momenta and cut — is the identification sub-step of **route
(b) sub-problem 1**. Avenue 1 and Remaining-open-step item 2 are relabelled
accordingly, reserving "route (a)" for the derivation of `ass:dictionary`. This
matters because route (a) is separately and substantially obstructed in the
integrated corpus (appH L4287-4288: the Presentation-A carrier supply is
obstructed under hypotheses (H1)-(H4); the kinetic-sign datum is recorded as not
derivable within the quadratic transfer class on real data; the continuum limit
is supplied only kinematically), and dispatching "proposal 348 = route (a)"
would scope the package against the wrong target.

**NEW-8.** "Gated on nothing unresolved" is **replaced** by the review's text:
gated on the open question of whether the slice-graph dressing reproduces the
Darboux-class selection dressing of appH L3557-3562, which ch06 L165-170 records
as a different construction; proposal 348 should open by deciding whether that
is decidable within the stated hypothesis class.

I re-read both load-bearing passages this round rather than copying the review's
quotation. appH L3557-3562 defines the 325 lifted momenta "with the
positive-definite form `h` and its selection taken as inputs and the background
profile `b` smooth", for "coordinate matrices within Hilbert-Schmidt distance of
a Darboux tuple", whereas the payload's `\mathsf\Pi_a=-i\mathsf T_a` are defined
from the slice graph `\Gamma_\epsilon` on the slice one-particle space. ch06
L165-170 records that `sec:status-A` gives "a different, selection-based
first-order construction of a commuting dressing of the `J_\mu` and of its joint
spectral projections, not of the algebra". The two dressings are therefore not
known to be the same construction, and the payload's C4 is conditional and C13
marks "on nonconstant backgrounds" conditional for exactly this reason. **No
assumption that the two coincide is made anywhere in this package.**

### §8 Decisions (i) and (ii), and what they change

**(i) Drop `\mathsf\Pi_\beta`.** Taken as the review recommends. Reason: the
symbol is undeclared (the notation list declares exactly four), it collides with
the declared slice `\mathsf\Pi_a` while carrying a bulk index `\beta`, and the
corpus already uses `\Pi_a` for kernel momenta at appH L10253. The alternative
variant — keep the symbol, change "Four symbols" to "Five", list it — would put
two distinct operators under one symbol in one paragraph and needs an extra
clarification the recommended variant does not. **Rejected alternative.** The
conjugated lift is instead named in words and written out explicitly, so nothing
is lost: the object is fully determined by
`\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}`, and its two
properties are carried by G10a/G10b. Consequence for the guards: the
`\mathsf{\Pi}` token pin drops from 7 to 6 and a new `ban-Pi-beta` guard prevents
regression.

**(ii) Qualify the opening denial.** Taken. Payload L5-9 now reads

```latex
rather than supplying a further ingredient. It does not construct the
Presentation-A algebra of Definition~\ref{def:rhoD} as an operator algebra:
the operators below are new objects on the slice one-particle space, and their
identification with the first-order lifted momenta and cut recorded above is
not established here.
```

This aligns the opening denial with the closing denial at L101-103 ("they do not
construct the algebra as an operator algebra on the matrix Hilbert-Schmidt
space"), removing the only residual friction with appH L3560-3562 identified in
ruling 7. **The denial is strengthened in scope, not weakened**: "as an operator
algebra" narrows what is denied constructing, and the paragraph still denies
constructing the Presentation-A algebra, still denies the identification, and
still leaves Problem A OPEN. The phrase "as an operator algebra" now occurs
exactly twice in the payload (L6 and L102) and is pinned by `req-op-algebra-qual`
and `req-opening-qual`; the certificate probe `'as an operator algebra'` returns
**2** on the spliced file. No new physics, no new assumption.

Side effect, handled: the rewrap separates "is" from "not established here" by a
line break, so `req-not-established` was widened to
`rb"is\s+not\s+established\s+here"` (§1). Without that the guard would have gone
dead silently — the failure mode the generator's own controls exist to catch,
and one the kit's single injected token control would not have caught.

**(iii)** New-7 relabelling: see §7.

## Claim classification

| # | claim | class |
|---|---|---|
| C1 | `\mathsf T_a=\partial_a+(\partial_a\Gamma_\epsilon)\partial_s` annihilates `x^s-\Gamma_\epsilon`, commutes pairwise; `[z^a,\mathsf\Pi_b]=i\delta_{ab}`, `[\mathsf\Pi_a,\mathsf\Pi_b]=0` exact at every order in `\epsilon` (G2, six cases) | **established identity**, *conditional on the slice-graph hypothesis class* |
| C2 | `P_\epsilon(R)=1_{\sigma_\epsilon^{-1}(R)}(J^Y)` is a PVM; the three relations hold exactly; `R\mapsto P_\epsilon(R)` is a Boolean-algebra **homomorphism** (G1, G1b) | **established derivation** |
| C2i | injectivity of that homomorphism for the corpus's `J^Y` and `\sigma_\epsilon` | **unresolved** (open); G6 exhibits both regimes in a finite model |
| C3 | `B^\mu=-iX_\epsilon^{\mu\beta}\partial_\beta\log\rho_\epsilon`, `\mathrm{div}\,X_\epsilon^\mu=0`, `B_1=0`, `B_2=-(i/2)\theta_0^{\mu\beta}\partial_\beta|\nabla H_1|^2` | **established identity** against the **graph** density; density-sensitive; does not extend the centre beyond first order |
| C4 | the presentation on nonconstant backgrounds is *the* Presentation-A algebra of `def:rhoD` | **conditional / not claimed** — the identification is not established (payload L6-9, L102-103) |
| C5 | `\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}` = plain lift + symmetrisation shift; skew for `\int uv\rho_\epsilon` with no residual bulk term; plain lift alone leaves `i(\partial\rho)fg` | **established identity** (formal-adjoint level only; G10a-G10d). **No** self-adjointness or Hermitian-ness claim |
| C6 | `[M_\chi,\mathsf\Pi_k]=i\partial_k\chi`; unit surface density with normal datum `-n_k`, a covector; the transport datum is a scalar `-\int_{\partial R}\mu v_1\cdot n`; the two do not coincide | **established** for the d=2 unit-circle witness **plus** a general type mismatch; **not** a classification over all `d` and all `b` |
| C7 | `s_1=v_1=\theta_0 b` | **established identity** (matches appH L3954) |
| C8 | the O(`\epsilon`) transport for nonconstant `v_1` in d=2 and d=3, Jacobian load-bearing, residual `O(\epsilon^2)` not zero | **established at O(`\epsilon`) only** (G8) |
| C9 | the truncation `X_\epsilon\to\theta_0` is order-consistent through `\epsilon^2` and changes `B_3` | **established** (G9); C16's full-flux `B_3` is a **re-derivation**, not an import |
| C10 | the state clause | **formal**; `Q_X` resolvent-series convergence **unresolved** (carried from 346) |
| C11 | the cut/momentum cross-relation | **unresolved**, currently unnamed |
| C12 | the centre beyond first order | **unresolved**; density-dependence of appH L3911-3913 carried, not settled |
| C13 | "on nonconstant backgrounds" | **conditional**; gated on C4 and on the NEW-8 dressing question |
| C14 | Problem A status | `OPEN` / `CRITICAL PATH for the matrix-derived label` / `PROGRAMME CONDITIONAL` — **unchanged, no label proposed** |

**Literature.** No citation is added, removed or changed by this package; the
payload introduces no new `\ref` beyond `def:rhoD` and `ass:dictionary`, both of
which already occur in the anchored corpus (token pins: `def:rhoD` 2,
`ass:dictionary` 1). Consequently no BibTeX record was checked this round and
`scripts/citecheck.py` was not run. **No reference is claimed as verified or
unverified**, because none is relied on.

## Proposed changes

**One file changes: `chapters/appH-microscopic-proofs.tex`.** One block is
inserted. Nothing is replaced, deleted or reworded anywhere else, and no stale
passage elsewhere requires a companion edit: the payload is an insertion before
the "Missing step." paragraph, and the bounded lists at appH L3630 and L3697 are
already aligned with it (ruling 7, re-checked this round).

### Insertion

- **File.** `chapters/appH-microscopic-proofs.tex`
- **Anchor.** `\paragraph{Missing step.}` — the first line of the
  "Missing step." paragraph of the Problem A ledger section.
- **Anchor location.** byte offset **580010**, PRE line **4255**, preceded by a
  CRLF blank line, occurring **exactly once** in the file. All four facts are
  asserted by the generator (with four injected controls: uniqueness,
  blank-before, anchor-absent, offset) and by the pack's PIN group.
- **Quoted boundary, immediately before the anchor** (the last sentence of the
  preceding paragraph, kept unchanged):

  > `…is not derived. The Lorentzian section is not treated and the positivity of \(P_X\) is not claimed. This state-of-the-Gaussian-action paragraph leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its completion PROGRAMME CONDITIONAL.`

- **Quoted boundary, immediately after the anchor** (kept unchanged):

  > `\paragraph{Missing step.}` / `Either route of the Problem~A item of Section~\ref{sec:ch17-done}:` / `(a)~a derivation of Assumption~\ref{ass:dictionary} from the matrix model that specifies the Hilbert space, the Weyl map, the continuum limit and the error at each order in \(\Theta\), and that supplies the Presentation-A carrier, t…`

- **What is kept.** Everything above and below. The splice is
  `replace(anchor, payload + anchor)`, so the anchor and all surrounding text
  survive byte-identically.

### The payload (final r3 text, 110 lines)

This is the exact content of `payload_src_347_r3.tex`. The two blocks changed
from round 2 are marked **[r3 NEW-1]** and **[r3 decision (ii)]**; every other
line is byte-identical to `payload_src_347_r2.tex`.

```latex
\paragraph{Slice generators and relations on nonconstant backgrounds (formal
continuation; bounded).}
This paragraph assembles generators and relations on the slice one-particle
space from the slice, transport and state data of the preceding paragraphs,
rather than supplying a further ingredient. It does not construct the
Presentation-A algebra of Definition~\ref{def:rhoD} as an operator algebra:
the operators below are new objects on the slice one-particle space, and their
identification with the first-order lifted momenta and cut recorded above is
not established here.
Keep the notation of those paragraphs: the dressed coordinate
\(\sigma_\epsilon^\mu=y^\mu+\sum_{n\ge1}\epsilon^n s_n^\mu\), the slice graph
\(\Gamma_\epsilon(z)=\sum_{n\ge1}\epsilon^nH_n(z)\), the induced density
\(\rho_\epsilon=(1+|\nabla\Gamma_\epsilon|^2)^{1/2}\) of the slice, the dressed
flux \(X_\epsilon^{\mu\beta}=\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\),
and the state kernel \(Q_X\) of the paragraph above. Four symbols are new here:
the slice tangent frame \(\mathsf{T}_a\), the lifted momenta
\(\mathsf{\Pi}_a=-i\mathsf{T}_a\), the cutoff multiplier \(M_\chi\) and the
symmetrisation shift \(-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\). The
material the missing step below names, namely slice, canonical momenta, state
and centre, is presented in four statements, the slice and the momenta together
and the cut as an extra clause. The slice and the cut are exact at every order
in \(\epsilon\); the centre clause is an exact bulk-term identity against the
graph density but does not extend the centre beyond first order; the state
clause is the one that remains formal.

The slice clause is exact. The slice is the graph of \(\Gamma_\epsilon\) over
the slice-transverse coordinates \(z\), so its tangent frame is
\(\mathsf{T}_a=\partial_a+(\partial_a\Gamma_\epsilon)\partial_s\), which
annihilates the graph-defining function \(x^s-\Gamma_\epsilon\), commutes
pairwise, and with the lifted momenta \(\mathsf{\Pi}_a=-i\mathsf{T}_a\) gives
\[
  [z^a,\mathsf{\Pi}_b]=i\,\delta_{ab},
  \qquad
  [\mathsf{\Pi}_a,\mathsf{\Pi}_b]=0,
\]
at every order in \(\epsilon\) and with no remainder. The first-order
restriction recorded earlier as holding ``up to that tilt and the induced
density'' is thereby accounted for: the tilt is exactly the graph tangency,
and the induced density is exactly the weight on the slice one-particle space.

The centre clause is a bulk-term identity against the graph density and is
carried by a single function. Against the graph density \(\rho_\epsilon\) of
the slice one-particle space the bulk term of the density-weighted adjoint is
\(B^\mu=-iX_\epsilon^{\mu\beta}\partial_\beta\log\rho_\epsilon\), with
\(\mathrm{div}\,X_\epsilon^\mu=0\), and the momentum-side object controlled by
the same function is the \(\rho_\epsilon^{1/2}\)-conjugated lift
\(\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}\), which is the
plain lift \(-i\partial_\beta\) plus the symmetrisation shift
\(-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\). Its formal adjoint for the
bilinear pairing \(\int u\,v\,\rho_\epsilon\) used above is minus itself, with
no residual bulk term, while the plain lift \(-i\partial_\beta\) alone leaves
the residual \(i\,\partial_\beta\log\rho_\epsilon\). Since
\[
  \log\rho_\epsilon=\tfrac{\epsilon^2}{2}|\nabla H_1|^2
  +\epsilon^3\,\nabla H_1\!\cdot\!\nabla H_2+O(\epsilon^4),
\]
the bulk term vanishes at first order and its second-order term is
\(-\tfrac{i}{2}\theta_0^{\mu\beta}\partial_\beta|\nabla H_1|^2\), the recorded
values, and the momentum shift likewise begins at second order. This is the
Gauss-law side of the identification and it is density-sensitive: against the
cut Jacobian density the recorded bulk term is of order \(\epsilon\) and
generally nonzero, so the second-order Gauss-law centre depends on which
density the smearing uses. The centre identification and the lifted momentum
are thus governed by one computable function of the slice data.

The cut clause is exact and is a projection-valued measure. The dressed cut is
\(P_\epsilon(R)=1_{\sigma_\epsilon^{-1}(R)}(J^Y)\), the constant-block cut with
the region relabelled by the symbol, and \(\sigma_\epsilon\) enters only
through the set map \(y\mapsto\sigma_\epsilon(y)\), so that no further star
product enters the relations among the cut projections, the whole
noncommutativity being carried by \(\sigma_\epsilon\) itself. Hence
\(P_\epsilon(R)P_\epsilon(R')=P_\epsilon(R\cap R')\),
\(P_\epsilon(R)^2=P_\epsilon(R)\) and \(P_\epsilon(R)^*=P_\epsilon(R)\) hold
exactly at every order, and the map \(R\mapsto P_\epsilon(R)\) is the pullback
of the constant-block projection-valued measure along \(\sigma_\epsilon\), hence
a homomorphism of Boolean algebras. It is injective, and therefore an
isomorphism onto its image, only if \(\sigma_\epsilon\) does not identify two
regions that differ on a set of positive spectral measure of \(J^Y\); that
condition is not established here, and it fails outright when the spectral
measure of \(J^Y\) is carried by a finite set.

The cut and the momenta do not commute with each other, and the defect is a
boundary flux whose normal datum differs from that of the recorded transport.
For a cutoff \(\chi\) equal to one on the relabelled region,
\[
  [M_\chi,\mathsf{\Pi}_k]=i\,\partial_k\chi,
\]
the density term cancelling because it is a multiplication, and as \(\chi\)
approaches the indicator of the region this is a unit surface density on the
boundary, with normal datum \(-n_k\) for \(n\) the outward normal. The
recorded first-order boundary transport is a different object with a different
datum: with \(s_1=v_1=\theta_0b\), the \(\epsilon\)-coefficient of the
pulled-back cut integral is \(-\int_{\partial R}\mu\,v_1\cdot n\), a scalar
density, the divergence-theorem form of the first-order boundary term, the
induced Jacobian being load-bearing as soon as \(v_1\) is nonconstant. The two
normal data do not coincide, so the defect is not the transport.

These are formal statements about generators and relations on the slice
one-particle space. They do not establish existence, convergence, positivity
or self-adjointness of any operator; they do not resolve the unresolved
resolvent-series convergence of the state kernel \(Q_X\); they do not
construct the algebra as an operator algebra on the matrix Hilbert-Schmidt
space, nor the algebraic inclusion of the missing step below generated by
\(K_0\) or by \([\hat X,\Phi]\), and they supply neither the reduced state nor
the modular Hamiltonian of Definition~\ref{def:rhoD}; they do not extend the
centre beyond first order; they do not address the identification sub-problem;
and Assumption~\ref{ass:dictionary} is not derived. The slice-generators
paragraph leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label,
and its completion PROGRAMME CONDITIONAL.
```

**[r3 decision (ii)]** — payload L5-9 (r2 L5-8): **323 B joined against 300 B
in round 2, +23 B and +1 line**. "It does not construct the Presentation-A
algebra of Definition~`def:rhoD`: the operators below are new objects…" becomes
"It does not construct the Presentation-A algebra of Definition~`def:rhoD` **as
an operator algebra**: the operators below are new objects…". Wording only; the
denial is kept and its scope is aligned with the closing denial at payload
L102-103.

**[r3 NEW-1]** — payload L46-52 (r2 L45-51), the 7-line block quoted in §1 and
§2 above: **495 B joined against 428 B in round 2, +67 B with no change in line
count**. The false identification is removed, the undeclared `\mathsf\Pi_\beta`
is dropped, and "alone" is added to the plain-lift clause.

**Labels and citations introduced.** None. The payload references only
`def:rhoD` (2 occurrences) and `ass:dictionary` (1 occurrence), both pre-existing
and both verified present in the corpus. No new `\label`. The kit's `new-label`
guard fires on an injected control, and `ban-label` is one of the 43 package
guards.

**Status sentence.** Exactly one, at the end of the contiguous block: "The
slice-generators paragraph leaves Problem~A OPEN, CRITICAL PATH for the
matrix-derived label, and its completion PROGRAMME CONDITIONAL." This matches
the house style of the preceding paragraph verbatim and matches the ledger entry
at appH L16-17. **No status, priority or completion classification is changed
anywhere**, in the payload or in any other file.

**Process language.** None. The generator's `process-language` guard fires on an
injected control; the payload contains no "as proposed above", no "the
researcher", no round references.

### Files changed outside the manuscript

None. `bib/` is untouched (no new entry, so `append_bib` is not used and
`scripts/citecheck.py` is not run). `chapters/ch06-entanglement-equilibrium.tex`
and `chapters/ch17-agenda.tex` are untouched. m10 is **not** acted on: neither
ch06 L162-164 nor appH L3560-3562/L10690 is edited.

## Verification scripts

All paths are absolute under
`C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\`.
No script under `scratch/gk347/` or `scratch/gk347r2/` was run or imported, and
`proposals/344-every-order-dressed-symbol-cut/verify_A_cut.py` was not run,
imported or executed. **Every check below is my own.**

### Artifact list (sha1, bytes)

| file | bytes | sha1 |
|---|---|---|
| `payload_src_347_r3.tex` | 6899 | `9da332c8a05bc43baab6e3f60902fdf49fcf62e9` |
| `patch_verify_347_r3.py` | 15679 | `fc2c7e84243465bd1c26cc7304158e166de4cf93` |
| `verify_347_r3.py` | 46201 | `8279e28461f8b5ac6671616bf6949c4e084dd042` |
| `output_verify_347_r3.txt` | 18302 | `d810d3143cb01da21348a7d276bf743717f9265e` |
| `make_payload_347_r3.py` | 19734 | `0f047c835e763f67a85aec5956ee3133bb7a1d91` |
| `output_payload_347_r3.txt` | 5547 | `407a35a269b45617b8173c883444276537a7a2d5` |
| `appH-spliced-347-r3.tex` | 1866501 | `ba6c21aceb7e573075d0961fd2ae91aa75bdd46b` |
| `output_cert_347_r3.txt` | 886 | `98fb64d28486ff6d7e3e475430b37a806affafb1` |
| `ast_scan_347_r3.py` | 7715 | `af07b59de2c81de0232f80743ccfe70bb2d505ec` |
| `output_ast_scan_347_r3.txt` | 1759 | `307ff1bce91d9b660219edb62605f0ddbf5b43f8` |
| `proposal-r3.md` | (this file; a file cannot carry its own hash) | — |

Inputs read, not modified: `payload_src_347_r2.tex` (6809 B,
`01dc4cfbf16c88cf4759b237d9ada5ff97edb007`), `verify_347_r2.py` (39241 B,
`5cceaa47a153f6d13ddc16d10ac6ddcbc7a2d4ff`), `review-r2.md` (49677 B,
`41e1f75298dd8511d4c9ee372f7b25ad566034b5`), `proposal-r2.md` (65285 B,
`74be7b93822c001c64d2ea49981355becb4d293c`), and
`chapters/appH-microscopic-proofs.tex` at PRE (1859491 B,
`c83805d5152d5c2c58ecc1c6548cef8b57923af5`).

### What each script checks

**`patch_verify_347_r3.py`** — builds `verify_347_r3.py` from the pinned r2
source by **7 asserted exactly-once `sub()` replacements**, then post-conditions
and `ast.parse`. It never edits the r2 source in place. The post-conditions
assert: the dead-control code form is gone and every surviving mention of the
phrase lies on a `#` line; the live anchor control occurs once; the r3 `G7d`
unit-norm check occurs once and the r2 form zero times; the G7e/G7f witness code
occurs once each; `OFF6` and `Pr6` occur once each; the superseded first-draft
round-3 controls ("doubling the transport datum", "halving the transport datum")
occur zero times; the one-sided G6 control form occurs zero times; and the
NEW-5 terminology correction holds (the mislabelled "colliding pairs differs
entirely" occurs 0 times, "colliding regions differs entirely" exactly once,
"image-class representative" exactly once, "the all-pairs test is not vacuous"
0 times). Run output: `edits applied: 7`, `post-conditions OK; AST parses`.

**`verify_347_r3.py`** — 305 exact-arithmetic checks in 16 groups. Symbolic
identities are sympy `expand`/`simplify` to zero; the G6 finite model is
`fractions.Fraction` and set arithmetic; **no numerical tolerance anywhere**.
Groups: PIN (repository pins), G1 (cut is a PVM, exact every order), G1b
(pullback is a Boolean homomorphism, set level), G1c/G1d (controls: non-pullback
relabeling and noncommuting generators break the PVM structure), G6 (injectivity:
positive and negative regimes, all-collisions symmetric difference, image-class
structure), G2 (slice-tangent lift, exact CCR, six `(d,s,N)` cases), G3 (defect
is a boundary normal flux), G3b (`s_1=v_1=\theta_0 b`), G7 (defect datum versus
transport datum, B2, with witnesses and ratios), G8 (O(`\epsilon`) transport with
nonconstant `v_1`, m3), G4 (`\log\rho_\epsilon` reproduces `B_1=0`, `B_2`), G9
(truncation order-consistency and `B_3`, m4), G5 (bilinear formal adjoint,
343/345), G10 (symmetrisation shift, m5 — the group that covers the NEW-1
correction).

**`make_payload_347_r3.py`** — kit selftest; payload-source hygiene with 7
controls; the PRE pin with 3 controls; the anchor with 4 controls; escape
survival with 2 controls; the kit guards with a `GuardConfig` and a dedicated
token-count control pair; 43 package-specific guards each with an injected
positive control; the canonical splice with 3 controls; and the byte accounting.
It writes only `appH-spliced-347-r3.tex`. **It is idempotent**: re-running it
produces a byte-identical log and a byte-identical spliced file (verified this
round by piping a fresh run through `diff` against the persisted
`output_payload_347_r3.txt` — identical — and re-hashing the spliced file to
`ba6c21ac…`).

`GuardConfig` used: `start=b"\\paragraph{"`,
`closer=b"PROGRAMME CONDITIONAL.\r\n\r\n"`,
`closer_token=b"paragraph leaves Problem~A OPEN"`, `ascii_only=True`,
`max_inline=90`,
`token_counts={rb"\mathsf{T}": 4, rb"\mathsf{\Pi}": 6, rb"M_\chi": 2,
rb"def:rhoD": 2, rb"ass:dictionary": 1, rb"PROGRAMME CONDITIONAL": 1}`.

### Reproduction pack

Exact re-run commands, from the repository root
`C:\Users\redgi\Projects\namcg-lab@gpu`, and the invariant output each must
produce. All use `python -I`. Suggested order: R0 and R4 (instant) -> R2 (~2 s)
-> R3 (~3 min) -> R1 (~207 s, last or in the background).

**R0 — the AST tautology scan (instant; independent confirmation of NEW-2).**

```
cd "C:/Users/redgi/Projects/namcg-lab@gpu"
python -I proposals/347-presentation-a-algebra-assembly/ast_scan_347_r3.py
```

Expected invariant output: exit code **0**, `failures: 0`, last line
`AST SCAN PASS`, and the three-row table above reproduced exactly --
r1 37/13 with 0 candidates, **r2 76/25 with 2 candidates both at L107**,
**r3 80/27 with 0 candidates** -- plus the four positive-control `[PASS]` lines
and 16 `[PASS]` / 0 `[FAIL]` in total. This scan reads `verify_347_r1.py`,
`verify_347_r2.py` and `verify_347_r3.py` and their persisted outputs; it writes
nothing and imports nothing from the repository.

**R1 — the verification pack (~207 s; it is the long one).**

```
cd "C:/Users/redgi/Projects/namcg-lab@gpu"
python -I proposals/347-presentation-a-algebra-assembly/verify_347_r3.py
```

Expected invariant output (last five lines):

```
checks / controls run : 305
failures              : 0
elapsed               : <varies; 206.8s observed>
RESULT                : ALL CHECKS AND CONTROLS PASS
```

and the exit code must be 0. Hard invariants, independent of machine load:
`[PASS]` **278**, `[CTRL FIRED]` **27**, `[FAIL]` **0**, `[CTRL VACUOUS]` **0**,
`[CTRL DEAD]` **0**, and the per-group tallies of §3 (PIN 8/2, G6 15/3, G7 8/7,
and the rest as tabulated). Elapsed time is **not** an invariant.

**R2 — the generator (~2 s).**

```
cd "C:/Users/redgi/Projects/namcg-lab@gpu"
python -I proposals/347-presentation-a-algebra-assembly/make_payload_347_r3.py
```

Expected invariant output, paste verbatim from `output_payload_347_r3.txt`:

```
SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
src sha1 9da332c8a05bc43baab6e3f60902fdf49fcf62e9  6899 B
PRE sha1 c83805d5152d5c2c58ecc1c6548cef8b57923af5  1859491 B  11571 CRLF  -- pin OK
INS sha1 36f64282b901737dee5b74def412678bcd0dfa3e  7010 B  CRLF=110
escape-survival: OK (backslash multiset identical)
payload guards: CLEAN
extra guards: CLEAN
package guards: 43, injected controls fired: 43
PRE   sha1 c83805d5152d5c2c58ecc1c6548cef8b57923af5  1859491 B
POST  sha1 ba6c21aceb7e573075d0961fd2ae91aa75bdd46b  1866501 B
anchor PRE line 4255, POST line 4365
payload POST lines 4255-4364
POST arithmetic: 1859491 + 7010 = 1866501  OK
generator controls fired : 63
generator controls dead  : 0
GENERATE OK
```

Kit `CTRL-FIRED` lines, all 23 present: `bom`, `bare-lf`, `bare-cr`,
`control-byte`, `double-blank`, `trailing-ws`, `label:no-such-label-kit`,
`display-balance`, `inline-balance`, `brace-balance`, `long-inline`,
`non-ascii`, `start`, `closer`, `closer-count`, `closure-claim`,
`process-language`, `new-label`, `escape-tail`, `inline-split`,
`double-backslash-cmd`, `orphan-name`, `token-count:\mathsf{T}`.

Package `ECTRL-FIRED` lines, all 43 present: `ban-EJ`, `ban-Pi-beta`,
`ban-algebra-title`, `ban-bare-Pi_a`, `ban-bare-T_a`, `ban-bare-inclusion`,
`ban-centre-exact`, `ban-exactly-transport`, `ban-isomorphism`, `ban-label`,
`ban-selfadj-claim`, `ban-shift-identified`, `ban-symmetric`, `req-K0`,
`req-Mchi`, `req-against-graph-density`, `req-alone-leaves`, `req-bilinear`,
`req-carried-by-sigma`, `req-conjugated-lift`, `req-density-sensitive`,
`req-does-not-construct`, `req-finite-support`, `req-formal-adjoint`,
`req-four-statements`, `req-gauss-law`, `req-hatX-Phi`, `req-homomorphism`,
`req-injective-cond`, `req-mathsf-Pi`, `req-mathsf-T`, `req-minus-itself`,
`req-no-star-product`, `req-not-established`, `req-not-transport`,
`req-op-algebra-qual`, `req-opening-qual`, `req-plain-plus-shift`,
`req-reduced-state`, `req-slice-momenta-together`, `req-status`,
`req-symshift`, `req-two-data`.

**R3 — the out-of-repo compile certificate (~3 min; needs a writable scratch
directory OUTSIDE the repository).**

```
cd "C:/Users/redgi/Projects/namcg-lab@gpu"
python -I scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/namcg347r3cert" "chapters/appH-microscopic-proofs.tex=proposals/347-presentation-a-algebra-assembly/appH-spliced-347-r3.tex" --probe "Slice generators and relations" --probe "conjugated lift" --probe "homomorphism of Boolean algebras" --probe "the defect is not the transport" --probe "as an operator algebra" --probe "paragraph leaves Problem"
```

Expected invariant output (paste verbatim from `output_cert_347_r3.txt`):

```
ba6c21aceb7e573075d0961fd2ae91aa75bdd46b chapters/appH-microscopic-proofs.tex (1866501 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 1, > 2.0pt 0, max 0.245pt
Output written: 728 pages, 5041223 bytes
probe 'Slice generators and relations': 1
probe 'conjugated lift': 1
probe 'homomorphism of Boolean algebras': 1
probe 'the defect is not the transport': 1
probe 'as an operator algebra': 2
probe 'paragraph leaves Problem': 3
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

The certificate **targets the hash `ba6c21aceb7e573075d0961fd2ae91aa75bdd46b`**
(1866501 B) — i.e. it compiles the very file the splice produced, not a rebuild.
Page count 728 and `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` are the
invariants; both are identical to the round-2 certificate, so the r3 payload adds
no right-margin breach and no page. The probe `'as an operator algebra': 2` is
the decision-(ii) marker: it must be 2 (payload L6 and L102), and it would be 1
if only the closing denial were present.

**R4 — repository pins (instant; asserts nothing outside the proposal folder
changed).**

```
cd "C:/Users/redgi/Projects/namcg-lab@gpu"
git rev-parse HEAD                      # 14819d7dfd07b95a85f2f243c95959199769141f
git status --porcelain                  # only ?? proposals/347-presentation-a-algebra-assembly/...
git diff --check                        # rc=0, no output
python -I -c "import hashlib;b=open('chapters/appH-microscopic-proofs.tex','rb').read();print(len(b),hashlib.sha1(b).hexdigest())"
# 1859491 c83805d5152d5c2c58ecc1c6548cef8b57923af5
```

Expected: HEAD `14819d7dfd07b95a85f2f243c95959199769141f`; branch `local/gpu`;
`git status --porcelain` lists **only** untracked files inside the proposal
folder (the eight r3 artifacts plus `review-r2.md`, which the gatekeeper wrote);
`git diff --check` silent; appH still at PRE. **PRE is confirmed still
`c83805d5152d5c2c58ecc1c6548cef8b57923af5` at 1,859,491 B** — proposal 347 has
not been integrated, so the anchor is unchanged and the splice arithmetic is the
same shape as in round 2.

### Splice arithmetic

```
PRE   c83805d5152d5c2c58ecc1c6548cef8b57923af5   1859491 B   11571 CRLF   no BOM
INS   36f64282b901737dee5b74def412678bcd0dfa3e      7010 B     110 CRLF
POST  ba6c21aceb7e573075d0961fd2ae91aa75bdd46b   1866501 B
      1859491 + 7010 = 1866501   OK   (the payload ends CRLF CRLF, so the
                                       canonical replace(anchor, payload+anchor)
                                       adds exactly the payload bytes)
anchor PRE line 4255 -> POST line 4365   (offset 580010)
payload occupies POST lines 4255-4364
```

Round 2 for comparison: INS 6919 B / 109 CRLF / `d2f2e595…`; POST 1866410 B /
`959d93ec…`; anchor POST line 4364; payload POST lines 4255-4363.

Delta, measured block by block on the LF-only sources:

| block | r2 | r3 | delta |
|---|---|---|---|
| decision (ii), payload L5-9 (r2 L5-8) | 300 B / 4 lines | 323 B / 5 lines | **+23 B, +1 line** |
| NEW-1, payload L46-52 (r2 L45-51) | 428 B / 7 lines | 495 B / 7 lines | **+67 B, 0 lines** |
| every other line | — | — | byte-identical |
| source total | 6809 B / 108 LF | 6899 B / 109 LF | +90 B, +1 LF |

The CRLF payload delta is **+91 B**, not +90: the one added line contributes one
extra CR on top of its LF. The accounting identity is
`INS = source bytes + number of LF + 2`, and it holds in both rounds
(6809 + 108 + 2 = 6919; 6899 + 109 + 2 = 7010); the `+2` is the blank-line CRLF
that keeps the canonical `replace(anchor, payload + anchor)` join exact.

### Limits of the pack (recorded, per m4 and the dispatch)

- **G4 truncates the flux.** G4 sets `X_\epsilon\to\theta_0` in
  `B^\mu=-iX_\epsilon^{\mu\beta}\partial_\beta\log\rho`. G9 shows this is
  order-consistent for `B_1` and `B_2` and that it changes `B_3`. **Any future
  package claiming an `O(\epsilon^3)` centre result must not inherit this
  truncation.** G9 supplies the full-flux `B_3` (C16) so the limitation is bounded
  rather than open.
- **G8 covers the `O(\epsilon)` coefficient only.** The inverse map used is
  `G_\epsilon(y)=y-\epsilon v_1(y)`, the inverse of
  `\sigma_\epsilon(y)=y+\epsilon v_1(y)+O(\epsilon^2)` to `O(\epsilon)`; the
  residual `\det DG_\epsilon-(1-\epsilon\,\mathrm{div}\,v_1)` is asserted to be
  `O(\epsilon^2)`, not zero.
- **G6 is a finite model** (§5). It says nothing about the corpus's actual `J^Y`.
- **G7 is a witness plus a type argument** (§4), not a classification over all
  `d` and all `b`.
- **The all-collisions test does not enumerate the 393216 pairs** (§5); it tests
  every collision record against its class representative and pins the class
  structure from which the all-pairs statement follows.
- **G10 is a formal-adjoint statement at the level of densities.** It proves no
  operator-theoretic property: no self-adjointness, no essential self-adjointness
  on a domain, no spectral claim.
- **No check in this pack establishes existence, convergence, positivity or
  self-adjointness of any operator**, and none is claimed.
- **Green checks are not coverage.** The round-2 lesson (a 299-check pack and the
  integrated text disagreed on one sentence) is addressed in §1 by mapping every
  clause of the corrected sentence to the check that asserts it. The gatekeeper
  should re-read that mapping rather than trust the count.

## Decisions Taken

Binding orchestrator decisions were followed and are **not** re-litigated: drop
the undeclared `\mathsf\Pi_\beta` using the gatekeeper's recommended variant,
keeping the declared four-symbol list intact; qualify the opening denial "as an
operator algebra"; relabel avenue 1 and Remaining-open-step item 2 from "route
(a)" to "route (b) sub-problem 1: the identification". Binding "do not"
instructions were honoured: m2 not reopened; m10 not acted on; the identification
not attempted (proposal 348, not started); no gatekeeper witness script run or
imported; no r1/r2 artifact modified; `review-r1.md` taken as context only.

Decisions I took myself this round, none of which changes a status, priority,
completion label, Chapter 17 scope, critical-path set or core assumption:

1. **NEW-1 implemented with a formatting deviation, not a content deviation.**
   The review's literal snippet cannot be pasted (it trips `inline-split` and
   `long-inline` at `max_inline=90`). I re-wrapped it so no inline body exceeds
   69 B and no inline group is split, keeping every clause the review verified.
   *Rejected alternatives:* (i) paste it verbatim and loosen `max_inline` — not
   allowed without author approval, and it is an author directive; (ii) put the
   identity in a display — rejected because it is not the payload's own result
   and would give the paragraph a fourth display, changing its shape for no
   mathematical gain; (iii) split the identity across two inline groups as the
   review has it but shorten one side — rejected because the review's own clause
   list requires both `S` and the decomposition to appear, and any shortening
   loses a verified clause.
2. **NEW-3 strengthened rather than renamed.** The review offered "rename to
   match, or sweep several `\theta`". I proved the exact all-`\theta` unit-norm
   identity instead, which makes the original name true. *Rejected alternative:*
   rename to "nonzero at `\theta=\pi/3` in at least one component" — strictly
   weaker than what is available at no extra cost, and it would leave the
   payload's "nonzero for every `\theta`"-style generality unproved.
3. **NEW-4 answered through the ratio, not through the disjunction.** Substituting
   the witnesses and keeping a disjunction would leave a control whose failure
   mode is invisible. Computing the exact rescaling factor at each witness and
   showing it non-constant gives two independently falsifiable controls that also
   state the mathematical content. *Rejected alternative:* drop the `or` and
   test each disjunct at a fixed witness (allowed by the review) — it produces
   two controls but conveys less, since the ratio form exhibits *why* no constant
   rescaling works.
4. **NEW-5 terminology fixed inside the pack, and the optional coverage
   extension taken.** My first r3 draft repeated the round-2 mislabelling in the
   new control's name; I corrected the label and the comments and added a
   post-condition so it cannot regress. I extended the symmetric-difference test
   from `coll6[0]` to every collision record (+3.4 s) rather than leaving the
   coverage gap, and I report that it does not enumerate the 393216 pairs.
   *Rejected alternative:* enumerate all 393216 pairs explicitly — the property
   follows from the pinned class bijection, and the enumeration would add cost
   without adding a distinguishable assertion.
5. **No further G10 control added.** §1 records why a direct "the shift alone is
   not the conjugated lift" control would be redundant with G10a and would change
   the pinned counts without adding coverage.
6. **NEW-6 numbers re-measured on the r3 run rather than carried from r2.** The
   r2 attribution was wrong and the r3 run's timings differ from r2's, so the
   reproduction pack now quotes r3 numbers and labels elapsed time as
   machine-load dependent, with the counts as the invariants.
7. **The reproduction pack pins ACTUAL counts, not the review's expected ones.**
   305 / 278 / 27 / 0, with the item-by-item accounting of §3 explaining every
   difference from 298 / 274 / 24. The dispatch required this explicitly.
8. **`req-not-established` widened** to `is\s+not\s+established\s+here` because
   decision (ii) rewrapped the sentence. Without this the guard would have gone
   dead — a silent regression the kit's single injected token control would not
   catch, which is why the generator carries its own two-part token-count
   control.
9. **The certificate probe list was extended** with `'as an operator algebra'`
   (expected 2) so that decision (ii) is machine-checked in the compiled output
   and not only in the source.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies.

Reasons. (i) The package derives no new mathematical result this round: the
correction removes a false sentence, and the identities it replaces were already
in the round-2 package and already re-derived by the gatekeeper in ruling 2.
(ii) No critical-path problem is advanced: Problem A stays OPEN, route-(b)
sub-problem 1 is **not** advanced to a derivation, and the identification is
explicitly not attempted. (iii) The round-2 verdict was `MILESTONE: none` with
`PROGRESS: improving`, and round 3 moves the same package from
"accept-with-required-revisions" to "integrate" without changing its scope or
its claim. (iv) No new object, definition or assumption enters the NAMCG core.
(v) The scan-mechanism question is not resolved and protocol 3(c) is not engaged,
so no scan-boundary trigger fires.

If the gatekeeper disagrees and finds a trigger, the candidate would be the
closing of m5's residual ("the sentence carrying the pairing carries NEW-1"),
which ruling 5 recorded as the one thing standing between G10 and a full m5
closure. I do **not** claim that as a breakthrough: it is a wording correction
inside an already-accepted package.

## Status-label recommendation

**None. No label change is proposed, and no label was changed in any file.**

Critical-path list re-derived from the current sources this round: ch17
`sec:ch17-done` L710-752 enumerates items 1-8 as **A, B, C, D1, E, F, G-derived,
N**; L705 and L764-765 mark **H, I, J** optional within their stated scopes; the
problem-ledger appendix at `app:status` agrees. No discrepancy with round 2 and
no discrepancy between the two sources.

Affected labels, all unchanged:

- **Problem A**: `OPEN` / `CRITICAL PATH for the matrix-derived label` /
  `PROGRAMME CONDITIONAL` (appH L16-17). The payload's own status sentence
  asserts exactly this and is the only status text the package introduces.
- **Route (b) sub-problem 1**: not advanced to a derivation. The package
  presents generators and relations on the slice one-particle space and denies
  constructing the algebra; it does not supply the algebra, the state, the centre
  beyond first order, or the identification.
- **C4** stays conditional; **C13** stays conditional; **C2i** stays open;
  **C11** and **C12** stay unresolved; **C10** stays formal.

## Author decision needed

**None.**

The three `RESEARCHER-DECISION` items were taken by me in "Decisions Taken" and
§8, favouring the NAMCG infrared derivation and the full-GR derivation: (i) and
(ii) protect the integrated text from a misreading that would make the slice
momenta look identified with the 325 objects when they are not, and (iii)
prevents proposal 348 from being scoped against the separately obstructed route
(a). None of the three changes a status, priority, completion label, Chapter 17
scope, critical-path set or core assumption, so none is escalated.

**m10 remains queued for the author and is not acted on.** It is a pre-existing
tier drift between **merged** prose: appH L3560-3562 and appH L10690 assert a
first-order construction of the Presentation-A algebra on nonconstant backgrounds
within the Darboux class, while ch06 L162-164 denies it and ch06 L165-170
partially reconciles by recording `sec:status-A`'s content as "a different,
selection-based first-order construction … not of the algebra". The payload does
not worsen the drift — it denies constructing the algebra, states its operators
are new and unidentified, and leaves Problem A OPEN, so appH L10690's "is not
constructed" remains true after integration. Resolving it would change what the
corpus records as constructed, which is an author decision. I record the
gatekeeper's recommendation without originating the resolution: whichever tier is
adopted, **ch06 L162-164 is the passage to update**. Neither passage is edited
here.

No `STRUCTURAL - author only` item arises. Spacetime and the metric stay emergent
throughout: every object in the payload lives on the slice one-particle space
built from the emergent slice graph `\Gamma_\epsilon`, and no fundamental or
non-emergent metric is introduced, assumed or sketched.

## Remaining open step

What would still be needed to close the original target, "constructing that
algebra on nonconstant backgrounds, with its slice, canonical momenta, state and
centre":

1. **An actual algebra.** A multiplication, closure, involution and an inclusion
   on an operator algebra on the matrix Hilbert-Schmidt space, with the
   generators of this package shown to be its elements. This package produces
   relations only, and says so.
2. **The identification (route (b) sub-problem 1: the identification, queued
   separately as proposal 348).** Proof that `\mathsf T_a`, `\mathsf\Pi_a`,
   `P_\epsilon` and `B^\mu` **are** the 325 first-order lifted momenta and cut,
   and an explicit statement that appH L3560-3562 is being extended beyond first
   order. **NEW-8: this is gated on the open question of whether the slice-graph
   dressing reproduces the Darboux-class selection dressing of appH L3557-3562,
   which ch06 L165-170 records as a different construction; proposal 348 should
   open by deciding whether that is decidable within the stated hypothesis
   class**, not by assuming it. It requires revising appH L3630, L3697 and
   L4020-4021 and engages protocol 3(c). It was **not** taken here, by binding
   orchestrator decision.
3. **Injectivity of the cut homomorphism** for the corpus's `J^Y` and
   `\sigma_\epsilon`, or the precise hypothesis under which it holds (C2i). G6
   shows both outcomes are possible and exhibits each; it does not decide the
   corpus case.
4. **The cut/momentum cross-relation.** This package shows the two do not
   commute, identifies two boundary fluxes and shows their normal data differ
   (C6, C11). The operator identity relating them is missing and is currently
   unnamed.
5. **The centre beyond first order**, with the density-dependence of appH
   L3911-3913 settled rather than carried (C12). G9/C16 supplies `B_3` with the
   full flux, which is an input to this step, not the step.
6. **`Q_X` analytic completion** (C10, carried from 346): resolve or bound the
   resolvent-series convergence. This is the only thing keeping the state clause
   formal.
7. **The identification sub-problem** (appH L4268-4272), gated on 2.

## Ranked open avenues after this result

Ranked derivation-first, per the 2026-11-20 author directive: avenues whose
exploration could yield positive derivation-grade data for a named missing step
come first; avenues whose only plausible outcome is the same negative in a
further named class are recorded at the bottom and are **not** proposed as the
next package while anything positive-aimed is open.

1. **Route (b) sub-problem 1: the identification — prove it and extend appH
   L3560-3562 to every order (positive-aimed; the single largest advance
   available).** Success criterion: an explicit proof that the payload's
   `\mathsf T_a`, `\mathsf\Pi_a`, `P_\epsilon(R)` and `B^\mu` coincide with the
   325 first-order lifted momenta and cut, plus the text edits to appH
   L3630/L3697/L4020-4021. **NEW-8: gated on the open question of whether the
   slice-graph dressing reproduces the Darboux-class selection dressing of appH
   L3557-3562, which ch06 L165-170 records as a different construction; proposal
   348 should open by deciding whether that is decidable within the stated
   hypothesis class.** This is what would convert C4 from conditional to
   established and would make the package a derivation-grade step on the named
   missing step. Queued separately as proposal 348 by orchestrator decision; what
   transfers from this package is G2 (the chart CCR over six cases), G6 (the
   homomorphism half, which route (b) sub-problem 1 inherits unchanged) and
   G9/C16 (the full-flux `B_3`, needed for any every-order centre claim).
2. **Establish injectivity of `R\mapsto P_\epsilon(R)` for the corpus's `J^Y`
   and `\sigma_\epsilon`, or state the precise hypothesis (positive-aimed).**
   Success criterion: a proof or a counterexample for the corpus objects, not for
   a model. G6 supplies the exact dichotomy, the two witnesses, and — new in
   round 3 — the pinned image-class structure (`len(cls6) == len(im6n)`, all
   classes of size 4) that makes the finite model's combinatorics transferable to
   any set-map/spectral-support pair. The open content is only the spectral
   measure of `J^Y`, which appH L3573-3576 already constrains (one commuting
   tuple). This is what avenue 1's Boolean part needs; it does **not** need
   inheritance of the Boolean algebra, which round 1 wrongly assumed.
3. **Supply the actual cut/momentum cross-relation (positive-aimed; currently
   unnamed).** Success criterion: an operator identity, or a proof that none
   exists in the stated class. G7 bounds what it cannot be: it is not a
   contraction of one normal datum into the other, and — new in round 3 — the
   obstruction is exhibited at both witnesses through the exact ratios
   `\tan\theta` and `\cot\theta`, each proved non-constant.
4. **`Q_X` resolvent-series convergence (positive-aimed, analytic; independent of
   1-3, can run in parallel).** Success criterion: convergence or a bound. This
   is the only thing keeping the state clause formal, and it is carried from 346.
5. **Centre beyond first order via the `\log\rho_\epsilon` lever
   (positive-aimed), with the density-dependence of appH L3911-3913 settled
   rather than carried.** Success criterion: `B_3` and beyond computed against a
   **declared** density, with the Gauss-law/electric distinction of appH
   L3688-3689 respected. G9/C16 supplies `B_3` with the full flux against the
   graph density. Round 3 adds the momentum side: G10a-G10d give the conjugated
   lift's decomposition and skew property exactly, so an every-order centre
   claim now has both sides expressed through the single function
   `\log\rho_\epsilon`.
6. **The identification sub-problem (appH L4268-4272), gated on 1.**

**On the record, not proposed as the next package** (negative-aimed; their only
plausible outcome is the same bounded negative in a further named class):

7. Extending the C6 non-coincidence of the two normal data from the d=2
   unit-circle witness to a classification over all `d` and all `b`. The type
   obstruction (covector versus scalar) is already general and is stated as such
   in the payload; a classification would sharpen a statistic of an object the
   integrated text records as carrying no data for the target, and would not move
   any missing step. Recorded because it arose; not proposed.
8. Pushing the G6 injectivity analysis to further finite models. The dichotomy is
   already exhibited in both directions with paired controls, and round 3 pinned
   the class structure; more models add no data for the corpus case, which is
   what avenue 2 asks.
9. **(new, on the record)** Enumerating all 393216 unordered colliding pairs in
   G6 instead of testing every collision record against its class representative.
   The property follows from the pinned class bijection (§5), so this would add
   cost without adding a distinguishable assertion. Recorded for completeness
   because the dispatch asks that incompleteness be reported rather than dropped:
   the enumeration is **not** performed, and the reason is given.

## Special instructions for the gatekeeper

**Scope limits.** This is a presentation-and-bounded-negative package. It must
not be read as, and the integrated text must not say, that the Presentation-A
algebra of `def:rhoD` is constructed, that route-(b) sub-problem 1 is advanced to
a derivation, that the payload's operators are the 325 first-order lifted
momenta and cut, that the centre is extended beyond first order, that the cut
homomorphism is injective, that a cut/momentum cross-relation exists, that
`Q_X` converges, or that any operator is self-adjoint or Hermitian.

**What must not be asserted.**

- Do not assert that the r3 pack reaches the review's expected 298/274/24. It
  reaches **305/278/27/0** and §3 accounts for every difference. If you re-run
  and get different counts, the first thing to check is whether you ran
  `patch_verify_347_r3.py` before `verify_347_r3.py`; the pack is generated, not
  hand-maintained.
- Do not assert that the review's literal NEW-1 snippet is in the payload. It is
  not, for the guard reasons of §2; the clauses are, individually.
- Do not assert that G6 enumerates the 393216 pairs. It does not (§5).
- Do not assert that any elapsed time is an invariant. Only the counts are.
- Do not assert that m5 is fully closed. G10 closes its substance and the
  NEW-1 residual is now removed, but m5's original finding was about the payload
  stating the pairing at all; the gatekeeper should rule on whether that is now
  complete.
- Do not assert a status change of any kind. None is proposed.

**What I ask you to re-check, in priority order.**

1. **§1's identity, independently.** `S=\rho^{-1/2}(-i\partial)\rho^{1/2}`
   equals the plain lift plus the shift, and is skew for `\int uv\rho` with no
   residual bulk term, while the plain lift alone leaves `i(\partial\rho)fg`.
   This is the one place where round 2's integrated-candidate text and its pack
   disagreed, so please re-derive it from the payload sentence rather than from
   G10's code.
2. **§2's deviation.** Whether the re-wrap preserves every clause of your
   snippet, and whether the two guards you would have wanted loosened are
   correctly left alone.
3. **§3's accounting.** Whether the +7/+4/+3 delta from 298/274/24 is complete
   and whether each added check earns its place. In particular whether the
   NEW-3 unit-norm strengthening and the NEW-4 ratio form are the right answers
   to your two findings, or whether you prefer the literal rename-and-substitute.
4. **§5's sufficiency argument.** That testing every collision record against its
   class representative, plus the pinned bijection `len(cls6)==len(im6n)`, does
   establish the all-pairs symmetric-difference property, and that the corrected
   terminology is now consistent everywhere in the pack (the post-condition
   asserts the mislabelled form occurs 0 times).
5. **The NEW-5 terminology fix inside the pack.** I found and corrected this in
   my own first r3 draft; please confirm no third instance of the confusion
   survives anywhere in `verify_347_r3.py` or in this proposal.
6. **§6's re-attribution** against the r3 header timings, and whether "every
   other group is under 2.5 s" is the honest form.
7. **The certificate.** That the targeted hash is the spliced file, that
   `'as an operator algebra': 2` is the right probe count, and that 728 pages
   with 0 overfull above 2pt is unchanged from round 2.
8. **That nothing outside the proposal folder changed** (R4), and that PRE is
   still `c83805d5…` at 1,859,491 B.

**Reproduction order.** R4 (instant) → R2 (~2 s) → R3 (~3 min) → R1 (~207 s).
R1 is the long one; run it last or in the background. R3 needs a writable scratch
directory **outside** the repository; the kit removes its own scratch trees and
reports `scratch trees removed: True`.

**Relevant absolute paths.**

- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\proposal-r3.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\payload_src_347_r3.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\patch_verify_347_r3.py`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\verify_347_r3.py`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\output_verify_347_r3.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\make_payload_347_r3.py`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\output_payload_347_r3.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\appH-spliced-347-r3.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\output_cert_347_r3.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\ast_scan_347_r3.py`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\output_ast_scan_347_r3.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\review-r2.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch06-entanglement-equilibrium.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\scripts\payload_kit.py`
