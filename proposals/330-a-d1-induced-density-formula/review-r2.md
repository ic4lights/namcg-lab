VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

# Gatekeeper review — proposal 330-a-d1-induced-density-formula, round 2 (revision round)

**Base:** `2de51a3` (HEAD, branch `local/gpu`). **Reviewer:** independent gatekeeper, read-only.
**Proposal:** `proposals/330-a-d1-induced-density-formula/proposal-r2.md`, 49,920 B,
sha256 `aa2308158729c448743a4af63d811e5d767835af716ba21c514ee00c751e8ca6` — **VERIFIED, exact match**.
**Previous review:** `review-r1.md`, 37,528 B, sha256
`6c374ec1ca43ab621e0fa2507642c25ac190ea72b9792a9d7c0fd9b988eae4e0` — **VERIFIED, exact match**.
**Round-1 proposal:** `proposal-r1.md`, 34,837 B, sha256
`3a2e0764d91c6315ecf836dabd7c8822ee480c043af2aa5eae18ed65f5a46077` — **VERIFIED, exact match**.
**Packs:** `verify_330_r2.py` 36,088 B sha256(16) `6926bdf6276819a9`;
`verify_330_r1.py` 29,768 B sha256(16) `61a6c928daabf582` — **both VERIFIED, exact match**.

---

## Verdict

Every r1 finding is closed on the evidence, the central mathematics re-derives cleanly under my own
independent script, and the two flagged items resolve in the researcher's favour on one and against the
review's own r1 text on the other; what remains are three informational wording points, one of which is a
correction to my own r1 review rather than to this proposal.

---

## Source reading

**Digest + targeted reads.** No full scan performed and none claimed.

- `python scripts/make_digest.py --check` prints `DIGEST CURRENT` (re-run by me). Head `2de51a3`,
  `dirty-chapters: no`. appH sha256(16) `360180a3619eddab`, ch17 `d21372c7cf796f05` — both live-verified.
- `chapters/` and `bib/` are **clean at `2de51a3`** (`git status --short -- chapters/ bib/ namcg-book7.tex`
  is empty); the tree is dirty only in `reports/` and `proposals/`. This round changes no definition,
  assumption, scope statement or status passage and integrates no payload, so no protocol-3 trigger fires
  (see "Scan debt").
- Live reads performed in full this round: appH L15-24, L124-134, L2241-2251, L2530-2548, L2572-2579,
  L2649-2651, L2903-2915, L3557-3600, L3649-3705, L3702-3735, L10038-10043; ch17 L681-760; ledger LF
  L10126-10127, L10141, L10145-10147 and the STALLED scan; frontier LF L144-161, L177-192; 327
  `proposal-r4.md` L374/L385/L389 (rows 6, 17, 21) and L545-562; 328 `proposal-r3.md` L685-703.
- No unreadable files.

### LF-citation convention (applied throughout)

appH is CRLF with **0 bare LF** (re-measured: 1,820,239 B, 10,981 CR, 10,981 CRLF, `b"\n"`-split yields
10,982 elements the last empty), so LF line = CRLF line = index in a `b"\n"` split + 1.
`reports/ledger.md` carries exactly **4 bare CR bytes** (re-measured), so I cite ledger LF lines and never
`splitlines()`. All appH and ledger citations below are LF-line verified against live bytes.

---

## Claim under review

**Problem A** (`ass:dictionary`, the matrix-to-modular map), route (b) sub-problem 1, the
(D-1)/(D-2) density distinction.

Quoted verbatim from the problem-ledger appendix, appH L15-17 (live, re-read this round):

> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL.`

*Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.*

**Original target**, ch17 L721-723 (`sec:ch17-done` item 1), live and verbatim:

> "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are
> re-derived without invoking it. Renaming the same map does not meet this item."

**Critical-path set re-derived from live ch17 L720-752** (my own read, not the proposal's):
A (L721), B (L724), C (L728), D1 (L732), E (L738), F (L740), G-derived (L743), N (L747). H, I, J
optional (ch17 L705, verbatim: "Problems~H, I, and J are optional within their stated scopes.").
The proposal's re-derivation is **correct line by line**. ch17 L688-693 also verified verbatim: a
derivation of B or F that still invokes `ass:dictionary` is DERIVED only after Problem A.

**Edge attacked:** 328 avenue 1, frontier `next_A1_lead` (frontier L179, `rank: 2`), whose `src` quotes
328 `review-r3.md` L100. Verified present at L179.

**Proposal's headline (r2):** the two "induced densities" are the induced densities of the two faces of
one recorded relabelling flow `T_eps(y) = y + eps*theta_0*b(y)`; under reading (S) (an **input**) the
graph-restriction density has first-order coefficient exactly 0, versus (D-2)'s `±(1/2)theta_0 F`; the
327 symmetry clause is branch-conditional. No closure claimed.

---

## Checks performed

### 1. Reproduction pack (run first, per protocol)

| Command | Result |
|---|---|
| `python -I proposals/330-a-d1-induced-density-formula/verify_330_r2.py` | `--- summary: 56 checks, 0 failures ---`, exit **0** |
| `python -I .../verify_330_r2.py --selftest` | all **nine** perturbations `[FIRED]`, `0 missed perturbations`, `ALL PERTURBATIONS FIRED`, exit **0** |
| `python -I .../verify_330_r1.py` | `--- summary: 45 checks, 0 failures ---`, exit **0** |
| `python -I .../verify_330_r1.py --selftest` | all **5** `[FIRED]`, exit **0** |

I diffed all four of my live runs against the captured `output_verify_330_r2.txt` (3,981 B,
sha256(16) `fc47c43b551f4851`), `output_selftest_330_r2.txt` (4,742 B, `44340dc603cdc08b`),
`output_verify_330_r1.txt` and `output_selftest_330_r1.txt`: **all four byte-identical**. The r1
baselines are unmodified. No DEAD control. All 30 `P`-block needles, the `P19` absence re-scan, the
`S`/`D`/`J`/`C`/`M`/`L` blocks and the nine self-test perturbations reproduce.

### 2. Independent re-derivation (my own script `scratch/gk330/gk_rederive.py`, 24 checks, 0 failures)

Written from the corpus definitions, not from the researcher's pack:

- **GK-A** `(T_eps(y))_2 - sigma^2(y) = 0` identically for a general constant antisymmetric `theta_0`
  (independent symbols), hence `T_eps^{-1}(Pi) = {sigma^2 = 0}` = the dressed slice. **Confirmed.**
- **GK-B** Series/IFT solution of `eta + eps*z_2(y_par, eta) = 0` gives `a_1 = -zeta_2|_Pi` and
  `a_2 = +zeta_2|_Pi * d_2 zeta_2|_Pi`; numeric residual of the two-term height is `O(eps^3)` with
  ratios `[7.93, 7.97, 7.98]` (~8). **Confirmed**, matching appH L3569-3570 at first order.
- **GK-C** `det(I_3 + g g^T) = 1 + |g|^2` symbolically (`n=3`). **Confirmed.**
- **GK-D** `sqrt(1 + eps^2 gz) = 1 + (eps^2/2) gz + O(eps^3)`; `d/deps|_0 = 0` **exactly**; and
  `sqrt(w) = 1 + (eps^2/4)|grad zeta_2|^2` so `W = 0` on the (S)/(D-1) branch. **Confirmed.**
- **GK-E** `det(I + eps M) = 1 + eps tr M + O(eps^2)`. **Confirmed.**
- **GK-F** `div(theta_0 b) - (1/2) theta_0^{mu nu} F_{mu nu} = 0` for a **general** constant antisymmetric
  `theta_0` and `b = A - dG`; `div(theta_0 d lambda) = 0`; and the identity **fails** for a symmetric
  `theta_0` (control). **All three confirmed.**
- **GK-G** (my own, supporting F3) the corpus transport sign chain: `R_eps = T_eps^{-1}(R)`, so
  `<phi, 1_{R_eps} psi> = int_R phibar psi o T_eps^{-1} det(DT_eps)^{-1}`, and
  `det(DT_eps)^{-1} = 1 - eps div(zeta) + O(eps^2)`, giving
  `d/deps|_0 = -int_R div(zeta) phibar psi = -int_{dR}(zeta.n) phibar psi` — **exactly** appH L3585.
  So the corpus transport does realise the **pullback** sign. **Confirmed**; this is the step the
  proposal asserts but does not derive, and it holds.
- **GK-H** 327-model first-order split of `P^T (C_0 + eps C_1) P`, `P = (1+eps W)(1+eps Xi)`, by central
  finite difference: general `W` gives `C_1 + W^T C_0 + C_0 W + [C_0,Xi]` (res. 1.3e-08); symmetric `W`
  gives `C_1 + {W,C_0} + [C_0,Xi]` (res. 4.0e-08); `W = 0` gives `C_1 + [C_0,Xi]` (res. 2.4e-08).
  **Confirmed**, reproducing 327 rows 7/21 and the corpus identity at appH L2909-2912.
- **GK-I** `(D-2)` branch: `sqrt(1 + eps*(1/2)theta_0 F) = 1 + (eps/4) theta_0 F`, so `W = (1/4)theta_0 F`.
  **Confirmed.**
- **GK-J** Block C rebuilt independently with a **numerically constructed** `theta_0` and exact `F`:
  profile 1 (`A=(y_2,0,0,0)`, `G=0`) gives `c_1 = 0`, `c_2 = -theta_0[0][1] = -1`; profile 2
  (`A = d(y_1 y_3)`, so `F = dA = 0`) gives `c_2 = 0`, `c_1 = (1/2)(theta_0[1][0]^2 + theta_0[1][2]^2)
  = 0.58`; orbit shift `lambda = y_1 y_3` on profile 1 leaves `c_2 = -1` invariant and moves
  `c_1: 0 -> 0.58`; and the shift `lambda = y_2` leaves `c_1 = 0` (see ST8 below). **All confirmed.**
- **GK-K** The (D-1) first-order coefficient is `0` for **every** profile (it is quadratic in `grad eta`),
  so the two first-order coefficients agree iff `c_2 = (1/2)theta_0 F = 0`. **Confirmed.**

I also re-derived the flat-metric density independently: for the Euclidean ambient metric,
`sqrt(det(pullback)) = 1 + (eps^2/2)(|d_1 z|^2 + |d_3 z|^2 + |d_4 z|^2) + O(eps^3)`, i.e.
`w = 1 + (eps^2/2)|grad zeta_2|^2|_Pi + O(eps^3)`. **Confirmed.**

### 3. Corpus and citation verification (all against live bytes, LF convention)

Every citation in the changed text was checked. **All of the following verified verbatim:**

- appH L15-17 Problem A ledger label (exact three-field wording) — **unchanged, reproduced exactly**.
- appH L126-133 trace pairing `Tr W_Theta(f)W_Theta(g) = (2pi)^{-2}|Pf Theta|^{-1} int fg` on
  `R^4` (L130), with the "trace density" at L131 — the flat label-space measure. **Verified.**
- appH L2243 `Fix a positive-definite form h_{mu nu} on the index set, such as delta_{mu nu} of the
  Euclidean section` — the **selection form on the matrix index set**, `delta` one recorded example.
  **Verified**, and the r2 re-scoping (F4) is accurate.
- appH L2576 `on the Euclidean section, where w = delta`. **Verified present.** See Finding N2 for a
  wording point on how r2 characterises this object.
- appH L2650 `To first order the symbol of X ... is y + eps theta_0(A - partial G)`; L2651 orbit shift
  `A -> A - partial G` leaves `F` unchanged. **Verified.**
- appH L2905 symplectic form `sigma((f_1,g_1),(f_2,g_2)) = <f_1,g_2> - <g_1,f_2>`, preserved because
  `O_eps` is real orthogonal — **carries no density**. **Verified.**
- appH L2908 `A map that acts on the fields alone, or a symmetric map such as 1 + eps T_w, changes
  sigma at first order`; L2909-2912 the covariance identity `dC_eps/deps|_0 + [C_0,Xi]`. **Verified**
  (pins P26/P27; the F8 caveat is accurately recorded).
- appH L3565 `b = A - partial G`; L3568-3571 slice as zero set of `J'_2 = sigma^2`, graph over `Pi` of
  first-order height `-eps(theta_0 b)_2`, IFT nondegeneracy `partial sigma^2/partial y^2 = 1`;
  L3577-3588 cut and the boundary transport with `R_eps = {y : y + eps theta_0 b(y) in R}` at L3586
  and the minus sign at L3585; L3589-3591 Weyl isometry; **L3593-3597 the (D-1) record with no formula**;
  L3653-3659 the (D-2) record with `div(theta_0 b) = (1/2)theta_0 F`, `F = dA` at L3657; L3663
  "graph restriction"; L3671 "flat density"; L3693-3695 first-order-in-gradient scope; L3699-3700 closer.
  **All verified.**
