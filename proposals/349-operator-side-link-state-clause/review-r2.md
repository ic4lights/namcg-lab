VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/1

## Verdict

One clause is missing a hypothesis the package's own check already carries, so the fourth statement is false over a subvariety of the declared class; everything else — all three round-1 MAJORs, all ten round-1 MINORs, the pins, the compile, and the mathematics — verifies, and my own round-1 record required four corrections, all in the researcher's favour.

## Source reading

**Digest + targeted reads. No full scan performed**, and I verified the non-necessity rather than accepting the dispatch's assertion.

Digest status: I did not re-run `make_digest.py` (read-only constraint; it writes `scratch/`). `git status --porcelain` is **empty** before and after every command I ran, so `chapters/` and `bib/` are clean and committed at this review; the author has merged the prior integrations. Protocol 3(c) does not fire — the payload is additive and I verified that at the byte level rather than assuming it (below). Protocol 3(a): round 1 pinned the next literal 5-item boundary at ordinal 248 against proposed ordinal 246; round 2 integrates nothing. Protocol 3(d): the tree is clean, not dirty.

Read in full this round: `payload_src_349_r2.tex` (103 lines), `payload_src_349_r1.tex` (for the clause-by-clause r1→r2 diff), `proposal-r2.md` §7 L457–504, §8 L506–522, §9 L524–551, §10, the reproduction pack L795–874, the pins table, the claim-classification table, the special instructions; `review-r1.md` findings L108–132, the BREAKTHROUGH reasoning L170–174, the ranked relaxations L153–162, the corrected snippets L176–239; `verify_349_r2.py` header/CLASS note, core definitions, groups A–H including group G verbatim (L774–812) and group H's byte-string table (L836–850); `groupN_349_r2.py`; `make_payload_349_r2.py` BAN list; `fix_major2.py` L80–149 and tail; `patch_349_r2_neg.py` control literals; `output_fix_major2.txt`, `output_verify_349_r2.txt`, `output_patch_349_r2_neg.txt`; `MILESTONE.md`.

Corpus passages read or re-read live: `chapters/appH-microscopic-proofs.tex` L15–24 (ledger label), L2290, L4190–4206, L4285–4291, L4366–4427, L4427–4434, L4441–4446, L4453–4475, L4488–4492; `chapters/ch17-agenda.tex` L385–390, L400–409.

**No file was unreadable.** Nothing in the repository was written by me: `git status --porcelain` is empty after all runs, and the generator's own check confirms `LIVE appH untouched: dcab5d3544d8f5c7686ae089a3576b635382bc44  1874194 B  11808 CRLF`. My throwaway scripts live in `/tmp/gk349/`; my capped re-run output is `proposals/349-operator-side-link-state-clause/_gk_rerun_verify.txt`.

## Claim under review

**Round-2 payload** (`payload_src_349_r2.tex`, 5,933 B, sha1 `1578b8a6d30bd450ba3282d01826ad19cd082b03`), to be spliced before the two-line anchor at `chapters/appH-microscopic-proofs.tex` L4492. Four statements in one declared class:

1. **S1** the Moyal commutator truncates exactly for \(\deg a\le2\): \([a^l,\phi]_\star=\mathrm i\theta_0^{mn}(\partial_ma^l)(\partial_n\phi)\), and \([y^l,\phi]_\star=\mathrm i\theta_0^{ln}\partial_n\phi\) on the whole symbol algebra; failure at cubic degree.
2. **S2** the **concentration step**: with \(\phi_t(y)=\phi(y-tv)\) and \(D_v=\sum_{bn}(\partial_vq_{bn})\partial_b\partial_n+\sum_b(\partial_vr_b)\partial_b\), *exactly* \(P_1\phi_t=(P_1\phi+tD_v\phi)_t\); hence \(\|P_1\phi_t\|\ge t\|D_v\phi\|-\|P_1\phi\|\) and \(P_1\) unbounded whenever \(D_v\phi\ne0\).
3. **S3** the obstruction sits on the composition: \(T_1\phi_t=(T_1\phi+tP_0^{-1}D_v\phi)_t\) as an \(L^2\) identity; \(T_1\) unbounded on the zero-mode subspace whenever \(D_v\phi\ne0\); no finite relative bound; and \(P_2\phi_t=(P_2\phi+tD_v^{(2)}\phi+\tfrac{t^2}{2}Q_{vv}\phi)_t\) with \(Q_{vv}\) constant-coefficient.
4. **S4** the affine subclass separates the two conclusions: \(P_1\) unbounded via \(k^TM_1k\) while \(T_1=\pi_1(k)/L(k)\) is bounded and \(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) is available; the five measured ratios witness \(y\)-dependence, not unboundedness.

**Original target.** Problem A, the infrared dictionary. Verbatim from the problem-ledger appendix (`chapters/appH-microscopic-proofs.tex` L16–18), with its scope qualifier intact:

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it. Neither is achieved; … A scope-limited Presentation-B model may retain
> Assumption~\ref{ass:dictionary} and claims no derivation from the
> matrix model.

*Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.* Unchanged by this proposal, and the payload's closer (lines 102–103) restates it exactly: "This operator-side paragraph leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its completion PROGRAMME CONDITIONAL." No normalization of the qualifier, no label change. `chapters/ch17-agenda.tex` L387–388 agrees (`\emph{OPEN; CRITICAL PATH for the matrix-derived label.}`) and L400–409 still says "neither step derives Assumption~\ref{ass:dictionary}".

The head edge is `A.beyond-first-order-algebra-all-orders`, route (b) sub-problem 1: the operator-side link of the state clause. This proposal supplies neither `ass:dictionary` nor a critical-path derivation; it is an important sub-lemma plus a bounded negative.

## Checks performed

**Reproduction pack, re-run by me, every command hard-capped.** All nine steps executed through `scripts/run_capped.py`:

