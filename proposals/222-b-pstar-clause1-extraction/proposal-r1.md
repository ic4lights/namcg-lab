# Proposal 222-b-pstar-clause1-extraction, round 1

Item 222, K=1. Chain-3 head edge `B.nonblock-h2-pstar-clause1-degree-theta-uniform-extraction`
(frontier.yaml L3974-3994, rank 7, state untried). Branch `local/gpu`. Date 2026-12-15.
Nothing outside `proposals/222-b-pstar-clause1-extraction/` was changed; no git write command was run.

## Result

**The clause-(1) extraction theorem is proved (positive result).** On the rotation-invariant class, at
arbitrary `theta` with `theta_1 theta_2 != 0`, and for **formal** profiles `A, C, B_3, B_4` (arbitrary
functions of `(r^2, x^3, x^4)`, `r^2` kept formal — Method B, the recorded extraction), the vanishing of
every `(x^1,x^2)`-monomial coefficient of the 64 `P_*`-coupling residuals
`N^c_{nm} - P_c L_n L_m N^c_{nm}(sigma x)` forces the four reduced conditions

```
R1 = d_3 A = 0,   R2 = d_4 A = 0,   R3 = 2 d_S B_3 - d_3 C = 0,   R4 = 2 d_S B_4 - d_4 C = 0.
```

The forcing is by **exact differential-polynomial identities at symbolic theta**: each reduced condition
`R_i` equals an explicit nonzero **polynomial** multiple `lambda_i(theta)` of the `(x^1,x^2)`-constant
coefficient of an explicit coupling residual, with

```
lambda in { +2 t1^2 t2, -2 t1^2 t2, +4 t1^2 t2, -4 t1^2 t2 },
```

whose common zero locus is exactly `{t1=0} u {t2=0}` — the locus already excluded by invertibility of the
constant block (`det Theta-bar = t1^2 t2^2`, appH L2691). Hence there is **no exceptional theta inside the
domain** `theta_1 theta_2 != 0`, and the identities are not degree truncations: the extraction is uniform
in the profile degree.

This **closes the clause-(1) gap**, the only unproved link of the structural chain recorded at appH L2736
(clauses (2)-(4) are already exact identities for general profiles — item-221 r2 licensing record). The
per-degree uniqueness of the item-221 paragraph therefore upgrades to a structural statement on the
polynomial class at arbitrary theta: the chain *coupling => reduced conditions => d_s(domega_34)=0 =>
d_s^2(r^2 A)=0 => A constant* is now licensed at arbitrary theta for formal profiles.

**Bounds (not overclaiming).** (i) The null-space *decomposition* (constant relative rescalings direct-sum
closed-gauge modes) remains the item-221 statement **at the computed degrees**; this package does not extend
it. (ii) The extraction is the Method-B / formal-`r^2` extraction; the extension of the coupling step to
general **smooth** profiles (Claim 8, the formal-`r^2` extraction subtlety) remains **open**. (iii) The RDM
reading takes input (I) (the Osterwalder-Schrader reconstruction selecting `P_*`) as a **stated hypothesis**.
(iv) Problem B's original target is untouched: **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**.

## Target and status

- **Problem:** B (replica Ward identity / fixed-volume tensor-block stationarity), ledger label
  `sec:status-B`.
- **Current status (problem-ledger appendix, appH L2203-2205, quoted):** "Status: OPEN. Priority:
  CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the
  stationarity condition for the tensor block is not derived."
- **Original target (appH L2225-2234):** derive `delta S_D = 0` from the microscopic dynamics for the
  allowed fixed-volume variations; establish the area contribution and its relation to the **emergent**
  metric without presupposing it. **Not addressed by this package.**