- appH L3702-3732 Missing step; L3709-3719 route-(b) sub-problems 1 and 2; L3719-3721 standing caveat
  "the two do not meet the item by themselves". **Verified.**
- appH L10040-10042 Problem A gates `ass:Sent-density` (hence G-derived). **Verified in r1; not
  re-read this round** (unchanged text, clean tree).
- ledger LF L10126-10127 "the (D-1)/(D-2) first-order distinction (provenance-conditional on 325) is a
  LEAD for future work, not a result" — **verbatim**; L10141; L10145-10147 Problem A unchanged.
  **Verified.** STALLED scan re-run: the only STALLED records at LF >= 9700 are **307 at L9784** and
  **322 at L9946** — the proposal's carried claim is **correct**.
- frontier L179 `next_A1_lead: {rank: 2, ...}` with the 328 review-r3 L100 quote; L184
  `derivation_first_qualification_post328_329slug`; L190 `next_full_scan_ordinals_post328_329slug: [234]`.
  **Verified.** The current `recommended_dispatch_post337` queue (L144-160) carries next_2 "ATTEMPTED
  TWICE", next_3 "attacked by package 327 ... Residuals named", next_4 rule-3 closeness, next_5 not
  unblocked, next_6 all-orders, next_7 bounded sub-lemma, next_8 demoted — the r1 alternative-rejection
  list is **still accurate**; r2 drops the long list and keeps the substance, which is fine.
- 327 `proposal-r4.md` **L551-552** (H3): "carrying the same cut dressing with generator `\Xi` and the
  same relabelling Jacobian density" — **verbatim**; **L555-557**: cut-side factor `[C_0,Xi] + {W,C_0}`
  "where `W` is the symmetric induced density of the graph restriction" — **verbatim**. The conflation
  (both wordings in one sub-lemma) is **real**. Row 6 (L374, `P_e = M_e O_e`, `M_e = 1 + eps W`, tagged
  **model**, "the corpus does not write the density factor into the restricted covariance"); row 17
  (L385, `dC^prep/delta eps|_0`, **unresolved**, "the named missing step"); row 21 (L389, general `W`).
  **All verified.**
- 328 `proposal-r3.md` **L690-692**: "The corpus **does** record the slice as a graph of first-order
  height `-eps(theta_0 b)_2` at L3569-3570, so the `O(eps)` height is a corpus fact; only the density
  formula is 325's." — **verbatim**, and the F7 scoping is accurate. **L693-699**: "The sub-lemma's `W`
  is **(D-2)**, the cut-relabeling Jacobian, which *is* non-trivial and *is* recorded (with formula), but
  which the corpus does **not** attach to the one-particle space." — **verified**; see Finding N3.
- **DRAFT anchor facts (re-measured by me, independently of the pack):** the block spanning appH
  **L3694-L3702** is **432 bytes**, sha256(16) **`3fcf1239a6d3089f`**, **1 occurrence**; the bare
  `\paragraph{Missing step.}` occurs **9x**. **All three exactly as recorded** (the pack's P28/P29/P30
  reconstruct the block as `b"\n".join(LINES[3693:3702])`, which spans L3694 through the end of the
  L3702 text with its trailing CR excluded; my own reconstruction agrees on bytes, hash and occurrence).
- **DRAFT labels:** `ass:dictionary` defined once (ch03), `sec:ch17-done` defined once (ch17),
  `def:rhoD` defined once (ch06). **No duplicates.** The DRAFT uses only `\ref{ass:dictionary}`, which
  is defined and used in 94 corpus files.
- **DRAFT hygiene:** zero process-language hits (no "as proposed", "the researcher", finding tags);
  braces and parentheses balanced; the longest inline math segment is 49 characters
  (`\operatorname{div}(\theta_0 b)=\tfrac12\theta_0 F`), all others <= 39 — all comfortably inside the
  2pt Overfull \hbox threshold. The F9 grammar fix ("it does **not** derive Assumption~... at all") is
  applied. The r1 long formula is gone from the DRAFT body.

### 4. Shared tooling

No payload is spliced this round, so `payload_kit.py selftest`, the canonical splice, the compile
certificate and `build_check.py` do not apply, and the proposal says so explicitly. I confirm nothing
under `chapters/` or `bib/` was touched. No citations were added, so `citecheck.py` has no new BibTeX
entries to run.

---

## Adjudication of the two flagged items

### Item 1 — the classification tally. **The researcher is right; my r1 review was wrong.**

I re-counted both tables from the live files rather than from either account:

