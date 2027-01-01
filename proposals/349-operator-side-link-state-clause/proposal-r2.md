# Proposal 349-operator-side-link-state-clause, round 2

Round 2 of `proposals/349-operator-side-link-state-clause/`. It answers
`review-r1.md` (verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/3`): three MAJOR findings
and MINORs 1–10. Round 1 was never integrated, so **round 2 supersedes
`payload_src_349_r1.tex` entirely**; the integrator must use
`payload_src_349_r2.tex` and nothing from round 1.

I wrote nothing outside `proposals/349-operator-side-link-state-clause/`. The
live `chapters/appH-microscopic-proofs.tex` is **untouched by me**: re-hashed at
the end of this task, 1,874,194 B, sha1
`dcab5d3544d8f5c7686ae089a3576b635382bc44`, 11,808 CRLF, no BOM — the pinned PRE.
No status, priority or completion label was touched anywhere. No git write
command was run.

---

## Result

**What round 2 establishes.** The round-2 payload is the smallest text that
records, for the declared class, four operator-side statements with every
hypothesis attached at the point of use:

1. the exact Moyal truncation `[a^l,φ]_⋆ = iθ_0^{mn}(∂_ma^l)(∂_nφ)` for
   `deg a ≤ 2`, hence `P_0` constant-coefficient second order with symbol
   `L(k) = k^TK_wk`, and `P_1`, `P_2` second order **with no higher order
   appearing over the declared class**;
2. the **concentration step derived rather than measured**:
   `P_1φ_t = (P_1φ + t D_vφ)_t` exactly, whence
   `‖P_1φ_t‖ ≥ t‖D_vφ‖ − ‖P_1φ‖` and unboundedness of `P_1` on `L^2`
   **whenever `D_vφ ≠ 0`**;
3. the **relocation of the obstruction to the composition** `T_1 = P_0^{-1}P_1`,
   with the identity holding **in `L^2`, not merely formally**, and with the
   `D_vφ ≠ 0` hypothesis carried at both places round 1 omitted it
   (MAJOR 3), plus the affine subclass recorded as the case where it fails;
4. the **affine separation**: on the affine subclass `P_1` is the unbounded
   degree-two homogeneous multiplier `k^TM_1k` while `T_1 = π_1(k)/L(k)` is
   bounded, `P_2` is constant-coefficient so `Q_vv` vanishes identically, and
   the operator-norm Neumann criterion is available.

**What round 2 additionally derives (new this round, mine, not in round 1 and
not in the review).** The vanishing of `∫P_1φ dy` and `∫D_vφ dy` holds for
**every** Schwartz `φ`, not only for `φ ∈ S_0`: the divergence bracket
`Σ_bn ∂_b∂_n q_1bn − Σ_b ∂_b r_1b + s_1` is the **zero polynomial** because
`deg q_1 = 1`, `deg r_1 = 0`, `s_1 = 0` (checks N1a, N1b, EXACT residual 0).
Review check 10 reached the same conclusion *through* `S_0`; `S_0` is
sufficient but not necessary, and the payload now states the stronger fact
without naming `S_0`. A grid witness on `[-8,8)^4` at two spacings and two
origins, including the **bare Gaussian, which is not in `S_0`**, discriminates
the zero-mode hypothesis numerically (N1c; classified NUM witness only).

**What round 2 does NOT establish, and must not be read as establishing.**
No critical-path step of Problem A is derived from the matrix theory. The
bounded negative of round 1 is not extended, not weakened and not closed: it
rules out **one route** (the relative-boundedness hypothesis on which analytic
perturbation theory about `P_0 + εP_1 + ε²P_2` would rest) for **one
decomposition** in **one norm**, on **one scalar reduction**, and it
**establishes no other route**. The resolvent series beyond the affine subclass
remains **open**. `Assumption~\ref{ass:dictionary}` is not derived. The
Presentation-A algebra, its modular Hamiltonian, the reduced state, the
identification sub-problem, the centre beyond first order and the Lorentzian
section are all untouched. Problem A remains OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL.

**One defect of my own, found and repaired inside round 2.** My round-2 *draft*
rendered the MAJOR-2 correction as "…carry **neither direction** of the
unboundedness inference…". That is ambiguous at exactly the location MAJOR 2
flagged: `review-r1.md` L110 records that unbounded ratio growth **does** entail
unboundedness, and the payload derives that direction two paragraphs earlier.
Round 2 adopts the gatekeeper's own recommended wording, keeps the one additive
clause the recommendation did not carry, and **BANs the draft phrasing with its
own injected positive control** so it cannot return (`ban:both-directions-ambiguous`,
`ECTRL-FIRED`). The repair is scripted, backed up and re-run clean from the
pinned draft: `fix_major2.py`, `FIX PASS`, 0 failures.

---

## Target and status

**Problem.** Problem A (`sec:status-A`), head edge
`A.beyond-first-order-algebra-all-orders`, route (b) sub-problem 1, state
clause: the resolvent-series convergence of the state kernel `Q_X`, and within
the class the reduced state relevant to `def:rhoD`.

**MINOR 8 discharged — the Ledger label paragraph reproduced verbatim.**
`chapters/appH-microscopic-proofs.tex` L15–24, read live this task:

```
\paragraph{Ledger label.}
Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
derived, or the chains of the other critical-path problems re-derived
without invoking it. Neither is achieved; the general
matrix-to-modular map, a sub-problem of the second for the chains
that use the algebra of Definition~\ref{def:rhoD}, remains unproved. A scope-limited Presentation-B model may retain
Assumption~\ref{ass:dictionary} and claims no derivation from the
matrix model.
```

The round-2 payload's closer restates the three components verbatim and names
the paragraph type (MINOR 7):

> `This operator-side paragraph leaves Problem~A OPEN, CRITICAL PATH for the
> matrix-derived label, and its completion PROGRAMME CONDITIONAL.`

**Sources re-read live this task, not recalled.**

- `chapters/ch17-agenda.tex` L400–409: "A derivation must specify the Hilbert
  space, Weyl map, continuum limit, and error at each order in `Θ`. The item of
  Section~\ref{sec:ch17-done} is also met if the chains of the other
  critical-path problems are re-derived without Assumption~\ref{ass:dictionary}.
  For the chains that use the Presentation-A algebra of
  Definition~\ref{def:rhoD}, this includes constructing that algebra on
  nonconstant backgrounds and identifying its modular Hamiltonian from matrix
  data (Section~\ref{sec:status-A}); neither step derives
  Assumption~\ref{ass:dictionary}."
- `chapters/ch17-agenda.tex` L713–718: the label *Completed infrared derivation
  (matrix-derived)* "applies only if all the critical-path problems below are
  DERIVED. DERIVED means no remaining assumed premise in the claimed chain".
- `chapters/ch17-agenda.tex` L688–693: "A derivation of B or F that still
  invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."
- `chapters/ch17-agenda.tex` L721–751 (the `sec:ch17-done` enumerate): the eight
  required items are Problem A, B, C, **D1**, E, F, **G-derived** ("G-model and
  G-external do not meet this item") and N. `CRITICAL PATH` also occurs at
  L123 (B), L150 (C), L340/L354 (D, with D1 the derived gauge-symmetry item),
  L388 (A), L412 (E), L421 (F), L492 (G), L515 (N). H, I and J are optional
  within their stated scopes; L757 records that "Problem~D stays OPEN and
  CRITICAL PATH" and L766 that Problem I is a prerequisite only if drag is
  claimed derived.
- Problem-ledger appendix (`chapters/appH-microscopic-proofs.tex`, label
  `app:status`, prints last): 348's integrated state-clause paragraph and its
  denials/closer; the obstruction paragraph this package attaches to is
  **L4453–4475**, the load-bearing measured-ratio sentence **L4469–4472**
  (`16.8` to `65.9` for `n=1,…,5`, against `2.83` constant for affine dressing,
  "so \(P_1\) is unbounded on \(L^2\) and the operator-norm Neumann criterion is
  unavailable"), the named relaxation **L4473–4475**; the label-indexed
  `P_1` record is **L4199–4201**; the `deg a ≤ 2` truncation record is
  **L4460–4462** and the composition-symbol record **L4466–4468**; the
  sufficient-not-necessary criterion record is **L4441–4446**; the anchor
  `\paragraph{Missing step.}` + `Either route of the Problem~A item of
  Section~\ref{sec:ch17-done}:` is at **PRE line 4492**, offset 594713, count 1.
- `reports/ledger.md` (1,805,826 B, sha1 `0728e6a3dc13b3c98d3ed57418fbfd350a57d17b`,
  11,309 LF lines, 4 legacy CR): the Counters line at **L11309** gives
  `accepted=15`, integrated ordinal 245 = package 348, **next free ledger
  ordinal 246, next proposal ID 349**, and the appH pins pre-edit 1,866,556 B /
  post-348 **1,874,194 B sha1 `dcab5d3544d8f5c7686ae089a3576b635382bc44`** —
  which is exactly the PRE this package splices into.
- `reports/graph/frontier.yaml`: re-hashed this task, **6,527,177 B, sha1
  `2f5c9b337199cc9a47467f74dc64b127190d2165`, 15,848 LF lines, 0 CR** — the
  size and sha1 round 1 recorded, so round 1's discrepancy note 1 (the dispatch
  quoted a `FRONTIER:` header that is not line 1; line 1 is a comment) still
  holds and is **not** re-reported as new. I did not rely on `frontier.yaml` for
  any claim in this proposal.

**Original target.** Derive `ass:dictionary`: specify the Hilbert space, the Weyl
map, the continuum limit and the error at each order in `Θ`, plus the
Presentation-A carrier of `Φ^I{}_A` (ch17 L400–409), **or** re-derive the other
critical-path chains without it.

**Dependencies.** Route (b) sub-problem 1 is the construction (slice, canonical
momenta, state, centre); 347 delivered slice, momenta and centre, so the state
is the remaining named ingredient and the object sub-problem 2 consumes. ch17
L688–693 gates B and F on Problem A. Nothing in this package discharges a
dependency; it removes one *route* inside the state clause.

**Classification of this package: DERIVED within a named class, PROGRAMME-
CONDITIONAL as a whole.** Rule 3 honoured: no closure by scope, no conditional
result presented as a close, no label touched, no scope change proposed.

**Discrepancies found and flagged, not silently resolved.** See "Research and
reasoning" §7 for the two internal inconsistencies inside `review-r1.md` itself
(MINOR 3's snippet vs its finding; MINOR 5's snippet vs the derived strength),
and §8 for the retraction of my own suspicion about review check 10. No
contradiction with the dispatch was found.

---

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` printed
`DIGEST CURRENT`. I did not stop there, because the standing note warns that the
check is vacuous on a dirty tree: I decoded the digest's `file-hashes` record and
compared all **30** entries against freshly hashed live bytes — **NONE
mismatch**, including `chapters/appH-microscopic-proofs.tex` (digest
`f497d5880864`, live `f497d5880864`, sha256[:12]) and `chapters/ch17-agenda.tex`
(`d21372c7cf79`). The digest records `head: 6c47888f70b0b5409207c28ce6b3ea5617a405a1`
(current HEAD) and `dirty-chapters: no`. `git status --porcelain` shows no
modification under `chapters/`; the modified paths are `.claude/commands/run-cycle.md`,
`CLAUDE.md`, `reports/graph/frontier.yaml`, `scripts/make_digest.py`, plus
untracked `scripts/apply_guard_writecheck.py`, `scripts/apply_instruction_fixes.py`,
`scripts/full_scan.py`, `scripts/kill_orphaned_runs.py` and my own
`proposals/349-operator-side-link-state-clause/`. **I made none of those
changes** and touched none of those files.

**Read in full this task.** `payload_src_349_r2.tex` (103 lines);
`review-r1.md` L106–135 (Findings, all eleven) and L176–241 (Corrected snippet);
`proposal-r1.md` L106–190 (Target and status). **Read by range.**
`chapters/appH-microscopic-proofs.tex` L13–26 (Ledger label), L4460–4481
(obstruction paragraph tail and 348's closer); `chapters/ch17-agenda.tex`
L398–412, L686–695, L711–720, L720–775 (grep-extracted item list);
`reports/ledger.md` tail (L11297–11309). Round 1's full reads of appH
L4196–4210 and of the ledger appendix entry were re-verified by the string check
N0a rather than re-read in full. No file in the manifest was unread; I do not
claim a full scan, which is not required of a proposal that changes no
definition, assumption, scope statement or status passage.

---

## Research and reasoning

### 0. What round 2 changes, and why nothing else moves

Round 1 was accepted with required revisions. All three MAJOR findings are
defects in **hypothesis-carrying and in pointing at a record that does not
exist**, not defects in the mathematics: the gatekeeper's L134 records that
"no finding shows a central step false, unsupported or circular: Lemmas A, B and
D are exact identities I re-derived to residual 0". Round 2 therefore adds **no
new physics and no new assumption**; it makes one assumption explicit (MAJOR 1),
scopes two sentences to what they can bear (MAJOR 2, MAJOR 3), and adds the
clauses MINORs 2–7 ask for. The one genuinely new mathematics is §5 below, and
it only *strengthens* an existing clause.

### 1. MAJOR 1 — the scalar reduction is a hypothesis, not a corpus record

Round 1's declared class said "the scalar reduction of the label index **used
above**". No such record exists. The corpus records the **label-indexed** action
at appH L4199–4201:

```
(P_1\phi)_k=\sum_lw_l\bigl([y^l,[a^l,\phi_k]]_\star
+[a^l,[y^l,\phi_k]]_\star\bigr)
-2\mathrm i\sum_lw_l\,[(\theta_0^{T}F\theta_0)^{lk},\phi_l]_\star,
```

in which the `c`-term genuinely couples `φ_l` to the label `k`, so the index does
**not** drop out for `P_1`. Check **N0a** verifies this by string search rather
than by eye: `(P_1\phi)_k=` is present in the live appH.

Round 2 replaces the pointer with a description of the reduction and of its
status:

> `the reduction of the label-indexed operators recorded above to a single
> scalar field, with that index frozen at a fixed value`

and the closer's scope sentence now says `on that scalar reduction` (guard
`den:class-restated`). The reduction actually performed in the pack — freeze the label
index at `k = 3` and use one scalar field in both slots — is documented at
`verify_349_r1.py` L14–17, read live this task (`the label index k of the
recorded P_1/P_2 is frozen at k = 3 and the same field is used in both slots, as
in proposal 348 groups C2/C4`), and it is precedented in the 348 pack at
`verify_348_r1.py` L854 (`moyal(sandq[l, 3], pw2, thr_c, 2) — ...`), but it is
recorded in **no** integrated text. Round 2 does not propose to record it: that
would be a corpus addition beyond this paragraph, and the review left the wording
to the researcher. **Classification: HYPOTHESIS, now explicit.** It is
load-bearing — it scopes every statement in the paragraph — which is precisely
why it is now named as a hypothesis of this paragraph.

Three NEG guards and one BAN guard were added so the round-1 pointer cannot
return: `neg:scalar-reduction-used-above`, `neg:scalar-reduction-short`,
`ban:label-index-used-above`.

### 2. MAJOR 2 — which ratio growth is meant, and the fidelity repair

Round 1 said "the ratio growth recorded above is a `y`-dependence diagnostic
rather than an `L^2`-unboundedness diagnostic". Read literally this is false, and
as integrated it would sit two lines after appH L4472 "so \(P_1\) is unbounded on
\(L^2\)" and flatly contradict it.

Round 2 adopts the gatekeeper's recommended wording:

> `The five measured ratios recorded in the obstruction paragraph above witness
> the \(y\)-dependence of the coefficients without witnessing unboundedness:
> five points are not a recorded limit, and on the affine subclass the ratio is
> constant while \(P_1\) is unbounded. The unboundedness itself is supplied by
> the concentration step above.`

The subject is now unambiguously **the five measured points** (appH L4471), which
are finite data and not a recorded limit; the valid implication
"ratio growth ⇒ unboundedness" is left standing, and the payload's own
concentration step supplies the unboundedness rigorously instead.

**My own round-2 draft defect, found and repaired.** My first round-2 rendering
said "carry **neither direction** of the unboundedness inference". The subject of
that sentence was the *inference*, and the review's L110 states that the
direction "ratio growth ⇒ unboundedness" is valid — the payload derives it at
L44–47. So the draft phrasing was ambiguous at exactly the flagged location and
reintroduced the defect class MAJOR 2 is about. Repair:

- the payload now carries the recommended wording plus the additive clause
  `five points are not a recorded limit` (true, and not in the recommendation);
- the REQ guard `s4:both-directions` is renamed `s4:not-witnessing-unboundedness`
  and now requires `coefficients without witnessing unboundedness`;
- a **new BAN guard** `ban:both-directions-ambiguous` with regex
  `carry neither direction of the unboundedness inference` and its own injection
  literal was added, so the draft phrasing cannot return silently. Its injected
  control fires: `ECTRL-FIRED ban:both-directions-ambiguous`.

The repair is scripted (`fix_major2.py`), not hand-edited: it backs up both files
recording both hashes, recovers the old INS and old POST from the artefacts on
disk, proves the live appH still has the pinned PRE bytes, reads `ANCHOR` back
**out of the installed generator** rather than transcribing it, edits the payload
and the generator, recomputes the SRC/INS/POST pins with the payload kit's own
`to_crlf_payload` and `splice_before`, asserts the three POST **line** pins are
unchanged (the edit is line-count neutral), re-reads both files from disk and
compiles the generator. First run: `FIX FAIL`, 1 failure — my own
splice-arithmetic *check* was wrong (`splice_before` consumes the anchor and
re-emits it once, so the tail must start after the anchor, not at the offset).
The transformations it performs were correct; I fixed the check, restored both
files from their backups and re-ran clean: `FIX PASS`, 0 failures.

### 3. MAJOR 3 — hypothesis carrying at the headline of S3

Round 1 stated "`T_1` is unbounded on the zero-mode subspace" and "the ratio …
grows without bound: `P_1` admits no finite relative bound" **without** the
hypothesis `D_vφ ≠ 0`, while the declared class **includes** the affine subclass,
where `D_v ≡ 0` and `T_1 = π_1(k)/L(k)` is bounded (round-1 pack control at
`verify_349_r1.py` L476–478; corpus check G3 at L788–791; payload line 71).
Round 1 carried the qualifier correctly at two other places, so this was an
internal inconsistency in hypothesis-carrying at the headline step.

Round 2 carries it at both locations:

> `and \(T_1\) is unbounded on the zero-mode subspace whenever \(D_v\phi\ne0\);
> on the affine subclass \(D_v\) vanishes identically and \(T_1\) is bounded, as
> the fourth statement records.`
>
> `…so the ratio of \(\|P_1\phi_t\|\) to \(\|P_0\phi_t\|\) grows without bound
> whenever \(D_v\phi\ne0\): \(P_1\) admits no finite relative bound…`

**Independent re-derivation of the affine boundedness** (mine, agreeing with the
gatekeeper's L112 and with review check 7). On the affine subclass
`a^l = c^l_m y^m + d^l`, so `∂_m a^l = c^l_m` is constant and
`[a^l,a^k]_⋆ = iθ_0^{mn}c^l_mc^k_n` is constant: pack **N4a** verifies this on
16/16 components with residual 0 and degree `[−1, 0]`, i.e. constant. Then `P_2`
is constant-coefficient (**N4b**: `deg q^{(2)} = [0]`, `deg r^{(2)} = [−1]`,
`s^{(2)} = 0`), so the second term of the recorded `P_2` annihilates every field
and `∂_v²q^{(2)} = 0` (**N4c**, 0/16 entries for **both** translation vectors
`v = (1/3,−1/2,2/5,1)` and `v = (1,1,−1,1)`, against 16/16 nonzero of degree
`[0]` on the quadratic dressing for both — agreeing with pack F1 and review
check 7). And `D_v^{(2)} ≡ 0` (**N4d**, 0/16 and 0/4). Separately, in the affine
subclass both `k^TM_1k` and `L(k)` are homogeneous of degree 2, so
`|k^TM_1k|/L(k)` is homogeneous of degree 0, bounded on the unit sphere provided
`L` is nonvanishing there, and `P_1` **is** `P_0`-bounded — so round 1's
unqualified "no finite relative bound" was false over the declared class, as the
gatekeeper says. Two NEG guards (`neg:T1-unbounded-unqualified`,
`neg:no-relative-bound-unqualified`) and one BAN
(`ban:diagnostic-mislabel`) were added so the unqualified forms cannot return.

### 4. MINOR disposition

| # | Review finding | Round-2 disposition |
|---|---|---|
| 1 | "Four statements are new." overclaims novelty. The truncation is recorded at appH L2290 (`ad^X_\mu f = \sigma^\mu\star f - f\star\sigma^\mu` is `i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta f` exactly for degree at most 2) and at L4460–4462, and the composition-symbol premise at L4466–4468. The review's third citation, **L4290, does not verify** — see §7.4 | **Discharged by deletion**, the review's own suggested discharge. NEG guard `neg:four-statements-are-new` with an injected control. The genuinely new content — Lemmas A, B, D and their consequences — is what the paragraph now presents as supplied, and the payload says so at L47 (`derived rather than measured`, guard `s2:derived-not-measured`) |
| 2 | "exactly second-order" ambiguous, and stronger than the corpus record on two degenerate families (348 review-r2 L67) | **Discharged.** Now `second-order differential operators with no higher order appearing over the declared class, and on the checked family the coefficients of \(P_1\) are affine in \(y\) and those of \(P_2\) at most quadratic in \(y\)` — the disambiguation *and* the 348-style family scoping. NEG guard `neg:exactly-second-order`. The degrees themselves remain verified EXACT by pack B1/B2/B3/B4 |
| 3 | `D_v^{(2)}` used without definition | **Discharged**, and the review's suggested wording is **wrong** — see §7.1. The payload now says `where \(D_v^{(2)}\) is the operator \(D_v\) built from the coefficients of \(P_2\), and \(Q_{vv}=\sum_{bn}(\partial_v^{2}q^{(2)}_{bn})\,\partial_b\partial_n\) is constant-coefficient`. Pack N1b2 verifies its coefficients are degree `[1]` (affine, **not** constant), which is what the review's own finding L118 and check 7 say |
| 4 | never records that failure of a *sufficient* criterion is not a divergence statement | **Discharged** (optional clause taken): `that criterion being sufficient and not necessary, so its failure is not a divergence statement`, cross-referencing the corpus record at appH L4441–4446 |
| 5 | `T_1` maps `S_0` into `L^2`, so Lemmas B and D read as formal identities | **Discharged and strengthened.** The payload says `the identity holds in \(L^2\), not merely formally: the integrals of \(P_1\phi\) and of \(D_v\phi\) both vanish, so \(1/L\) applied to either is square integrable near \(k=0\) in four dimensions` — and the vanishing is proved for **every** Schwartz `φ` (N1a/N1b), not only on `S_0`. See §7.2 for why I did not use the review's snippet wording |
| 6 | no affine-subclass control for `Q_vv` | **Discharged both ways**: pack controls N4a–N4d, and the payload clause `\(P_2\) is constant-coefficient so \(Q_{vv}\) vanishes identically` (guard `s4:Qvv-vanishes-affine`) |
| 7 | the closer's generic "This paragraph" | **Discharged**: `This operator-side paragraph`, matching the seven existing closers, whose line numbers I re-verified live this task by grepping `leaves Problem~A OPEN`: appH **L3779, L3840, L3883, L3924, L4149, L4363, L4489** — exactly the seven the review lists, each naming its paragraph type ("This operator determination", "This second-order cut determination", "beyond-first-order data paragraph", "state-clause paragraph"). The repetition itself is the convention and is not treated as a defect |
| 8 | the proposal does not reproduce the Ledger label verbatim | **Discharged here**: the verbatim paragraph is reproduced in "Target and status" above |
| 9 | decision D6's tolerance justification is internally muddled | **Accepted, not defended.** See §7.3 |
| 10 | the vacuous-F5 intermediate was never pinned in a `.v1.bak` | **Discharged by the round-2 discipline**: every round-2 file edited in place now has a `.vN.bak` with both hashes recorded in `output_fix_major2.txt` — `payload_src_349_r2.tex.v1.bak` (5,959 B, `96f9c49f…`), `make_payload_349_r2.py.v3.bak` (34,299 B, `c612866f…`), `appH-spliced-349-r2.tex.v1.bak` (1,880,259 B, `98a56ebf…`), `fix_major2.py.v1.bak`/`.v2.bak`. The vacuous intermediate of round 1 still exists only in the narrative; I did not reconstruct it |

### 5. Round-2 mathematics: the divergence bracket and its consequences

All of this is new this round, mine, and it is what supports the strengthened
`L^2` clause. It lives in `groupN_349_r2.py`, spliced into `verify_349_r2.py` as
group N (checks N0a, N1a, N1a2, N1b, N1b2, N1c, N2, N3, N4a–N4d).

**The bracket.** For `Pφ = Σ_bn q_bn ∂_b∂_nφ + Σ_b r_b ∂_bφ + sφ` with smooth
coefficients of polynomial growth, integrate by parts twice and once:

```
∫ Pφ dy = ∫ [ Σ_bn ∂_b∂_n q_bn − Σ_b ∂_b r_b + s ] φ dy ,
```

up to boundary terms that vanish for Schwartz `φ` **only if** the coefficients
grow sub-polynomially — which they do here, being polynomials. Call the bracket
`B[P]`. If `B[P] ≡ 0` as a polynomial, then `∫Pφ dy = 0` for **every** Schwartz
`φ`, with no zero-mode hypothesis.

- **N1a (EXACT, residual 0).** `B[P_1] = Σ_bn ∂_b∂_n q_1bn − Σ_b ∂_b r_1b + s_1`
  is the **zero polynomial**, because pack B1 gives `deg q_1 = 1` on 16/16,
  `deg r_1 = 0` and `s_1 = 0`: `∂_b∂_n` of a degree-1 polynomial is 0 and `∂_b`
  of a constant is 0. Hence `∫P_1φ dy = 0` for every Schwartz `φ`.
  **Teeth:** adding `y_0²` to `q_1[0][0]` makes `B[P_1]` the nonzero constant 2,
  and the check fails.
- **N1a2 (EXACT, observation only).** The same bracket vanishes for `P_2`
  (residual 0, degree `−1`), so `∫P_2φ dy = 0` for every Schwartz `φ`. **Not
  added to the payload**: widening the declared class is a scope change, and the
  payload claims this for `P_1` and `D_v` only. Recorded here so the gatekeeper
  knows the observation exists and was deliberately left out.
- **N1b (EXACT, residual 0).** `∫D_vφ dy = 0` for every Schwartz `φ`: `D_v` has
  constant coefficients (because `deg q_1 = 1`) and no zeroth-order term, so
  `B[D_v] = 0`. **Teeth:** a zeroth-order term of coefficient 1 makes the bracket
  1.
- **N1b2 (EXACT).** `D_v^{(2)}`, the operator `D_v` built from the coefficients
  of `P_2`, has coefficients of degree `[1]` — affine, **not** constant — and
  zero bracket. This is the definition the payload now states (MINOR 3) and it
  agrees with review check 7.
- **N1c (NUM witness only).** Grid witness on `[-8,8)^4` at spacings 1.0 and
  0.5, evaluated at **two origins** (`off = 0` and `off = spacing/2`): the
  relative grid integral of `P_1φ` is 8.09e-12 / 4.16e-12 and of `D_vφ`
  2.62e-06 / 3.13e-12; for the **bare Gaussian** (which is **not** in `S_0`: its
  Fourier transform at the origin is `(2π)^2`) `P_1φ` is 4.55e-13 / 2.32e-13 and
  `D_vφ` 2.48e-07 / 1.93e-13, against 1.00e+00 for the bare Gaussian's own
  relative integral on both grids (its full `L^1` mass, the Gaussian being
  positive). The origin-shift disagreement is ≤ 5.24e-06. Threshold 1e-4, ≈40×
  the measured worst, set **after** probing (`_probe_n1c.py` measured 2.5e-06 at
  spacing 1.0, 2.9e-12 at 0.5, 2.3e-02 at 1.5 — which is why the box was widened
  to radius 8 and the grid refined, not the other way round). The bare Gaussian
  is what discriminates the zero-mode hypothesis: the vanishing integrals of
  N1a/N1b are **not** a consequence of `∫φ = 0`.
- **N2 (EXACT).** `∫_0^1 r^{2α−1}dr = 1, 1/2, 1/3, 1/4, 1/6` for
  `α = 1/2, 1, 3/2, 2, 3`, all finite; `α = 0, −1, −1/2` all give `oo`. So the
  radial integral converges iff `α > 0`, and `α = 1` — the worst case a vanishing
  integral supplies — gives `1/2`. This reproduces review check 10's `α = 1`
  value.
- **N3 (EXACT).** `P_0^{-1}` **alone** does **not** map Schwartz functions into
  `L^2` when `φ̂(0) ≠ 0`: `∫_cut^8 r^{-4}r^3 dr = −log(cut) + log(8) → ∞` as
  `cut → 0+`. With a second-order vanishing transform, `∫_cut^8 r dr = 32 −
  cut²/2 → 32`, finite. **This is why the declared class carries the zero-mode
  hypothesis for `P_0^{-1}`, and why the payload's `L^2` clause is stated for
  `P_1φ` and `D_vφ` — whose transforms do vanish at the origin by N1a/N1b — and
  not for `φ`.** Without N3 the payload's clause would look like it contradicted
  the class declaration.
- **N4a–N4d.** As in §3.
- **N0a.** appH L4199–4201 is genuinely label-indexed (string-verified), so the
  scalar reduction is a hypothesis, not a corpus record (§1).

**Why the strengthened `L^2` clause is the right one to state.** With
`g = P_1φ` (or `D_vφ`), N1a/N1b give `ĝ(0) = ∫g dy = 0`, hence `ĝ = O(|k|)`.
`L(k) = k^TK_wk` is nonvanishing away from the origin for positive-definite
`K_w`, so `1/L = O(|k|^{-2})` near the origin and `ĝ/L = O(|k|^{-1})`; then
`∫|ĝ/L|² d^4k = ∫ O(r^{-2}) r^3 dr = ∫ O(r) dr`, convergent. That is exactly the
radial computation N2 performs with `α = 1`, and exactly review check 10's
parenthetical `|k|^2/(c|k|^2)^2 = |k|^{-2}`, integrable. N3 shows the hypothesis
cannot be dropped for `P_0^{-1}` itself.

### 6. Review checks 10 and 11, re-derived by me

Both are the gatekeeper's own additions ("My own addition, not in the pack").
I re-derived each independently rather than accepting it.

- **Check 10** (`∫P_1φ dy = ∫D_vφ dy = 0` on `S_0`, hence `T_1` maps `S_0` into
  `L^2` and Lemmas B and D are `L^2` identities). **Re-derived and confirmed,
  and strengthened** (§5, N1a/N1b/N2): the vanishing needs no zero-mode
  hypothesis. The gatekeeper's route used `∫φ = 0` from `S_0`; the bracket route
  does not.
- **Check 11** (`Q_vv ≡ 0` identically on the affine subclass, so S3's fourth
  statement and S4's "criterion is available" do not conflict). **Re-derived and
  confirmed**, now with pack controls rather than analysis alone: N4a (constant
  `[a^l,a^k]_⋆`, 16/16, residual 0), N4b (`P_2` constant-coefficient), N4c
  (`∂_v²q^{(2)} = 0` on 0/16 for two distinct `v`, with the quadratic dressing
  giving 16/16 nonzero of degree `[0]` as the control), N4d (`D_v^{(2)} ≡ 0`).

### 7. Four things I must report rather than resolve silently

**7.1 `review-r1.md` is internally inconsistent about MINOR 3.** The *finding*
(L118) says "Note the pack verifies its coefficients are degree [1] (affine,
**not** constant)". The *corrected snippet* (L235) says to insert "where
`D_v^{(2)}` is the analogous **constant-derivative** operator built from the
coefficients of `P_2`". These cannot both be right. Check 7 (L84) sides with the
finding: "`D_v^{(2)}` coefficients are degree [1] (affine, **not** constant)",
and pack N1b2 confirms it EXACT. **I followed the finding and the pack, not the
snippet.** The payload therefore says "the operator `D_v` built from the
coefficients of `P_2`" and attaches "constant-coefficient" to `Q_vv`, which *is*
constant-coefficient on the declared class (`∂_v²` of a degree-≤2 polynomial). If
the gatekeeper intended the snippet literally, the payload would assert something
the pack disproves.

**7.2 `review-r1.md`'s MINOR 5 snippet is weaker than what is proved.** L237
suggests "Both `P_1φ` and `D_vφ` have vanishing integral **on `S_0`**". N1a/N1b
prove it for **every** Schwartz `φ`. Not a contradiction — `S_0` is sufficient —
but the payload states the stronger fact and does not name `S_0`, so the clause
does not silently import a hypothesis it does not need. Deviation reported.

**7.3 MINOR 9 accepted; my round-1 D6 justification was muddled and I withdraw
it.** D6 said a 1e-9 threshold "would have failed a true identity (the round-1
value was 7.55e-06 at the then-larger `t` range)" and rejected "keeping 1e-9 and
excluding `t=4`". The gatekeeper is right that this is muddled: E5 excludes
`t = 5, 6`, and the retained `t = 4` residual is **2.51e-11** (re-confirmed in
the round-2 diag re-run: `t=4 EXP 2.506e-11 DIR 2.501e-11`), so 1e-9 **would
pass** on the retained grid. The 1e-8 is a conservative leftover from the larger
range, and the 7.55e-06 figure belongs to the excluded `t = 6`. No manuscript
effect. The discipline that D6 lacked is now applied where it matters: the
round-2 N1c threshold was set **after** measuring (`_probe_n1c.py`), at ≈40× the
measured worst, with a monotone-trend control and two grid refinements.

**7.4 One citation in `review-r1.md` MINOR 1 does not verify.** MINOR 1 (L114)
cites appH **L2290**, **L4290** and **L4460–4462** for the `deg a \le 2` commutator
truncation. I read all three live: L2290 verifies exactly, and L4460–4462 verifies
("the identity extends to quadratic \(a\), its \(n=2\) Moyal term cancelling by
relabelling, and failing at cubic degree, the \(n=3\) term surviving"). **L4290 does
not**: it is the tail of the *slice-clause* display `[z^a,\mathsf{\Pi}_b]=i\,\delta_{ab},
[\mathsf{\Pi}_a,\mathsf{\Pi}_b]=0` "at every order in \(\epsilon\) and with no
remainder" (L4285–4290), which is a different statement about the slice CCR, not
the Moyal truncation. **MINOR 1's substance is unaffected** — the truncation is
already recorded twice, so deleting "Four statements are new." discharges it — and that is what round 2 does. Reported because a citation that does not verify
must not be carried forward into an integrated paragraph, and because the same
drift class (a line number quoted from a frontier record rather than re-read)
is the one CLAUDE.md warns about.

### 8. Retraction, and the search for a contradiction with the review

The dispatch asked me to report any contradiction with it or with the review.
**I found none with the dispatch, and none with the review's mathematics.**

I did form a suspicion mid-round — that review check 10's parenthetical
`|k|^2/(c|k|^2)^2 = |k|^{-2}` was arithmetically sloppy. **That suspicion was
my own error and I retract it.** On re-derivation the parenthetical is exactly
right: read it as `|ĝ|^2/L^2` with `ĝ = O(|k|)` (α = 1, the worst case the
vanishing integral supplies) and `L = c|k|^2`, it gives `|k|^{-2}/c^2`, and
`∫|k|^{-2}d^4k = 2π^2∫r dr` converges at the origin. N2 and §5's radial
computation reproduce it. **No contradiction may be reported on this point, and
none is.**

The two genuine inconsistencies I did find are inside `review-r1.md` itself
(§7.1, §7.2), both resolved in favour of the verified mathematics, and both
reported above rather than absorbed.

### 9. Two verification defects of my own, caught by controls rather than by reading

Recorded because they are the same failure class as round 1's vacuous guards and
because the gatekeeper should know the controls that caught them.

- **A control must test the artefact, never a transcription of it.**
  `patch_349_r2_neg.py`'s C1 control originally tested a *local copy* of the NEG
  table. The patch had installed `subspace\\. Moreover` (regex = literal
  backslash + any character) while the control's local `FIXED[0]` used
  `subspace\. Moreover`. **The control passed while the installed guard stayed
  dead.** Fixed by (a) `BS2`→`BS` in `NEW_NEG`, (b) an idempotent
  `REPAIR_OLD`/`REPAIR_NEW` edit for the bytes already installed, (c) replacing
  C1 with a block that reads the NEG table back **out of the edited generator**
  by slicing and `exec`, then asserts for each of the 7 entries that the regex
  matches the round-1 bytes, matches its own literal, and is **absent from round
  2**. All 7 now report `C1 CTRL OK`.
- **`bool(True)`-style controls are vacuous, and so is a comparison of an object
  with itself.** The first N1c draft compared a Riemann sum against the FFT zero
  mode **of the same array** — algebraically identical, so it could not fail —
  and gated it on `bool(True)`. Replaced by an **origin-shift** comparison
  (`grid_pair` evaluates the same grid at `off = 0` and `off = spacing/2`), which
  can fail and does report a real bound (≤ 5.24e-06).
- **A sympy trap worth recording:** `sp.Integer(sp.Rational(1,3)) == 0`. Coercing
  the translation vector `V` with `sp.Integer` truncated it to `(0,0,0,1)`, so
  the `D_v` grid witness used the wrong direction and the quadratic `Q_vv` count
  came out 14/16 instead of 16/16. **Caught by a FAIL, not by reading.** Fixed
  with `list(V)`, and a new control `N4c-CTRL` reproduces the truncation so the
  trap cannot return silently.

### 10. Comparison with the original target

The original target is a derivation of `ass:dictionary` (Hilbert space, Weyl
map, continuum limit, error at each order in `Θ`, Presentation-A carrier) **or**
a re-derivation of the other critical-path chains without it. This package
delivers **neither**. It delivers: within a named class and one explicit
hypothesis, the operator-side identities that locate the obstruction (the
relative-boundedness hypothesis for `P_0/P_1` is unavailable), the rigorous
replacement for a measured ratio (the concentration step), and the exact
separating case (the affine subclass). That is progress on the state clause's
internal structure; it is not the target, and §"Remaining open step" states what
is.

---

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | `[a^l,φ]_⋆ = iθ_0^{mn}(∂_ma^l)(∂_nφ)` exactly for `deg a ≤ 2`; `[y^l,φ]_⋆ = iθ_0^{ln}∂_nφ` on the whole symbol algebra | **Established identity** (EXACT, raw series to `nmax=3`, pack A1/A2; teeth: a cubic dressing breaks A1 on 1/4 components) |
| 2 | `P_0` constant-coefficient second order, symbol `L(k) = k^TK_wk`; `P_1`, `P_2` second order with no higher order over the declared class | **Established** (pack A2, B1–B4; degrees `deg q_1=[1]`, `deg r_1=[0]`, `s_1=0`, `deg q_2≤2`, `deg r_2≤1`, `s_2=0`; B3/B4 faithfulness of the extraction on a degree-3 field) |
| 3 | `σ_{P_1}(y,k)` exactly affine-linear in `y` with nonzero gradient in 4/4 directions; `deg_y σ_{P_2} ≤ 2` so the degree-1 part cannot be cancelled at any `ε ≠ 0` | **Established** (pack C1, C2; C3 cross-checks against proposal 348's independent envelope symbol at `k=(1,2,3,4)/10`, residual 0; teeth at the perturbed `k`) |
| 4 | Lemma A: `P_1φ_t = (P_1φ + t D_vφ)_t` exactly; `‖P_1φ_t‖ ≥ t‖D_vφ‖ − ‖P_1φ‖` | **Established identity** + triangle inequality (the only inequality used) |
| 5 | `P_1` unbounded on `L^2` **whenever `D_vφ ≠ 0`**, at rate linear in `t` | **Conditional result**, hypothesis carried explicitly in round 2 (MAJOR 3) |
| 6 | `P_0^{-1}` is a Fourier multiplier and commutes with translation; `σ_{P_0^{-1}} = 1/L` is `y`-independent | **Established** (already recorded at appH L4466–4468; re-derived and used, **not** claimed as new) |
| 7 | Lemma B: `T_1φ_t = (T_1φ + t P_0^{-1}D_vφ)_t`, and the identity holds in `L^2` | **Established identity**; the `L^2` clause is **established** by N1a/N1b + N2 + §5's radial computation |
| 8 | `∫P_1φ dy = 0` and `∫D_vφ dy = 0` for **every** Schwartz `φ` | **Established** (N1a, N1b, EXACT residual 0; teeth installed). This **strengthens** review check 10, which used `S_0` |
| 9 | `∫P_2φ dy = 0` for every Schwartz `φ` | **Established but deliberately not claimed** in the payload (N1a2; widening the declared class is a scope change) |
| 10 | `P_0^{-1}` alone does not map Schwartz into `L^2` when `φ̂(0) ≠ 0` | **Established** (N3, EXACT: `−log(cut) + log(8) → ∞`) |
| 11 | Lemma C: `P_1` admits no finite relative bound to `P_0`, whenever `D_vφ ≠ 0` | **Conditional result**, hypothesis carried explicitly in round 2 |
| 12 | Lemma D: `P_2φ_t = (P_2φ + t D_v^{(2)}φ + (t²/2)Q_vvφ)_t`; `Q_vv` constant-coefficient; criterion fails for every `ε ≠ 0` whenever `Q_vvφ ≠ 0`, that criterion being sufficient and not necessary | **Established identity** + **conditional** failure statement, hypothesis carried |
| 13 | On the affine subclass: `[a^l,a^k]_⋆` constant; `P_2` constant-coefficient; `Q_vv ≡ 0`; `D_v^{(2)} ≡ 0`; `P_1` unbounded while `T_1` bounded; the Neumann criterion available | **Established** (N4a–N4d, EXACT, two distinct `v`, with controls; agrees with review check 7 and pack F1) |
| 14 | The five measured ratios witness the `y`-dependence without witnessing unboundedness; five points are not a recorded limit | **Established** as a statement about the five data points at appH L4471; the affine constant ratio `2.83` is the corpus record |
| 15 | The relative-bound statement rules out one route to the resolvent series and establishes no other | **Scope statement**, not a result. The resolvent series beyond the affine subclass remains **open** |
| 16 | The scalar reduction (label index frozen at a fixed value, one scalar field in both slots) | **Hypothesis**, explicit in round 2, recorded in no integrated text (N0a) |
| 17 | N1c grid numbers (8.09e-12, 2.62e-06, 1.00e+00, ≤5.24e-06, threshold 1e-4) | **NUM witness only.** Witnesses, not proofs; tolerance stated; threshold set after probing |
| 18 | Lemma B residual by two evaluation routes agreeing to 1.944e-12, DIR residual 7.546e-06 at the grid level | **NUM witness only** (diag E5; the residual is a property of the GRID, the WRAP column isolating box truncation) |
| 19 | The round-2 payload compiles and adds no Overfull `\hbox` above 2pt | **Established** by two out-of-repo compile certificates (max 0.245pt, 0 above 2.0pt) |
| 20 | "The bounded negative redirects the search toward the bounded-geometry relaxation" | **Conjecture / mechanism.** The relaxation is named at appH L4473–4475 and left open; nothing here derives it |

No claim in this package is a fit, an empirical calibration, or a literature
result imported without derivation. **No citation is added**: the payload carries
no `\cite`, and `ban:cite` enforces that. Every corpus fact quoted above was read
live from `chapters/` this task; no bibliography record was fetched, so none is
reported as verified.

---

## Proposed changes

### File 1 (the only manuscript change): `chapters/appH-microscopic-proofs.tex`

**Operation: a pure insertion before an anchor. No existing sentence, equation or
label is replaced, removed or reworded. Zero deletions.**

- **Anchor (93 B, occurs exactly once, PRE offset 594713, PRE line 4492, POST
  line 4596, preceded by a CRLF blank line):**

```
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

  The two-line form is **necessary**: the generator's control
  `the two-line anchor is necessary: the one-line form is ambiguous` fires, and
  `anchor pin rejects a doubled anchor` / `anchor pin rejects a one-byte deletion
  elsewhere` both fire.
- **Insertion point:** immediately before the anchor, i.e. at the end of 348's
  integrated state-clause paragraph block and its denials/closer (appH
  L4366–4491 in PRE numbering), so the new paragraph becomes the last
  operator-side paragraph before the `Missing step.` record. This is the
  convention the seven existing closers follow.
- **Payload:** `payload_src_349_r2.tex`, 5,933 B source, normalised to CRLF and
  given the trailing `CRLF CRLF` blank-line join by `pk.to_crlf_payload` →
  **INS 6,039 B, sha1 `40aa39a654a591100ba2af96d098264bdf4ad442`, 104 CRLF**.
- **POST:** `PRE 1,874,194 + INS 6,039 = 1,880,233 B`, sha1
  `a554e2d283fdae93faeba04b584f90852510503b`, 11,912 CRLF, **0 deletions**;
  slice-recomputed POST identical to `pk.splice_before` output; payload occupies
  **POST lines 4492–4595**, anchor at **POST line 4596**.
- **Spliced file for the certificate:**
  `proposals/349-operator-side-link-state-clause/appH-spliced-349-r2.tex`
  (1,880,233 B, `a554e2d2…`). The superseded round-2 draft spliced file is kept
  as `appH-spliced-349-r2.tex.v1.bak` (1,880,259 B, `98a56ebf…`).

**Labels used by the payload, all verified to exist:** `ass:dictionary`,
`def:rhoD`, `sec:ch17-done`. The payload adds **no** `\label` (`ban:new-label`
enforces this) and **no** `\cite` (`ban:cite`). No duplicate label is introduced.
`python scripts/label_index.py` run live this task on all three: `ass:dictionary`
defined once at `chapters/ch03-matrix-action.tex:362`; `def:rhoD` defined once
at `chapters/ch06-entanglement-equilibrium.tex:176`; `sec:ch17-done` defined
once at `chapters/ch17-agenda.tex:711`. Each has many existing use sites in
`chapters/appH-microscopic-proofs.tex`; the payload adds three **uses** and
**no** definition, so no duplicate label is introduced and `ban:new-label`
enforces that.

**The full round-2 payload text** (LF source; the integrator's kit normalises to
CRLF):

```latex
\paragraph{The operator-side link: the concentration step derived, and the obstruction relocated.}
This paragraph supplies the operator-level step that the obstruction paragraph
above records through a measured ratio, and relocates the obstruction. The class
is the constant-\(\theta_0\) Darboux class on the Euclidean section with weights
\(w\) and \(\xi=1\), a dressing \(a\) of degree at most two in the chart
coordinate \(y\), the reduction of the label-indexed operators recorded above
to a single scalar field, with that index frozen at a fixed value, and symbols
whose Fourier transform vanishes at the origin.

First, the Moyal commutator truncates exactly. For \(\deg a\le2\),
\[
  [a^l,\phi]_\star=\mathrm i\,\theta_0^{mn}(\partial_ma^l)(\partial_n\phi),
  \qquad
  [y^l,\phi]_\star=\mathrm i\,\theta_0^{ln}\partial_n\phi ,
\]
the second on the whole symbol algebra: the even Moyal orders cancel in a
commutator, the odd ones double, and the \(n\ge3\) terms of a quadratic \(a\)
vanish. The truncation fails at cubic degree, where the \(n=3\) term survives.
Hence \(\mathrm{ad}_{y^l}\) is the constant-coefficient first-order operator
\(\mathrm i\theta_0^{ln}\partial_n\), and \(P_0=\sum_lw_l\,\mathrm{ad}^2_{y^l}\)
is a constant-coefficient second-order differential operator with symbol
\(L(k)=k^{T}K_wk\); \(P_1\) and \(P_2\) are second-order differential operators
with no higher order appearing over the declared class, and on the checked
family the coefficients of \(P_1\) are affine in \(y\) and those of \(P_2\) at
most quadratic in \(y\).

Second, the concentration step. Write \(\phi_t(y)=\phi(y-tv)\), let
\(q_{bn}\), \(r_b\) and \(s\) denote the coefficients of \(P_1\) as a
second-order differential operator, and set
\[
  D_v=\sum_{bn}(\partial_vq_{bn})\,\partial_b\partial_n
      +\sum_b(\partial_vr_b)\,\partial_b ,
\]
a constant-coefficient second-order operator, because the coefficients of
\(P_1\) are affine. Then, exactly, and with no inequality beyond the triangle
inequality,
\[
  P_1\phi_t=\bigl(P_1\phi+t\,D_v\phi\bigr)_t .
\]
The term \(D_v\phi\) must be shifted together with \(\phi\): the unshifted form
\(P_1\phi_t=t\,D_v\phi+(P_1\phi)_t\) is false whenever \(D_v\phi\) is
non-constant. Since \(\|\phi_t\|=\|\phi\|\),
\[
  \|P_1\phi_t\|\ \ge\ t\,\|D_v\phi\|-\|P_1\phi\| ,
\]
so \(P_1\) is unbounded on \(L^2\) whenever \(D_v\phi\ne0\), at a rate linear
in \(t\). This is the concentration step, derived rather than measured.

Third, the obstruction sits on the composition, not on \(P_1\) alone. The
symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent, so every term
of the composition beyond the pointwise product \(\sigma_{P_1}/L\) carries a
\(y\)-derivative of \(1/L\) and vanishes; \(P_0^{-1}\) is therefore a Fourier
multiplier and commutes with translation. Hence \(T_1=P_0^{-1}P_1\) obeys
\[
  T_1\phi_t=\bigl(T_1\phi+t\,P_0^{-1}D_v\phi\bigr)_t ,
\]
and the identity holds in \(L^2\), not merely formally: the integrals of
\(P_1\phi\) and of \(D_v\phi\) both vanish, so \(1/L\) applied to either is
square integrable near \(k=0\) in four dimensions. \(T_1\) is unbounded on the
zero-mode subspace whenever \(D_v\phi\ne0\); on the affine subclass \(D_v\)
vanishes identically and \(T_1\) is bounded, as the fourth statement records.
Moreover \(P_0\phi_t=(P_0\phi)_t\) freezes the denominator, so the ratio of
\(\|P_1\phi_t\|\) to \(\|P_0\phi_t\|\) grows without bound whenever
\(D_v\phi\ne0\): \(P_1\) admits no finite relative bound, and the
relative-boundedness hypothesis on which analytic perturbation theory about
\(P_0+\epsilon P_1+\epsilon^2P_2\) would rest is unavailable for this
decomposition. The \(P_2\) contribution enters the same family one order
higher,
\[
  P_2\phi_t=\bigl(P_2\phi+t\,D_v^{(2)}\phi+\tfrac{t^{2}}{2}\,Q_{vv}\phi\bigr)_t ,
\]
where \(D_v^{(2)}\) is the operator \(D_v\) built from the coefficients of
\(P_2\), and \(Q_{vv}=\sum_{bn}(\partial_v^{2}q^{(2)}_{bn})\,\partial_b\partial_n\)
is constant-coefficient; whenever \(Q_{vv}\phi\ne0\) the operator-norm Neumann
criterion fails for every \(\epsilon\ne0\), that criterion being sufficient and
not necessary, so its failure is not a divergence statement.

Fourth, the affine subclass separates the two conclusions recorded above. There
\(P_1\) acts as the degree-two homogeneous multiplier \(k^{T}M_1k\), hence is
unbounded on \(L^2\), while \(T_1\) is the scale-invariant multiplier
\(\pi_1(k)/L(k)\), hence bounded, \(P_2\) is constant-coefficient so
\(Q_{vv}\) vanishes identically, and the criterion
\(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) is available. Unboundedness
of \(P_1\) on \(L^2\) therefore neither follows from nor implies unavailability
of the operator-norm Neumann criterion. The five measured ratios recorded in
the obstruction paragraph above witness the \(y\)-dependence of the
coefficients without witnessing unboundedness: five points are not a
recorded limit, and on the affine subclass the ratio is constant while
\(P_1\) is unbounded. The unboundedness itself is supplied by the
concentration step above.

These are statements within the class named above, for dressings of degree at
most two, on that scalar reduction, and on symbols whose Fourier transform
vanishes at the origin. They do not derive
Assumption~\ref{ass:dictionary}; they do not construct the Presentation-A
algebra or the algebraic inclusion generated by \(K_0\); they do not supply the
reduced state or the modular Hamiltonian of Definition~\ref{def:rhoD}; they do
not address the identification sub-problem; they do not extend the centre
beyond first order; no Lorentzian section is treated. The relative-bound
statement rules out one route to the resolvent series and establishes no
other; the bounded-geometry relaxation named above remains open. This
operator-side paragraph leaves Problem~A OPEN, CRITICAL PATH for the
matrix-derived label, and its completion PROGRAMME CONDITIONAL.
```

**Round-1 payload is superseded, not amended.** `payload_src_349_r1.tex`
(4,917 B, `38e9873d…`) and its backup `payload_src_349_r1.tex.v1.bak` (4,911 B,
`5ca926ae…`) are retained for the audit trail and **must not be integrated**.
The integrator's single source of truth is `payload_src_349_r2.tex`.

**Stale passages elsewhere: none.** The insertion replaces no text, so no other
passage becomes stale. Two passages the payload *refers to* were re-read live and
are consistent with it: appH L4469–4472 (the five measured ratios and the
"so `P_1` is unbounded" sentence) and appH L4441–4446 (the sufficient-not-necessary
criterion). No ledger, `MILESTONE.md`, `bib/`, `figs/`, `code/`, `agents/` or
build file needs a change from this package.

### Files inside the proposal folder (not manuscript, listed for completeness)

`payload_src_349_r2.tex` (+ `.v1.bak`), `make_payload_349_r2.py` (+ `.v1.bak`,
`.v2.bak`, `.v3.bak`), `patch_349_r2_neg.py` (+ `.v1.bak`), `fix_major2.py`
(+ `.v1.bak`, `.v2.bak`), `groupN_349_r2.py`, `fix_groupN.py`, `fix_groupN2.py`,
`make_verify_349_r2.py`, `verify_349_r2.py`, `_probe_n1c.py`,
`appH-spliced-349-r2.tex` (+ `.v1.bak`), and the nine `output_*.txt` run logs.
`_explore_n.py` was created, used and **deleted** (superseded by
`_probe_n1c.py` and verify group N); nothing references it.

---

## Verification scripts

All scripts live in `proposals/349-operator-side-link-state-clause/` and were
re-run **capped** for this round (`scripts/run_capped.py --timeout N`, outer
`timeout` at or below the 10-minute cap). Every one returned `rc=0`.

| Script | What it checks | Round-2 result |
|---|---|---|
| `patch_349_r2_neg.py` | repairs the three vacuous NEG guards in the generator; reads the NEG table **back out of the installed generator** and asserts each of the 7 regexes matches the round-1 bytes, matches its own literal, and is absent from round 2 | `PATCH PASS (no byte moved; already applied)`, rc=0, 0.3 s. C1×7 `CTRL OK`, C2×3, C2b, C3 `CTRL OK` |
| `fix_major2.py` | the MAJOR-2 fidelity repair (§2): backups with both hashes, PRE recovery and proof, line-count-neutral payload edit, SRC/INS/POST repin, REQ rename, BAN + injection literal, re-read from disk, compile | `FIX PASS`, 0 failures, rc=0, 0.2 s |
| `make_payload_349_r2.py` | kit selftest; SRC/PRE/anchor/INS/POST pins each with perturbation and truncation controls; 10 source-hygiene guards; escape survival (item 144); `pk.check_payload`; 96 package guards each with an injected positive control; 67 REQ **deletion** controls; bounded adjacent-duplication guard with a **varying** span; splice; round-1 artefact and LIVE-appH regression | `GENERATOR PASS`, rc=0, 1.0 s. **96 package guards (67 req + 7 neg + 22 ban), 29 injected controls fired, 67/67 REQ deletion controls fired, 150 generator controls fired, 0 dead.** Duplication guard clean, 3 controls firing, and the fixed-length-8 variant **MISSES** the 33-byte corruption (documents why the span varies). LIVE appH asserted untouched |
| `make_verify_349_r2.py` | splices `groupN_349_r2.py` into the pinned round-1 harness with five controls: C1 compiles; C2 all **46** round-1 `ok()/ctrl()` opening lines survive verbatim (33→45 `ok`, 13→26 `ctrl`); C3 group N spliced once and `grid_pair`, `div_bracket`, `d2_coeffs`, `p2_action_aff` each defined once, N0a…N4d present; C4a the 4 group-N functions defined exactly once and 18 names assigned; C4 all 18 round-1 helper definitions unchanged; C5 output ≠ input | `BUILD PASS`, rc=0, 0.2 s. POST `verify_349_r2.py` 63,031 B, sha1 `75d0918d4dffaef5121236b955ed74fe0db9a828`, 1219 lines |
| `verify_349_r2.py` | 88 checks and controls in **nine printed groups**: A Moyal truncation, B coefficient extraction, C standard symbol, D Lemma A, E Lemmas B and C, F Lemma D and the resolvent criterion, G the affine separation, H corpus lineage (EXACT string searches on the live appH bytes), and the new round-2 group N. 60 `[PASS]` lines + 28 control lines = 88 | **88 checks/controls run, 0 failures, elapsed 129.5 s, `RESULT: ALL CHECKS AND CONTROLS PASS`**, rc=0, wall 130.9 s |
| `diag_349_e5.py` | Lemma B residual by two independent evaluation routes (EXP and DIR) on a 24^4 grid, box `[-12,12)`, with a WRAP column isolating box truncation | rc=0, wall 86.1 s, `failures 0`. Max EXP-route and DIR-route residual 7.546e-06; **EXP-vs-DIR gap 1.944e-12**, so the residual is a property of the GRID, not of the evaluation. Both `[PASS]` |
| `_probe_n1c.py` | probe-first measurement that set the N1c box, grids and threshold (§5) | used, its numbers recorded in `groupN_349_r2.py`'s comments |
| `groupN_349_r2.py` | the 12 group-N `ok()` sites and 13 `ctrl()` sites, including `div_bracket`, `grid_pair` (cached lambdify, two origins), `d2_coeffs`, `p2_action_aff` | all pass inside `verify_349_r2.py` |

### Reproduction pack

Run from the repository root `C:/Users/redgi/Projects/namcg-lab@gpu`. Every
command is wrapped in `scripts/run_capped.py`; the outer `timeout` is at or below
the 10-minute cap. Expected invariant outputs are given so the gatekeeper can
reproduce mechanically before re-deriving.

```
# Every command is a single line.  Run from the repository root
# C:/Users/redgi/Projects/namcg-lab@gpu, in Git Bash or PowerShell.
# scripts/run_capped.py enforces the 5-minute default / 10-minute maximum and
# prints "run_capped: rc=N wall=Ns"; it exits 124 on a cap.

# 0. payload kit self-test
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore scripts/payload_kit.py selftest
#   expect: SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)

# 1. NEG-guard repair (idempotent)
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/patch_349_r2_neg.py
#   expect: PATCH PASS (no byte moved; already applied); 7x "C1 CTRL OK",
#   3x "C2 CTRL OK", "C2b CTRL OK", "C3 CTRL OK"

# 2. MAJOR-2 fidelity repair (idempotent)
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/fix_major2.py
#   expect: FIX PASS, "0 failure(s)"; in particular
#   "POST LINE pins unchanged: payload 4492-4595, anchor 4596"

# 3. generator
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/make_payload_349_r2.py
#   expect: GENERATOR PASS
#   SRC   1578b8a6d30bd450ba3282d01826ad19cd082b03  5933 B  102 LF  OK
#   INS   40aa39a654a591100ba2af96d098264bdf4ad442  6039 B  104 CRLF
#   "POST arithmetic: 1874194 + 6039 = 1880233  OK; slice-recomputed POST identical"
#   "POST pin OK (a554e2d283fdae93faeba04b584f90852510503b, 1880233 B, 11912 CRLF);
#    payload at POST lines 4492-4595, anchor at POST line 4596"
#   "package guards: 96 (67 req + 7 neg + 22 ban), injected controls fired: 29"
#   "REQ deletion controls: 67/67 fired"
#   "ECTRL-FIRED ban:both-directions-ambiguous"
#   "fixed-length-8 variant on the same 33-byte corruption: MISSED"
#   "generator controls fired : 150" / "generator controls dead  : 0"
#   "LIVE appH untouched: dcab5d3544d8f5c7686ae089a3576b635382bc44  1874194 B  11808 CRLF"

# 4. verify builder
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/make_verify_349_r2.py
#   expect: BUILD PASS; "C2 CTRL OK : all 46 round-1 ok()/ctrl() opening lines
#   survive verbatim"; POST verify_349_r2.py 63031 B sha1 75d0918d... 1219 lines

# 5. the mathematical pack  (~130 s)
python -I -W ignore scripts/run_capped.py --timeout 560 -- python -I -W ignore proposals/349-operator-side-link-state-clause/verify_349_r2.py
#   expect: "checks / controls run : 88", "failures : 0",
#   "RESULT : ALL CHECKS AND CONTROLS PASS"

# 6a. out-of-repo compile certificate  (~40-50 s).
#     Use a FRESH scratch directory name outside the repository; the kit removes
#     it and reports "scratch trees removed: True".
python -I -W ignore scripts/run_capped.py --timeout 560 -- python -I -W ignore scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/cert349r2d" chapters/appH-microscopic-proofs.tex=proposals/349-operator-side-link-state-clause/appH-spliced-349-r2.tex --probe "concentration step" --probe "without witnessing unboundedness" --probe "five points are not a recorded limit" --probe "frozen at a fixed value" --probe "grows without bound whenever" --probe "square integrable near" --probe "PROGRAMME CONDITIONAL"
#   expect: CERT PASS; "a554e2d2... chapters/appH-microscopic-proofs.tex
#   (1880233 B)"; "rc=[0, 0, 0, 0]"; "undefined citations: 0, undefined
#   references: 0, multiply defined: 0"; "Overfull hbox: total 1, > 2.0pt 0,
#   max 0.245pt"; "732 pages"; probes 4/1/1/1/1/1/123;
#   "git diff --check rc=0, 0 lines"; trailing-space control "rc=2 -> FIRED"

# 6b. second certificate, complementary probes  (~40 s)
python -I -W ignore scripts/run_capped.py --timeout 560 -- python -I -W ignore scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/cert349r2e" chapters/appH-microscopic-proofs.tex=proposals/349-operator-side-link-state-clause/appH-spliced-349-r2.tex --probe "derived rather than measured" --probe "five measured ratios" --probe "affine subclass separates" --probe "no higher order appearing" --probe "paragraph leaves Problem" --probe "vanishes identically" --probe "constant-coefficient so"
#   expect: CERT PASS; probes 1/1/1/1/5/21/1

# 7. Lemma B two-route diagnostic  (~86 s)
python -I -W ignore scripts/run_capped.py --timeout 560 -- python -I -W ignore proposals/349-operator-side-link-state-clause/diag_349_e5.py
#   expect: "failures 0"; "max EXP-route residual : 7.546e-06";
#   "[PASS] the two independent evaluation routes agree ... max gap 1.944e-12"
```

**Mechanics-only caveat, stated plainly.** The kit checks mechanics: parameter
coverage, off-default values, byte accounting, compile. Counterexample teeth for
the *mathematics* are my job and are installed as `CTRL FIRED` / `ECTRL-FIRED` /
`REQ deletion controls` lines inside `verify_349_r2.py` and
`make_payload_349_r2.py`; the gatekeeper should re-derive the central identities
rather than trust the green lines.

**Right-margin scan (author directive 2026-11-26).** Both certificates report
`Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` on the 732-page build, so the
insertion adds **no** box wider than 2pt. Source line lengths, measured, not
estimated: the longest payload source line is **98 B**, the `\paragraph{…}`
title (line 1), which LaTeX sets as a run-in heading and breaks; the next
longest are 83 B (line 73, inside a `\[ … \]` display), 81 B (line 70, a
display) and 80 B (lines 3, 4, 6, 20, ordinary text). Every long expression
in the payload is a display, none is set inline. `fix_major2.py` additionally
asserts the four lines it introduces are ≤ 70 B.

**Run logs on disk.** `output_kit_selftest_349_r2.txt`,
`output_patch_349_r2_neg.txt`, `output_fix_major2.txt`,
`output_gen_349_r2.txt`, `output_build_verify_349_r2.txt`,
`output_verify_349_r2.txt`, `output_cert_349_r2.txt`,
`output_cert_349_r2b.txt`, `output_diag_349_e5_r2.txt`.

**Final pins (all re-computed after the last edit).**

| artefact | bytes | sha1 |
|---|---|---|
| `payload_src_349_r2.tex` (SRC) | 5,933 | `1578b8a6d30bd450ba3282d01826ad19cd082b03` |
| `payload_src_349_r2.tex.v1.bak` (superseded draft) | 5,959 | `96f9c49fd9ff186415888394fea9f9413625b3cb` |
| INS (CRLF-normalised, with the blank-line join) | 6,039 | `40aa39a654a591100ba2af96d098264bdf4ad442` |
| PRE = live `chapters/appH-microscopic-proofs.tex` | 1,874,194 | `dcab5d3544d8f5c7686ae089a3576b635382bc44` |
| POST = `appH-spliced-349-r2.tex` | 1,880,233 | `a554e2d283fdae93faeba04b584f90852510503b` |
| `appH-spliced-349-r2.tex.v1.bak` (superseded draft) | 1,880,259 | `98a56ebff53f725256c0e432ec1e38a50e02619d` |
| `make_payload_349_r2.py` | 35,284 | `8271a0bccacafe204f6f88cc81811ed7d8b6b7b8` |
| `make_payload_349_r2.py.v3.bak` (pre-repair) | 34,299 | `c612866f16dee4d263239aed0a0aa37ba785cdd0` |
| `patch_349_r2_neg.py` | 12,313 | `253239a0729e848b3f5630296740c4028cb1c847` |
| `fix_major2.py` | 16,166 | `46f002331631709377329affe791328e7ab5275f` |
| `groupN_349_r2.py` | 21,231 | `28a6268f89730dcbee9556887cdc793e38947af3` |
| `make_verify_349_r2.py` | 9,410 | `71a212fb0bc283c0d1968dfb4c36ea930015301c` |
| `verify_349_r2.py` | 63,031 | `75d0918d4dffaef5121236b955ed74fe0db9a828` |
| `verify_349_r1.py` (pinned input) | 40,959 | `9a420e5717f60f6b2916763a02a58165000f3423` |
| `_probe_n1c.py` | 7,969 | `ea91ceedde8c7480f5040fa513aecc5ba8941778` |
| `diag_349_e5.py` | 8,865 | `25689a0ebc871d21b586d17787e3362f55859784` |

Arithmetic: `1,874,194 + 6,039 = 1,880,233`, **0 deletions**, CRLF 11,808 →
11,912 (+104), anchor PRE line 4492 → POST line 4596, payload at POST lines
**4492–4595**.

---

## Decisions Taken

Routine choices that change no status, priority, completion label, Chapter 17
scope, critical-path set or core assumption. All decided in favour of the
NAMCG infrared derivation and the full-GR (matrix-derived) derivation. No
`RESEARCHER-DECISION` flag was left open.

- **D-R2-1. Adopt the gatekeeper's MAJOR-2 wording over my draft's "carry neither
  direction" phrasing, and BAN the draft phrasing.** Reason: the review records
  that ratio growth *does* entail unboundedness and the payload derives that
  direction two paragraphs earlier, so a sentence whose subject is the *inference*
  is ambiguous at the flagged location. Rejected alternative: keep the draft and
  rely on the clarifying clause "five points are not a recorded limit" to scope
  it — rejected because it leaves the same defect class MAJOR 2 is about, and
  because the gatekeeper's wording is already accepted text. The additive clause
  is kept.
- **D-R2-2. Record N1a2 (`∫P_2φ dy = 0`) as an observation in this proposal only,
  not in the payload.** Reason: widening the declared class is a scope change,
  and the payload's clause is about `P_1` and `D_v`. Rejected alternative: add it
  to the payload — it would enlarge the class without a review request and would
  need its own guard set.
- **D-R2-3. Follow review check 7 / the MINOR-3 *finding*, not the MINOR-3
  *snippet*, on whether `D_v^{(2)}` is constant-coefficient.** Reason: the pack
  proves its coefficients are degree `[1]` (affine), and the snippet's
  "constant-derivative" would assert something the pack disproves. Reported in
  §7.1 rather than absorbed.
- **D-R2-4. State the `L^2` clause without naming `S_0`.** Reason: N1a/N1b prove
  the vanishing for every Schwartz `φ`, so naming `S_0` would import a
  hypothesis the clause does not need. Reported in §7.2.
- **D-R2-5. Set the N1c threshold by probing first** (box `[-8,8)^4`, spacings
  1.0 and 0.5, threshold 1e-4 ≈ 40× the measured worst, two origins, plus a
  monotone-trend control). Reason: MINOR 9's failure class was a tolerance
  justified by a measurement taken on a different grid. Rejected alternative:
  reuse the round-1 box and threshold.
- **D-R2-6. Repair the MAJOR-2 phrasing by script with restore-and-rerun, not by
  in-place editing.** Reason: the first run of `fix_major2.py` failed on my own
  arithmetic *check* after having already written both files; restoring from the
  backups and re-running clean gives an auditable trail draft → repair → final,
  and proves the repair is reproducible from the pinned draft.
- **D-R2-7. Add a BAN guard for the draft phrasing rather than relying on the
  sha1 pin alone.** Reason: item-117 lesson — a pin detects *any* change, a guard
  detects *this* regression and names it. Its injected control fires.
- **D-R2-8. Withdraw round-1 decision D6's tolerance justification** (MINOR 9).
  Reason: the retained `t = 4` residual is 2.51e-11, so 1e-9 would pass; the
  7.55e-06 figure belongs to the excluded `t = 6`. No manuscript effect; the
  round-2 diagnostic threshold is 1e-4 and is stated as such.
- **D-R2-9. Do not reconstruct the round-1 vacuous-F5 intermediate.** MINOR 10
  asked for none; the round-2 discipline (every in-place edit backed up with both
  hashes) is what discharges it going forward.
- **D-R2-10. Leave `_explore_n.py` deleted.** It was a scratch probe superseded
  by `_probe_n1c.py` and verify group N; keeping a superseded probe in the folder
  would invite the gatekeeper to re-run a script whose thresholds were never
  probe-set.

---

## Milestone assessment

**None. Routine.** No `MILESTONE.md` trigger applies.

Reasons, stated so the gatekeeper can check them: no critical-path problem's
original target is derived; the package derives operator-side identities within a
named class and one explicit hypothesis, and it removes **one route** inside
Problem A's state clause while leaving the state clause open; no missing step of
the head edge `A.beyond-first-order-algebra-all-orders` is closed; no gap is
minted or retired in `reports/graph/frontier.yaml`; no definition, assumption or
scope statement in the NAMCG core is changed. The round-2 strengthenings (N1a,
N1b, N3) are real mathematics but they strengthen a *clause of an
unintegrated paragraph*; they do not touch the matrix-to-modular map, which is
the sub-problem the Ledger label names as unproved. Round 1 was assessed the same
way and the gatekeeper agreed (`MILESTONE: none`).

---

## Status-label recommendation

**Re-derived from the current sources this task, not recalled.**

- `chapters/ch17-agenda.tex` L713–718 + the `sec:ch17-done` enumerate at
  L721–751: the *Completed infrared derivation (matrix-derived)* label requires
  **eight** items — Problem A, B, C, **D1**, E, F, **G-derived**, N — and
  "DERIVED means no remaining assumed premise in the claimed chain". G-model and
  G-external expressly do not meet the G item; L354 and L757 keep Problem D OPEN
  and CRITICAL PATH for the scope-limited Presentation-B model.
- `chapters/appH-microscopic-proofs.tex` L15–24 (Ledger label, Problem A) and
  L4149 (348's beyond-first-order closer) carry the same three components.
- `reports/ledger.md` L11309 Counters: `accepted=15`, next free ledger ordinal
  **246**, next proposal ID **349**.

**Affected labels: none.** This package proposes no change to any status,
priority or completion classification, in manuscript text or elsewhere. Problem A
stays **Status OPEN, Priority CRITICAL PATH for the matrix-derived label,
Completion PROGRAMME CONDITIONAL**, and the round-2 payload's closer restates all
three verbatim. The critical-path set is unchanged: A, B, C, D1, E, F, G-derived,
N required; H, I, J optional within their stated scopes.

---

## Author decision needed

**None.**

No core change is proposed. The one assumption round 2 makes explicit — the
scalar reduction of the label-indexed operators — is recorded as a hypothesis of
this paragraph, not as a corpus fact and not as a redesign. If the author later
wants that reduction recorded as integrated text rather than as a paragraph
hypothesis, that is a separate corpus addition for the integrator with its own
review; I have not proposed it and no part of this package depends on it.

Nothing here changes the NAMCG core, makes a critical-path dependency optional, or
introduces a fundamental spacetime or metric. Spacetime stays emergent throughout:
every object is a symbol on the Euclidean section of the constant-`θ_0` Darboux
class, and the `Moyal`/star calculus is the recorded one.

---

## Remaining open step

What would still be needed to close the **original** target (derive
`ass:dictionary`, or re-derive the other critical-path chains without it):

1. **The state clause beyond the affine subclass.** The resolvent series for
   `Q_X` is analysed here only through the relative-boundedness route, which is
   unavailable for the decomposition `P_0 + εP_1 + ε²P_2`. A convergent treatment
   needs either (a) a relative bound established for this pair — which round 1's
   Lemma C rules out for *this* decomposition, so a different decomposition or a
   different norm is required — or (b) the corpus's own bounded-geometry
   relaxation (appH L4473–4475: symbols with bounded derivatives in weighted
   norms), which is **named and left open** and which nothing in this package
   derives.
2. **The general matrix-to-modular map**, the sub-problem of route (b)'s second
   branch that the chains using `def:rhoD`'s algebra need (appH L20–22). Untouched.
3. **The Hilbert space, Weyl map, continuum limit and error at each order in
   `Θ`** (ch17 L400–402), and the **Presentation-A carrier of `Φ^I{}_A`** on
   nonconstant backgrounds with its modular Hamiltonian identified from matrix
   data (ch17 L403–409). Untouched.
4. **The identification sub-problem** and the **centre beyond first order**, both
   expressly denied by the payload's closer.
5. **The Lorentzian section** (Problem E). Not engaged; `no Lorentzian section is
   treated`.

**What this package does move.** Item 1's route-(a) branch is now sharply
bounded: for this decomposition in this norm the relative-boundedness hypothesis
is unavailable, with the hypothesis `D_vφ ≠ 0` carried and the affine subclass
identified as the case where `P_1` *is* `P_0`-bounded. That redirects the search
toward item 1's branch (b) and toward other decompositions or norms — it is a
**conjecture/mechanism**, not a derivation, and it closes nothing.

---

## Special instructions for the gatekeeper

**Scope limits — what must not be asserted from this package.**

1. Do **not** read the bounded negative as closing anything. It rules out one
   route for one decomposition in one norm on one scalar reduction, and it
   establishes no other. The resolvent series beyond the affine subclass is
   **open**.
2. Do **not** read the `L^2` clause as a claim that `T_1` maps *all* Schwartz
   functions into `L^2` unconditionally. N3 shows `P_0^{-1}` alone fails when
   `φ̂(0) ≠ 0`; the clause is about `P_1φ` and `D_vφ`, whose transforms vanish at
   the origin (N1a/N1b).
3. Do **not** read N1a2 (`∫P_2φ dy = 0`) as payload content. It is an observation
   in this proposal only and was deliberately left out (§5, D-R2-2).
4. Do **not** read N1c or the diag E5 numbers as proofs. They are NUM witnesses
   with stated tolerances; the load-bearing statements are the EXACT ones.
5. Do **not** read the scalar reduction as a corpus record. It is a hypothesis
   (N0a proves appH L4199–4201 is label-indexed).
6. Do **not** treat any status, priority or completion label as changed. None is.

**What to re-check first.**

- **The MAJOR-2 fidelity repair (§2).** This is the one place round 2 departs from
  the review's snippet in a way I initiated. Confirm that (i) the payload now
  reads `witness the \(y\)-dependence of the coefficients without witnessing
  unboundedness: five points are not a recorded limit`, (ii) the draft phrase
  `carry neither direction of the unboundedness inference` is absent from the
  payload, (iii) `ban:both-directions-ambiguous` is installed with its injection
  literal and its control fires (`ECTRL-FIRED`), and (iv) the REQ guard
  `s4:not-witnessing-unboundedness` fires its deletion control. If you judge the
  recommended wording to be wrong somewhere, say so; I adopted it precisely to
  avoid re-litigating MAJOR 2.
- **The two internal inconsistencies in `review-r1.md` (§7.1, §7.2).** Both are
  resolved in favour of the verified mathematics. §7.1 is the one that would
  change integrated text if resolved the other way: the MINOR-3 snippet's
  "constant-derivative" is false for `D_v^{(2)}` (degree `[1]`, affine), per the
  review's own finding L118, check 7 L84 and pack N1b2.
- **The `sp.Integer` truncation trap (§9).** `sp.Integer(sp.Rational(1,3)) == 0`
  silently changed a translation vector and produced a 14/16 instead of 16/16
  count. If you re-derive N4c, carry `V` exactly; `N4c-CTRL` reproduces the trap.
- **The two vacuous controls (§9).** The C1 control that tested a transcription
  instead of the artefact, and the N1c control that compared an array with its own
  FFT zero mode. Both are fixed and both fixes have controls. Check that the
  fixes are the ones installed, not the ones described.
- **Pins.** SRC `1578b8a6…` 5,933 B; INS `40aa39a6…` 6,039 B; PRE
  `dcab5d35…` 1,874,194 B; POST `a554e2d2…` 1,880,233 B; anchor PRE line 4492 /
  POST line 4596; payload POST lines 4492–4595. Note that the **round-2 draft**
  pins (`96f9c49f…`, `66e5f49b…`, `98a56ebf…`, 1,880,259 B) are superseded and
  survive only as `.v1.bak` / `.v3.bak`; anything quoting them is quoting the
  draft.
- **The live appH.** `chapters/appH-microscopic-proofs.tex` is 1,874,194 B, sha1
  `dcab5d3544d8f5c7686ae089a3576b635382bc44`, 11,808 CRLF, no BOM — verified at
  the end of this task and asserted inside `make_payload_349_r2.py` §8 and inside
  `fix_major2.py` §5. I wrote nothing into `chapters/`, `bib/`, `reports/`,
  `scripts/`, `.claude/`, `figs/`, `code/`, `agents/` or `MILESTONE.md`, and ran
  no git write command. The working-tree modifications and untracked scripts that
  `git status` shows outside my proposal folder are not mine.
- **Full scan not claimed.** This proposal changes no definition, assumption,
  scope statement or status passage, so the mandatory full scan does not apply;
  the digest was verified entry-by-entry against live bytes instead (30/30 match).