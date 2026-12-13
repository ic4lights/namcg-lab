# Proposal 200-a-rank4-transport-orientation-selection, round 1

Target: chain-4 HEAD edge `A.map.rank4-stabilizer-symmetry-derivation`
(Problem A, rank-4 region), via the avenue-1 fork recorded by item 199's
review: the **transport-orientation / matrix-integral side**. Round K = 1.

## Result

**Bounded negative (fork (b)), with genuinely new content.** The three
matrix-integral-side data the dispatch named as candidate breakers of the
adjoint-involution exchange -- (i) the sign structure of `h_P`, (ii) the
time-index / `w_k` choice, (iii) the raising characterisation of `h_fl`
(appH L1372) -- **each fail within the recorded corpus**, verified candidate by
candidate against what the manuscript actually records. The three failures are
**one mechanism** (a structural separation): every recorded matrix datum is
either an `H`-factor datum, blind to the `K` choice, or an involution-invariant
`K`-factor datum, and the only `H`--`K` coupled recorded structure, the
transport, carries the involution to the group automorphism `r -> 1/r`. Hence no
functional of the recorded corpus can prefer `h_fl` over its adjoint image, and
the selecting ingredient is **localized outside the recorded corpus**: a
regulated trace whose regulator is determined by the matrix theory (not
imported), state or defect data the background does not carry, or an interacting
action beyond the recorded kinetic term -- none recorded. The selection datum
(input (a), the identification of the positive spectral subspace, appH L1374)
**remains OPEN and undrived**; nothing is closed.

This is dispatch-legitimate fork (b), not the deprioritized "no-go extension"
pattern: the orchestrator dispatched avenue 1 (item-199 review-r1.md L67,
"the only avenue whose plausible outcome is a positive derivation") with an
explicit fork-(b) allowance, the frontier reserved "the argument that breaks the
J-exchange" as *researcher origination*, and the dispatch required verifying the
three named candidates against the record before choosing. The headline is that
candidate-by-candidate verification plus the structural separation plus the
precise localization -- not an extension of item 199's no-go to a wider class.

## Target and status

- **Problem (ledger appendix `app:status` + ch17):** Problem A, the infrared
  dictionary. ch17-agenda.tex L377-392: `\paragraph{Problem A: the infrared
  dictionary.}` `\emph{OPEN; CRITICAL PATH for the matrix-derived label.}`.
  Completion criterion (ch17 L383-392, `eq:dict-again`): Assumption~\ref{ass:dictionary}
  (the map `[\hat X_\mu,\Phi] <-> i\Theta_{\mu\nu}D^\nu\Phi` plus
  higher-derivative corrections) is derived, specifying the Hilbert space, Weyl
  map, continuum limit and error at each order in `\Theta`.