- **r1 table (17 rows):** established = rows 1, 2, 3, 4, 5, 9, 10, 11, 14, 17 = **10**; conditional =
  7, 8, 12, 13 = **4**; input = 6 = **1**; unresolved = 15, 16 = **2**. Total 17.
- **Applying the F1 split** (row 11 -> 11a established + 11b conditional) to that base gives
  established **10**, conditional **5**, input **1**, unresolved **2** = **18 rows**.

The review-r1 F1 "required action" closed with "The classification tally then becomes 9 established / 5
conditional / 1 input / 2 unresolved." **That was my arithmetic error in round 1**: the split adds a
conditional row without removing an established one, and claim 5 stays established under the F3
sign-convention caveat (the derivation is established; only the sign is a convention). The correct
post-split tally is **10/5/1/2 = 18**, exactly as the proposal records.

The researcher's handling is the right one: it re-counts, states the disagreement explicitly, and does
not silently propagate the review's number. **No finding against the proposal.** I record the correction
to my own r1 text here so the orchestrator does not re-raise it, and I withdraw the 17-row figure.

The r2 table itself verifies: 18 rows, tags 10/5/1/2, and the tally line names the right row sets
(established 1,2,3,4,5,9,10,11a,14,17; conditional 7,8,11b,12,13; input 6; unresolved 15,16).

### Item 2 — is ST8 a teeth check? **Yes, and C3 carries the orbit-dependence teeth. F5 is satisfied.**

ST8 injects the orbit shift `lambda = y_2`. Under it, `b -> b - d lambda = (y_2,0,0,0) - (0,1,0,0)`, so
`(theta_0 b)_1 = theta_0[1][0](y_2 - 1)` has **zero base gradient** and `c_1` stays `0`. The C3 condition
`|c_1_after - c_1_before| > 1e-3` therefore **fails**, and ST8 fires. I reproduced this independently
(GK-J, last check).

What ST8 does and does not prove:

- **What it proves.** That C3's `c_1` is genuinely *computed* from `(A, G, lambda)` rather than asserted:
  a legitimate member of the orbit class for which `c_1` does **not** move makes the check fail. So C3
  is not a tautology on a hardcoded literal. That is a real positive control.
- **What it does not prove, and is not meant to.** It does not falsify the orbit-dependence claim,
  because that claim is a *non-invariance* statement — "there exists an orbit shift that moves `c_1`" —
  and ST8 exhibits a shift that does not. The teeth for the claim itself are carried by **C3** (the
  generic shift `lambda = y_1 y_3` moves `c_1: 0 -> 0.58`, which I re-derived by hand and numerically)
  and **C5** (the separation survives the sweep `theta_0^{(0,1)} in {-2,-1,-0.5,0.5,1,2}`).

