# Proposal 173-a-rank4-higher-order-d-transcription, round 2

## Result

The mathematics of r1 is unchanged; the review-r1 verdict (ACCEPT WITH REQUIRED REVISIONS) found the core result
correct and asked for wording changes. This round applies all six findings:
- the required wording fix (Finding 1, the gatekeeper's Corrected snippet, verbatim);
- the three recommended payload edits (Findings 2-4);
- the added T3e positive controls (Finding 5);
- the corrected description of what the package supplies (Finding 6, proposal text only).

What is established (unchanged from r1; see proposal-r1.md, Research sections 1-6, for the derivations, which
remain valid and were re-derived by the gatekeeper):
- exact complex-frame identities `D_w = ell z(d_2 - i d_3)`, `D_z = -ell z(d_0 - i d_1)`, `[D_w,D_z] = 2 ell D_z`,
  `P = -D_z/(2 ell)`, `Z = -(D_w - (w/z)D_z)/(2z)`;
- the all-order closed form `Z^m P^{m'} = (-ell/z)^m sum_j C(m,j)(w/z)^j prod_{iota=j}^{m-1}(D_w/(2ell) - iota)(-D_z/(2ell))^{j+m'}`,
  with coefficient-modulus sum `m!/j!`, and its conjugate and mixed products;
- every `B_n` as an explicit bidifferential operator in the `D_k`; `B_1 = -(i/2)(Theta^{-1})_{kl} D_k f D_l g`
  exactly; and, **as corrected in r2**, with coefficients on the left `B_n` differs from
  `(1/n!)(-(i/2)(Theta^{-1})_{kl} D_k (x) D_l)^n` by words with fewer than `n` fields on at least one factor, all
  given explicitly by the closed form and the multinomial (this is an exact statement; the display is not
  "the part with n fields on each factor", which is ordering-dependent because the `D_k` do not commute and
  `Theta^{-1}` is not constant);
- the HS window bound in nested commutators with `X_0 +- i X_1`, `X_2 +- i X_3`, with explicit window suprema;
- the Wirtinger truncation bound with constant `2^N/(q!(N-q)!)` and its window form `K^C_N eps^N`;
- the frozen form, the item-172 instance `B_2(w,chi)`, and C9 (the appH L140 matrix-selected `B_2` equals the
  item-170 `B_2` on this chart).

What this supplies, stated correctly (Finding 6): **all-order product-level (star-product) error control in
matrix-commutator form** on the rank-4 Weyl algebra: explicit HS bounds on `Q(f)Q(g) - sum_{n<N} Q(B_n(f,g))` at every
truncation order `N`, through nested commutators with the matrices. This is *not* the "error at each order in
Theta" of ch17 L391-392: that phrase concerns the dictionary map `[X,Phi] <-> i Theta D Phi`, and on this background
appH L218 already records that error as exactly zero at every order. The two objects are related (both are
consumed by an error-controlled identification) but different. r1's sentence claiming this package "supplies the
'error at each order in Theta' component of ch17 L391-392" is withdrawn and must not be repeated in the ledger or a
digest.

Not established (unchanged): the sizes of the shorter-word contributions for given profiles and values of `K^C_N`;
`||D_n||` for `n >= 2`; selection of the Weyl pair, ordering datum or kappa; the continuum limit and fluctuations;
the `H_D`/`U_ent` identification (the Missing step).

Problem A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
CONDITIONAL." Spacetime remains emergent.

## Changes from r1

Payload hunks (all applied byte-wise by `edit173_r2.py` to the pinned `payload_src_r1.tex`,
sha1 `043888c75e2aac5f4244938dcd73b7524098ccbe`, 7,781 B; each OLD asserted exactly once, each NEW exactly once
after, re-application refuses = stale-text positive control fired for all four):

| Hunk | Finding | OLD (r1) | NEW (r2) | Delta |
|---|---|---|---|---|
| H1 | 1 (required) | `..., and the part of \(B_n\) with \(n\) fields on each factor is` + display ending `^{n},` + `all shorter words carrying the coefficients above.` | Gatekeeper Corrected snippet verbatim: `..., and, with the coefficients on the left, \(B_n\) differs from` + display ending `^{n}` (no comma) + `by words with fewer than \(n\) fields on at least one factor, all given explicitly by the formulas above.` | +55 B |
| H2 | 2 | `On a coordinate window \(|z-z_*|\le s'\), \(|w-w_*|\le t'\) with \(s'<r_*\), the suprema are at most` | `On a coordinate window \(\mathcal W_{s',t'}\) of the preceding paragraph, or any coordinate window \(|z-z_*|\le s'\), \(|w-w_*|\le t'\) with widths \(s'<r_*\) and \(t'\), the suprema are at most` | +94 B |
| H3 | 3 | `Thus \(\zeta\mathsf Z=D_w/(2\ell)+\bar p\,\mathsf P\) is the sum of two commuting Euler fields, ` | `Thus \(\zeta\mathsf Z=D_w/(2\ell)+\bar p\,\mathsf P\), where \(\zeta\mathsf Z\) and \(\bar p\,\mathsf P\) are commuting Euler fields, ` | +38 B |
| H4 | 4 | truncation display `\sum_{k=0}^{N}`, `\mathsf Z^k\mathsf P^{N-k}`, `\mathsf P^k\mathsf Z^{N-k}`, `{k!\,(N-k)!}` | same with `q` | 0 B |

Result: `payload_src_r2.tex` sha1 `96eb221e0b318f014d547e0d4b0037cd4c0d7804`, 7,968 B (= 7,781 + 187).

Notation checks for H2 and H4:
- **H2.** appH L993 (item 172) defines `\mathcal W_{s,t}` as "the coordinate window `|z-z_*|\le s`, `|w-w_*|\le t` in
  `\Omega`" at the frame `p_*=0`, and L995 puts `s'=(1+\varpi)s`, `t'=(1+\varpi)t` with `(1+\varpi)s<r_*`; L999 and
  L1004 use `\mathcal W_{s',t'}`. The r2 sentence therefore names exactly that window (where `s'<r_*` holds by L995)
  and, separately, any coordinate window about `(z_*,w_*)` with free widths `s'<r_*`, `t'`. The generator asserts
  that the L993 definition, the L995 definition of `s',t'` and the token `\mathcal W_{s',t'}` are present in
  sec:status-A (reused-symbol check, with a control removing `\mathcal W_{s',t'}`). The bound itself is unchanged:
  on either window `|z| >= r_* - s'` and `|w| <= |w_*| + t'`.
- **H4.** `q` has 0 occurrences in the item-170..172 paragraphs (PRE lines 844-1031; control fires on injection).
  In the rest of sec:status-A it occurs at L142 (the pairing `\sigma((m,n),(p,q))`), L164-170 (the Weyl-pair
  symbol map `q`, `q_k`), and L250-582 (unrelated local uses: a determinant, a Gaussian offset `q`, the pairs
  `\bar q`, `\bar q_c`). In the payload `q` occurs 7 times, all inside the truncation display (asserted), as a bound
  summation index. See Decisions Taken.

Finding 5 (verification): `derive173_r2.py` is a new file, a copy of `derive173.py` (r1 sha1
`cd5362c3d7f946b7b09ca18687cd274d406a1046`, unchanged), with the docstring updated (sha1 after the docstring edit
`8c2515e97ba2fb94e37a637851f63c9466a7a813`) and the T3e block replaced byte-wise by `patch_derive173_r2.py`
(old block asserted exactly once; re-running refuses, stale control fired), final sha1
`6add731c0cc692c5e31410de7e7eaa2ceb3a7600`. New tests:
- **T3f** (required control): leading word with `Theta^{-1}` scaled by `11/10`; must FAIL at n = 1, 2, 3. It fails
  with lam-degree of the difference equal to `2n` (2, 4, 6), i.e. the error appears at the top order, as it must.
- **T3g** (extra control): index-swapped pairing (`0 <-> 1` on the second slot); must FAIL at n = 1, 2, 3; it does
  (degree 2, 4, 6). Unlike the transpose (= sign flip, invisible at even n), both controls fire at every n.

Finding 6: proposal text only (Result, Target and status, Comparison, Milestone assessment rewritten; see above and
below). No payload change was needed; the payload never made this claim.

Unchanged: anchor, insertion point, closing sentence, every other payload sentence, every r1 verification output.

## Target and status

- **Problem A.** Ledger (appH L15-20): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL." ch17 L378 agrees. No discrepancy.
- **Original target.** The Missing step (appH L1032-1039): an error-controlled identification of the algebraic
  inclusion generated by `K_0` (or `[X,Phi]`) with `H_D` or `U_ent` for the general non-quadratic matrix model.
- **Critical-path set** at the full-GR / matrix-derived scope (ch17, re-derived): A, B, C, D1, E, F, G-derived, N.
- **Edge.** Chain 4 (`A.map.rank4-statelevel-egorov-bridge`): "explicit higher-order D-transcription constants on
  coordinate windows" (review-170-r3, review-172-r2).
- **Classification.** A DERIVED bounded sub-lemma on one background inside a PROGRAMME CONDITIONAL problem. It
  supplies all-order product-level (star-product truncation) error control in matrix-commutator HS norms on the
  rank-4 Weyl algebra. It does not supply the ch17 "error at each order in Theta" of the dictionary map (already
  exactly zero on this background, appH L218), the continuum limit, or the identification.

## Source reading

Digest + targeted reads; not a full scan. No definition, assumption, scope or status passage is changed, so
protocol 3(c) is not triggered. For r2 I re-read: review-r1.md in full; payload_src_r1.tex; make173.py;
derive173.py; appH L990-1004 (item-172 window notation, `\mathcal W_{s,t}`, `s'`, `t'`); appH L190 (`r_*=r(x_*)`);
all `q` occurrences in sec:status-A (L12-1040) by script. The r1 source reading (proposal-r1.md) stands.
PRE re-hashed at the start of r2 and by the generator: sha1 `6b78f57bfe32fe5059dffa0a689a5ef3e09396b1`,
1,071,999 B, matching the pin; re-hashed again after the certificate: unchanged.

## Research and reasoning

The derivations are those of proposal-r1.md sections 1-6 and are not repeated. Two points are re-examined for r2.

**Leading word (Finding 1).** Write `d_{y_I} = e_I^a D_a` with non-constant `e_I^a` (first-order identity). A
product of `n` chart fields is then `e...e D_{a_1}...D_{a_n}` plus terms where at least one `D` has acted on a
coefficient `e`, which carry fewer than `n` fields. Because `[D_k,D_l] = ell c_kl^m D_m` and the `e`, `Theta^{-1}`
are not constant, the decomposition "top part + shorter words" depends on the chosen ordering convention (coefficients
left, fields in a given order); changing the order of the `D`s in a top word changes it only by shorter words. Hence
the precise statement is: with coefficients on the left, `B_n - (1/n!)(-(i/2)(Theta^{-1})_{kl} D_k (x) D_l)^n` is a
sum of words with fewer than `n` fields on at least one factor, each given explicitly by the closed form and the
multinomial. This is what T3e (and the gatekeeper's plane-wave test) check: for `f = e^{i lam k.x}`,
`g = e^{i lam k'.x}`, a word with `a` fields on `f` and `b` on `g` contributes at most `lam^{a+b}`, so the
difference has lam-degree at most `2n-1` while `B_n` has degree `2n`. The T3f control shows that the test detects a
wrong top coefficient (scaling `Theta^{-1}` by `11/10` changes the `lam^{2n}` coefficient by the factor
`(11/10)^n - 1 != 0`).

**Euler fields (Finding 3).** `zeta Z` and `pbar P` are Euler fields (`zeta d_zeta`, `pbar d_pbar` on independent
holomorphic variables) and commute; `D_w/(2ell) = zeta Z - pbar P` is their difference, not an Euler field. The proof
uses only that `zeta Z` and `pbar P` commute (hence `A = zeta Z - pbar P` commutes with `S = pbar P`), so the r2 wording
is exact and the proof is unchanged.

**Window (Finding 2).** On item 172's `\mathcal W_{s',t'}` (frame `p_*=0`, so `w_*=0`), `|z| >= r_* - s'`, `|w| <= t'`,
giving suprema `ell/(r_*-s')` and `t'/(r_*-s')`, which is the stated `(|w_*|+t')/(r_*-s')` at `w_*=0`. On a general
window about `(z_*,w_*)` with `|z_*| = r_*` the same triangle-inequality argument gives the stated bound.

### Literature

None added; unchanged from r1 (Beltita-Beltita analogue mentioned only in r1 proposal text, not independently
verified, not in the payload).

### Comparison with the original target (corrected per Finding 6)

The package supplies, on the rank-4 Weyl algebra and from matrix data alone:
- every order-n Moyal term written in the dictionary's own fields `D_k`, with explicit coefficients;
- explicit HS bounds on the star-product truncation error at every order `N`, in nested commutators with the
  matrices, on coordinate windows.

The ch17 L391-392 requirement "error at each order in Theta" refers to the dictionary map; on this background its
error is already recorded as zero (appH L218). The present package is a different object: product-level error
control, which an error-controlled identification would consume alongside the (exact) dictionary. It does not
supply the continuum limit or the `H_D`/`U_ent` identification.

## Claim classification

| Claim | Class |
|---|---|
| Complex frame identities, brackets, coefficient actions | established (exact identity; T0, T1) |
| All-order closed form; conjugate and mixed products; coefficient sum `m!/j!` | established (hand proof, re-derived by the gatekeeper; exact checks) |
| Complex multinomial form of `B_n` | established (algebra; T3a, n <= 4) |
| `B_1 = -(i/2) Theta^{-1} D D` exactly | established (T3c with control) |
| Leading word of `B_n` up to words with fewer than `n` fields on a factor (coefficients left) | established (argument above; T3e with T3f/T3g controls at n = 1, 2, 3) |
| HS transcription bound with window suprema (incl. item-172 `\mathcal W_{s',t'}`) | established (inequality; N3) |
| Wirtinger truncation bound, constant `2^N/(q!(N-q)!)`, window form `K^C_N eps^N` | established (N1, N2, F4) |
| Frozen form; item-172 instance; C9 | established (F1-F3; T4; T5 with control) |
| All-order product-level error control in matrix-commutator HS norms | established (combination of the above with item 170's `||.||_A` bound) |
| Sizes of shorter-word contributions; values of `K^C_N`; `||D_n||` for n >= 2 | unresolved |
| Continuum limit; ordering/Weyl-pair selection; `H_D`/`U_ent` identification | unresolved (Missing step) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Where:** one new paragraph inserted immediately before the unique two-line anchor
`\paragraph{Missing step.}` + CRLF + `An error-controlled identification of the algebraic inclusion generated`
(PRE line 1032; the single-line form has 9 hits, the two-line form exactly 1). It sits directly after the item-172
paragraph, whose closer `... and it closes nothing in Problem~A.` + CRLF CRLF is asserted adjacent by the generator.

**What is kept:** all existing text. Nothing is replaced. No `\label`, `\ref` or `\cite`.

**Payload:** `payload-r2.bin` (CRLF, 8,032 B, 64 CRLF), generated from `payload_src_r2.tex` (LF, 7,968 B). Full
text:

```latex
\paragraph{Transcription of the Moyal terms into the fields \(D_k\) at every order on the rank-\(4\) chart.}
(full text: proposals/173-a-rank4-higher-order-d-transcription/payload_src_r2.tex, sha1 96eb221e0b318f014d547e0d4b0037cd4c0d7804)
```

The four changed passages, as they read in r2:

```latex
Thus \(\zeta\mathsf Z=D_w/(2\ell)+\bar p\,\mathsf P\), where \(\zeta\mathsf Z\) and \(\bar p\,\mathsf P\) are commuting Euler fields, \(\zeta^m\mathsf Z^m\) is the falling product ...
```

```latex
With \(\Theta^{-1}\) the inverse matrix of \(\Theta_{kl}\) on \(\Omega\), one has \(B_1(f,g)=-\tfrac{\mathrm i}{2}(\Theta^{-1})_{kl}\,D_kf\,D_lg\) exactly, and, with the coefficients on the left, \(B_n\) differs from
\[
\frac{1}{n!}\Bigl(-\frac{\mathrm i}{2}\,(\Theta^{-1})_{kl}\,D_k\otimes D_l\Bigr)^{n}
\]
by words with fewer than \(n\) fields on at least one factor, all given explicitly by the formulas above.
```

```latex
On a coordinate window \(\mathcal W_{s',t'}\) of the preceding paragraph, or any coordinate window \(|z-z_*|\le s'\), \(|w-w_*|\le t'\) with widths \(s'<r_*\) and \(t'\), the suprema are at most \(\ell/(r_*-s')\) and \((|w_*|+t')/(r_*-s')\).
```

```latex
\Bigl\|Q(f)Q(g)-\sum_{n<N}Q\bigl(B_n(f,g)\bigr)\Bigr\|_{\mathrm{HS}}
\le2^N\sum_{q=0}^{N}\frac{\|\mathsf Z^q\mathsf P^{N-q}f\|_A\,\bigl\|Q(\mathsf P^q\mathsf Z^{N-q}g)\bigr\|_{\mathrm{HS}}}{q!\,(N-q)!},
```

The closing sentence is unchanged: "... do not select the Weyl pair or the ordering datum, supply a continuum limit,
treat fluctuations or identify the algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes
nothing in Problem~A." Its phrase "exact identities of differential operators at every order" now fits the
corrected leading-word sentence, which is itself an exact identity (difference = explicit shorter words).

Stale passages elsewhere: none (as in r1; item 171's "no closed form for `\|\mathcal D_n\|`" stays true).

## Verification scripts

Folder `proposals/173-a-rank4-higher-order-d-transcription/`; run from the repo root. r1 scripts and outputs are
unchanged and remain valid (`hiorder173.py`, `frozen173.py`, `num173.py`, `derive173.py`).

| Script (new in r2) | sha1 | Checks | Output |
|---|---|---|---|
| `edit173_r2.py` | `ac274cc33692c2de52e3321a2302a7f531c4f31e` | pins r1 source; applies H1-H4 exactly once each; stale-text controls (re-application refuses for all 4); stale r1 phrases absent in r2 and present in r1 | writes `payload_src_r2.tex` |
| `patch_derive173_r2.py` | `aedc750718098aa5abf17cf3b3da086f91bb1338` | replaces the T3e block of `derive173_r2.py` exactly once; refuses on re-run | modifies `derive173_r2.py` only |
| `derive173_r2.py [ell] [maxorder]` | `6add731c0cc692c5e31410de7e7eaa2ceb3a7600` | r1 T0-T5 plus T3f (1.1*Theta^{-1}) and T3g (index-swapped pairing) controls at n = 1, 2, 3 | `derive173-r2.out` (ell=3/7, order 3, 111 s); `derive173-r2-ell9over4.out` (ell=9/4, order 2) |
| `make173_r2.py` | `a1105ab45154e13176bf330aa54e0cdfe9033706` | PRE pin; two-line anchor unique; item-172 adjacency; r2 source pin; Corrected-snippet verbatim check with control; kit guards + every CTRL; 14 extra forbidden tokens (incl. 4 stale-r1 phrases) each with control; escape survival + 4 controls; 33 required tokens + 3 mutation controls; no-ref; notation collision (16 new symbols absent; q absent from the item-170..172 block, confined to the truncation display; 18 reused definitions incl. `\mathcal W_{s,t}`, `s'`, `t'`, `\mathcal W_{s',t'}` present; controls); canonical splice; POST by slicing and by replace | `make173-r2.out`; writes `payload-r2.bin`, `appH-spliced-r2.tex` |
| `scripts/payload_kit.py selftest` | (kit) | kit self-test | `selftest-r2.out` |
| `scripts/payload_kit.py cert` | (kit) | out-of-repo compile certificate | `cert173-r2.out` |

The order-3 main run (T2 closed form for m+m' <= 3) was chosen to finish inside the 10-minute cap; the r1 runs at
order 4 (two ell) and `hiorder173.py` (m+m' <= 7) still cover higher orders, and the closed form has a hand proof at
every order.

### Reproduction pack

```
python proposals/173-a-rank4-higher-order-d-transcription/edit173_r2.py                # 4x "applied once"; 4x CTRL-FIRED stale-text; sha1 96eb221e...
python proposals/173-a-rank4-higher-order-d-transcription/derive173_r2.py 3/7 3        # SUMMARY: ALL EXPECTED (unexpected outcomes: 0); ~2 min
python proposals/173-a-rank4-higher-order-d-transcription/derive173_r2.py 9/4 2        # SUMMARY: ALL EXPECTED
python proposals/173-a-rank4-higher-order-d-transcription/make173_r2.py                # lines below
python scripts/payload_kit.py selftest                                                  # SELFTEST PASS (23 positive controls fired ...)
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/173-a-rank4-higher-order-d-transcription/appH-spliced-r2.tex
```

Note: `edit173_r2.py` re-writes `payload_src_r2.tex` with identical bytes (pinned in `make173_r2.py`); running
`patch_derive173_r2.py` again refuses (expected) and changes nothing.

Expected invariants (`derive173-r2.out`, identical lines in the ell=9/4 run):
```
T3e  B_1 = (1/n!)(-(i/2)Thinv D(x)D)^n + shorter words (deg_lam -1<2) PASS
T3f  CTRL: 1.1*Thinv leading word (deg_lam 2, must FAIL) n=1     FAIL
T3g  CTRL: index-swapped Thinv pairing (deg_lam 2, must FAIL) n=1 FAIL
T3e  B_2 = (1/n!)(-(i/2)Thinv D(x)D)^n + shorter words (deg_lam 3<4) PASS
T3f  CTRL: 1.1*Thinv leading word (deg_lam 4, must FAIL) n=2     FAIL
T3g  CTRL: index-swapped Thinv pairing (deg_lam 4, must FAIL) n=2 FAIL
T3e  B_3 = (1/n!)(-(i/2)Thinv D(x)D)^n + shorter words (deg_lam 5<6) PASS
T3f  CTRL: 1.1*Thinv leading word (deg_lam 6, must FAIL) n=3     FAIL
T3g  CTRL: index-swapped Thinv pairing (deg_lam 6, must FAIL) n=3 FAIL
N nonzero entries (a, value): [(0, -3/7), (1, -3/7), (1, 3/7)]
SUMMARY: ALL EXPECTED (unexpected outcomes: 0)
```

Generator lines (`make173-r2.out`):
```
PRE pin OK: sha1 6b78f57bfe32fe5059dffa0a689a5ef3e09396b1 1071999 B
two-line anchor unique (single-line form has 9 hits); directly preceded by the item-172 closer: OK
payload_src_r2.tex pin OK: sha1 96eb221e0b318f014d547e0d4b0037cd4c0d7804 7968 B
Corrected snippet (review-r1): 417 B; occurs in payload 1 time(s)
CTRL-FIRED snippet-verbatim (one-word mutation breaks the match)
payload guards: CLEAN ; CTRL-FIRED x23 (kit: bom ... orphan-name)
CTRL-FIRED forbid-* x14 (incl. forbid-r1-shorter-words, forbid-r1-part-of-Bn, forbid-r1-euler-sum, forbid-r1-k-index)
escape-survival: CLEAN ; CTRL-FIRED escape-survival x4
required-tokens: CLEAN ; CTRL-FIRED required-tokens (\iota, 2^N and \mathcal W_{s',t'} mutations) ; CTRL-FIRED no-ref guard
notation-collision (new symbols absent from sec:status-A of PRE): CLEAN ; CTRL-FIRED notation-collision
index q: 0 hits in the item-170..172 paragraphs (PRE lines 844-1031); 36 hits elsewhere in sec:status-A, lines [142, 164, 168, 170, 250, 305, 307, 310, 313, 315, 349, 351, 410, 412, 510, 559, 582]
CTRL-FIRED q-collision ; index q in payload: 7 occurrences, all in the truncation display
reused-symbol definitions present in sec:status-A: CLEAN ; CTRL-FIRED reused-symbol check (\mathcal D_n and \mathcal W_{s',t'} removed from copies)
PRE   sha1 6b78f57bfe32fe5059dffa0a689a5ef3e09396b1  1071999 B
INS   sha1 9fdf65b3502854536c74d4767dffb47ac259d949  8032 B  CRLF=64
POST  sha1 c5f79e808752add37ca0835057272d95c3ca357d  1080031 B
anchor PRE line 1032, POST line 1096 ; payload POST lines 1032-1095
POST recomputed by slicing and by replace(anchor, INS+anchor): OK
```

Certificate (`cert173-r2.out`):
```
c5f79e808752add37ca0835057272d95c3ca357d chapters/appH-microscopic-proofs.tex (1080031 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 505 pages, 3649685 bytes
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```
Right-margin scan: 0 Overfull hbox (the corrected display has no trailing comma and is the same width as r1's).
Working tree after the run: appH sha1 still `6b78f57bfe32fe5059dffa0a689a5ef3e09396b1`.

## Decisions Taken

- **Finding 2: name the item-172 window and keep `s',t'` as free widths for the general window**, using the
  gatekeeper's wording adapted ("or any coordinate window `|z-z_*|\le s'`, `|w-w_*|\le t'` with widths `s'<r_*` and
  `t'`"). The item-172 window is the instance the localized-symbol chain consumes, so naming it ties the bound to
  that chain; keeping the explicit inequalities keeps the general-base-point statement self-contained. Rejected:
  renaming the widths (adds a fourth width pair to sec:status-A and loses the link to item 172).
- **Finding 4: `q` as the truncation index.** `q` has no use in the item-170..172 paragraphs, and inside the payload
  it is confined to one display as a bound index. Its sec:status-A uses (L142 pairing, L164-170 Weyl-pair map `q`,
  L250-582 local uses) are in other paragraphs and of different type. Rejected: `j` (already the free index of
  `\mathcal K_j` and of the closed form in the same paragraph), Greek letters (`\nu`, `\mu`, `\tau`, `\rho` all have
  sec:status-A uses; `\mu`, `\tau` inside items 170-172), and keeping `k` (collides with `D_k`, `X_k` in the same
  paragraph).
- **Finding 5: two controls.** The required scaled control (T3f) plus an index-swapped pairing (T3g), both firing at
  every n, so the leading-word test has teeth at odd and even n.
- **Finding 6: description.** The package is described as all-order product-level (star-product) error control in
  matrix-commutator form; the ch17 "error at each order in Theta" of the dictionary map is recorded as exactly zero
  on this background (appH L218) and is not claimed.

## Milestone assessment

Routine. A bounded DERIVED sub-lemma (exact identities at every order and explicit operator inequalities on one
background) feeding Problem A's Missing step; not the Missing step itself, no continuum limit, and not a closure of
any ch17 component. No trigger fires.

## Status-label recommendation

Critical-path list (ch17 + ledger, re-derived): A, B, C, D1, E, F, G-derived, N. Problem A unchanged: "Status: OPEN.
Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." No label change.

## Author decision needed

None.

## Remaining open step

1. Continuum limit for the A_{4,12} background (ch17 L391).
2. The error-controlled identification of the algebraic inclusion with `H_D` or `U_ent` (appH L1032-1039); the
   commutator-form product-level error bounds here are the input it would consume, together with the exact
   dictionary (L218).
3. Selection of the Weyl pair, ordering datum and kappa.
4. Lowest rank (sharpening only): explicit `K^C_N` and shorter-word norms for fixed profiles; `||D_n||` for n >= 2.

## Special instructions for the gatekeeper

- Per review-r1, only the diff needs confirming: H1-H4 (table above) against `payload_src_r1.tex`; the generator
  checks that H1 equals the Corrected snippet of review-r1.md byte-for-byte (LF->CRLF).
- Confirm H2's reference to "the preceding paragraph": the payload is inserted directly after the item-172
  paragraph (adjacency asserted), which defines `\mathcal W_{s,t}` (L993) and `s',t'` (L995).
- Re-run `derive173_r2.py` at an off-default ell (e.g. `7/3 2`) to see T3f/T3g fire.
- Do not assert: closure of Problem A, the dictionary assumption or the Missing step; that the continuum limit or
  the ch17 "error at each order in Theta" (dictionary map) is supplied by this package; computed values of `K^C_N`.
