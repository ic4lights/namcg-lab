# Proposal 221-b-pstar-linear-solution-space, round 2

Target: frontier head edge `B.nonblock-h2-pstar-linear-solution-space-nullspace` (Problem B, chain-3
head, rank 7) with rider edge `B.nonblock-h2-pstar-ghost-operators-uniqueness-scope` (rank 9).
Round 2 — revision round addressing gatekeeper `review-r1.md`
(sha1 `d6127558a9b166aa53008ee5b6425940a71cf7a6`, 24,789 B; verdict
`ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1`).
Branch `local/gpu` (checked out; no git write command run). Work date 2026-12-15.

## Result

**Round 2 changes no mathematical result.** The r1 computation stands exactly as the gatekeeper
re-derived it (nullity 20/35/56 = 1+19/34/55 at d=2/3/4, θ=(1,3); null space =
span{constant relative rescaling} ⊕ {dϖ=0}; ghost operators add no independent condition; TIE-1/2/3).
Round 2 applies the two review-r1 findings and adds one licensing check:

1. **Finding 1 (MAJOR, required) — DONE.** Payload sentences 4–5 are replaced **verbatim** by the
   review's corrected snippet (byte-for-byte verified, 463 B and 476 B), scoping the uniqueness
   conclusion to the computed degrees and marking the coupling-step extension as not established.
   Claim-table rows 3–4 now carry the degree bound; row 9's evidence citation is re-anchored off the
   vacuous control onto TIE-3. No new physics, no new assumption, no label change.
2. **Finding 2 (MINOR, optional) — DONE.** The vacuous `met_P == met_S` ghost-rider control in
   `pstar_nullspace.py` (which compared a list to itself) is replaced by a real TIE-3 comparison with
   three checks (`tie_chart`, `teeth_mixed`, `ctrl_false`). The script goes from 36 to 38 PASS, 0 FAIL;
   the other 35 check lines are byte-identical to r1.
3. **Licensing check (new, not a finding) — one coverage gap found and closed.** The payload's
   structural chain has four clauses. Clause (3), "differentiating δρ=0 then forces
   ∂_s²(r²A)=0", was covered by **no** r1 check: N2(a) verified only the hand-substituted commutator
   and N2(b) only the product rule. `licensing_r2.py` (new) proves it from the exact identity
   d_S(δρ) = 2θ₁·d_S²(r²A) + (θ₂/2)(∂₃Ccond4 − ∂₄Ccond3) imposed on the C-condition solution set,
   with a teeth control. **No clause of the chain is unlicensed**; the review's corrected snippet is
   unaltered. See "Structural-chain licensing" below.

The revised package re-verified clean end to end: splice deterministic (POST
`db1ba18b8031ce8622c251a033d3270af173cd8c`, 1,340,474 B), pin suite 49/49 PASS, compile certificate
`CERT221R2 PASS` (rc=[0,0,0,0], 0 undefined refs, **0 Overfull \hbox >2pt**, 573 pages, all probes
including the two r1 unscopec wordings absent), `payload_kit selftest` PASS (23 controls).

**Still not established (unchanged from r1):** the degree-uniform (all-polynomial-degree) and
smooth-class versions of the P_\*-uniqueness analogue (Claim 8, conditional); the Problem B Missing
step (δS_D=0 from microscopic dynamics, area term, relation to the emergent metric); second order,
Dirac fields, edge modes, matrix measure. Problem B remains **OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL**.

## Target and status

- **Problem:** B (replica Ward identity / fixed-volume tensor-block stationarity), ledger label
  `sec:status-B`. **Status OPEN, Priority CRITICAL PATH, Completion PROGRAMME CONDITIONAL** —
  unchanged by this package, re-read against the live PRE this round.
- **Original target:** derive δS_D=0 from microscopic dynamics and establish the area contribution and
  its relation to the emergent metric. This package does **not** address that target; it computes the
  P_\*-invariant δρ=0 directions on a polynomial class, filling the item-220 limitation clause.
- **Classification:** PROGRAMME-CONDITIONAL. The result lives in the Poisson-limit chart, which uses
  `ass:dictionary`, so it stays PROGRAMME-CONDITIONAL until Problem A.
- **DERIVED or PROGRAMME-CONDITIONAL:** PROGRAMME-CONDITIONAL (scoped derivation).

## Source reading

**digest + targeted reads.** The tree is author-dirty (item-219/220 integrations + reports awaiting
commit), so `make_digest --check` is not relied on for freshness; the PRE pin was re-verified by hash
instead and matches (`3f7c099ffbae130675450651a73239d2b54e95ff`, 1,337,535 B). Read in full this
round: `review-r1.md` (all 114 lines), `JOURNAL.md`, `proposal-r1.md` (all 388 lines),
`payload_src_r1.tex` and `payload_src_r1-original.tex`, `splice221_r1.py` (and its diff against
`splice221_r1-original.py`), `cert221_r1.py`, `metric_pde_tie.py` (all 131 lines), and the N2/Teeth/
Ghost-rider ranges of `pstar_nullspace.py` (L1-130, L378-486). Targeted reads bearing on the
licensing check: `chapters/appH-microscopic-proofs.tex` L2689-2712 (the rotation-covariant
directions paragraph, the recorded dϖ at L2697, δρ=0 at L2699, the two metric PDEs at L2702-2705 and
the recorded **P**-uniqueness consequence at L2706) and the status-sentence lines 2403-2965;
`scripts/payload_kit.py` (`read`, `to_crlf_payload`, `escape_survival`, `check_payload`,
`splice_before`, `splice_report`, `compile_cert`). No file was unreadable. **No full scan:**
protocol 3(c) does not fire (the round-2 edits change no definition, assumption, scope statement or
status passage; they tighten wording inside an already-conditional inserted paragraph and touch test
scripts), and the periodic 3(a) scan is due at ordinal 148.

## Research and reasoning: review findings and actions taken