The researcher's characterisation is therefore accurate: ST8 is a sensitivity demonstration that proves
the check computes, while C3 is the check that carries the orbit-dependence content. The proposal's
"Parameter coverage" paragraph says exactly this ("C3 uses a generic `lambda = y_1 y_3` (c1 changes) and
ST8 uses the special `lambda = y_2` (c1 invariant), bracketing the dependence"), which is honest and
correct.

**ST6, ST7, ST9 likewise verified as genuine:** ST6 (`A_1 = y_2 + y_1`) makes `c_1 != 0`, breaking C2's
"c1 = 0" half; ST7 (symmetric `theta_0`) makes `theta_0 F = 0` for every profile, so `c_2 = 0` and the
separation fails — this is the antisymmetry hypothesis carrying the (D-2) coefficient; ST9 (flat profile,
`c_2 = 0`) makes the graph and relabelling first-order coefficients coincide, breaking D5. Each
recomputes an independent quantity and fails an original threshold. **No vacuous controls.**

**F5 is satisfied.** Block C is now constructive (profiles built from an actual `(A, G)` with `F = dA`
and `b = A - dG`, coefficients computed by `_coeffs`, orbit covariance computed, free parameter swept),
D5 is constructive, and four new perturbations probe them. I re-derived the whole of block C
independently (GK-J) and it agrees.

---

## Per-finding re-verification (r1 F1-F9 and the RESEARCHER-DECISION)

| r1 finding | Severity | Status in r2 | Evidence |
|---|---|---|---|
| **F1** claim 11 tagged `established` while depending on conditional claim 8 | major | **CLOSED** | Row 11 split into 11a (face identification, established, dependency list now "flow identity S1; corpus readings L3593-3597, L3653-3659" — claim 8 removed) and 11b (slice-face density value, conditional on claim 8 / (S)). Result C reworded: "The *identification* ... is **established**; the *density value* on the slice face is claim 8, **conditional**". DRAFT re-drafted with a new heading ("the two faces of one flow") that no longer asserts distinctness as fact over an (S)-conditional formula, and the formula is now explicitly conditioned ("Under the recorded ambient flat measure ..."). I re-checked that 11a's dependencies are genuinely non-conditional: the (D-2)=image-face identification follows from (D-2)'s own wording ("the Jacobian density of the relabelling") plus the flow identity, and the (D-1)=preimage-face identification follows from appH L3568-3569 ("The slice is the zero set of the dressed slice coordinate") plus `(T_eps)_2 = sigma^2`. Neither needs (S). **The split is sound.** |
| **F2** vacuity consequence selects the branch 327 (H3) / 328 do not, and labels (D-2) a "mistake" | major | **CLOSED** | The consequence is now branch-conditional in both directions (Result + claim 12). 327 `proposal-r4.md` L551-552 and 328 `proposal-r3.md` L693-699 are recorded beside it and I verified both verbatim. The "mistakenly" framing is deleted; verify M4 is restated branch-neutrally ("the two branches are distinguishable", "NOT a 'mistake' branch"). A branch caveat is recorded. The RESEARCHER-DECISION is resolved as option (b). See the dedicated row below. |
| **F3** (D-2) sign: corpus transport realises the minus sign | required-minor | **CLOSED** | Result B re-tagged "established up to the sign convention the corpus records"; appH L3582-3586 cited with `R_eps = T_eps^{-1}(R)` and the minus sign; the contrast-table (D-2) cell now carries `±(1/2)theta_0 F`; claim 5 re-tagged and its dependency string extended to "transport L3582-3586, F3"; pins P20/P21 added and reproducing. **I went further and derived the sign chain myself (GK-G): the corpus minus sign does coincide with the pullback convention**, so the proposal's characterisation is not merely honest but correct. |
| **F4** two supports for reading (S) (L2243, L2576) are the index-set selection form | required-minor | **CLOSED** | Reading (S) re-anchored on L126-133 (trace pairing, flat measure on `R^4`) and L3671 ("flat density"), with L2905 for the density-free symplectic pairing; L2243/L2576 re-stated as the selection form on the matrix index set with `delta` one recorded example ("such as `delta_{mu nu}` of the Euclidean section"), matching appH L2243 verbatim. Pins P22-P25 added and reproducing. The "No closure" paragraph's `h = delta` (L2243, L2576) reference is also replaced by the flat label-space measure. One residual wording point on L2576 is recorded as Finding N2 (informational). |
| **F5** verify blocks C1-C4, D5 PASS on hardcoded literals; no self-test probes them | required-minor | **CLOSED** | Block C rebuilt constructively; D5 constructive; C5 sweeps a free parameter; ST6-ST9 added and all fire. I re-ran the pack (56/0, 9/9 fired), diffed against the captured outputs (byte-identical), and re-derived block C independently (GK-J, 0 failures). See the adjudication above. |
| **F6** "10,982 CRLF lines" off by one | informational | **CLOSED** | Corrected to 10,981 CRLF lines with the `b"\n"`-split explanation; ch17 sha256(16) given as `d21372c7cf796f05` with the 14-hex digest note. I re-measured: 1,820,239 B, 10,981 CR, 10,981 CRLF, 0 bare LF, 10,982 split elements. Pin L3 reproduces. |
| **F7** part of the "upgrade" over 328 already in 328's record | informational | **CLOSED** | Result A now carries an explicit "Scope of the increment over 328 (F7)" paragraph citing 328 `proposal-r3.md` L690-692 (verified verbatim) and claiming only (i) reading (S) and (ii) the explicit `sqrt(1+|grad eta|^2)` formula with its `O(eps^2)` coefficient and orbit-dependence. The r1 "upgrades package 328's row 11" sentence is gone. |
| **F8** (D-2) "hence symmetric" sits against appH L2908 | informational | **CLOSED** | A branch caveat is added quoting appH L2908 (verified verbatim: "a symmetric map such as `1 + eps T_w`, changes `sigma` at first order") and the L2909-2912 covariance identity derived from the `sigma`-preserving orthogonal `O_eps`, concluding that the (D-2) branch with nonzero symmetric `W` is in tension with the corpus's `sigma`-preservation — scoped as a completeness gap on an already-model-conditional consequence, not an error. Pins P26/P27 reproduce. The r1 "(hence symmetric)" phrasing is removed. |
| **F9** DRAFT grammar + right-margin caution | informational | **CLOSED** | "it does **not** derive Assumption~\ref{ass:dictionary} at all" applied; the long formula removed from the DRAFT body (longest remaining inline segment 49 characters); a forward-looking right-margin caution recorded. I verified the DRAFT is brace/paren-balanced, label-clean and process-language-clean. No build is required (nothing spliced). |
| **RESEARCHER-DECISION** which branch to foreground | flag | **CLOSED** | Resolved as option (b) in "Decisions Taken" item 1, with reasoning, rejected alternatives (a) and (c), and the note that it changes no status, priority or completion label and keeps spacetime emergent, so it returns to the researcher, not the author. This is the correct routing under the standing rules: it is a scope-of-record/wording choice touching no label, no Chapter 17 scope, no critical-path set, no core assumption and no merged text. I concur with (b); it is also the option I favoured in r1. |

**All nine findings and the flag are CLOSED.** No finding is reopened, and no new blocking or major
finding arises.

---

## New findings

No blocking and no major findings. Three informational points, none of which blocks acceptance.

### N1 — informational — claim 10's "orbit-dependent" would read cleaner with Part 4's "generally"

**Location.** proposal-r2.md claim table row 10; contrast table row "orbit covariance"; Result C.

**Finding.** Claim 10 states "(D-1) `O(eps^2)` coeff orbit-dependent; (D-2) first-order coeff
orbit-invariant" and is tagged **established**. The (D-2) half is a theorem (`div(theta_0 d lambda) = 0`,
GK-F'). The (D-1) half is a non-invariance statement: C3 exhibits a shift that moves `c_1`, but ST8 (and
my GK-J) exhibit a legitimate orbit shift, `lambda = y_2`, under which `c_1` does **not** move. Part 4 of
the proposal already says this correctly — "`|\nabla(theta_0(b - partial lambda))_2|^2` **generally**
differs from `|\nabla(theta_0 b)_2|^2`" — and the "Parameter coverage" paragraph brackets the dependence
explicitly. Only the claim-table cell and Result C drop the qualifier.

**Reason.** "Orbit-dependent" in the standard sense (not orbit-invariant) is supported by C3 and is not
false. But if this row is transcribed into a ledger record, the unqualified form could be read as
"every orbit shift moves `c_1`", which ST8 contradicts.

**Required action.** None required for acceptance. Optional one-word precision: "generally
orbit-dependent", matching Part 4. I do not treat this as blocking because the mathematics as stated is
correct and the proposal's own body already carries the qualifier.

### N2 — informational — appH L2576's `w = delta` is a Gaussian-kernel weight, not strictly the index-set selection form

**Location.** proposal-r2.md Part 3, reading (S) paragraph; "Decisions Taken" item 4; verify pin P25.