- **This package's target:** the chain-3 head edge — a degree-uniform and theta-uniform extraction theorem
  (ledger ## 221 Open step; review-221-r2 relaxation 1; proposal-221-r2 Remaining open step item 3). This is
  a **sub-lemma** of the structural chain, ranked first by proposal-221-r2 L456 because "it is a sub-lemma of
  item 4 and its success criterion is positive derivation-grade data".
- **Dependencies:** ledger ## 221 records "Not gated on anything upstream." The result is a
  **PROGRAMME-CONDITIONAL scoped derivation** (the chart uses `ass:dictionary`; ch17 L671-676 keep any
  Problem-B result short of DERIVED until Problem A).
- **Classification:** DERIVED = PROGRAMME-CONDITIONAL (sub-lemma closed; original target open).

## Source reading

**Digest + targeted reads.** The tree is author-dirty (items 219/220/221 integrations and reports await the
author's commit), so `make_digest --check` was not relied on (memory: vacuous when dirty); the PRE pin was
re-verified by direct hash on disk: `chapters/appH-microscopic-proofs.tex` sha1
`db1ba18b8031ce8622c251a033d3270af173cd8c`, 1,340,474 B, 6,738 CRLF content lines, 0 bare LF, no BOM,
anchor once at content line 2742, status-sentence count 18 — all match the dispatch pins. Read in full this
round: `reports/sme-scout-20261215-1733.md` (the latest scout; Routes 1-5 ranked for this gap),
`reports/graph/frontier.yaml` (head edge L3974-3994 and the chain-3 dispatch order L5905-5926),
`reports/ledger.md` blocks ## 220 and ## 221, `proposals/221-b-pstar-linear-solution-space/review-r2.md`
(the Clause-(1) N2(c) check at the five sampled pairs, L31; relaxations L53-57),
`proposals/221-b-pstar-linear-solution-space/proposal-r2.md` (Remaining open step items 3-4, L442-453),
`proposals/221-b-pstar-linear-solution-space/payload_src_r1.tex` and `splice221_r1.py` (the payload/splice
pattern this package follows), and `chapters/appH-microscopic-proofs.tex` L2686-2742 (the recorded
domega/delta-rho forms L2697-2699, the metric PDEs L2702-2705, the recorded **P**-uniqueness consequence
L2706, the item-220 paragraph L2725-2730, the item-221 paragraph L2732-2741, the Order-`LUV^2` anchor
L2742) and L2199-2238 (the Problem-B ledger entry and Missing step). Targeted: `scripts/payload_kit.py`
(guards, positive controls, `splice_before`, `compile_cert`), `MILESTONE.md`. No file was unreadable.
**No full scan:** protocol 3(c) does not fire (this package adds a new conditional paragraph and touches no
definition, assumption, scope statement or status passage; the item-221 bound clause is kept verbatim); the
periodic 3(a) scan is due at ordinal 148 and this item integrates after 145.

## Research and reasoning

**Setting (inherited, appH L2690-2699).** The Poisson limit, Gaussian order, `n_D=0`, `alpha=1`, first order
in `eps` about the constant block `Theta-bar` with `Theta-bar^{12}=theta_1`, `Theta-bar^{34}=theta_2`;
`omega = Theta^{-1}` requires `Theta-bar` invertible, `det Theta-bar = theta_1^2 theta_2^2`, so
`theta_1 theta_2 != 0` throughout. The rotation-invariant ansatz (appH L2693)
`varpi = A(x^1 dx^2 - x^2 dx^1) + C(x^1 dx^1 + x^2 dx^2) + B_beta dx^beta` with `A, C, B_beta` functions of
`(r^2, x^3, x^4)`; `d_s = d/dr^2`. Recorded first-order forms (appH L2697):
`domega_12 = 2 d_s(r^2 A)`, `domega_34 = d_3 B_4 - d_4 B_3`,
`domega_{i beta} = x^i(2 d_s B_beta - d_beta C) - (Jx)^i d_beta A`.

**The coupling residuals.** The `P_*` coupling is the action-level invariance law of the item-220 paragraph
(appH L2726-2730): `N^c_{n'm'}(y) = P_c L_{n'} L_{m'} N^c_{n'm'}(sigma y)` with `N^c_{nm} =
Theta-bar^{ab} d_a delta-Theta^{nm}`, chart Jacobian `P = diag(1,-1,1,1)` on the derivative slot and index
map `L = L_* = diag(-1,1,1,1)` on the two `delta-Theta` slots, `sigma x` the chart reflection `x^2 -> -x^2`.
The 64 residuals are `Res(c,n,m) = N^c_{nm} - P_c L_n L_m N^c_{nm}(sigma x)`. In the recorded (Method-B)
extraction `r^2` is kept formal as `S` and the S-aware total derivative `Dx(e,i) = d_i e + 2 x_i d_S e`
(`i<2`) is used, so each residual is a polynomial in `(x^1,x^2)` with coefficients in the jets and `(S,x^3,x^4)`;
"every `(x^1,x^2)`-monomial coefficient vanishing" is the clause-(1) hypothesis.

**The forcing identities (the result).** With `R1 = d_3 A`, `R2 = d_4 A`, `R3 = 2 d_S B_3 - d_3 C`,
`R4 = 2 d_S B_4 - d_4 C`, the `(x^1,x^2)`-constant (monomial `(0,0)`) coefficients of explicit residuals are:

| reduced condition | residual `(c,n,m)` | `lambda` | residual `(c,n,m)` | `lambda` |
|---|---|---|---|---|
| `R1 = d_3 A` | `(3,0,1)` | `+4 t1^2 t2` | `(3,1,0)` | `-4 t1^2 t2` |
| `R2 = d_4 A` | `(2,0,1)` | `-4 t1^2 t2` | `(2,1,0)` | `+4 t1^2 t2` |
| `R3 = 2 d_S B_3 - d_3 C` | `(0,0,3)` | `+2 t1^2 t2` | `(0,3,0)` | `-2 t1^2 t2` |
| | `(1,1,3)` | `+2 t1^2 t2` | `(1,3,1)` | `-2 t1^2 t2` |
| `R4 = 2 d_S B_4 - d_4 C` | `(0,0,2)` | `-2 t1^2 t2` | `(0,2,0)` | `+2 t1^2 t2` |
| | `(1,1,2)` | `-2 t1^2 t2` | `(1,2,1)` | `+2 t1^2 t2` |

Each entry is the exact identity `const_coeff(Res(c,n,m)) = lambda * R_i` of differential polynomials in the
jets (verified symbolically at general `theta`, `verify_clause1.py` V1; the constant coefficient is read with
`r^2` formal, so the `x^2`-dependent terms of `delta-Theta` drop out and only the `(x^1,x^2)`-independent part
survives). The multiples are nonzero polynomials vanishing exactly on `{t1=0} u {t2=0}` (V2). Hence the
vanishing of all coupling-residual monomial coefficients forces `R1=R2=R3=R4=0` at every theta with
`theta_1 theta_2 != 0`.

**Hand-derivation of one entry (the mechanism).** For `Res(3,0,1)`, with `S` formal:
`dal_{01} = Dx(varpi_1,0) - Dx(varpi_0,1) = 2A + 2 x_1^2 d_S A + 2 x_2^2 d_S A`, whose `(x^1,x^2)`-constant
coefficient is `2A`. Then `delta-Theta_{01} = Theta-bar-conjugate = 2 t1^2 (x_1^2 d_S A + x_2^2 d_S A + A)`,
constant coefficient `2 t1^2 A`; `N^3_{01} = Theta-bar^{23} Dx(delta-Theta_{01}, 2) = t2 d_3 delta-Theta_{01}`,
constant coefficient `2 t1^2 t2 d_3 A`; and `P_3 L_0 L_1 = -1`, `delta-Theta_{01}` even under `sigma`, so
`Res(3,0,1) = 2 N^3_{01}` with constant coefficient `4 t1^2 t2 d_3 A = 4 t1^2 t2 R1`. (This is the
`handcheck_r1.py` output, reproduced below.) The mechanism is the same for the other entries: the
`(x^1,x^2)`-constant extraction picks out the block-component `delta-Theta` whose derivative carries the
reduced condition, and the `L_*` sign structure supplies the `+-` and the factor `2` or `4`.

**Why this is the recorded extraction, and its bound.** The extraction keeps `r^2` formal (Method B), exactly
as the item-221 Clause-(1) N2(c) check did ("on formal profiles", review-r2 L31) and as the item-221
per-degree null-space analysis did at its Method-B degrees. The physical (Method-A) statement for general
**smooth** profiles — substituting `r^2 = x_1^2 + x_2^2` before extracting — is the formal-`r^2` extraction
subtlety of Claim 8 (proposal-221-r2 item 4), which is **downstream and harder** and is **not** claimed here.
The extraction theorem proved here is precisely proposal-221-r2 Remaining open step item 3 ("every
`(x^1,x^2)`-monomial coefficient of the coupling residuals vanishing forces the four reduced conditions,
beyond the five sampled theta pairs"), now at general theta and general degree.

**Comparison with the original target.** The original Problem-B target (`delta S_D = 0` from the microscopic
dynamics, the area term, the relation to the emergent metric) is untouched. This package closes a named
sub-lemma of the structural mechanism inside the item-220/221 conditional result; it supplies no new input
toward `delta S_D = 0`, the measure Jacobian, or the `ass:dictionary` premise.

## Claim classification

| # | claim | class |
|---|---|---|
| 1 | The forcing identities `const_coeff(Res(c,n,m)) = lambda_i R_i` hold exactly at symbolic theta for formal profiles (the 10 entries of the table). | **established** (exact sympy identity, V1; independent hand-derivation, `handcheck_r1.py`) |
| 2 | The multiples are exactly `+-2 t1^2 t2`, `+-4 t1^2 t2`, nonzero on `theta_1 theta_2 != 0`, zero locus `{t1=0} u {t2=0}`. | **established** (V2) |
| 3 | The extraction is uniform in the profile degree and theta-uniform inside the domain (no exceptional sector). | **established** (differential-polynomial identity, not a truncation; V1 symbolic theta; per-degree row-span cross-check V5 at d=2,3,4) |
| 4 | The clause-(1) gap (the only unproved link of the structural chain) is closed for formal profiles at arbitrary theta. | **established** (1+2+3, plus the item-221 r2 record that clauses (2)-(4) are exact identities) |
| 5 | The chain to constant `A` is licensed at arbitrary theta for formal profiles; the per-degree uniqueness upgrades to a structural statement on the polynomial class. | **conditional** (inherits the item-221 structural-chain scope; the upgrade is the chain's conclusion, quotable record for clauses (2)-(4)) |
| 6 | The null-space decomposition (rescalings direct-sum closed-gauge) holds. | **input / record** (item-221, at the computed degrees; not extended here) |
| 7 | The extension of the coupling step to general smooth profiles (Claim 8). | **unresolved** (the formal-`r^2` extraction subtlety; open) |
| 8 | The RDM reading of the result. | **input** (I) — the OS reconstruction selecting `P_*`; a stated hypothesis |
| 9 | `delta S_D = 0` from the microscopic dynamics; the area term; the emergent-metric relation. | **unresolved** (the Problem-B Missing step; untouched) |

## Proposed changes

One insert-only conditional paragraph in `chapters/appH-microscopic-proofs.tex`, immediately after the
item-221 paragraph and immediately before the unique Order-`LUV^2` anchor paragraph (appH content line 2742,
POST-221). No existing equation, sentence or label is changed or removed.

**Anchor (quoted, occurs exactly once in PRE, verified by `splice222_r1.py`):**

```latex
\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge sector of the connection sector (conditional; not closure).}
```

**What is kept:** the entire item-221 paragraph (appH L2732-2741) including its closing bound clause
("the extension of the coupling step beyond these polynomial profiles is not established here") and its
scoped status sentence; the Order-`LUV^2` anchor paragraph and everything after it. The new paragraph is
inserted between them.

**Payload** (`payload_src_r1.tex`, sha1 `b5ca22be1f56cc1f95793c94c617245dd98d7bc1`, 2,423 B source;
INS sha1 `df947c25f872cc59a571f497941fb26771b9451a`, 2,435 B after CRLF normalisation, 10 CRLF lines):

```latex
\paragraph{The extraction of the reduced conditions from the \(P_\ast\) coupling, uniform in the profile degree and in \(\theta\) (conditional; not closure).}
Keep the setting of the preceding paragraph: the Poisson limit, the Gaussian order, \(n_D=0\), \(\alpha=1\), first order in \(\varepsilon\) about the constant block \(\bar\Theta\), and the rotation-invariant \(\varpi\), with \(\bar\Theta\) invertible, \(\det\bar\Theta=\theta_1^2\theta_2^2\), so that \(\theta_1\theta_2\neq0\).
The \(P_\ast\) coupling conditions are the \(64\) residual invariance conditions of the paragraph on the pairing \(P_\ast\), linear in the jets of \(A\), \(C\), \(B_3\), \(B_4\).
For profiles \(A\), \(C\), \(B_3\), \(B_4\) that are arbitrary functions of \((r^2,x^3,x^4)\), the vanishing of every \((x^1,x^2)\)-monomial coefficient of these coupling residuals forces the four reduced conditions \(\partial_3A=0\), \(\partial_4A=0\), \(2\partial_sB_3=\partial_3C\) and \(2\partial_sB_4=\partial_4C\): each reduced condition is an exact nonzero polynomial multiple of an explicit \((x^1,x^2)\)-monomial coefficient of an explicit residual, the multiples being \(\pm2\theta_1^2\theta_2\) and \(\pm4\theta_1^2\theta_2\), which vanish exactly on the excluded locus \(\theta_1\theta_2=0\).
These are differential-polynomial identities at symbolic \(\theta\), not statements about a degree truncation, so the extraction is uniform in the profile degree and admits no exceptional \(\theta\) inside \(\theta_1\theta_2\neq0\).
This closes the coupling step of the structural chain of the preceding paragraph: with the cross-derivative-symmetry, \(\delta\rho\)-differentiation and regularity steps already exact identities, the chain to constant \(A\) is now licensed at arbitrary \(\theta\), while the constant-relative-rescaling and closed-gauge description of the null space remains a statement at the computed degrees of the preceding paragraph; the extension of the coupling step to general smooth profiles remains open.
These computations are input-free mathematics; their reading as a statement about the reduced density matrix takes as hypothesis the selection of \(P_\ast\) by the Osterwalder-Schrader reconstruction, as in the preceding paragraphs.
They do not treat second order, Dirac fields, edge modes or the measure of the matrix integral, and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

The payload carries **exactly one** scoped status sentence `Problem~B remains open and PROGRAMME
CONDITIONAL.` (the canonical closer), raising the count 18 -> 19. It states input (I) as a hypothesis,
keeps the null-space description per-degree, and keeps the smooth-class extension open. `\ref{ass:EE}` is a
defined chapter label (ch06; the certificate reports 0 undefined / 0 multiply-defined references). No new
`\label`, no `\cite`, no display math, no process language.

**Splice (out-of-repo, insert-only).** `splice222_r1.py` pins PRE `db1ba18b...`/1,340,474 B, asserts the
anchor occurs once and is preceded by a CRLF blank line, runs the full `payload_kit` hygiene guard set (all
22 positive controls FIRE) plus three custom hard-constraint guards with teeth (the per-degree-bound phrase,
the input-(I) hypothesis phrase, and the smooth-class-open phrase each occur exactly once; a phrase-deletion
mutant drops the count to 0), then `splice_before`. POST sha1 `b6d697076f51e6e6b81398ef95b9e05788fb112e`,
1,342,909 B (+2,435); anchor PRE line 2742 -> POST line 2752; payload POST lines 2742-2751; status count
18 -> 19; 0 bare LF; no BOM; CRLF count rises by exactly 10.

**Stale passages elsewhere:** none. The item-221 bound clause ("the extension of the coupling step beyond
these polynomial profiles is not established here", appH L2736) is **not** edited — it correctly records the
item-221 paragraph's own scope, and the new paragraph records the extension as a separate, later result. No
other passage bears on the extraction theorem.

## Verification scripts

All under `proposals/222-b-pstar-clause1-extraction/`. Exact sympy/rational arithmetic; no command-line
arguments. Run from the repository root.

1. **`verify_clause1.py`** (sha1 `17492fd42a2a5298e2274991003a2b4344da6be3`, 14,529 B) — the main check.
   - Command: `python proposals/222-b-pstar-clause1-extraction/verify_clause1.py`
   - Expected invariant output (`verify_output_r1.txt`, sha1 `e75f9c3b...`, 3,696 B): ends `ALL PASS`;
     V1 four PASS lines (each `identity 0=True`); V2 the lambda set
     `['-2*t1**2*t2', '-4*t1**2*t2', '2*t1**2*t2', '4*t1**2*t2']` and the zero-locus PASS; V3 eight random
     rational theta pairs (seed 222) specialize correctly; V4 three controls FIRE; V5 at d=2,3,4 for four
     theta pairs `rank([M;R]) = rank(M)` with ranks `15/15, 36/36, 70/70`; V5-teeth PASS. 13 PASS lines plus the ALL PASS summary,
     0 FAIL.
   - What it checks: V1 the ten forcing identities at symbolic theta (`c_i - lambda_i R_i == 0` exactly,
     `c_i != 0`, `lambda_i != 0`); V2 the lambda zero loci; V3 random-rational-theta specialization plus a
     profile teeth (`A = x^3` leaves `c_1 = 4 t1^2 t2 != 0`); V4 teeth (a wrong lambda `+1` breaks the
     identity; a wrong coefficient breaks it; `c_1` is not identically zero); V5 an **independent per-degree
     code path** — the row span of the 64-residual coupling coefficient matrix at d=2,3,4 contains every
     reduced condition (`rank([M;R]) = rank(M)`), plus a rescaling teeth.
2. **`handcheck_r1.py`** — the focused hand-derivation of `Res(3,0,1)` and `Res(3,1,0)` (the mechanism of
   claim 1), independent of the FORCING table.
   - Command: `python proposals/222-b-pstar-clause1-extraction/handcheck_r1.py`
   - Expected (`handcheck_r1-output.txt`): the four printed constant coefficients `2A`, `2 t1^2 A`,
     `2 t1^2 t2 d_3 A`, `4 t1^2 t2 d_3 A`, and the two `True` lines
     (`= 4 t1^2 t2 d_3 A`, `= -4 t1^2 t2 d_3 A`).
3. **`explore_clause1.py`** (sha1 `1d1285bb...`) — the search that found the forcing structure (80
   `(x^1,x^2)`-monomial coefficients, 17 jet atoms, strict/weak proportional-coefficient search).
   - Command: `python proposals/222-b-pstar-clause1-extraction/explore_clause1.py`
   - Expected (`explore_output_r1.txt`): the STRICT proportional coefficients for all four reduced
     conditions with the `+-2 t1^2 t2` / `+-4 t1^2 t2` multiples; 0 WEAK.
4. **Splice + certificate.**
   - `python proposals/222-b-pstar-clause1-extraction/splice222_r1.py` -> `SPLICE222 OK`; PRE
     `db1ba18b...`/1,340,474 B, INS `df947c25...`/2,435 B/CRLF=10, POST `b6d69707...`/1,342,909 B,
     status 18->19; writes `appH-spliced-r1.tex` and `splice-r1.txt`.
   - `python scripts/payload_kit.py cert C:/Users/redgi/cert222-scratch "chapters/appH-microscopic-proofs.tex=proposals/222-b-pstar-clause1-extraction/appH-spliced-r1.tex" --probe "The extraction of the reduced conditions from the" --probe "uniform in the profile degree and in" --probe "remains a statement at the computed degrees" --probe "takes as hypothesis the selection of" --probe "the extension of the coupling step to general smooth profiles remains open" --probe "each reduced condition is an exact nonzero polynomial multiple"`
     -> `CERT PASS` (`cert222_r1-output.txt`, sha1 `bf7da3fe...`): rc=[0,0,0,0]; 0 undefined citations /
     references / multiply-defined; **Overfull \hbox total 0, >2.0pt 0, max 0.000pt**; 573 pages; all six
     probes >= 1 (the input-(I) probe is 2 — it also occurs in the item-221 paragraph L2738); throwaway-repo
     `git diff --check` rc=0 with the trailing-space control FIRED (rc=2); scratch trees removed.

**Reproduction pack (mechanical, before re-deriving).** Run 1, 2, 4 above in order; expect `ALL PASS`, the
two `True` lines, and `CERT PASS` with `Overfull \hbox ... > 2.0pt 0`. The load-bearing invariants: the ten
identities `c_i - lambda_i R_i == 0` (V1); `rank([M;R]) = rank(M)` at d=2,3,4 (V5: 15, 36, 70); the lambda
set `{+-2 t1^2 t2, +-4 t1^2 t2}` (V2); status-sentence count 18 -> 19; 0 overfull > 2pt.

## Decisions Taken

1. **Method-B / formal-`r^2` framing (chosen).** The extraction theorem is proved with `r^2` kept formal
   (Method B), matching the item-221 Clause-(1) N2(c) check ("on formal profiles") and the recorded
   extraction. *Rejected alternative:* the Method-A physical framing (substitute `r^2 = x_1^2+x_2^2` first),
   which is the Claim-8 smooth-class statement and the formal-`r^2` extraction subtlety — downstream, harder,
   and not the head edge's target. The payload says "arbitrary functions of `(r^2,x^3,x^4)`" and keeps the
   smooth-class extension explicitly open, so the framing is not overstated.
2. **Per-degree bound retained on the null-space decomposition (chosen; mandatory).** The payload states the
   rescaling/closed-gauge description "remains a statement at the computed degrees", honouring item-221 r1
   Finding 1. *Rejected alternative:* stating the full null-space description as structural — unsupported,
   the decomposition was computed only at d<=4 at sampled theta.
3. **Input (I) as a stated hypothesis (chosen; mandatory).** The payload's RDM-reading sentence takes the OS
   reconstruction selecting `P_*` as a hypothesis, as in the preceding paragraphs. *Rejected alternative:* an
   unconditional RDM reading — not supported (the rank-8 fork edge records a live competing reading).
4. **One paragraph, not a rewrite of the item-221 bound clause (chosen).** The item-221 bound clause is kept
   verbatim; the new paragraph records the extension separately. *Rejected alternative:* editing L2736 — would
   rewrite a correct record and violate the minimal-insertion rule.
5. **V5 extended to d=2,3,4 (chosen).** Parameter coverage matching the item-221 record (d=2,3,4); the
   per-degree row-span check is a fast independent code path (ranks 15/36/70). *Rejected alternative:* d=2
   only — weaker coverage for no cost saving.
6. **No status/priority/completion label change; no author decision.** Problem B stays
   OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Milestone assessment

**Candidate for trigger 1 (bounded; the gatekeeper decides).** This package derives — not assumes — an
important remaining step for Problem B (a Chapter-17 critical-path problem in the problem-ledger appendix):
the clause-(1) extraction theorem closes the **only unproved link** of the structural chain, upgrading the
per-degree uniqueness to a structural statement on the polynomial class at arbitrary theta, with no new
unsupported input. This matches the dispatch's "missing link closed" example. **Bounds that keep it from
being inflated:** it is a sub-lemma of a mechanism inside the item-220/221 *conditional* result; Problem B's
original target (`delta S_D = 0`, the area term, the emergent-metric relation) is untouched; the result stays
PROGRAMME-CONDITIONAL (`ass:dictionary`); the smooth-class extension and the RDM reading remain open. I do
**not** claim trigger 2 (no no-go), 3 (no merged claim is wrong — the item-221 record is confirmed and
extended), 4 (no label change) or 5 (no core/scope change). Whether this rises to a milestone is for the
gatekeeper.

## Status-label recommendation

**None.** The current critical-path set re-derived from ch17 (L703-735) and the problem-ledger appendix is
A, B, C, D1, E, F, G-derived, N (H, I, J optional within their stated scopes). Problem B remains
**OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL** (appH L2203-2205, untouched). No label, priority or
completion-classification change is warranted or proposed: the original target is not derived, and the result
is a PROGRAMME-CONDITIONAL sub-lemma. The head edge `B.nonblock-h2-pstar-clause1-degree-theta-uniform-extraction`
could be moved from `untried` to `attempted-integrated` on integration, but that is a frontier-record update
for the orchestrator, not a manuscript label change.

## Author decision needed

**None.** No core definition, assumption, scope statement or label is touched; no option was considered that
would make spacetime non-emergent; the routine choices (framing, per-degree bound, input-(I) hypothesis,
one-paragraph insert, V5 coverage) are recorded in "Decisions Taken".

## Remaining open step

To close the **original** Problem-B target, the following remain (this package closes none of them):

1. The Problem-B Missing step (appH L2225-2234): derive `delta S_D = 0` from the microscopic dynamics for
   the allowed fixed-volume variations; establish the area contribution and its relation to the **emergent**
   metric without presupposing it or the Chapter-5 fluctuation split.
2. Lift PROGRAMME-CONDITIONAL to DERIVED by discharging the `ass:dictionary` premise via Problem A (gated
   upstream; ch17 L671-676).
3. **Smooth-class extension (Claim 8):** prove the coupling step for general **smooth** profiles — the
   formal-`r^2` extraction subtlety (proposal-221-r2 item 4) — giving the full `P_*`-uniqueness analogue of
   appH L2706. This is the exact downstream continuation of the theorem proved here; the present package
   supplies its formal-profile (Method-B) core.
4. Extend the null-space **decomposition** (rescalings direct-sum closed-gauge) beyond the computed degrees,
   if a structural route to it exists (the present package proves only the extraction sub-lemma).
5. The second-order, Dirac, edge-mode and matrix-measure scopes remain untreated (as the payload states).

Ranked derivation-first per the 2026-10-15 / 2026-11-20 directives: item 3 first (the named downstream
continuation of this package's result, positive-aimed), then item 4, then item 2 (gated on Problem A), then
item 1 (the actual Missing step). Items 1, 3, 4, 5 are outside this package's scope and are recorded, not
proposed here.

## Special instructions for the gatekeeper

- **Scope limits — do not assert** that Problem B is closed, that the Missing step (`delta S_D = 0`) is
  addressed, that the result holds for general **smooth** profiles or beyond the polynomial class, that the
  null-space **decomposition** is structural, or that the RDM reading is unconditional. Input (I) (the OS
  reconstruction selecting `P_*`) must remain a stated hypothesis wherever the result is read as RDM-relevant;
  the extraction computation itself is input-free.
- **Re-derive the central identities independently** (do not only re-run my script): the recorded forms
  appH L2697-2699, `N^c_{nm} = Theta-bar^{ab} d_a delta-Theta^{nm}`, the `L_*` sign structure, and at least
  one forcing entry (e.g. `Res(3,0,1)`, whose constant coefficient is `4 t1^2 t2 d_3 A`) from the recorded
  forms, in exact arithmetic, **without importing `verify_clause1.py`**. The mechanism is the formal-`r^2`
  constant-coefficient extraction: with `S` formal the `x^2`-dependent terms of `delta-Theta` are not constant
  in `(x^1,x^2)` and drop out, leaving the block-component multiple.
- **Re-check the framing bound.** The payload claims the extraction for "arbitrary functions of
  `(r^2,x^3,x^4)`" with `r^2` formal (Method B). Confirm this is not read as the Claim-8 smooth-class
  statement; the payload's own sentence "the extension of the coupling step to general smooth profiles remains
  open" must be present (the splice guard pins it).
- **Re-run the reproduction pack** (Verification scripts, items 1, 2, 4) and confirm `ALL PASS`, the two
  `True` lines, and `CERT PASS` with `Overfull \hbox ... > 2.0pt 0` and 573 pages.
- **Anchor pins** use POST-221 wording: PRE `db1ba18b...`/1,340,474 B, anchor once at content line 2742,
  status count 18; the payload lands at POST lines 2742-2751, status 18 -> 19. Do **not** re-prove the
  item-220/221 established results (quotable record); do **not** re-enter item-217 class (P) or item-218
  Lemma O; do **not** state uniqueness unconditionally (the per-degree bound is mandatory).
- **The V5 row-span check is a cross-check, not the theorem.** The theorem is V1 (the symbolic-theta
  differential-polynomial identities); V5 is an independent per-degree code path. If V1 is re-derived by hand
  and holds, V5's role is corroborative.
- **Protocol 3(c) does not fire** (new conditional paragraph; no definition/assumption/scope/status passage
  changed; the item-221 bound clause is kept verbatim). The periodic 3(a) full scan is due at ordinal 148.