| step | result |
|---|---|
| 0 `payload_kit.py selftest` | PASS, 23 positive controls fired |
| 1 `patch_349_r2_neg.py` | PASS, no byte moved; **7×** `C1 CTRL OK`, **3×** `C2 CTRL OK`, `C2b`, `C3` — matching the pack's expectation *and* the recorded run line for line |
| 2 `fix_major2.py` | **MISMATCH** — `AssertionError` from its own step-0 backup guard, rc=1. See MINOR 1 |
| 3 `make_payload_349_r2.py` | GENERATOR PASS; SRC `1578b8a6…` 5933 B 102 LF; INS `40aa39a6…` 6039 B 104 CRLF; POST arithmetic \(1874194+6039=1880233\); 96 guards (67 req + 7 neg + 22 ban), 29 injected controls, 67/67 REQ deletion controls, 150 controls fired / **0 dead**; `ECTRL-FIRED ban:both-directions-ambiguous`; fixed-length-8 duplication variant MISSED the 33-byte corruption (the varying-span guard has teeth); LIVE appH untouched |
| 4 `make_verify_349_r2.py` | BUILD PASS; rebuilt `verify_349_r2.py` to **exactly** the pinned `75d0918d…` 63031 B 1219 lines; all 46 round-1 `ok()`/`ctrl()` opening lines survive verbatim |
| 5 `verify_349_r2.py` | 88 checks/controls, **0 failures**, ALL PASS (119 s). My re-run diffed against `output_verify_349_r2.txt`: **identical except five wall-clock timings** |
| 6a `payload_kit.py cert` (7 probes) | **CERT PASS**, rc=[0,0,0,0], 0 undefined citations, 0 undefined references, 0 multiply defined, Overfull total 1 / **>2.0pt 0** / max **0.245pt**, 732 pages, probes 4/1/1/1/1/1/123, `git diff --check` rc=0, trailing-space control **FIRED**, scratch trees removed |
| 6b `payload_kit.py cert` (complementary probes) | **CERT PASS**, same POST hash `a554e2d2…` 1880233 B, probes **1/1/1/1/5/21/1** exactly as the pack predicts |
| 7 `diag_349_e5.py` | failures 0; EXP-route max residual 7.546e-06 (excluded \(t=6\)); two-route gap 1.944e-12 |

**Byte-level splice, re-derived independently of the generator.** PRE `dcab5d35…` 1,874,194 B; INS 6,039 B `40aa39a6…`; POST `a554e2d2…` 1,880,233 B; \(1{,}874{,}194+6{,}039=1{,}880{,}233\) ✓. SRC CRLF form 6,035 B + the 4-byte CRLF-CRLF tail = 6,039 ✓. INS lands at POST byte 594713 = POST line 4492 ✓. **Deleting POST lines 4492–4595 reproduces PRE byte-for-byte** — a pure insert; no integrated text is silently edited. The two-line anchor occurs exactly once in PRE and once in POST; the one-line form occurs 9 times in PRE, so the two-line anchor is necessary ✓. CRLF 11,808 → 11,912 (+104) ✓.

**Independent re-derivation, on my own witnesses, not the pack's.** Four scripts of my own, all capped:

- `indep1.py` — random rational dressing, **my** weights, label frozen at \(k=1\) (not the pack's 3), **my** \(v\) and \(t\) including negative \(t\), 5 fields. Degrees: \(\deg q_1=[1]\), \(\deg r_1=[0]\), \(s_1=0\); \(\deg q_2=[2]\), \(\deg r_2=[1]\), \(s_2=0\). Extraction faithful (residual 0). **Lemma A exact on 0/15 failures**, unshifted form nonzero 12/15. **Lemma D exact on 0/15.** \(D_v^{(2)}\) degrees **[0,1] — affine, not constant**. \(Q_{vv}\) degree [0], 16/16 nonzero. Brackets \(B[P_1]=B[D_v]=B[D_v^{(2)}]=B[P_2]=0\). Moyal truncation exact on my quadratic dressing, cubic control nonzero 4/4. \([y^l,\phi]_\star\) exact on a degree-7 field. Raw-Moyal \(\mathrm{ad}^2\) vs \(k^TK_wk\) residual 0. \(\theta_0^2=-I\).
- `indep2.py` — **degenerate dressing families**, to test MINOR 2's disambiguation and the unscoped "affine" at payload line 34. On the one-coordinate family \(\deg q_1=[-1,1]\) and \(\deg r_1=[-1,0]\): some coefficients **vanish**, so the *order* can drop below 2 — "exactly second-order" would have been false, and "no higher order appearing" is the correct descriptor ✓. Across all four nontrivial families (one-coordinate, rank-1, random dense, plus a trivial \(a\equiv0\) member): \(\deg q_1\le1\), \(\deg r_1\le0\), \(s_1=0\), \(\deg q_2\le2\), \(\deg r_2\le1\), \(s_2=0\) **over the whole declared class**, so payload line 34's unscoped "because the coefficients of \(P_1\) are affine" is safe. Frozen-label independence checked at \(KK=0,1,2,3\): identical degree structure at every label ✓.
- `indep3.py` — a **genuinely affine** dressing (my first attempt was invalid: the pack-style builder quadratizes its input, so my "affine" family came out degree 2; I discarded it and rebuilt). With \(a^l=\sum_m c^l_my^m+d^l\): \(\deg q_1=[0]\), \(r_1\equiv0\), \(s_1=0\); \(\deg q_2=[0]\), \(r_2\equiv0\), \(s_2=0\) — \(P_2\) constant-coefficient ✓; **\(Q_{vv}\) 0/16, \(D_v\) 0/16, \(D_v^{(2)}\) 0/16, all identically zero** ✓; \(\pi_1(k)\) degree 2 homogeneous ✓; and **\(\pi_1-k^TM_1k\) residual exactly 0** with \(M_1=\theta_0^T(Da^TW+W\,Da)\theta_0\), \(W=\mathrm{diag}(w)\) ✓ — reproducing appH L4394/L4398 and pack G1 on my own dressing.
- `indep4.py` — the **counterexample** behind MAJOR 1 below.

**§9's three controls probed for teeth** (the dispatch asked for this in the spirit of the round-1 vacuous-guard probe):

1. *Control must test the artefact.* `patch_349_r2_neg.py` now slices and `exec`s the NEG table **out of the edited generator** and asserts, for each of 7 entries, that the regex matches the round-1 bytes, matches its own literal, and is **absent from round 2**. I re-ran it: 7× `C1 CTRL OK`, identical to the recorded run. The four literals include `neg:no-relative-bound-unqualified` = `grows without bound: \(P_1\) admits no` and `neg:exactly-second-order` = `exactly second-order differential` — so MAJOR 3's and MINOR 2's banned strings are **mechanically confirmed absent** from the round-2 payload ✓.
2. *`bool(True)`-style and self-comparison controls are vacuous.* `grid_pair` evaluates the same grid at `off = 0.0` **and** `off = spacing/2.0`. I confirmed the two routes are **not** algebraically identical: on the \(S_0\) witness they differ by 3.847e-07 (relative) / 7.694e-07 (route); on the bare Gaussian by 1.000e+00 / 4.280e-08. The comparison can fail ✓. `N1c-CTRL2` reports the real bound ≤5.2e-06, and that number is **sourced** — `output_verify_349_r2.txt` L100 and `proposal-r2.md` L410, classified "NUM witness only" at L588 ✓.
3. *The sympy coercion trap.* I reproduced `sp.Integer(sp.Rational(1,3)) == 0` → `True`, confirming the truncation \(V=(1/3,-1/2,2/5,1)\mapsto(0,0,0,1)\). I then checked that the trap is caught by the check itself, not only by the control: on my generic quadratic \(q^{(2)}\) the truncated vector gives **0/16** nonzero where the exact vector gives **16/16**, so `N4c`'s own `nz == 16` assertion fails ✓. `N4c-CTRL` reproduces the truncation so it cannot return silently ✓. `N4c` also tests **two** translation vectors, \(v=(1/3,-1/2,2/5,1)\) and \(v=(1,1,-1,1)\) — off-default coverage ✓.

**Rule 7 digit scan.** 83 digit runs across the payload; the only digits are 0, 1, 2, 3, all structural (\(\theta_0\), \(\xi=1\), \(\deg a\le2\), \(n\ge3\), \(n=3\), subscripts 0/1/2, \(t^2/2\)). **No measured number enters the payload.** The word "five" is sourced from appH L4471 ("for \(n=1,\dots,5\)"). Hygiene: 0 `\label`, only `ass:dictionary` and `def:rhoD` as `\ref`s (both resolve — the compiler reports 0 undefined references), 0 `\cite`, displays 6/6, inlines 78/78, all short.

**Notation cross-check against the corpus above the anchor.** \(M_1\) recorded at appH L4394 ✓; \(L(k)=k^TK_wk\) at L4398 ✓; \(\pi_1\) at L4429 and L4438 ✓; \(S_1,S_2,\lambda_{\min}(K_w)\) in the criterion display at L4432 ✓; \(Da\) at L4376–4378 and L4394 ✓. \(Q_{vv}\) and \(D_v\) have **0** occurrences in the whole corpus, so both are new and both are defined inside the payload (lines 30–33 and 73) ✓. No undefined notation. (Pre-existing, out of scope, no action: appH L4429 writes the scale-invariance variable as \(\nu\) in the formula but "scale invariant in \(k\)" in prose; the payload's uniform \(k\) is consistent with L4398.)

**Corpus consistency.** The ledger label L15–24 quoted in the proposal matches live verbatim ✓. ch17 L387–388 and L400–409 match ✓. The seven existing per-paragraph closers are exactly L3779, L3840, L3883, L3924, L4149, L4363, L4489, so the payload's "This operator-side paragraph" matches the convention ✓. appH L4441–4446 ("The criterion is sufficient, not necessary") supports payload lines 75–76 ✓. appH L4469–4472 (ratios 16.8→65.9 vs 2.83 constant, "so \(P_1\) is unbounded on \(L^2\) and the operator-norm Neumann criterion is unavailable") is **not** contradicted by the round-2 wording ✓. appH L4473–4475 (bounded-geometry relaxation) is left open by payload line 101 ✓.

**Right margin.** My own `cert` runs: Overfull total 1, **>2.0pt 0**, max **0.245pt**, 732 pages, against the recorded baseline. The payload introduces no margin breach ✓.

**Not verified by me:** the corpus's measured numbers (16.8→65.9, 2.83, \(t=0.7,\epsilon=1\Rightarrow1.89\), \(r^*=1/0.7\)) are corpus records I did not re-measure — and the payload carries none of them. No literature was consulted: the payload cites nothing, so `citecheck.py` had no entry to run; I claim no citation check.

## Findings

### MAJOR 1 — one required revision

**Location:** `payload_src_349_r2.tex` lines 78–80 (S4, first clause) and lines 87–89 (S4, the ratio clause).

**Finding:** "There \(P_1\) acts as the degree-two homogeneous multiplier \(k^{T}M_1k\), hence is unbounded on \(L^2\)" states the unboundedness over "the affine subclass" without the hypothesis \(M_1\ne0\). The inference "degree-two homogeneous multiplier ⇒ unbounded" holds only for a **nonzero** multiplier. The declared class at lines 4–8 ("a dressing \(a\) of degree at most two in the chart coordinate \(y\)") includes affine dressings, and \(M_1=\theta_0^T(Da^Tw+w\,Da)\theta_0\) vanishes on the 6-parameter subvariety \(\{Da:\ Da^Tw+w\,Da=0\}\) (equivalently \(WDa\) antisymmetric, since \(W=\mathrm{diag}(w)\) is symmetric), which contains \(Da=0\). On that subvariety \(\pi_1\equiv0\) and \(P_1\equiv0\), which is bounded.

**Reason.** I constructed an explicit member rather than arguing abstractly (`indep4.py`, with the pack's own weights \(w=(5/3,2,11/4,2/3)\)): take \(B\) antisymmetric with \(B_{01}=1,\ B_{10}=-1\) and \(Da=W^{-1}B\), giving \(Da_{01}=3/5\), \(Da_{10}=-1/2\), all other entries zero — a **non-constant** affine dressing, \(\deg a^0=\deg a^1=1\), \(a^2,a^3\) constant. Verified exactly: \(Da^TW+W\,Da=0\) on all 16 entries; \(M_1\) **0/16** nonzero; and building \(P_1\) from the full Moyal product, **\(q_1\equiv0\), \(r_1\equiv0\), \(s_1=0\), so \(P_1\) is identically zero and bounded on \(L^2\)**.

This is the same species as round-1 MAJOR 3, which I graded MAJOR on the ground that "the declared class includes the affine subclass, and there \(D_v\equiv0\) … so line 58's 'no finite relative bound' is also false over the declared class." Consistency with my own frozen review requires the same grade here. The mitigating factors are real and I state them: the failure set is measure-zero and needs an explicit construction to exhibit; nothing in the paragraph's logic uses it (on that family \(T_1\equiv0\) is bounded and the criterion \(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) holds trivially with \(S_1=0\), so S4's *separation* conclusion is unaffected); the corpus at appH L4392–4399 records only the formula and does not assert unboundedness there; and **the sentence is byte-identical to round 1**, which I accepted without flagging it. This is a late gatekeeper-side find, not a researcher regression.

The decisive point is that **the package's own check already carries the hypothesis**: pack G2 (`verify_349_r2.py` L793–797) reads "the affine \(P_1\) multiplier \(k^TM_1k\) is homogeneous of degree 2 and **NONZERO** (%d/16 entries of \(M_1\) nonzero), so \(\sup_k|m(k)|=\infty\): \(P_1\) is UNBOUNDED on \(L^2\) inside the affine subclass", asserted with `nzM1 > 0`, and the recorded run reports "NONZERO (14/16 entries of \(M_1\) nonzero)". The payload is therefore *weaker than its own verified statement*. That also makes the fix a wording alignment, not new physics — and the payload's own standard is to carry such hypotheses explicitly at four other locations (lines 41, 46, 60, 63–64, 74), so the omission is an internal inconsistency in hypothesis-carrying.

**Required action.** Carry \(M_1\ne0\) at **both** locations, as round-1 MAJOR 3's required action did. Exact text in the Corrected snippet section. No new physics, no new assumption: \(M_1\ne0\) is the pack's own `nzM1 > 0` and appH L4394's recorded object.

### MINOR 1 — reproduction-pack step 2 is not reproducible as printed

**Location:** `proposal-r2.md` L815–823 (pack step 2) and L74–75.

**Finding:** Step 2 is labelled "(idempotent)" with expected output "`FIX PASS`, '0 failure(s)'; in particular 'POST LINE pins unchanged: payload 4492-4595, anchor 4596'". Re-running it on the delivered tree gives `AssertionError: a DIFFERENT backup already exists: payload_src_349_r2.tex.v1.bak (96f9c49f…) vs payload_src_349_r2.tex (1578b8a6…)`, rc=1. `fix_major2.py` contains no "idempotent", "already applied" or "FIX PASS" re-entry branch: it is a **one-shot** repair whose step-0 guard deliberately refuses to clobber an auditable `.vN.bak` with different bytes. Its recorded run (`output_fix_major2.txt` L2, L4) shows that when it *was* run, `payload_src_349_r2.tex` was still the pre-fix draft `96f9c49f…`; the fix then produced `1578b8a6…`. The correct re-run procedure — "restored both files from their backups and re-ran clean" — is described at `proposal-r2.md` L310–311 but omitted from the pack.

**Reason it is MINOR and not blocking, stated explicitly so the orchestrator can overrule.** My standing rule records a pack mismatch as blocking. I judged this one non-blocking because it is a mislabelled *historical repair*, not a check on the delivered artefact: the guard asserted **before** writing (`git status` clean, every hash unchanged), and every load-bearing pin reproduces exactly — step 3 rebuilds SRC/INS/POST from the delivered source, step 4 rebuilds `verify_349_r2.py` to the identical sha1, steps 5/6a/6b/7 reproduce the recorded outputs, and the script's own final checks ("new INS does not contain the banned phrase", "LIVE appH STILL untouched") are assertions about the *result*, which I verified directly. Both superseded hashes are documented at L364 and L898, so the audit trail is intact. No mathematical claim, pin, spliced byte or manuscript sentence depends on step 2.

**Required action:** none for integration. If the proposal is resubmitted, relabel step 2 as one-shot and state the restore-first precondition, so a later gatekeeper does not read rc=1 as a broken package.

### MINOR 2 — observation, no action

`proposal-r2.md` §9's header reads "**Two** verification defects of my own" over **three** bullets (L529, L540, L546). Readable as "two verification defects plus one code defect caught by a control", and the dispatch itself counts three. Proposal-side only; no manuscript effect. **Required action: none.**

### Surfaced to the author, not a finding against this package

- **appH L4464–4468 composition-symbol gap: status mitigated, not closed.** Round 1 recorded that the payload "makes [the scalar reduction] explicit but points at the wrong place (MAJOR 1)". Round 2's lines 6–7 now say "the reduction of the label-indexed operators recorded above to a single scalar field, with that index frozen at a fixed value", and the label-indexed operators **are** recorded above at appH L4199–4201, so the pointer is now correct and the `ban:label-index-used-above` guard prevents the old phrasing from returning. L4464–4468 itself is unchanged and still silent on the reduction; after integration the explicitness sits one paragraph later. Per the dispatch this is out of scope and round 2 does not change its status materially, so I raise no finding.
- **Pre-existing corpus notation drift** at appH L4429 (\(\nu\) in the formula, "\(k\)" in the prose). Not touched by this proposal.

## Adjudication of items 7.1–7.4

The dispatch's self-precedent applies: **a mis-citation in a frozen review is reported, not defended.** All four items are decided in the researcher's favour, and three of them require my round-1 record to be corrected. `PRIOR-CLAIM-ERROR` is **not** raised: no merged or integrated claim is wrong, and a review is not merged text. But the researcher was right to have followed the finding over the snippet, and had they followed my snippet literally, a **false claim** would have entered the manuscript.

**7.1 — CONFIRMED. My record is wrong; the payload is right.** `review-r1.md` L118 (MINOR 3's finding) and L84 (my check 7) both say \(D_v^{(2)}\)'s coefficients are degree [1], "affine, **not** constant"; my corrected snippet at L235 said to insert "the analogous **constant-derivative** operator built from the coefficients of \(P_2\)". These contradict each other, and the snippet is the false one. My independent re-derivation settles it: on a quadratic dressing the \(q\)-part of \(D_v^{(2)}\) has degree **[1]** (`indep2.py`: "D_v^(2) q-part degrees: [1] -> AFFINE (degree 1), NOT constant: the round-1 snippet's 'constant-derivative' would be FALSE"), with the \(r\)-part degree [0] — which is why my earlier combined run printed [0,1]. The cause is structural: \(\partial_v\) of a degree-2 coefficient is degree 1. The payload's wording is correct on both counts — line 72 says "\(D_v^{(2)}\) is the operator \(D_v\) built from the coefficients of \(P_2\)" with no constancy claim, and "constant-coefficient" at lines 73–74 attaches only to \(Q_{vv}=\sum_{bn}(\partial_v^2q^{(2)}_{bn})\partial_b\partial_n\), which I verified is degree **[0]** and 16/16 nonzero on a quadratic dressing and 0/16 on the affine subclass. Pack N1b2 agrees EXACT and cites "review check 7" by name. **Correction to my record: L235's snippet is withdrawn as false.** The phrase recurs nowhere else in `review-r1.md`.

**7.2 — CONFIRMED. My snippet was weaker than what is proved.** L237 suggested "Both \(P_1\phi\) and \(D_v\phi\) have vanishing integral **on \(S_0\)**". Pack N1a proves the divergence bracket \(B[P_1]=\sum_{bn}\partial_b\partial_nq_{1bn}-\sum_b\partial_br_{1b}+s_1\) is the **zero polynomial** (residual 0), so \(\int P_1\phi\,dy=0\) for **every** Schwartz \(\phi\) and the hypothesis \(\int\phi=0\) is never used; N1b does the same for \(D_v\). I confirmed this independently on my own dressing: \(B[P_1]=B[D_v]=B[D_v^{(2)}]=B[P_2]=0\). The payload's unscoped wording (lines 57–58) is therefore the stronger and correct fact, and it does not silently import a hypothesis it does not need. Pack N1a2 goes further (\(B[P_2]=0\) too) and is deliberately **not** claimed in the payload — "RECORDED AS AN OBSERVATION ONLY … because widening the declared class is a scope change" — which is the right discipline and which I verified the payload respects (line 58 names only \(P_1\phi\) and \(D_v\phi\)). **Correction to my record: L237's snippet is withdrawn as unnecessarily scoped.** My check 10 (L87) reached the same conclusion through \(S_0\) and is not wrong, only weaker; the payload's L58 clause is what should be read as the result.

**7.3 — CONFIRMED honest, and my round-1 MINOR 9 stands.** The researcher withdraws round-1 D6's justification. I re-ran the diagnostic: the retained \(t=4\) residual is **2.506e-11** (EXP route) / 2.501e-11 (DIR route), well below 1e-9, so a 1e-9 threshold **would pass** on the retained grid; the 7.546e-06 figure belongs to the **excluded** \(t=6\). D6's reasoning was therefore muddled exactly as I said, and the 1e-8 is a conservative leftover. Two things make this non-issue rather than a mere documentation point: (i) **nothing in the payload depends on D6** — my digit scan shows the payload carries no measured number at all; (ii) the discipline D6 lacked is now applied where it matters, the round-2 N1c threshold having been set *after* measuring (`_probe_n1c.py`), at ≈40× the measured worst, with a monotone-trend control (`N1c-CTRL`: halving the spacing moves the \(D_v\phi\) residual from 2.6e-06 to 3.1e-12, a factor 8e+05) and a second grid refinement. **No correction to my record; MINOR 9 is discharged.**

**7.4 — CONFIRMED. My record is wrong at three places.** MINOR 1 (L114) cited appH **L2290**, **L4290** and **L4460–4462** for the \(\deg a\le2\) truncation. I re-read all three live:
- **L2290 verifies exactly**: "In the same calculus \(\mathrm{ad}^X_\mu f=\sigma^\mu\star f-f\star\sigma^\mu\) is \(\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\,\partial_\beta f\) exactly for \(\sigma^\mu\) of degree at most \(2\), and each term of its Moyal expansion is a differential operator in general." ✓
- **L4460–4462 verifies exactly**: "quadratic in \(y\) -- the identity extends to quadratic \(a\), its \(n=2\) Moyal term cancelling by relabelling, and failing at cubic degree, the \(n=3\) term surviving --". ✓
- **L4290 does NOT verify.** It reads "at every order in \(\epsilon\) and with no remainder." — the tail of the **slice-clause** display at L4285–4289, \([z^a,\mathsf{\Pi}_b]=i\,\delta_{ab}\), \([\mathsf{\Pi}_a,\mathsf{\Pi}_b]=0\). That is a statement about the slice CCR, not the Moyal truncation. The researcher's diagnosis is exactly right, and their note on the drift class ("a line number quoted from a frontier record rather than re-read") is the right lesson.

MINOR 1's substance is unaffected — the truncation is recorded twice (L2290 and L4460–4462), so deleting "Four statements are new." discharges it, and that is what round 2 does (line 8 now ends "…vanishes at the origin.", with no novelty claim, and `ban:`/`neg:` guards plus the 22-entry BAN list prevent it returning). **Correction to my record: the "L4290" citation must be struck at L114, L140 and L197.** Two of the three records I relied on verify; one does not, and it should not have been carried.

**§8's retraction — CONFIRMED correct, and I withdraw nothing.** The researcher suspected my check-10 parenthetical `|k|^2/(c|k|^2)^2=|k|^{-2}` was "arithmetically sloppy", then retracted. The retraction is right and my parenthetical stands: read as \(|\hat g|^2/L^2\) with \(\hat g=O(|k|)\) (the \(\alpha=1\) case the vanishing integral supplies) and \(L=c|k|^2\), it gives \(|k|^{-2}/c^2\), and \(\int|k|^{-2}d^4k=2\pi^2\int r\,dr\) converges at the origin. Pack N2 reproduces it independently: \(\int_0^1r^{2\alpha-1}dr=\{1/2,\,1/3,\,1/4,\,1/6\}\) for \(\alpha=1/2,1,3/2,2,3\), all finite, with the note "Review check 10's \(\alpha=1\) value 1/2 is reproduced". **No contradiction may be reported on this point and none is.** The researcher also correctly reports that they found no contradiction with my review's mathematics, and that the two genuine inconsistencies are inside `review-r1.md` itself.

**The BREAKTHROUGH mis-dating — CONFIRMED, reported not defended.** `review-r1.md` L172 reason (i) reads "the 2026-10-15 directive excludes bounded no-go results". That attribution is wrong on two counts. The **2026-10-15** directive (and `run-cycle.md` step 2a, L131: "a bounded no-go still never marks a target dead") is the one that obliges me to *list and rank relaxations after a no-go* — which is why L153's ranking cites it correctly. The **2026-11-20** derivation-first directive (`CLAUDE.md` L55) is the one about deprioritizing packages whose headline extends a bounded no-go; it is a dispatch-priority rule, not an exclusion from BREAKTHROUGH. The actual basis for excluding bounded no-go results is my standing BREAKTHROUGH definition: "Routine sharpenings, corrections, conditional reductions and bounded no-go results are not breakthroughs."

**The conclusion is unchanged and does not depend on the mis-dating**, because reasons (ii) and (iii) stand on their own: Lemma A is a sub-lemma closing a gap inside an already-integrated bounded positive (348, ordinal 245), not a derivation of a critical-path step; the resolvent series beyond the affine subclass is still not derived; `ass:dictionary` is derived nowhere; and MILESTONE trigger 1 requires deriving an important *remaining* step. **Correction to my record: L172 reason (i) is re-anchored to the BREAKTHROUGH definition, with the 2026-11-20 directive noted as a separate deprioritization rule.** L153's citation of 2026-10-15 is correct and stays.

## Scope of what is established

**DERIVED within the declared class** (constant-\(\theta_0\) Darboux class, Euclidean section, weights \(w>0\), \(\xi=1\), dressing \(a\) of degree at most two in \(y\), the scalar reduction with the label index frozen at a fixed value, symbols with \(\hat\phi(0)=0\), unweighted \(L^2(\mathbb R^4,dy)\), the decomposition \(P_X=P_0+\epsilon P_1+\epsilon^2P_2\) with \(P_0=\sum_lw_l\,\mathrm{ad}^2_{y^l}\) as free part, and — as restored by round-1 MAJOR 3 and now carried at both locations — \(D_v\phi\ne0\) for the chosen \(v\)):

- the exact Moyal truncation for \(\deg a\le2\) and its failure at cubic degree (S1);
- the translation identity \(P_1\phi_t=(P_1\phi+tD_v\phi)_t\) **exactly**, with no inequality beyond the triangle inequality, and the falsity of the unshifted form whenever \(D_v\phi\) is non-constant (S2, Lemma A);
- \(P_1\) unbounded on \(L^2\) whenever \(D_v\phi\ne0\), at a rate linear in \(t\) (S2);
- \(T_1\phi_t=(T_1\phi+tP_0^{-1}D_v\phi)_t\) as an \(L^2\) identity, not merely formal, because \(\int P_1\phi=\int D_v\phi=0\) for **every** Schwartz \(\phi\) (S3, Lemma B — strengthened beyond my round-1 record per 7.2);
- \(T_1\) unbounded on the zero-mode subspace whenever \(D_v\phi\ne0\); \(P_0\phi_t=(P_0\phi)_t\) freezes the denominator; \(P_1\) admits no finite relative bound (S3, Lemma C);
- \(P_2\phi_t=(P_2\phi+tD_v^{(2)}\phi+\tfrac{t^2}{2}Q_{vv}\phi)_t\) with \(D_v^{(2)}\) affine-coefficient and \(Q_{vv}\) constant-coefficient (S3, Lemma D);
- the affine separation: \(P_1\) unbounded via \(k^TM_1k\) **on the members with \(M_1\ne0\)** (this qualifier is the one revision I require), \(T_1=\pi_1/L\) bounded, \(P_2\) constant-coefficient so \(Q_{vv}\equiv0\), and the criterion available (S4).

**Bounded negative.** Within the class above, the analytic-perturbation relative-boundedness hypothesis is unavailable **for this decomposition**, and the operator-norm Neumann criterion fails for every \(\epsilon\ne0\) whenever \(Q_{vv}\phi\ne0\). **This closes nothing** (hard rule 3): it is a bounded no-go about one decomposition in one norm, and the payload's own lines 100–101 say it "rules out one route to the resolvent series and establishes no other; the bounded-geometry relaxation named above remains open." **The class of the no-go is exactly the declared class above**; it is not a statement about arbitrary dressings, arbitrary norms, arbitrary decompositions or arbitrary topologies.

**CONDITIONAL / not derived:** every statement beyond the affine subclass; the availability of \(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\), which rests on the corpus at appH L4428–4440 and not on 349; the resolvent-series convergence beyond the affine subclass; the identification sub-problem; the Presentation-A algebra as an operator algebra; the reduced state and modular Hamiltonian of Definition~\ref{def:rhoD}; extension of the centre beyond first order; any Lorentzian section; and **Assumption~\ref{ass:dictionary}, derived nowhere**.

**Status.** Problem A remains **OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.** No label, priority or completion classification is proposed, and none is changed. The scalar reduction is correctly recorded in round 2 as a hypothesis of the paragraph rather than as a corpus record, which is what round 1's MAJOR 1 required.

**Relaxations that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive; I name the hypothesis each relaxes without developing any as research). This list is unchanged from round 1 L155–160 except that item 1 is now the *only* named relaxation the payload itself leaves open (line 101), which strengthens its standing:

1. **Bounded-geometry / weighted-norm symbol class** — appH L4473–4475 already names and leaves open "a bounded-geometry hypothesis, symbols with bounded derivatives in weighted norms". This relaxes exactly the hypothesis Lemma C consumes: unbounded \(y\)-growth of \(P_1\)'s coefficients under a translation-invariant \(L^2\) norm, where \(\phi_t\) escapes to infinity. **Most promising**: it is the manuscript's own named relaxation, it attacks the load-bearing hypothesis directly, the payload explicitly leaves it open, and the frontier records that a package on the operator-side step needs it.
2. **Change the norm rather than the symbol class** — modulation-space / phase-space (FBI-type) norms, or weights \((1+|y|)^{-s}\), in which translation does not preserve the norm and the \(t\)-linear growth of Lemma A is absorbed. Distinct from 1: it relaxes the space, not the coefficients. Note that Lemma A's *identity* is norm-free, so this route attacks only Lemma C and the Neumann criterion, not S2.
3. **A different free part, or no Neumann series at all** — Lemma C is a statement about the decomposition with \(P_0\) as free part, and the payload scopes it "for this decomposition". Treating the full \(P_X\) as the free operator, or using a parametrix/resolvent construction instead of a Neumann series, sidesteps the relative-bound hypothesis entirely. The corpus's own Kato uses (appH L6341, L6438, L6478, L11109) take the relative bound as an explicit **supposition** about a different, Dirac-type pair, so this contradicts nothing merged; but it was a scout lead, never a manuscript route.
4. **A weaker topology** — the corpus's sharp root criterion \(r^*\) is pointwise on \(|\nu|=1\); convergence sector-wise, or in the strong operator topology, is not killed by \(\|\epsilon T_1+\epsilon^2T_2\|=\infty\). The payload's lines 75–76 already record that failure of a sufficient criterion is not a divergence statement, which keeps this avenue honest.
5. **Route (a), independent of the no-go** — deriving `ass:dictionary` from the matrix model (ch17 L400–409). Not a relaxation of the no-go but the other branch of the Problem A item, and the one ch17 L688–693 makes upstream of B and F. **Not a "relaxation" in the strict sense, but the highest-value target overall**, and per the derivation-first directive of 2026-11-20 it outranks further edges on the dependent problem.
6. **Further restriction of the dressing class** — reducing to dressings with \(\partial_vq_{bn}=0\) lands back in the affine subclass, which is already done and is PROGRAMME-CONDITIONAL. **Least promising**: a further scope reduction, and hard rule 3 forbids treating it as closure. The present finding is a caution against this direction in a new guise: the \(M_1=0\) subvariety shows that "restrict further" can remove the very conclusion being sought.

Within-core routes could relax, without my originating them: the norm (2), the decomposition/free part (3), the topology (4), or the coefficient class (1).

## Recommended disposition

**Revise one clause, then integrate.** The package is a coherent, consequential sub-lemma package and round 2 discharges all three round-1 MAJORs and all ten round-1 MINORs, each of which I re-verified against the delivered bytes rather than accepting the proposal's own disposition table. The claims genuinely share one context — one declared class, one set of translation identities, one witness family, one anchor — so no separation or consolidation is requested, and the bundle size is appropriate. The significance is real: it supplies the one step 348 explicitly identified as missing ("the standard Gaussian-concentration step … which the pack does **not** prove symbolically") and relocates the obstruction honestly, and the derivation is now *derived rather than measured*.

Integrate after MAJOR 1 is fixed. The fix is one qualifier at two locations, needs no new physics and no new assumption, and aligns the payload with the hypothesis its own check G2 already asserts. Do **not** integrate lines 78–80 as they stand: over the declared class they assert unboundedness on a subvariety where \(P_1\equiv0\), which is the exact defect class round-1 MAJOR 3 was raised for. Everything else integrates as-is, including MINOR 1 and MINOR 2, which are proposal-side and have no manuscript effect.

No `LABEL-CHANGE-PROPOSED` (the closer restates the ledger verbatim; no status, priority or completion classification is proposed or changed). No `AUTHOR-DECISION`. No `PRIOR-CLAIM-ERROR` (no merged or integrated claim is wrong; appH L4472–4473 is true and now independently supported). No `SME-CONSULT` (nothing in the verdict turns on a literature question; the payload cites nothing and both `\ref`s resolve). No `BREAKTHROUGH` — for the corrected reasons in the 7.1–7.4 adjudication above: round 2 derives no new mathematics, Lemma A remains a sub-lemma closing a gap inside an already-integrated bounded positive, the resolvent series beyond the affine subclass is still not derived, `ass:dictionary` is derived nowhere, and my standing BREAKTHROUGH definition excludes bounded no-go results. **The author should nonetheless note**, as round 1 did, that the operator-side link of the state clause is now closed on one side by derivation rather than by measurement, which materially changes what route (b) sub-problem 1 can achieve.

**Milestone triggers, against `MILESTONE.md` as written.** M1 no — round 2 derives nothing new; Problem A stays OPEN, the state clause beyond the affine subclass is open, `ass:dictionary` derived nowhere. M2 no — nothing is ruled out that was not already: appH L4473–4475's bounded-geometry relaxation is explicitly left open by the payload's own line 101, the operator-norm Neumann criterion was already recorded as unavailable at L4472–4473, and the Kato route was a scout lead. M3 no — no merged or accepted claim is shown wrong; both conclusions at appH L4472–4473 survive and are now independently supported. M4 no — no status, priority or completion-classification change is proposed. M5 no — additive, no structural change to the core, no scope change making a critical-path dependency optional, and spacetime remains emergent throughout (the payload treats \(P_X\), \(T_1\), \(S_0\) and the resolvent series; it makes no claim about the fundamental status of the metric). **No stop condition fires from this review**, and `PROGRESS: improving` keeps the round budget open.

## Corrected snippet

One correction, **no new physics and no new assumption**. \(M_1\ne0\) is not an added hypothesis: it is the pack's own assertion `nzM1 > 0` at `verify_349_r2.py` L793–797 and the recorded object at appH L4394, and it is exactly the condition under which the degree-two homogeneous multiplier \(k^TM_1k\) is nonzero. \(M_1\) is symmetric on the affine subclass (since \(Da^Tw+w\,Da\) is symmetric and \(\theta_0^TS\theta_0\) is symmetric for symmetric \(S\)), so \(M_1\ne0\iff\pi_1\not\equiv0\) and no second condition is needed.

**MAJOR 1 — lines 78–90.** Replace

```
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
```

with

```
Fourth, the affine subclass separates the two conclusions recorded above, on
its members with \(M_1\ne0\). There \(P_1\) acts as the degree-two homogeneous
multiplier \(k^{T}M_1k\), hence is unbounded on \(L^2\), while \(T_1\) is the
scale-invariant multiplier \(\pi_1(k)/L(k)\), hence bounded, \(P_2\) is
constant-coefficient so \(Q_{vv}\) vanishes identically, and the criterion
\(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) is available. Unboundedness
of \(P_1\) on \(L^2\) therefore neither follows from nor implies unavailability
of the operator-norm Neumann criterion. The five measured ratios recorded in
the obstruction paragraph above witness the \(y\)-dependence of the
coefficients without witnessing unboundedness: five points are not a
recorded limit, and on the affine subclass the ratio is constant while
\(P_1\) is unbounded whenever \(M_1\ne0\). The unboundedness itself is supplied
by the concentration step above.
```

Two changes only: the opening clause gains ", on its members with \(M_1\ne0\)", and the ratio clause gains "whenever \(M_1\ne0\)" — the hypothesis carried at both locations, exactly as round-1 MAJOR 3's required action specified for \(D_v\phi\ne0\). Line lengths stay well inside the margin (longest new line is 76 characters, all inline math short), so the 2 pt Overfull budget is unaffected; the generator must be re-pinned (SRC, INS, POST) and the certificate re-run, since the byte counts move.

**Optional, not required:** one further clause recording that the degenerate members exist, e.g. after "on its members with \(M_1\ne0\)", add "(\(M_1\) vanishes exactly when \(Da^{T}w+w\,Da\) is antisymmetric, and then \(P_1\) vanishes identically)". This is more informative than the minimum and costs nothing, but it is **not** required for accuracy and I do not require it.

**MINOR 1 — `proposal-r2.md` L815 and L822–823**, proposal-side only. Replace `# 2. MAJOR-2 fidelity repair (idempotent)` with `# 2. MAJOR-2 fidelity repair (ONE-SHOT)`, and replace the expectation block with the precondition and the true re-run behaviour:

```
#   ONE-SHOT. On the delivered tree payload_src_349_r2.tex is the POST-fix
#   bytes 1578b8a6... while .v1.bak holds the pre-fix draft 96f9c49f..., so the
#   step-0 backup guard fires and the script exits rc=1 with an AssertionError.
#   That is correct behaviour, not a broken package: it refuses to clobber an
#   auditable backup. To re-run, first restore payload_src_349_r2.tex from
#   .v1.bak and make_payload_349_r2.py from .v3.bak, then execute; expect
#   "FIX PASS", "0 failure(s)", and
#   "POST LINE pins unchanged: payload 4492-4595, anchor 4596".
#   The effect of this step is independently pinned by steps 3-7, which
#   reproduce SRC/INS/POST and verify_349_r2.py from the delivered bytes.
```

## What I require of the author

Nothing that needs an author decision. Three items are reported for the record:

1. **My round-1 review contains four errors, all in the researcher's favour, and I report rather than defend them.** (a) L235's MINOR 3 snippet instructed inserting "the analogous **constant-derivative** operator" for \(D_v^{(2)}\), which is false — its \(q\)-part has degree [1]; had it been followed literally a false claim would have entered integrated text. (b) L114, L140 and L197 cite appH **L4290** for the \(\deg a\le2\) truncation; L4290 is the tail of the slice-clause CCR display and does not verify. (c) L237's MINOR 5 snippet scoped the vanishing-integral clause to \(S_0\), which is weaker than what N1a/N1b prove. (d) L172's BREAKTHROUGH reason (i) attributes the exclusion of bounded no-go results to the 2026-10-15 directive; that directive is the ranked-relaxations one (cited correctly at L153), and the exclusion comes from the BREAKTHROUGH definition, with the 2026-11-20 derivation-first directive a separate deprioritization rule. None of the four affects any integrated claim, so `PRIOR-CLAIM-ERROR` is not raised.
2. **I missed a finding in round 1 that I raise now.** The \(M_1\ne0\) qualifier is absent from a sentence that is byte-identical to round 1 and that I accepted. I found it in round 2 only because I re-read appH L4392–4399 to check S4 against the corpus record of the affine subclass. `PROGRESS: improving` is therefore a fair reading of the researcher's work (3 major → 1 major, all three closed, no new blocking error), and the one open item is a gatekeeper-side late find, not a regression.
3. **The reproduction pack's step 2 is mislabelled.** A future gatekeeper following `proposal-r2.md` L815–823 literally will get rc=1 from `fix_major2.py`'s backup guard and could wrongly conclude the package is broken. The guard is correct and wrote nothing; the fix is the relabel above. No manuscript effect.