**Finding.** r2 states that "the positive-definite form `h` of appH L2243 and the `w = delta` of appH
L2576 are the **selection form on the matrix index set**". For L2243 this is exactly right (verified
verbatim). For L2576 the corpus sentence is "Keep the notation of the preceding paragraph on the Euclidean
section, where `w = delta`", and `w` there is the weight vector of the Gaussian operator
`L = sum_l w_l (ad^x_l)^2` (appH L2531, L2339). It is related to the index-set form by `h = sqrt(xi) w`
(appH L2424, L2579), so calling it an index-set object is defensible, but `w = delta` is not literally
the selection form `S_h`.

**Reason.** This does not affect the argument: L2576 is a *secondary* support, and the load-bearing
supports for reading (S) are appH L126-133 and L3671, both verified verbatim and correctly cited. The r1
defect (citing these as a fixed label-space convention `h = delta`) is genuinely fixed.

**Required action.** None required. If a ledger record is written, prefer citing L2243 alone for the
selection-form point, or cite L2576 as "the Euclidean-section weight `w = delta`, with `h = sqrt(xi) w`
(L2424)".

### N3 — informational — 328's record also names a missing basis/multiplication link that the proposal does not restate

**Location.** proposal-r2.md Part 5, "Scope limit"; claim 12.

**Finding.** The proposal quotes 328 `proposal-r3.md` L693-699 for the (D-2) identification and stops at
"which *is* non-trivial". The same 328 sentence continues: "... but which the corpus does **not** attach
to the one-particle space. So the clause as literally stated ... and the clause the sub-lemma needs ...
are **different statements**, and the corpus records data for only the second, **without the
basis/multiplication link (L-1)** that would make it a one-particle-space multiplication operator."

**Reason.** The proposal's "Scope limit" does say the consequence "is conditional on 327's *model* (a
modelling choice; the corpus does not write the density factor into the restricted covariance)", which
covers the same absence from the other side, and 327 row 6 (L374) is verified verbatim. So this is not an
overclaim. But the (D-2) branch's "the symmetry clause is **not** vacuous" is a statement about 327's
*model*, and 328's own record is careful that the corpus supplies no basis/multiplication link making `W`
a one-particle-space multiplication operator. A ledger record that foregrounds the branch question (as
option (b) does) should carry that caveat beside it.

**Required action.** None required for acceptance. Recommended for the ledger record: when the branch
question is recorded, note beside the (D-2) branch that 328's record conditions it on the absent
basis/multiplication link, so the "not vacuous" statement is read as a statement within 327's model.

---

## Hard-rule audit — all clear

- **No closure claim.** Stated explicitly in "No closure" (Result section), Part 6, "Status-label
  recommendation", and the DRAFT's closing scoped status sentence ("Problem~A remains OPEN; its
  completion remains PROGRAMME CONDITIONAL."). appH L15-17 is reproduced verbatim and unchanged.
- **No status/priority/completion-label change.** The proposal proposes none; `LABEL-CHANGE-PROPOSED`
  not applicable. I re-read appH L15-17 and ch17 L720-752 live: the labels are exactly as the proposal
  states them.
- **Emergence preserved.** The ambient structure used is a recorded flat-measure **input** (appH
  L126-133, L3671), not derived geometry; no fundamental metric or non-emergent spacetime is
  introduced. Nothing here triggers the `REJECT` rule.
- **No invented citations or numbers (rule 7).** Every number in the proposal was traced: 432 B /
  `3fcf1239a6d3089f` / 1 occurrence / 9x paragraph (re-measured by me independently); 1,820,239 B /
  10,981 CR / 10,981 CRLF / 10,982 split elements / 0 bare LF / 4 bare CR in the ledger (re-measured);
  ratios [7.85, 7.92, 7.96], rel err 2.53e-06, [2.0, 2.0, 2.0], 1.2200, [3.99, 4.0, 4.0], `c_1 = 0.58`,
  `c_2 = -1`, 0.1750, 4.2197, diff 1.53e-10, and the sweep set {-2,-1,-0.5,0.5,1,2} (all reproduced from
  my live pack run; 0.58, -1 and the profile-2 formula re-derived by hand in GK-J); 56/0 and 9/9 (re-run).
  No citation is invented; every cited work is a repository-internal record I read live.
- **Scoped status sentence present** in the DRAFT, closing it.
- **Reading (S) classified as `input`, not a derivation** (row 6) — correct, and the load-bearing
  conditionality is honoured in rows 7, 8, 11b, 12, 13. The r1 classification leak (F1) is closed.
- **No definition, assumption, scope statement or status passage is altered.** Confirmed against the live
  tree: `chapters/` and `bib/` are clean at `2de51a3`.
- **Tier audit of existing prose.** I found no unconditional assertion in the passages this proposal
  touches that the ledger or the relevant assumption treats as conditional. appH L3653-3659 states the
  (D-2) identity as a corpus fact and it is one (I re-derived it); appH L3593-3597 states the (D-1)
  record without a formula, which the proposal correctly records as the (L-1) absence.
- **Milestone: none.** Triggers 1-5 of `MILESTONE.md` assessed independently: 1 does not fire (no missing
  step derived; `dC^prep/deps|_0`, 327 row 17, verified still **unresolved**); 2 does not fire (no no-go
  over any class); 3 does not fire (I found no previously accepted manuscript claim to be wrong — the two
  errors I found this round are in my own r1 *review* text, not in merged text); 4 does not fire; 5 does
  not fire. This is a conditional clarification and a bounded conflation resolution — explicitly "not a
  breakthrough" under the 2026-10-14 directive.
- **`PRIOR-CLAIM-ERROR` not flagged.** The rule targets a previously merged/accepted *manuscript* claim.
  The two errors I found (the r1 tally suggestion and the GK-11 vanishing-condition phrasing, below) are
  in review-r1.md, a review document that was never merged into the manuscript, and both are corrected
  here. The proposal itself contains neither error.