### Finding 1 — MAJOR (payload wording / scope). REQUIRED. **ADDRESSED.**

*Finding (review-r1):* payload sentences 4–5 state the uniqueness conclusion ("holds in this class")
and the structural mechanism unconditionally, without the degree/class scope the evidence carries; the
computation is per-degree-bound (d=2,3 at five θ; d=4 at one θ) and the smooth-class reach is the
proposal's own conditional Claim 8. Claim-table rows 3–4 carry the same looseness.

*Action taken:* payload sentences 4–5 of `payload_src_r1.tex` replaced by the review's corrected
snippet. The replacement was made by a previous pass before this round resumed; **this round verified
it rather than trusting it** — both snippet sentences were extracted from the `## Corrected snippet`
blockquote of `review-r1.md` and compared **byte-for-byte** against payload lines 4 and 5
(`verify_r2.py` checks C3.1/C3.2: 463 B vs 463 B and 476 B vs 476 B, exact match). The r1 unscopec
phrasings `holds in this class:` and `The same conclusion is structural:` are gone (count 0); the
three scoped phrasings each occur exactly once. The splice script carries matching guards with a
positive control that the r1 payload must fail (`splice221_r1.py` SCOPED/UNSCOPEC block; verified
firing).

*The review's snippet was NOT altered.* Every character of both sentences is as written in
`review-r1.md`.

*Claim-table rows 3–4 (`proposal-r1.md`, byte surgery, LF preserved):*

- Row 3 now reads "Every solution has dϖ constant and A constant **at the computed degrees**
  (polynomials of total degree ≤ d: d=2,3 at the five sampled θ pairs, d=4 at (1,3)) | established
  (N1, **N3**)".
- Row 4 now reads "The P_\*-uniqueness analogue of appH L2706 holds **within the polynomial class at
  the computed degrees** (not for all polynomial degrees and not for smooth profiles; that extension
  is row 8) | established (follows from 2,3)".