- **Exact edge:** `A.map.rank4-stabilizer-symmetry-derivation`, the chain-4
  HEAD (frontier, rank 3 HELD, state attempted-open / PARTIAL ADVANCE, NOT
  CONSUMED). The edge's own target, the selection datum **input (a)** -- the
  identification of the physical one-particle space with the positive spectral
  subspace, i.e. the choice `K_> = {L_P>0} = {|zeta|>|zeta'|}` over
  `{L_P<0}` (appH L1367, L1372, L1374) -- is **STILL A DATUM, NOT DERIVED**
  (ledger ## 199 Open block).
- **Original target:** derive input (a) as a derivation from the matrix
  integral, not retain it as an input.
- **Dependencies:** `ass:dictionary` (stays an ASSUMPTION); the Missing step
  (appH L1766-1773, text unchanged); item 199's bounded no-preference result
  (established, **consumed, not re-derived**); the recorded KMS/modular-state
  obstruction (appH L1141-1142, re-verified live, **not relitigated**).
- **Classification:** the selection datum is **PROGRAMME-CONDITIONAL** (an
  input, not derived). This package derives no part of it.

## Source reading

**digest + targeted reads.** The digest reported `DIGEST CURRENT`, but the tree
is dirty (item 199 integrated this session), and per the standing caveat
`make_digest --check` is vacuous on a dirty tree; therefore **every
anchor-critical passage and every line reference was re-verified live** against
`chapters/appH-microscopic-proofs.tex` (sha1 `3a17db313ab9844cf7978d14d1758f18e043fa27`,
1,201,093 B, 6,105 CRLF, no BOM) before use. Line numbers at or above old L1757
drifted +9 (item-199 insertion at L1757; frontier `post123_repin`); the Missing
step is now appH L1766-1773.

Read in full or in the cited ranges:
- `chapters/appH-microscopic-proofs.tex`: ledger label L15-20; Duflo--Moore
  operator and modular flows L1096-1130 (C, `h_P`, `sigma^P_t`, obstruction
  L1141-1143); quadratic fluctuations L1360-1394 (raising L1372, input-(a)
  passage L1374, translation half-space L1387); the charge/`H_quad`/two-readings
  block L1396-1603; items 191-199 paragraphs and the Missing step L1605-1773
  (item-191 summary L1615, item-199 paragraph L1757-1764, anchor L1766).
- `chapters/ch17-agenda.tex` L373-402 (Problem A/E status and criterion), L704
  (completion claim).
- `reports/graph/frontier.yaml`: head-edge block `A.map.rank4-stabilizer-symmetry-derivation`
  and `post123_decision` (targeted extraction; the file is ~109k tokens).
- `reports/ledger.md` ## 199 (integration record, Open block).
- `proposals/199-a-rank4-weight-flow-selection/{proposal-r1.md, review-r1.md,
  make199_r1.py, cert199_r1.py, cert199_r1_output.txt, test_pins_r1.py}`.
- `proposals/198-a-rank4-selection-datum/review-r2.md` (ranked relaxations).
- `reports/sme-scout-20261212-0052.md` (routes 1-4; no positive feed to this
  avenue -- route 3 names the head edge via the GMA template but the
  literal-state instantiation is blocked by appH L1141-1142).
- `scripts/payload_kit.py` (GuardConfig, guards, check_payload, compile_cert,
  selftest), `scripts/label_index.py` (def:rhoD, def:Uent).

No file was unreadable. No full scan claimed (this package changes no
definition, assumption, scope statement or status passage; it is insert-only).

## Research and reasoning

### The fork question

Item 199 established (consumed here): every recorded **multiplicity-space**
datum is invariant under the adjoint involution `J : e -> conj(e(-1-.))` on
`K`, which commutes with the flow and exchanges the two candidate one-particle
spaces `h_fl` and `h_{-L_P}`; hence no functional of the recorded
multiplicity-space data prefers `h_fl` (review-r1.md L60, bounded class). That
no-go **forks to avenue 1**: the residual datum must come from data outside the
recorded multiplicity-space data, on the transport-orientation / matrix-integral
side, whose three named candidates are the sign structure of `h_P`, the
time-index/`w_k` choice, and the raising characterisation (appH L1372). The
dispatch required verifying what the manuscript **actually records** about each
before choosing, and determining the honest fork: (a) positive derivation,
(b) bounded negative, (c) conditional.

### Candidate-by-candidate verification (the new content)

**(i) Sign structure of `h_P` -- FAILS.** The record (appH L1108, L1111,
L1114, L1118) fixes `C = 2 pi/|zeta| = 2 pi ell (X_2^2+X_3^2)^{-1/2}` as a
**positive** self-adjoint operator (Duflo--Moore), with density
`h_P = C^{-2} = PfTheta/(4 pi^2 ell^4) = |zeta|^2/(4 pi^2)`, **positive** off
`zeta=0`. There is therefore no sign ambiguity in `h_P`: `h_P^{it}` is
single-valued with a real logarithm (a negative base would carry a branch phase
`~ pi`, which `h_P` does not). The recorded flow direction
`sigma^P_t(X_0)=X_0+2 ell t` (L1126) is J-invariant because `J` commutes with
the flow (item 199 D4; re-verified: `L_P` odd under `q -> -1-q`, so an even
generator would invert the flow -- tooth B2d). Verified: A6, C1, B2 (sympy +
finite grid). *No sign structure to exploit.*

**(ii) Time-index / `w_k` choice -- FAILS.** The time index (whether the flow is
the translation in `x_0`, a spatial coordinate for the time index on `E_2` or
`E_3`, appH L1391) and the signs `w_k` (in the action) are **label-side data on
the `H` factor**. The involution `J` is defined on the `K` factor only (L1760)
and hence acts **trivially on the labels**; and the recorded symmetry-class
(family) condition `varphi(q)=conj(varphi(-1-q))` (L1702) is **preserved** by
`J` (`J M_varphi J = M_varphi`, verified C2). The record itself (L1374) states
`j_P` "is selected only by requiring a symmetry of the action that fixes the
background" -- a label/background-side requirement, not a `K`-orientation one.
*Label-side data cannot orient the `K` half-space exchange.*

**(iii) Raising characterisation -- FAILS (J-dual).** The record (L1372) gives
`h_fl` as "the parts of the fluctuations that raise `(X_2^2+X_3^2)^{1/2}`",
equivalently supported in `{|zeta|>|zeta'|}` (L1367). The involution
`q -> -1-q` (equivalently the kernel substitution `zeta' -> zeta^2/zeta'`, A5)
**exchanges** the raising and lowering half-spaces `{ |zeta|>|zeta'| }` and
`{ |zeta'|>|zeta| }` (A7, B0c, B3, C3): the dual **lowering** characterisation
holds for the adjoint image `h_{-L_P}`. No recorded requirement singles out the
raising side; the reversed flow is recorded as giving the adjoint image
(L1371), treated symmetrically. A third structure, the translation
positive-energy half-space `{zeta_1>zeta_1'}` (L1387), is **not** a candidate:
the flow generator takes **both signs** on it (verified B4), so it cannot orient
the flow. *The raising characterisation is J-dual, not J-breaking.*

### Structural separation (the one mechanism)

The three failures are one mechanism, refining item 191's tensor-factor
separation (L1605-1617) with item 199's involution invariance: every recorded
matrix datum is either (a) an `H`-factor datum -- `X_k`, `D`, `K_0`, `h_P`, the
Duflo--Moore operator, the standard pair -- **blind to the `K` choice** (item
191's mechanism; `Tr(A x 1)` diverges, L1615), or (b) a `K`-factor datum
**invariant under `J`** (item 199's bound); and the **only** recorded structure
coupling the two factors is the transport `Y`, whose multiplicative coordinate
`r=(1+q)/q` carries `J` to the **group automorphism `r -> 1/r`** (A4). The full
adjoint `a(zeta,zeta') -> conj(a(zeta',zeta))` is canonical and also realizes the
swap, so the `J`-swap is a symmetry of the whole recorded corpus. **No functional
of the recorded corpus can prefer `h_fl` over its adjoint image.** This is
consistent with, and sharpens, the item-191 closing statement (L1615).

### Localization of the missing ingredient

Since no recorded datum breaks the exchange, the selecting ingredient is **not a
recorded matrix datum but an input from outside the recorded corpus**. Mirroring
the recorded item-191 statement (L1615) with item-192's constraint (iii), the
candidates are: (1) a **regulated trace whose regulator is determined by the
matrix theory rather than imported** (item 192, appH L1619-1635, records that a
regulated trace breaks the degeneracy only by importing multiplicity data, and
constraint (iii) requires the regulator to be shown matrix-determined); (2)
**state or defect data that this background does not carry** (the literal-state
/ KMS instantiation is blocked by the recorded obstruction L1141-1142,
re-verified, not relitigated); (3) an **interacting action beyond the recorded
kinetic term** (the recorded action is exactly quartic, L1752). None is recorded
here.

### Hypotheses the obstruction depends on, and the relaxation each admits

(per the 2026-10-15 no-go-fork directive; the obstruction is bounded by these,
not conclusive beyond them)

- **(H1) the recorded transport `Y`.** `J` is canonical on it (`r -> 1/r`), so
  no alternative transport within the record helps. *Relaxation:* a different
  `H`--`K` identification -- but `Y` is determined by the matrix realization and
  no alternative is recorded.
- **(H2) the rank-4 background.** The rank-2 fuzzy sphere is blocked by the
  rank obstruction. *Relaxation:* another background -- none recorded at this
  scope.
- **(H3) the flow as the recorded continuous symmetry.** A larger class (all
  `w_k` equal) adds `H`-side rotations, which are J-invariant. *Relaxation:* a
  larger symmetry class -- still J-invariant on the `H` side.
- **(H4) the recorded quartic action.** Cubic / matter / higher-order terms
  would be label- or `H`-side and are not recorded beyond the quartic kinetic
  term (L1752). *Relaxation:* an interacting action -- localization (3) above;
  a model input, not matrix-derived.
- **(H5) the recorded `K`-space structure.** No alternative is recorded.
  *Relaxation:* none within the record.
- **(H6) the recorded real structure.** No alternative is recorded.
  *Relaxation:* none within the record.

### Ranked remaining avenues (derivation-first, 2026-11-20 directive)

1. **Matrix-determined regulated trace** (localization (1)) -- the most
   matrix-internal remaining route and the only one whose exploration could
   yield **positive derivation-grade data** for input (a): a regulator derived
   from the matrix theory (item 192 constraint (iii)) that breaks the `J`-
   exchange. Honest caveat: item 192 and the item-199 review record that a
   regulated trace breaks the degeneracy only by importing multiplicity data, so
   the plausible outcome is a further bounded no-go **unless** the regulator is
   itself matrix-derived; the open question (does a matrix-determined regulator
   exist?) is a genuine derivation-grade target.
2. **State / defect datum** (localization (2)) -- blocked for the literal-state
   instantiation by the recorded KMS obstruction (L1141-1142); broader defect
   data is not carried by the background. Recorded on the list for completeness;
   not proposed as the next package while anything positive-aimed is open.
3. **Interacting action beyond the kinetic term** (localization (3)) -- a new
   model input, not a derivation from the matrix integral; derivation-grade
   potential is low.
4. **Dictionary-side selection** -- gated on `ass:dictionary`, which stays an
   ASSUMPTION; transfers to the front only if avenue 1's matrix-internal routes
   fail.
5. **Full family beyond multiplication subgroups** -- bottom (rule 2a); plausible
   outcome is the same bounded no-go in a further named class.

Avenues 2, 3 and 5 have plausible outcomes that are the same no-go in a further
named class or a blocked route; per the derivation-first directive they are
recorded at the bottom and **not** proposed as the next package while avenue 1's
matrix-internal route (1) is open. Avenue 1's sub-route (1) is the one whose
success criterion is a positive derivation (a matrix-determined regulator).

### Comparison with the original target

The original target -- derive input (a) from the matrix integral -- is **not
met**: input (a) remains an input. This package does not narrow that target's
statement; it **localizes** the missing ingredient precisely (outside the
recorded corpus, with the three recorded sub-candidates and the constraint on
any regulator) and **exhausts the dispatch's success criterion** (the three
named candidates), which is a genuine redirection of the head-edge attack.

## Claim classification

- **Established (derived here):** the three candidate failures (i)-(iii), each
  a derivation from the recorded corpus; the structural separation; the
  `r -> 1/r` automorphism of the transport under `J`; the positivity and
  single-valuedness of `h_P`; the J-duality of the raising characterisation;
  the both-signs property of the flow generator on `{zeta_1>zeta_1'}`.
  (verify200_r1.py: A1-A7, B0-B4, C1-C3; 55 PASS / 0 FAIL.)
- **Established (consumed, not re-derived):** item 199's adjoint-involution
  analysis and bounded no-preference class; item 191's tensor-factor separation;
  the recorded KMS obstruction (appH L1141-1142).
- **Conditional:** that a matrix-determined regulated trace (avenue 1) could
  supply the J-breaking ingredient -- phrased only as a ranked avenue, **not**
  in the payload.
- **Input:** the selection datum input (a) / `j_P`; `ass:dictionary`; the
  time-index and `w_k` choices.
- **Conjecture / mechanism:** the localization of the missing ingredient to the
  three recorded sub-candidates (mirrors appH L1615).
- **Unresolved:** input (a) itself; the Missing step (appH L1766-1773); whether
  a matrix-determined regulator exists.

## Proposed changes

**One file, insert-only.** `chapters/appH-microscopic-proofs.tex`: a single new
paragraph spliced **before** the unique two-line "Missing step." anchor (the
paragraph lands between the integrated item-199 paragraph, which ends
"...and close nothing in Problem~A." at L1764, and the anchor at L1766). No
existing equation, sentence or status passage is removed or replaced; the
item-198 redirect (L1753), the item-191 summary (L1615), the input-(a) passage
(L1374) and the Missing step (L1766-1773) all remain accurate per-paragraph
records and are **refined, not falsified**.

- **Anchor (quoted, occurs once in PRE):**
  `\paragraph{Missing step.}` + `An error-controlled identification of the
  algebraic inclusion generated` (the single-line heading occurs 9 times and is
  never the anchor).
- **Payload source:** `payload_src_r1.tex` (LF, UTF-8, no BOM, 4,216 B, 9
  lines), spliced as the CRLF block `INS` (4,227 B, 10 CRLF).
- **Closer:** "and close nothing in Problem~A." occurs exactly once in the
  payload (tree count 19 -> 20 after splice).
- **`\ref`:** only `def:rhoD` (ch06 L133) and `def:Uent` (ch06 L293), both
  verified defined uniquely. No `\label`, no `\cite`, no status tokens.
- **One scoped status block** in the house style: a "These are ..."
  establishment sentence and a "They do not ..., and close nothing in
  Problem~A." scoping sentence.

```latex
\paragraph{Three recorded candidates for breaking the adjoint-involution exchange each fail within the recorded corpus, and the selecting ingredient is localized outside it.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) with \(\mathsf q=\zeta'/(\zeta-\zeta')\), the half-space \(\mathfrak K_>=\{\operatorname{Re}\mathsf q>-\tfrac12\}\) and the one-particle space \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak K_>)\), the flow \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\) with generator \(\mathsf L_{\mathrm P}=2\ln(|1+\mathsf q|/|\mathsf q|)\), the Duflo--Moore operator \(\mathcal C=2\pi/|\zeta|\) and its density \(h_{\mathrm P}=\mathcal C^{-2}\), the adjoint involution \(\mathsf e\mapsto\bar{\mathsf e}(-1-\cdot)\) of \(\mathfrak K\), and the two candidate one-particle spaces \(\mathfrak h_{\mathrm{fl}}\) and \(\mathfrak h_{-\mathsf L_{\mathrm P}}\) of the preceding paragraph.
The sign structure of \(h_{\mathrm P}\) does not break the exchange: \(\mathcal C\) is a positive operator, so \(h_{\mathrm P}=\mathcal C^{-2}=|\zeta|^2/(4\pi^2)\) is positive off \(\zeta=0\), the power \(h_{\mathrm P}^{\mathrm it}\) is single-valued with a real logarithm, and the recorded flow direction \(\sigma^{\mathrm P}_t(X_0)=X_0+2\ell t\) is invariant under the involution, which commutes with the flow.
The time index on \(E_2\) or \(E_3\) and the signs \(w_k\) do not break it either: these are label-side data on the \(\mathcal H\) factor, the involution acts on the \(\mathfrak K\) factor only and hence acts trivially on the labels, and the recorded family condition \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\) is preserved by the involution.
Nor does the raising characterisation of \(\mathfrak h_{\mathrm{fl}}\) as the parts that raise \((X_2^2+X_3^2)^{1/2}\): the involution exchanges the raising and lowering half-spaces \(\{|\zeta|>|\zeta'|\}\) and \(\{|\zeta'|>|\zeta|\}\) through \(\mathsf q\mapsto-1-\mathsf q\), the dual lowering characterisation holds for the adjoint image, and no recorded requirement singles out the raising side.
These three failures are one mechanism: every recorded matrix datum is either a datum of the \(\mathcal H\) tensor factor, blind to the \(\mathfrak K\) choice, or a datum of the \(\mathfrak K\) factor invariant under the involution, and the only recorded structure coupling the two factors is the transport, whose multiplicative coordinate \(\mathsf r=(1+\mathsf q)/\mathsf q\) carries the involution to the group automorphism \(\mathsf r\mapsto1/\mathsf r\); no functional of the recorded corpus can therefore prefer \(\mathfrak h_{\mathrm{fl}}\) over its adjoint image.
The ingredient that breaks the exchange is therefore not a recorded matrix datum but an input from outside the recorded corpus: a regulated trace whose regulator is determined by the matrix theory rather than imported, state or defect data that this background does not carry, or an interacting action beyond the recorded kinetic term, none of which is recorded here.
These are an exact candidate-by-candidate determination showing that each of the three named matrix-integral-side data fails to break the adjoint-involution exchange within the recorded corpus, an exact structural separation explaining the three failures as one mechanism, and exact symbolic and finite-grid verification of the transport, the involution and the density.
They do not derive the selection datum or the input \(\mathsf j_{\mathrm P}\), prove that no selecting ingredient exists beyond the recorded corpus, prove that the stated symmetry class is the full symmetry group of the action, resolve the reading of a background fixed when the flow shifts \(X_0\), treat a regulated trace, the interacting action, symbols of higher degree or the full family beyond multiplication subgroups, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Stale passages elsewhere:** none. No secondary replacement is needed
(insert-only is sufficient); the item-198 redirect, the item-191 summary and the
input-(a) passage remain accurate and are refined by, not in conflict with, this
paragraph.

## Verification scripts

All under `proposals/200-a-rank4-transport-orientation-selection/`. Run from the
repository root. Symbolic/numeric output is a check, not a proof.

### Reproduction pack

1. **`verify200_r1.py`** -- sympy exact identities (A1-A7) + numpy finite model
   with OFF-DEFAULT grids/seed and injected teeth (B0-B4) + candidate
   determination (C1-C3).
   - Re-run: `python -I proposals/200-a-rank4-transport-orientation-selection/verify200_r1.py`
   - Expected invariant output (saved in `verify200_r1_output.txt`): **55 PASS,
     0 FAIL**, `NFAIL = 0`, `VERIFY PASS`. Key invariants: A1 `L_P` odd under
     `inv`; A2 `|1+q|^2-|q|^2 = 1+2Re q`; A5 `q(zeta,zeta^2/zeta')=-1-q`; A6
     `h_P=|zeta|^2/(4pi^2)>0`; B1a `<Je1,Je2>=<e2,e1>` (antiunitary) with tooth
     B1b (linear pullback fails); B2b flow commutes at off-default
     `t in {1.7,-0.9,2.6,0.03,-3.3}` with tooth B2d (even generator inverts);
     B4 flow generator takes both signs on `{zeta_1>zeta_1'}`; C3a/C3b
     raising/lowering disjoint and exhaustive.
2. **`make200_r1.py`** -- generator: kit selftest, PRE pin fail-closed, anchor
   bookkeeping, SRC/INS pins, independent CRLF re-derivation, escape-survival
   guard + control, 9 content pins + closer/localization controls, negative
   pins, kit guards + `check_payload` (all 22 CTRL-FIRED), label/status-token
   controls, canonical splice with byte accounting, insert-only slice check,
   anchor-uniqueness/wrong-anchor/blank-line-join/idempotence controls, output
   pin. Writes `appH-spliced-r1.tex` and `splice-r1.txt`.
   - Re-run: `python -I proposals/200-a-rank4-transport-orientation-selection/make200_r1.py`
   - Expected invariant output: `SELFTEST PASS (23 positive controls fired)`;
     `PRE sha1 3a17db313ab9844cf7978d14d1758f18e043fa27  1201093 B`;
     `anchor unique at PRE line 1766; heading-only occurs 9 times`;
     `PAYLOAD source 4216 B -> CRLF INS 4227 B, CRLF=10`;
     `POST sha1 f6061222735fe7d132a8da515e4924ce91df325f  1205320 B (PRE + 4227 B)`;
     `POST minus payload == PRE byte-exact (insert-only)`; all CTRL lines fired.
3. **`test_pins_r1.py`** -- mechanical content-pin test against the LF source.
   - Re-run: `python -X utf8 proposals/200-a-rank4-transport-orientation-selection/test_pins_r1.py`
   - Expected: 9 pins each `count=1`, `ALL PINS MATCH` (saved in
     `test_pins_r1_output.txt`).
4. **`cert200_r1.py`** -- out-of-repo pdflatex compile certificate (scratch
   outside the repo, removed afterwards).
   - Re-run: `python -X utf8 proposals/200-a-rank4-transport-orientation-selection/cert200_r1.py`
   - Expected invariant output (saved in `cert200_r1_output.txt`):
     `POST pin verified: f6061222735fe7d132a8da515e4924ce91df325f  1205320 B`;
     `rc=[0,0,0,0]`; `undefined citations: 0, undefined references: 0, multiply
     defined: 0`; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
     `Output written: 537 pages`; each of the 5 unique probes `: 1`, closer
     `: 20`; `control (trailing space injected): ... FIRED`; `CERT PASS`.

### Splice pins (from `splice-r1.txt`)

```
PRE   sha1 3a17db313ab9844cf7978d14d1758f18e043fa27  1201093 B
INS   sha1 5118a493c5c9058a6c7b5a334428f6e0dab3a578  4227 B  CRLF=10
POST  sha1 f6061222735fe7d132a8da515e4924ce91df325f  1205320 B
anchor PRE line 1766, POST line 1776; payload POST lines 1766-1775
payload_src_r1.tex (LF source): sha1 3231173937ad09a1acb73e97c0accbff36090f2a, 4216 B, 9 lines, CRLF 0
byte delta POST-PRE = 4227 = len(INS) (payload ends CRLF CRLF; the anchor blank line is consumed)
insert-only: POST minus the INS slice equals PRE byte-exact (verified by slicing)
kit selftest: SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
```

**Right-margin discipline:** the compile certificate reports
`Overfull hbox: total 0, > 2.0pt 0, max 0.000pt` -- the payload adds no Overfull
`\hbox` above 2pt (baseline 535 pages -> 537 with this paragraph; page count is
informational, not a pass criterion).

## Decisions Taken

Routine choices decided in favour of the NAMCG infrared / full-GR derivation,
with rejected alternatives (no RESEARCHER-DECISION finding was pending; this is
round 1):

- **D1 -- fork (b), bounded negative.** Chosen because the record supports it:
  all three named candidates were verified to fail. *Rejected:* (a) positive
  derivation (no recorded candidate breaks the exchange); (c) conditional (the
  J-breaking ingredient is not importable as existing recorded data -- it must
  be matrix-derived, so a conditional import would violate constraint (iii)).
- **D2 -- verify the three candidates against what the manuscript actually
  records** (per the dispatch), not against the frontier's shorthand. Result:
  each fails. This is the "researcher origination" the frontier reserved.
- **D3 -- the payload mirrors the appH L1615 localization with item-192
  constraint (iii)**, importing no regulator, selecting no family member, and
  not relitigating the KMS obstruction (L1141-1142 re-verified, quoted only as
  the recorded block). The mention of "state or defect data" and "an interacting
  action" is a faithful statement of *absence* (mirroring L1615), not a bundling
  of an interacting-action derivation.
- **D4 -- rank the remaining avenues derivation-first:** the matrix-determined
  regulated trace (avenue 1) first as the only route whose success criterion is
  a positive derivation; the full family and the blocked state route at the
  bottom per the 2026-11-20 directive. *Rejected:* proposing the full-family or
  state route as the next package while avenue 1's matrix-internal route is open.
- **D5 -- no status/priority/completion label change.** Problem A stays
  `OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL`.
- **D6 -- insert-only, no secondary replacement.** The paragraph refines (does
  not falsify) the item-198 redirect and the item-191 summary; the smallest text
  that accurately records the result.

## Milestone assessment

**Routine -- no trigger fires.** Input (a) is not derived; the Missing step and
all critical-path targets remain open. Reasoning per trigger:
- **M1** (derives an important remaining step): **not fired** -- the package
  derives a candidate-by-candidate determination, a structural separation and a
  localization; component-level new content on the chain-4 head edge, below the
  milestone bar (precedent: items 191/194/195/198/199 all adjudicated
  non-milestone on this edge).
- **M2** (new no-go ruling out a class of routes the manuscript keeps open):
  **below the bar** -- the no-go is bounded to the three named candidates,
  explicitly forks to the remaining matrix-internal avenues (which stay open),
  and narrows rather than closes the transport-orientation avenue; the
  manuscript does not keep the three candidates open as a live positive route
  beyond the dispatch's success criterion, which this package exhausts.
- **M3/M4/M5:** none (no merged claim made wrong; no label change proposed; no
  structural/core change or scope change).
- **BREAKTHROUGH:** no -- not flagged to reward effort or elegance.

## Status-label recommendation

Derived from the current agenda and ledger: the full-GR / matrix-derived scope
requires **A, B, C, D1, E, F, G-derived and N** (ch17 L375-402 and the problem-
ledger appendix); H, I, J remain optional within their stated scopes. This
package touches **no** problem's status, priority or completion classification.
Problem A remains `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
label. Completion: PROGRAMME CONDITIONAL.` **No label change is warranted or
made.** No discrepancy between ch17 and the ledger appendix was found.

## Author decision needed

**none.** No label, scope or core change is proposed; no structural change is
sketched. The ranked avenues and the localization are research findings, not
author decisions.

## Remaining open step

To close the original target (derive input (a) from the matrix integral), one
still needs **a matrix-determined J-breaking ingredient** -- a datum derived
from the matrix theory, not imported, that prefers `h_fl` over `h_{-L_P}`. The
most matrix-internal candidate (avenue 1) is a **regulated trace whose regulator
is shown to be determined by the matrix theory** (item 192 constraint (iii));
the open question is whether such a regulator exists and breaks the exchange.
Independently and additionally, the **Missing step** (appH L1766-1773) -- an
error-controlled identification of the algebraic inclusion generated by `K_0`
with the modular Hamiltonian `H_D` or `U_ent`, holding for the general matrix
model before the composite metric is defined -- remains open and is a separate
critical-path dependency of the Chapter 17 full-GR criterion.

## Special instructions for the gatekeeper

- **Scope limits.** The result is a **bounded negative**: it holds "within the
  recorded corpus" (the rank-4 recorded background with the recorded transport
  `Y`). It does **not** prove that no selecting ingredient exists beyond the
  recorded corpus, and it does **not** close avenue 1 -- it exhausts the three
  *named* candidates and localizes the ingredient outside the record. Do not
  read the payload as closing the transport-orientation avenue or Problem A.
- **What must not be asserted.** That input (a) / `j_P` is derived; that a
  matrix-determined regulator exists (avenue 1 is a ranked avenue, phrased only
  in this proposal, **not** in the payload); that the state/defect or
  interacting-action routes work; any status/priority/completion change; any
  closure of Problem A, the Missing step, or `ass:dictionary`.
- **Consumed, not re-derived.** Item 199's adjoint-involution analysis and
  bounded no-preference class, item 191's tensor-factor separation, and the KMS
  obstruction (appH L1141-1142) are consumed as established. Please do **not**
  ask me to re-derive them; re-verify only that the payload consumes them
  correctly.
- **Re-check (mechanical).** (1) `verify200_r1.py` -> 55 PASS / 0 FAIL /
  VERIFY PASS, with teeth B1b, B2d, C1c firing and OFF-DEFAULT grids/seed;
  (2) `make200_r1.py` -> PRE/INS/POST pins as above, insert-only, all CTRLs;
  (3) `cert200_r1.py` -> CERT PASS, 0 overfull >2pt, 5 unique probes = 1,
  closer = 20; (4) the payload's `\ref` targets `def:rhoD`/`def:Uent` are
  defined uniquely (ch06 L133/L293); (5) the payload contains no status token,
  no `\label`, no `\cite`.
- **Framing check.** Confirm this is **not** the deprioritized "no-go extension"
  pattern: the three candidates are the dispatch's named success criterion, the
  verification is the frontier-reserved researcher origination, and the headline
  is the candidate-by-candidate determination + structural separation +
  localization. Confirm the payload's "They do not ..." scoping matches the
  bounded class and that no tier label leaks into the manuscript.
- **Line drift.** References at or above old L1757 drifted +9 (item-199
  insertion); the Missing step is appH L1766-1773; input (a) is appH L1374; the
  obstruction is L1141-1142; the raising characterisation is L1372; the
  translation half-space is L1387; the item-191 summary is L1615; the item-199
  paragraph is L1757-1764. All were re-verified live this round.