### A correction to my own r1 review, recorded for the record

**GK-11's stated vanishing condition was too loose.** review-r1 recorded: "it vanishes only when the
metric has no slice-crossing components." I re-tested this with a general constant ambient metric
(`scratch/gk330/gk_gk11*.py`):

- For a **general** constant metric the `eps^1` coefficient of `det(pullback)` is **not** zero — e.g. with
  only `g_{01} = x` nonzero off-diagonal it is `-2x * d_1 z`. **GK-11's core conclusion stands**: the
  vanishing of (D-1)'s first-order coefficient is genuinely *not* metric-independent, so reading (S)
  carries real load and the `conditional` tags on rows 7-8 are correct, not over-cautious.
- But the vanishing condition is stricter than "no slice-crossing components": setting only
  `g_{01} = g_{02} = g_{03} = 0` still leaves a nonzero `eps^1` coefficient
  (`2 g_{00}(g_{12} g_{23} d_4 z - g_{12} g_{33} d_3 z - g_{13} g_{22} d_4 z + g_{13} g_{23} d_3 z)`).
  The coefficient vanishes when the metric is **block-diagonal in the slice/normal split**
  (`g_{0i} = g_{1i} = 0`), which I confirmed symbolically.
- For the **flat** metric the `eps^1` coefficient is zero and the `eps^2` coefficient is
  `|d_1 z|^2 + |d_3 z|^2 + |d_4 z|^2`, giving `sqrt(det pullback) = 1 + (eps^2/2)|grad z|^2 + O(eps^3)` —
  an independent confirmation of Result A.

**Effect on this proposal: none.** The proposal cites GK-11 only as corroboration and explicitly does not
re-derive it ("it is not re-derived here and is cited only as corroboration that the `conditional` tags
are not over-cautious"). That scoping is **accurate and honest**, and the corroborating content — the
first-order vanishing is not metric-independent — is something I have now re-confirmed. The proposal does
not restate the vanishing condition, so it inherits no error. Recorded so the orchestrator does not
re-raise it and so any future use of GK-11 carries the corrected condition.

---

## Scope of what is established

**DERIVED: nothing.** This package derives no step of the matrix-to-modular map. It is a conditional
clarification plus a bounded conflation resolution.

**Established (verified by me, independent re-derivation):**

- The flow identity `(T_eps(y))_2 = sigma^2(y)` and hence `T_eps^{-1}(Pi) = {sigma^2 = 0}` = the dressed
  slice (GK-A); the (D-1)/(D-2) records are two distinct corpus statements (appH L3593-3597 vs
  L3653-3659); 327's sub-lemma uses both wordings (L551-552 vs L555-557), so the conflation is real.
- **The face identification (claim 11a):** (D-1) is the preimage face, (D-2) the image face, of one flow.
  This rests only on the flow identity plus the corpus's own wording and needs no reading (S).
- The slice height `eta = -eps*zeta_2|_Pi + eps^2*zeta_2*d_2 zeta_2|_Pi + O(eps^3)`, first order a corpus
  fact (appH L3569-3570), second order derived (GK-B).
- `div(theta_0 b) = (1/2)theta_0 F`, `F = dA`, for general constant antisymmetric `theta_0` and
  `b = A - dG`; `div(theta_0 d lambda) = 0`; the identity fails for symmetric `theta_0` (GK-F). A
  re-derivation of a corpus identity (appH L3657), not new mathematics, as the proposal states.
- `det(I + eps M) = 1 + eps tr M + O(eps^2)`; the (D-2) first-order coefficient **up to the sign
  convention**, with the corpus transport verified to realise the pullback (minus) sign (GK-E, GK-G).
- `det(I_3 + grad eta grad eta^T) = 1 + |grad eta|^2` (`n = 3`) and the surface-measure identity
  (GK-C; pack D1/D2).
- The 327-model first-order split for general, symmetric and zero `W` (GK-H), reproducing 327 rows 7/21
  and the corpus identity at appH L2909-2912.
- (L-1) stands: the corpus records **no** formula for (D-1). My own re-scan of appH L3557-3700 finds no
  density-formula token (the only `det` hit in the wider region is the word "determined" at L3658);
  `P19` reproduces.
- The classification tally **10 established / 5 conditional / 1 input / 2 unresolved = 18 rows** (my
  re-count; see the adjudication above).

**Conditional (on reading (S), an input — not a corpus sentence):**

- `(D-1) = sqrt(1 + |grad eta|^2)` and `= 1 + (eps^2/2)|grad(theta_0 b)_2|^2|_Pi + O(eps^3)`, first-order
  coefficient exactly 0 (GK-D). My re-test of GK-11 confirms the vanishing is **not** metric-independent,
  so (S) is genuinely load-bearing and the `conditional` tags are correct and not over-cautious.
- (D-1)'s `O(eps^2)` coefficient is orbit-dependent in the non-invariance sense (C3; with the ST8 caveat
  that special shifts can leave it fixed); (D-2)'s first-order coefficient is orbit-**invariant** (a
  theorem).
- The 327 consequence, **in both directions**: vacuous at first order under (S)/(D-1);
  `W = (1/4)theta_0 F != 0` under 327's (H3)/(D-2). Both are conditional on 327's *model*, and the
  (D-2) side additionally on the absent basis/multiplication link that 328's record names (Finding N3).

**Open / unresolved (unchanged by this package):**