*Also touched (beyond the review's minimum, recorded here for transparency):* row 7's evidence cell
now cites `licensing_r2.py` L3 for the δρ-differentiation step (see the licensing section — no r1
check covered it), and row 9's citation is re-anchored per Finding 2. The review scoped the required
change to payload sentences 4–5 plus rows 3–4; the proposal's **Result** section already carries its
own bound parenthetically ("the smooth-class version ... is the natural reading of the generator
extraction verified at five pairs, not a separate theorem") and was left untouched.

### Finding 2 — MINOR (vacuous ghost-rider control). OPTIONAL. **ADDRESSED.**

*Finding (review-r1):* the "Ghost rider control" block computes `met_P` and `met_S` as the *same*
expression (both `dG[a,b] − P4[a]P4[b]·dG[a,b](x2↦−x2)`, with `dG` built without `Lvec`), so
`met_P == met_S` compares a list to itself and tests nothing about L-independence; the row-9 citation
to it is misleading. Required action: delete it, or replace it with the TIE-3 comparison, and
re-anchor the row-9 evidence citation to TIE-3.

*Action taken:* replaced (not deleted) by byte surgery, via a script that asserted the old block
occurred exactly once and printed pre/post sha1 and size. The new block:

- sources the metric components from `residualsA(1, 3, prof, L4)` — the **real code path** the null
  space is computed from — and asserts the residual count is 81;
- **`tie_chart`**: the computed metric residual equals the chart-reflection condition
  dG − P̄G(σx) with the chart Jacobian P̄ (no fluctuation index map), for all 16 components, by exact
  polynomial identity;
- **`teeth_mixed`**: the chart image P̄_aP̄_b differs from the L_\* image on **all eight mixed slots**
  and agrees on **all eight block slots** — so a metric condition wrongly L_\*-conjugated would be a
  genuinely different condition, and the distinction is localized rather than trivial;
- **`ctrl_false`** (positive control, must FIRE): the L_\*-conjugated condition does **not** reproduce
  the computed metric residual, so `tie_chart` has teeth.

The mixed/block slot split was probed before writing the check: P4 = diag(1,−1,1,1), L_\* =
diag(−1,1,1,1), so P̄_aP̄_b = −L_\*_aL_\*_b exactly on the eight mixed slots and +1 on the eight block
slots, and dG(σx) is nonzero at every mixed slot for the sampled profile (so the inequality is real,
not a zero-identity). All three checks PASS.

*Re-run:* `pstar_nullspace.py` → **38 PASS / 0 FAIL / ALL PASS**, exit 0, saved to
`pstar_nullspace_output_r2.txt` (the r1 output is preserved untouched). Diffed line-by-line against
`pstar_nullspace_output.txt`: exactly one r1 line removed (the vacuous control) and exactly three r2
lines added; the other **35 check lines are unchanged**. `metric_pde_tie.py` re-run →
`metric_pde_tie_output_r2.txt` is **byte-identical** to the r1 output (sha1 `2c5a59ac2614cdd5...`,
653 B), TIE-1/2/3 PASS.

### Page-count note (review-r1 "Mechanics", flagged for the integrator, not a finding)

The r1 certificate read 573 pages; the r2 certificate also reads **573 pages** (4,082,599 bytes) for
a +2,939 B insert (r1: +2,772 B). The pass/fail criteria are 0 undefined refs and 0 Overfull \hbox
>2pt, both satisfied; the page count is reported, not gated (`cert221_r2.py` docstring says so
explicitly).
## Structural-chain licensing (new this round)

The payload's uniqueness conclusion rests on a chain of clauses. Each was checked against the
recorded derivations; the result is that **all four are licensed and none is unlicensed**, but one was
licensed only by mathematical validity rather than by any r1 machine check, and that gap is now closed.

| clause | payload wording | r1 licensing | r2 status |
|---|---|---|---|
| (1) | "the \(P_\ast\) coupling forces \(\partial_\beta A=0\) and \(2\partial_sB_\beta=\partial_\beta C\)" | N2(c) of `pstar_nullspace.py`: at all five θ pairs the (x1,x2)-monomial coefficients of the 64 P_\*-coupling residuals contain the reduced conditions \(\partial_3A\), \(\partial_4A\), \(2\partial_SB_3-\partial_3C\), \(2\partial_SB_4-\partial_4C\) as θ-multiples; r1 gatekeeper re-verified (claim row 7, IN4) | **LICENSED.** Recorded independently at appH L2706 for \(P\): "The coupling \(\{\Theta^{\nu\mu},\cdot\,\}\) of the connection operator is \(P\)-invariant only if, in addition, \(\partial_\beta A=0\) and \(\partial_s(\partial_3B_4-\partial_4B_3)=0\)." `licensing_r2.py` L1 confirms the solution set used below is exactly those two C-conditions. |
| (2) | "the cross-derivative symmetry of \(C\) then gives \(\partial_s(\delta\omega_{34})=0\)" | N2(a): the *substituted* fragment \(\partial_3(\partial_4C/2)-\partial_4(\partial_3C/2)=0\) | **LICENSED, now strengthened.** `licensing_r2.py` L2 proves the exact identity \(\partial_s(\delta\omega_{34})=\tfrac12(\partial_3\,\mathrm{Ccond4}-\partial_4\,\mathrm{Ccond3})\) for general \(C\), so clause (2) is *exactly* the content of the two C-conditions and nothing more; imposing them gives \(\partial_s(\delta\omega_{34})=0\). |
| (3) | "differentiating \(\delta\rho=0\) then forces \(\partial_s^2(r^2A)=0\)" | **NO r1 check.** N2(b) verifies only the product rule \(\partial_S(SA)=S\partial_SA+A\); the report *name* mentions the implication but the asserted condition is the identity alone | **GAP FOUND, NOW CLOSED.** `licensing_r2.py` L3 proves the exact identity \(\partial_s(\delta\rho)=2\theta_1\partial_s^2(r^2A)+\tfrac{\theta_2}{2}(\partial_3\mathrm{Ccond4}-\partial_4\mathrm{Ccond3})\), shows that on the C-condition solution set \(\partial_s(\delta\rho)=2\theta_1\partial_s^2(r^2A)\) exactly, and concludes \(\partial_s^2(r^2A)=0\) from \(\delta\rho=0\) with \(\theta_1\neq0\). Teeth control: violating Ccond3 by \(2x_4\) leaves the residual exactly \(-\theta_2\neq0\), so clause (3) genuinely depends on clause (1). |
| (4) | "so \(r^2A\) is affine and \(A\) is constant by regularity at \(r=0\)" | N2(b): the product rule, with \(A=A(S)\); the "affine \(\Rightarrow\) constant" step is elementary and gatekeeper-verified (claim row 7) | **LICENSED.** `licensing_r2.py` L4 checks the general solution \(A=\alpha/S+\beta\), that the \(\alpha/S\) branch is singular at \(S=0\) from both sides (so *regularity*, not the ODE, forces \(\alpha=0\)), and the recorded separation-of-variables form of the same step at appH L2706. |

Two supporting points recorded rather than assumed:

- **\(\theta_1\neq0\) is a real requirement of clause (3)** (it divides by \(\theta_1\)). It is
  licensed by the invertibility of the constant block: appH L2691 writes \(\omega=\Theta^{-1}\), so
  \(\bar\Theta\) (with \(\bar\Theta^{12}=\theta_1\), \(\bar\Theta^{34}=\theta_2\)) must be invertible.
  The package scripts mirror this (`metric_pde_tie.py` declares `t1, t2` nonzero;
  `pstar_nullspace.py` samples five pairs, all with \(\theta_1\neq0\)).
- **Clause (1) is a generator-extraction statement, not a per-degree one.** N2(c) runs on *formal*
  profiles \(A(S,x^3,x^4)\), \(B_\beta\), \(C\) — not degree-truncated polynomials — so it is more
  general in the \((S,x^3,x^4)\) dependence than the per-degree null-space computation. The
  per-degree conclusion ("every solution at these degrees has dϖ and A constant") is carried
  independently by N1/N3, so the chain and the computation do not depend on each other. The
  Method-B (S-symbolic) extraction the chain uses is the recorded convention of items 144/220, and N4
  shows Method B implies Method A; this is the "formal-S subtlety" the r1 gatekeeper bounded, and the
  revised payload's closing clause ("the extension of the coupling step beyond these polynomial
  profiles is not established here") matches that bound exactly.

**A control that did NOT work, recorded because it is a trap for the next pass:** the first version of
the clause-(3) teeth control violated the C-conditions by a *constant* offset
(\(\partial_SB_3\mapsto\partial_3C/2+1\)). That control returned residual 0 — a constant offset is
annihilated by the subsequent \(\partial_3,\partial_4\) — so it was vacuous. It was replaced by a
non-constant violation (\(+x_4\)), which leaves exactly \(-\theta_2\). The control now fires.

## Pin table

All paths relative to `proposals/221-b-pstar-linear-solution-space/` unless stated. Nothing outside
this folder was created or modified; `chapters/` was not touched (the integrator applies ACCEPTed text).

| object | r1 / pre-edit | r2 / current | note |
|---|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | `3f7c099ffbae130675450651a73239d2b54e95ff`, 1,337,535 B | **UNCHANGED**, same sha1 and size | 6,728 CRLF content lines, 0 bare LF, no BOM; anchor once at L2732; status count 17. Re-verified at the start of this round (grounding check). |
| `payload_src_r1.tex` | `217743e4366474e17628c1233453edebc670b556`, 2,760 B (preserved as `payload_src_r1-original.tex`) | `243d4ec56e7feaa4b351aa6868b3555efdb9b0fe`, 2,927 B | LF-only (0 CR bytes); 133 backslashes; 9 lines; 41 inline-math bodies, max body 55 B, no display math |
| spliced INS (after `to_crlf_payload`) | `64159d9fb9c97544a2d176a67d969abbddb46cc7`, 2,772 B, CRLF=10 | `e3fa5bfdf7ca7dcae524f4804dd2d8290d436bf5`, 2,939 B, CRLF=10 | delta +12 over the source: 10 CR normalizations + the 2-byte blank-line join |
| POST | `appH-spliced-r1.tex` `87f99f94a9e999e3207dff3d25b769873598bcf2`, 1,340,307 B (superseded, kept for reference) | `appH-spliced-r2.tex` `db1ba18b8031ce8622c251a033d3270af173cd8c`, 1,340,474 B | 1,337,535 + 2,939 = 1,340,474 ✓; anchor PRE L2732 → POST L2742; payload POST L2732-2741; status 17→18; CRLF lines 6,728+10 = 6,738; 0 bare LF; no BOM |
| `pstar_nullspace.py` | `7cd39f2fcd7cb119f22e8d7de56f3809e2ec2039`, 21,875 B (preserved as `pstar_nullspace_r1-original.py`) | `740ce986ccb123866c4113a06fc2f624b4dd1110`, 23,696 B | Finding-2 replacement; 38 checks |
| `proposal-r1.md` | `2d09af425f63a3f0e0153f64fc2b58fb16611959`, 30,934 B (preserved as `proposal-r1-original.md`) | `8ce8e4c8e91b3417140311a8771d1b1081898836`, 31,409 B | rows 3, 4, 7, 9; LF preserved (0 CRLF) |
| `splice221_r1.py` | `1f5896201a3da0aac3db5bec83382bc588a17d70`, 5,682 B (preserved as `splice221_r1-original.py`) | `fc609962d3f6e618761cfd9bf1d8f7e7c5b8f35e`, 7,866 B | edited by a prior pass before this round; **read and diffed in full this round**, then re-run. Adds the r2 SCOPED/UNSCOPEC guards with a positive control on the r1 payload, the source→payload escape-survival guard with an escape-eaten control, the mirror count-2 assertion, and the r2 output filenames |
| `metric_pde_tie.py` | `9de15be358dc7e9c14c2593bf127a6f53d0cd8e2`, 5,797 B | **UNCHANGED** | |
| `cert221_r1.py` | `b660f75c36ef68554a74bf7cc9195b1b9c80282c`, 2,603 B | **UNCHANGED** (== `cert221_r1-original.py`) | `cert221_r2.py` is a NEW file |
| `review-r1.md` | `d6127558a9b166aa53008ee5b6425940a71cf7a6`, 24,789 B | **UNCHANGED** (read-only, as required) | |

New files this round: `verify_r2.py` (`7ebe1c8ceb727790b3aa7c7c973318b195d7cdb4`, 10,160 B),
`licensing_r2.py` (`86c05096886775b02826a0ec7646ff9150ab59e8`, 7,962 B),
`cert221_r2.py` (`bd6505511d7e7d154cac485145885abecece9ce4`, 4,232 B), and the four r2 outputs
(`pstar_nullspace_output_r2.txt` `ce37e7b5f420245c3b2a981e1a16ab7e637dcd7f` 6,822 B;
`metric_pde_tie_output_r2.txt` `2c5a59ac2614cdd564ab4db6a224d4be96a7f2f0` 653 B;
`licensing_r2_output.txt` `2d280cf5c09c7e645c616ae3002bba9d8d8e0842` 1,943 B;
`cert221_r2-output.txt` `400e3e2381af3bb65551873af5dd6bef08681b4b` 1,710 B) plus `splice-r2.txt`
(`418129c58104ac36c7c791b21ae0d854aa326399`, 260 B). The r1 outputs
(`pstar_nullspace_output.txt`, `metric_pde_tie_output.txt`, `cert221_output.txt`, `splice-r1.txt`) are
preserved untouched.

## Claim classification (round-2 deltas only)

The r1 claim table is unchanged except as recorded above. Classifications after the revision:

| # | Claim (r2 wording) | Class |
|---|-------|-------|
| 3 | Every solution has dϖ and A constant **at the computed degrees** (d=2,3 at the five sampled θ pairs; d=4 at (1,3)) | established (N1, N3) — **unchanged class, scope now stated** |
| 4 | The P_\*-uniqueness analogue of appH L2706 holds **within the polynomial class at the computed degrees** | established (follows from 2,3) — **unchanged class, scope now stated** |
| 7 | Structural mechanism (a),(b),(c) **plus the δρ-differentiation step** | established (N2 at five θ pairs; the differentiation step by `licensing_r2.py` L3, new this round) |
| 9 | Ghost conditions add no independent condition | established (record argument + TIE-3 + the r2 `tie_chart`/`teeth_mixed`/`ctrl_false` controls) |
| 8 | Structural mechanism extended to the full smooth class | **conditional** (unchanged; the payload now says so explicitly) |
| 11 | The RDM reading | **conditional** on input (I), the OS reconstruction selecting P_\* (unchanged) |
| 12 | Problem B closed / Missing step addressed | **not established** (out of scope; unchanged) |

New claim introduced this round, classified:

| # | Claim | Class |
|---|-------|-------|
| 13 | The four clauses of the payload's structural chain are licensed: (1) by N2(c) + appH L2706, (2) by the exact identity L2, (3) by the exact identity L3 imposed on the C-condition solution set, (4) by L4; with θ₁≠0 licensed by invertibility of \(\bar\Theta\) | established (`licensing_r2.py`, 10/10 PASS, exact sympy arithmetic) |

No claim was weakened, removed or strengthened by the revision other than by stating the degree bound
that the evidence already carried. No invented citations or numbers: the 24-generator count, the
invariance law and the metric pairing-independence remain item-220 record; the appH L2697/L2699/
L2702-2705/L2706 forms are quoted from the live PRE and re-read this round.

## Proposed changes

One insert-only conditional paragraph in `chapters/appH-microscopic-proofs.tex` — the same operation,
anchor and placement as round 1, with the revised payload. No existing passage is removed or
replaced; the item-220 paragraph (PRE L2725-2730) and its limitation clause are kept verbatim
(verified: `do not determine the full solution space` occurs once in POST).

| field | value |
|-------|-------|
| file | `chapters/appH-microscopic-proofs.tex` |
| operation | `splice_before` (insert-only), `require_blank_before=True` |
| anchor (quoted boundary) | `\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge sector of the connection sector (conditional; not closure).}` — occurs once in PRE (L2732) and once in POST (L2742) |
| placement | immediately before the anchor, i.e. immediately after the item-220 paragraph (asserted by offset ordering in `splice221_r1.py`) |
| payload source | `payload_src_r1.tex`, 2,927 B LF, sha1 `243d4ec56e7feaa4b351aa6868b3555efdb9b0fe`; `payload_kit.to_crlf_payload` yields INS 2,939 B, sha1 `e3fa5bfdf7ca7dcae524f4804dd2d8290d436bf5`, CRLF=10 |
| PRE | sha1 `3f7c099ffbae130675450651a73239d2b54e95ff`, 1,337,535 B |
| POST | sha1 `db1ba18b8031ce8622c251a033d3270af173cd8c`, 1,340,474 B (delta +2,939) |
| scoped status sentence | `Problem~B remains open and PROGRAMME CONDITIONAL.` — exactly one, in the repo's canonical form (byte-identical to the item-220 paragraph closer at PRE L2730); count 17 → 18 |
| kept | item-220 paragraph L2725-2730, the Order-\(\LUV^2\) paragraph and everything after, unchanged |

The revised payload (fenced; the file on disk is LF, the spliced INS is CRLF; sentences 4–5 are the
review-r1 corrected snippet, unaltered):

```latex
\paragraph{The solution space of the linear \(P_\ast\) system on the rotation-invariant class (conditional; not closure).}
Keep the setting of the preceding paragraph: the Poisson limit, the Gaussian order, \(n_D=0\), \(\alpha=1\), first order in \(\varepsilon\) about the constant block \(\bar\Theta\), and the rotation-invariant \(\varpi\). The \(P_\ast\) system is the conjunction of \(\delta\rho=0\), the two metric conditions and the \(P_\ast\) coupling conditions, and it is linear in the jets of \(A\), \(C\), \(B_\beta\), because \(\delta\Theta=-\bar\Theta\,(\mathrm d\varpi)\,\bar\Theta\) is linear in the second jets of \(\varpi\).
A null-space analysis of this residual system on profiles \(A\), \(C\), \(B_3\), \(B_4\) that are polynomials in \((r^2,x^3,x^4)\) of total degree at most \(d\), at five rational pairs \((\theta_1,\theta_2)\) and \(d=2,3\), gives by exact rational arithmetic that the null space is the direct sum of the one-dimensional space of constant relative rescalings of the two blocks and the space of closed-gauge modes with \(\mathrm d\varpi=0\); the rescaling part is degree-independent and the closed-gauge part grows with \(d\).
In particular every solution at these degrees has \(\mathrm d\varpi\) constant and \(A\) constant, so the \(P_\ast\)-uniqueness analogue of the rotation-covariant-directions paragraph holds within this polynomial class at the computed degrees: modulo the closed-gauge modes, the only first-order direction with \(\delta\rho=0\) for which the scalar, connection and ghost operators are all \(P_\ast\)-invariant is the constant relative rescaling of the two blocks.
The same conclusion is structural within this class: the \(P_\ast\) coupling forces \(\partial_\beta A=0\) and \(2\partial_sB_\beta=\partial_\beta C\), the cross-derivative symmetry of \(C\) then gives \(\partial_s(\delta\omega_{34})=0\), and differentiating \(\delta\rho=0\) then forces \(\partial_s^2(r^2A)=0\), so \(r^2A\) is affine and \(A\) is constant by regularity at \(r=0\); the extension of the coupling step beyond these polynomial profiles is not established here.
The ghost conditions add no independent condition: the ghost operator is \(D_\mu D^\mu=-\mathcal O_s\), the scalar and ghost fields carry no index of the block and the three pairings agree on them, and the metric conditions are pairing-independent, so the ghost conditions coincide with the two metric conditions already in the system.
These computations are input-free mathematics; their reading as a statement about the reduced density matrix takes as hypothesis the selection of \(P_\ast\) by the Osterwalder-Schrader reconstruction, as in the preceding paragraph.
They do not treat second order, Dirac fields, edge modes or the measure of the matrix integral, do not establish fixed-volume stationarity of the tensor block and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

Labels: only `\ref{ass:EE}` (defined once in `chapters/ch06`, no new `\label`, no duplicate
introduced — the certificate reports 0 undefined and 0 multiply-defined references). No new definition,
assumption environment or citation, so the package stays protocol-3(c)-exempt.

**Right-margin discipline:** the revised payload has 41 inline-math bodies, maximum 55 B (the same
maximum as r1, well under the 90 B guard), and no display math; the certificate reports **Overfull
\hbox total 0, > 2.0pt 0, max 0.000pt**.

**Stale passages elsewhere:** none requiring replacement. The item-220 limitation clause (PRE L2730)
is scoped to item-220 and remains true; the new paragraph immediately supplies what it deferred to.

## Verification scripts

All under `proposals/221-b-pstar-linear-solution-space/`. Exact sympy arithmetic; no CLI arguments
except the certificate (which takes an out-of-repo scratch directory).

| script | what it checks | r2 status |
|--------|----------------|-----------|
| `verify_r2.py` (**NEW**, `7ebe1c8c...`) | 49 mechanical checks: (A) PRE pin; (B) payload pins, LF-only source, 133 backslashes, macro survival, escape survival source→payload with an escape-eaten control; (C) the review-r1 corrected snippet applied **verbatim** (both sentences byte-for-byte) plus the scoped/unscopec phrase guards with a positive control that the r1 payload must fail; (D) exactly one scoped status sentence in the payload, byte-identical to the canonical item-220 closer, PRE count 17; (E) splice accounting — anchor once, payload once, **insert-only reproduces PRE byte-for-byte**, byte accounting, status 17→18, CRLF discipline, no BOM, ASCII payload, balanced inline math, mirror count 2, limitation clause preserved | **49/49 PASS**, `VERIFY221 OK`, exit 0 |
| `licensing_r2.py` (**NEW**, `86c05096...`) | the four structural-chain clauses as full implications with general profiles: L1 solution-set identification, L2 exact identity for \(\partial_s(\delta\omega_{34})\), L3 exact identity for \(\partial_s(\delta\rho)\) plus the teeth control, L4 regularity/affine step and the recorded separation form | **10/10 PASS**, `ALL PASS`, exit 0 → `licensing_r2_output.txt` |
| `pstar_nullspace.py` (`740ce986...`) | the null-space computation; the r1 vacuous ghost-rider control replaced by `tie_chart` / `teeth_mixed` / `ctrl_false` | **38 PASS / 0 FAIL / `ALL PASS`**, exit 0 → `pstar_nullspace_output_r2.txt` |
| `metric_pde_tie.py` (`9de15be3...`, unchanged) | TIE-1/2/3: the computed residual system is the target system | **3 PASS / `ALL PASS`**, exit 0 → `metric_pde_tie_output_r2.txt` (**byte-identical** to r1) |
| `splice221_r1.py` (`fc609962...`) | the insert-only splice with payload_kit hygiene guards, 22 positive controls (all CTRL-FIRED, 0 CTRL-DEAD), the r2 SCOPED/UNSCOPEC guards, escape-survival guard, mirror count-2 assertion and POST accounting | `SPLICE221 OK`, exit 0; POST byte-identical on re-run (**deterministic**) |
| `cert221_r2.py` (**NEW**, `bd650551...`) | out-of-repo pdflatex compile certificate of the revised spliced book + PDF probes (10 NEW, 2 present-controls, 4 absent-probes incl. the two r1 unscopec wordings, mirror count 2) | `CERT221R2 PASS`, exit 0 → `cert221_r2-output.txt` |

### Reproduction pack

Run from the repository root (`C:\Users\redgi\Projects\namcg-lab@gpu`). Each command is deterministic
(exact sympy / pdflatex); expected invariant outputs are given so the result can be reproduced
mechanically before re-deriving.

1. `python proposals/221-b-pstar-linear-solution-space/verify_r2.py`
   → expect `checks: 49/49 PASS` and `VERIFY221 OK`, exit 0.
   Invariants to read off: `A1 PRE sha1` = `3f7c099f...`; `B2` = 2927 B; `B3` = 0 CR bytes;
   `B5` = 133 backslashes; `C3.1`/`C3.2` = MATCH (463 B / 476 B); `D1` = 1; `E5` recovered sha1
   `3f7c099f...` 1,337,535 B; `E6` = `1337535 + 2939 = 1340474`; `E7` = `17 -> 18`;
   `E8` = `6738 = 6728 + 10`; `E13` = 2.
2. `python proposals/221-b-pstar-linear-solution-space/licensing_r2.py`
   → expect 10 `PASS`, 0 `FAIL`, last line `ALL PASS`, exit 0.
   Invariants: the L2 and L3 identities simplify to 0; the CTRL line reports the residual exactly
   \(-\theta_2\) (nonzero).
3. `python proposals/221-b-pstar-linear-solution-space/pstar_nullspace.py`
   → expect **38** `PASS`, 0 `FAIL`, last line `ALL PASS`, exit 0.
   Invariants: `N1 ... nullity=20 = 1 + gauge-dim(19)`, `nullity=35 = 1 + gauge-dim(34)`;
   `deg=2: nullity=20, gauge-dim=19`, `deg=3: 35/34`, `deg=4: 56/55`, each
   `nullity-1-gauge-dim=0`; `N2(a)/(b)/(c) PASS`; every Teeth `PASS`; and the three r2 ghost-rider
   lines `tie_chart`, `teeth_mixed`, `ctrl_false` all `PASS`.
   Runtime ≈ 4 min.
4. `python proposals/221-b-pstar-linear-solution-space/metric_pde_tie.py`
   → expect `TIE-1`, `TIE-2`, `TIE-3` `PASS`, `ALL PASS`, exit 0; output byte-identical to
   `metric_pde_tie_output.txt` (sha1 `2c5a59ac2614cdd5...`, 653 B).
5. `python proposals/221-b-pstar-linear-solution-space/splice221_r1.py`
   → expect `SPLICE221 OK`, exit 0, all 22 `CTRL-FIRED` (0 `CTRL-DEAD`), `payload guards: CLEAN`, and
   `PRE sha1 3f7c099f... 1337535 B`, `INS sha1 e3fa5bfd... 2939 B CRLF=10`,
   `POST sha1 db1ba18b8031ce8622c251a033d3270af173cd8c 1340474 B (delta +2939)`,
   `anchor PRE line 2732, POST line 2742`, `payload POST lines 2732-2741`, `status count 17->18`.
   Re-running must reproduce `appH-spliced-r2.tex` byte-identically.
6. `python scripts/payload_kit.py selftest`
   → expect `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0.
7. `python proposals/221-b-pstar-linear-solution-space/cert221_r2.py C:/Users/redgi/cert221r2-scratch`
   (scratch dir **outside** the repository; runtime ≈ 8 min, 4 pdflatex passes on a 573-page book)
   → expect `CERT221R2 PASS`, exit 0.
   Invariants: `rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined references: 0, multiply defined: 0`;
   `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; `Output written: 573 pages`; all 10 `probe`
   lines ≥ 1 with the mirror probe exactly 2; both present-controls 1; all 4 absent-probes 0;
   `git diff --check rc=0` with `control (trailing space injected): ... -> FIRED`;
   `scratch trees removed: True`.

Pinned inputs reused, not edited: item-220 `pstar_conditions.py` (sha1 `cf243072...`, C4 = the
24-generator P_\*-set), item-144 `sym_nonblock_r2.py` (`dd14b450...`), item-146 `dtn_r1.py`
(`0dfd521d...`).

### Observed this round

`pstar_nullspace.py` 38 PASS / 0 FAIL / `ALL PASS` (exit 0); `metric_pde_tie.py` 3 PASS / `ALL PASS`
(exit 0, byte-identical to r1); `splice221_r1.py` `SPLICE221 OK` with all 22 controls fired (0 dead) and POST
reproduced byte-identically; `payload_kit.py selftest` `SELFTEST PASS` (23 controls); `verify_r2.py`
49/49 `VERIFY221 OK`; `licensing_r2.py` 10/10 `ALL PASS`; `cert221_r2.py` `CERT221R2 PASS` with
rc=[0,0,0,0], 0 undefined refs, 0 overfull >2pt, 573 pages, and the r1 unscopec wordings confirmed
absent from the compiled PDF.

## Decisions Taken

1. **Finding 1 corrected by replacement, not deletion.** The review offered two options: apply the
   corrected snippet, or delete sentence 5 (the structural chain). I applied the snippet verbatim.
   Reason: the chain is the part of the package that connects the computation to the recorded
   appH L2706 consequence, and the review's own snippet keeps it *bounded* rather than removing it;
   deleting it would discard verified content (N2) that the claim table still cites at row 7.
   Rejected: deletion (loses a licensed sub-result for no gain in defensibility).
2. **The review's snippet was treated as immutable.** Every byte of both sentences is as written in
   `review-r1.md`; the licensing check (step 4 of the dispatch) was run *against* the snippet rather
   than editing it. Had a clause been unlicensed the instruction was to flag it prominently — none was,
   so no flag is raised and the snippet stands as reviewed.
3. **Finding 2 fixed by replacement with a real TIE-3 comparison, not deletion.** The review allowed
   either. Replacement keeps a machine check on the ghost-rider claim and gives the row-9 citation
   something real to point at. The three checks were designed so each has teeth: `teeth_mixed` asserts
   the chart/L_\* distinction is localized (8 mixed slots differ, 8 block slots agree) rather than
   trivially different everywhere, and `ctrl_false` asserts the wrong conjugation is *rejected*.
   Rejected: deletion (would leave the ghost-rider claim carried only by prose and by TIE-3 in a
   separate script).
4. **The metric residual is sourced from `residualsA`, the real code path.** The r1 control failed
   partly because it rebuilt the expression by hand. The r2 checks pull the 16 metric components out
   of `residualsA(1, 3, prof, L4)` — the function the null space is actually computed from — and
   assert the residual count is 81, so the check would fire if the metric part of the builder were
   changed. Rejected: rebuilding from `buildA` directly (that is what made the r1 control vacuous).
5. **A new licensing script rather than edits to the passing r1 scripts.** `licensing_r2.py` is a new
   file; `metric_pde_tie.py` and `cert221_r1.py` are byte-stable, and `pstar_nullspace.py` changed
   only in the block the review flagged. Reason: the r1 verification pack is the gatekeeper's
   re-review baseline; keeping it stable makes the r2 diff readable.
6. **The clause-(3) teeth control uses a non-constant violation.** A constant offset is annihilated by
   the subsequent \(\partial_3,\partial_4\) and gave residual 0 (vacuous); \(+x_4\) gives exactly
   \(-\theta_2\). Chosen because it isolates the dependence of clause (3) on clause (1) with an
   exactly-computable residual.
7. **Row 7's evidence cell extended, and rows 3/4 re-scoped, in `proposal-r1.md` in place.** The
   dispatch directed in-place byte surgery with the original preserved; LF line endings preserved
   (the file has 0 CRLF). The review scoped the required change to rows 3–4; rows 7 and 9 were
   touched only to keep the evidence citations honest (row 9 because the review's Finding 2 required
   re-anchoring it; row 7 because a coverage gap was found). The proposal's **Result** section was
   left untouched — the review did not flag it and it already carries its bound parenthetically.
   Rejected: a separate `proposal-r2` claim table replacing the r1 one (would obscure the diff).
8. **`cert221_r2.py` written as a new file** with the r1 probes retained (all six survive the
   revision) plus four probes pinning the revised sentences and two absent-probes pinning that the
   r1 unscopec wordings are gone from the compiled PDF. The page count is reported, not gated.
   Rejected: editing `cert221_r1.py` in place (it is the r1 evidence and is pin-matched to
   `appH-spliced-r1.tex`).
9. **No status, priority or completion label touched anywhere.** Problem B stays OPEN / CRITICAL
   PATH / PROGRAMME CONDITIONAL. The revision changes wording inside an already-conditional inserted
   paragraph and test scripts only.

## Milestone assessment

**Routine.** No MILESTONE.md trigger applies. Round 2 changes no mathematical result, closes nothing,
changes no status/priority/completion label, and records a named open step of Problem B without
establishing the Problem B Missing step. It discharges a MAJOR wording finding and an optional test-
hygiene finding, and closes one verification-coverage gap in a licensed argument. That is progress
under the mission rules but not a milestone; the r1 assessment ("routine") stands.

## Status-label recommendation

**None.** Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (appH L2203-2205, untouched);
this package changes no label and no `LABEL-CHANGE-PROPOSED` arises.

Critical-path list re-derived from ch17 L660-676 and the problem-ledger appendix at the current
full-GR / matrix-derived scope: **A, B, C, D1, E, F, G-derived, N** (H, I, J optional within their
stated scopes). Unaffected by this package. Problem B stays PROGRAMME-CONDITIONAL on
`ass:dictionary` until Problem A (ch17 L671-676), whose Missing step (appH L2190) is unroutable in
the current edges. The affected label, reported for completeness and **not** changed: Problem B
(`sec:status-B`).

## Author decision needed

**None.** No RESEARCHER-DECISION or AUTHOR-DECISION flag arises in this round. The two review findings
were resolved by the actions recorded above; the licensing check raised no clause requiring an
author-level choice; no core definition, assumption, scope statement or label is touched; and no
option was considered that would make spacetime non-emergent.

## Remaining open step

To close the **original** Problem B target, the following remain (this package closes none of them;
the list is unchanged from r1 except that item 3 now names the exact missing piece):

1. The Problem B Missing step: derive \(\delta S_D=0\) from the microscopic dynamics for the allowed
   fixed-volume variations, and establish the area contribution and its relation to the **emergent**
   metric without presupposing that metric or the Chapter 5 fluctuation split (appH L2225-2234).
2. Lift the PROGRAMME-CONDITIONAL status by discharging the `ass:dictionary` premise via Problem A.
3. **Degree-uniform gap on the polynomial class** (the closest open step to this package's result):
   a PDE-level or inductive argument that the P_\*-coupling forces \(\partial_\beta A=0\) and
   \(2\partial_sB_\beta=\partial_\beta C\) for *all* polynomial degrees, not only the computed d ≤ 4.
   The r2 licensing check localises the missing piece precisely: clauses (2), (3), (4) of the chain
   are now proved as exact identities, so the **only** unproved link is the full-residual-to-
   generators implication of clause (1) at general degree — i.e. that every (x1,x2)-monomial
   coefficient of the coupling residuals vanishing forces the four reduced conditions, beyond the
   five sampled θ pairs.
4. Extend to the smooth class (Claim 8): prove the coupling step for general smooth profiles, which
   would give the full P_\*-uniqueness analogue of appH L2706. Harder (the formal-S extraction
   subtlety), and it is the exact P_\*-analogue of a recorded general-class result.
5. The second-order, Dirac, edge-mode and matrix-measure scopes remain untreated (as the payload
   states).

Ranked derivation-first per the 2026-11-20 directive: item 3 first (it is a sub-lemma of item 4 and
its success criterion is positive derivation-grade data — a degree-uniform extraction theorem — for a
named missing step), then item 4, then item 2 (gated upstream on Problem A), then item 1 (the actual
Missing step). Items 3–5 are outside this package's scope and are recorded, not proposed here.

## Special instructions for the gatekeeper

- **The review's corrected snippet is unaltered.** Re-verify byte-for-byte if you wish: extract the
  two `> ` lines under `## Corrected snippet` in `review-r1.md` and compare to lines 4 and 5 of
  `payload_src_r1.tex` (463 B and 476 B). `verify_r2.py` checks C3.1/C3.2 do this.
- **Do not assert** that Problem B is closed, that the Missing step (\(\delta S_D=0\)) is addressed,
  that the result holds beyond the computed degrees or beyond the polynomial class, or that the RDM
  reading is unconditional. Input (I) (the OS reconstruction selecting P_\*) must be stated as a
  hypothesis wherever the result is read as RDM-relevant; the computation itself is input-free.
- **Re-check the Finding-2 replacement's teeth.** The point of `ctrl_false` is that it can fail:
  confirm that the L_\*-conjugated condition really is *not* the chart-reflection condition, and that
  `teeth_mixed`'s mixed/block split is the one implied by P4 = diag(1,−1,1,1) and
  L_\* = diag(−1,1,1,1) rather than an artifact of the sampled profile. I probed dG(σx) ≠ 0 at all
  eight mixed slots for that profile; a different profile could in principle vanish there.
- **The licensing check is new mathematics of mine, not from the review.** Re-derive the two exact
  identities (L2: \(\partial_s(\delta\omega_{34})=\tfrac12(\partial_3\mathrm{Ccond4}-\partial_4
  \mathrm{Ccond3})\); L3: \(\partial_s(\delta\rho)=2\theta_1\partial_s^2(r^2A)+\tfrac{\theta_2}{2}
  (\partial_3\mathrm{Ccond4}-\partial_4\mathrm{Ccond3})\)) before relying on them. They are the
  load-bearing content of claim 13. Note that they are stated for the recorded appH L2697/L2699 forms
  of \(\delta\omega_{12}\), \(\delta\omega_{34}\) and \(\delta\rho\), which the r1 gatekeeper verified
  against the scripts (X1, IN6); if either recorded form is wrong, the identities inherit that.
- **θ₁ ≠ 0 is used in clause (3).** I licensed it from the invertibility of \(\bar\Theta\) (appH
  L2691 writes \(\omega=\Theta^{-1}\)). If you read the setting as permitting \(\theta_1=0\), clause
  (3) needs that extra hypothesis stated; the payload does not state it, because the recorded
  appH L2706 argument for \(P\) does not either.
- **Linearity:** confirm no "quadratic/nonlinear" wording survives anywhere in the package (the
  item-220 review-r1 Finding-1 correction remains mandatory).
- **Line numbers:** the payload cites none. The script docstrings cite appH L2690-2699, L2702-2706,
  L2725-2730, L2961, L5113-5114 against the PRE (pre-221) file; after integration everything after
  L2731 shifts +10.
- **Compile certificate:** `cert221_r2-output.txt` carries the right-margin scan (0 overfull >2pt).
  The scratch tree was built and removed in `C:/Users/redgi/cert221r2-scratch`, outside the repository.
- **Scope limit:** insert-only and protocol-3(c)-exempt. If you judge the structural sentence still
  to overstate anything, the bounded alternative remains the review's own: delete that single
  sentence; the null-space headline (Claims 2-6) is independent of it.
- **Ordinal 145.** No label change. The 3(a) periodic full scan is due at ordinal 148.