- (L-1) no unconditional (D-1) formula; (L-2) no real graph basis; `dC^prep/deps|_0` (327 row 17), the
  named missing step; the branch question (which density object the sub-lemma's `W` is); the reading
  question; routes (a) and (b) in full.
- **Problem A remains `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`,
  `Completion: PROGRAMME CONDITIONAL`.** Spacetime and the metric remain emergent.

### Relaxations that could still favour the infrared / full-GR derivation, ranked

(These are the relaxations the sources already name; I rank them, I do not originate them.)

1. **The branch question (the resolved RESEARCHER-DECISION target).** Determine from 327's (H1)-(H3) and
   328's record which density object the sub-lemma's `W` actually is. *Most promising first step* and the
   cheapest: it is a documentation/consistency resolution that decides whether the symmetry clause is
   vacuous or not, and it gates the value of everything below. This package localises it but does not
   settle it. Carry Finding N3's caveat with it.
2. **The reading question (proposal "Remaining open step" item 2).** Replace reading (S) with a derivation
   from the matrix theory of which ambient density the graph-restriction pairing consumes, or show the
   clause is density-free. This is the direct route from `conditional` to `derived` for rows 7-8 and
   would discharge (L-1). Under the derivation-first directive this outranks everything except item 1,
   because it converts an input into data. My GK-11 re-test sharpens it: any derivation must also say
   *which* ambient structure the matrix theory selects, since the first-order vanishing is not
   metric-independent.
3. **The named missing step `dC^prep/deps|_0` (item 5; 327 row 17).** The proposal itself observes that
   "the non-trivial first-order structure sits in the state-side change". This is the actual missing step
   of route-(b) sub-problem 2 and is where derivation-grade data would land.
4. **(L-2) a real graph basis / weaker real structure** (328 review-r3 avenue 3). Supplies (L-2) directly.
5. **The density factor from the covariance side** (328 review-r3 avenue 2), correctly gated on item 1.
6. **Record the Darboux-class reality conventions** (328 review-r3 avenue 4) — documentation step, lowest
   impact, cheapest.

Items 1-2 are upstream of 3-6 on the proposal's own dependency account and on appH L10040-10042
(Problem A gates `ass:Sent-density`, hence G-derived). Per the derivation-first dispatch priority, an
attack on item 1 or 2 outranks further sharpening of the statistic in items 4-6.

---

## Recommended disposition

**Accept the package as recorded; do not integrate this round.**

The proposal's own default — **no manuscript payload** — is correct and I endorse it again. The headline
result is conditional on an interpretive reading that is not a corpus sentence, and the
route-(b)/Missing-step neighbourhood (appH L3557-3732) is scope-sensitive.

On recording: consistent with 327/328/329, a **by-slug ledger record consuming no ordinal** is the natural
disposition. It keeps the protocol-3(a) full-scan debt at its pinned ordinal **234** and avoids
consuming the ordinal this package was pointed at. If the record is written, carry the three informational
points above: the corrected tally (10/5/1/2 = 18), the "generally orbit-dependent" qualifier (N1), and
328's basis/multiplication-link caveat beside the (D-2) branch (N3).

The optional DRAFT should **not** be integrated on the strength of this review. It is now correctly
conditioned and branch-caveated, but the proposal itself marks it not-for-integration until a gatekeeper
ACCEPT *and* author sign-off, and the route-(b) region is scope-sensitive. If a payload is ever pursued,
the anchor facts are re-verified (432 B, `3fcf1239a6d3089f`, 1 occurrence) and a build scan against the
2pt threshold is required at integration time.

---

## Corrected snippet

No new physics or assumptions are needed for any finding in this round. The three informational points
require wording only.

**N1 — claim table row 10 (optional one-word precision):**

```
| 10 | (D-1) `O(eps^2)` coeff generally orbit-dependent; (D-2) first-order coeff orbit-invariant | **established** |
```

**N2 — reading (S) support sentence, if a ledger record is written (optional):**

```
The selection form on the matrix index set is appH L2243 (`h` a positive-definite form,
`delta_{mu nu}` one recorded example); the Euclidean-section weight `w = delta` (L2576) is related
to it by `h = sqrt(xi) w` (L2424). Neither is a label-space density.
```

**N3 — ledger record, beside the (D-2) branch (recommended):**

```
328's accepted record conditions the (D-2) branch on a basis/multiplication link the corpus does
not supply (proposal-r3.md L693-699): the corpus attaches the relabelling Jacobian to the cut, not
to the one-particle space. The "not vacuous" statement is therefore a statement within 327's model.
```

---

## Scan debt

**Deferred again; the debt stands at ordinal 234.** Protocol 3 requires a literal full scan of every
current `chapters/**/*.tex` file when (a) every 5th integrated item, (b) a milestone verdict, (c) the
proposal changes a definition, assumption, scope statement or status passage, or (d) the digest is stale
or `dirty-chapters: yes`.

None fires here: the digest is `DIGEST CURRENT` with `dirty-chapters: no` and a matching tree-hash (I
re-ran `--check`); I claim no milestone; the proposal alters no definition, assumption, scope statement
or status passage (verified against a clean `chapters/` and `bib/` at `2de51a3`); and **no payload is
integrated this round**, so no integrated item is added. The carried debt is pinned at ordinal **234**
(frontier L190 `next_full_scan_ordinals_post328_329slug: [234]`).

**Direct answer to the orchestrator's question:** my verdict is **not** a bare ACCEPT, so it does not
lead to integration, and **the full scan need not be discharged before this round's disposition**. It
becomes due only if package 330 is later integrated and consumes ordinal 234 — in which case the literal
full scan must be discharged at or before that integration. A by-slug record consuming no ordinal (my
recommended disposition) leaves the debt exactly where it is, at 234, to be discharged at the next
ordinal-consuming integration. The chunked-scan-agent question remains an open author decision and is
not resolved by this review.

---

*Review performed read-only. The only file written is this review; no manuscript, ledger, frontier or
proposal file was created, modified, staged or committed. My verification scripts live in
`scratch/gk330/` (git-ignored): `gk_rederive.py` (24 independent re-derivations), `gk_gk11.py`,
`gk_gk11b.py`, `gk_gk11c.py` (the GK-11 re-test), and the captured live pack runs.*
