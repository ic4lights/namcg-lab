I have completed all verification. Writing the review.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/1

## Verdict

The M-C repair is real, correct and I re-derived every step of it independently with my own construction; all four round-2 majors and all six minors are closed and the payload certifies end to end — but `proposal-r3.md` §3/D2 attributes the gluing hypotheses `S(0)=0, S(1)=1` to the vanishing of the Abel boundary terms, which I falsified with an explicit counterexample, so one record correction is required before the package is recorded.

## Source reading

**Digest + targeted reads. No full scan performed and none claimed.**

`python scripts/make_digest.py --check` printed `DIGEST CURRENT` (head `d7b6931`, `chapters-hash 5aef3cdd4cf88bcf`, `dirty-chapters: no`, `files: 30`). Per the standing caveat this carries no freshness evidence on its own, so I re-pinned every load-bearing file from live bytes myself. `chapters/` is clean in this tree (`git status --porcelain -- chapters` returns 0 lines); the dirty state is `reports/graph/frontier.yaml`, `reports/ledger.md` and the untracked `proposals/321-a-c2-spectral-bound/`.

Live pins I re-established this session:

| file | bytes | sha256 |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | 1,804,399 | `ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4` (CRLF 10,795, bare LF 0, bare CR 0, no BOM; sha1 `7f8eb7e1…`) |
| `proposals/…/payload_src_r3.tex` (LF) | 6,850 | `8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22` |
| canonical CRLF `INS` | 6,893 | `ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd` (sha1 `4282fc05…`, CRLF 41) |
| `appH-spliced-r3.tex` (POST) | 1,811,292 | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` |
| `proposal-r3.md` | 57,121 | `1cbabea8fb5040df…` (matches the dispatch) |

Read **in full** this round: `proposal-r3.md` (918 lines); `review-r2.md` (263 lines); `proposal-r2.md` (919 lines, all of it); `payload_src_r3.tex` (all 41 lines); `make_payload_src_r3.py`; `make_payload_r3.py`; `mc_321r3.py`; `ma_321r3.py`; `MILESTONE.md`.

Read by targeted range: `scripts/payload_kit.py` L63–330 (`to_crlf_payload`, `PROCESS_WORDS`, `GuardConfig`, `guards`, `escape_survival`, `positive_controls`, `check_payload`, `splice_before`, `splice_report`); `chapters/appH-microscopic-proofs.tex` L10–25 (`sec:status-A`), L3140–3170 (the item-229 paragraph, its closing sentence at L3165 and the anchor at L3167), L7199–7206 and L9798–9805 (Problems D and G); `chapters/ch17-agenda.tex` L343–351, L385–395, L668–680, L688–696, L740–746; `reports/graph/frontier.yaml` L5550–5578; `reports/ledger.md` entry 230; `bound_321r2.py` L20–60 and L405–420, `bound_321r3.py` L25–62 and L405–435, `verify_321r3.py` L1–10, L360–430, `explore_321r2.py` L100–190.

**Protocol 3(a) is UNDISCHARGED and I carry it forward as an OPEN AUTHOR QUESTION**, exactly as at r2 and as `reports/ledger.md` entry 230 records ("carried through ordinal 230 … the structural-issue author decision … remains open"). Two points sharpen it this round and I state both: (i) r3 amends the payload's hypothesis block by adding three conditions to H2, which is the closest this package comes to a scope statement, so a reader could argue 3(c) is engaged even though the amended text is unmerged; (ii) 3(a) is already engaged independently and, per the ledger, the literal 30-file scan is not achievable in one review context. I did not perform a full scan and do not claim one.

## Claim under review

**Claim (R-1 / U-T, repaired).** For the box lattice of `n` sites, a region cut `chi[y] in [0,1]` with compact support and a **monotone** step `S` with `S(0)=0`, `S(1)=1`, `0 <= S <= 1`, `C^2` on `[0,1]`, `M_1 = sup|S'|`, `M_2 = sup|S''|`, collar width `delta_s = cn` in lattice sites (`c in (0,1)` fixed, physical width `delta_s/n = c`), collar strictly inside the box (`m+1 < y_0`, `n-m-2 > y_1`), separation `m = max(1, round(bn))`:

`C_2(n) <= A^2 (Psi_p + Psi_q)` for every `n >= 3`, with `A = K/(2c)`, **`K = 40 M_1 + 4 M_2`**, `Psi = 54.712015`, all independent of `n`.

**Original target.** Problem A, the infrared dictionary. Live status, quoted verbatim from `chapters/appH-microscopic-proofs.tex` L16–24:

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it. Neither is achieved; the general
> matrix-to-modular map, a sub-problem of the second for the chains
> that use the algebra of Definition~\ref{def:rhoD}, remains unproved.

`chapters/ch17-agenda.tex` L388: `\emph{OPEN; CRITICAL PATH for the matrix-derived label.}`

`Status: OPEN. Priority: CRITICAL PATH.` Classification `PROGRAMME CONDITIONAL`. The proposal proposes no label change ("Affected labels: none"), consistent with CLAUDE.md rule 2.

The critical-path table in `proposal-r3.md` reproduces the ledger appendix correctly; I re-derived it from live bytes (sections at L12, 3551, 6963, 7199, 8247, 8500, 9798, 10017, 10143, 10288, 10452; D at L7203 and G at L9802 both `OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL`). The flagged discrepancy is real: the appendix carries single D and G sections, while CLAUDE.md rule 1 and Chapter 17 name D1 (`ch17-agenda.tex` L345, L670) and G-derived (L743). Reported, not resolved silently. Correct handling.

## Checks performed

### A. Reproduction pack re-run in full (all byte-identical)

`python -I scripts/payload_kit.py selftest` → **SELFTEST PASS, 23 positive controls fired**.

Every script re-run from the repository root with `python -I`; every output compared against the recorded capture:

| script | rc | output vs capture |
|---|---|---|
| `make_payload_src_r3.py` | 0 | six anchors, all "occurs 1 time"; `+7/+141/+386/+0/+37/+203 B` at bytes 512/3071/3903/4797/5268/6195; wrote 6,850 B, sha256 `8e71c16d…` — **matches the pack exactly** |
| `mc_321r3.py` | 0 | `out-mc-r3.txt` **byte-identical** |
| `ma_321r3.py` | 0 | `out-ma-r3.txt` **byte-identical** |
| `bound_321r3.py` | 0 | `out-bound-r3.txt` **byte-identical** |
| `verify_321r3.py` | 0 | `out-verify-r3.txt` **byte-identical** |
| `verify_321r3.py --off-default` | 0 | `out-verify-r3-offdefault.txt` **byte-identical** |
| `explore_321r2.py`, `investigate_321r2.py` | 0 | byte-identical to **both** the r3 and the r2 captures (determinism check on the two unchanged scripts) |
| `make_payload_r3.py` | 0 | `out-payload-r3.txt` **byte-identical**, `CERT PASS` |

After my re-runs all eight r3 artifacts are byte-identical to their recorded pins, and `git status` is unchanged from the start of the session. No repo drift.

### B. Independent re-derivation of the M-C repair (my own code, own construction)

I wrote `C:\Users\redgi\gk321r3\gk_lib.py`, `gk_mc.py`, `gk_chain.py`, `gk_psi.py`, `gk_Tq.py`, `gk_d2.py`, `gk_consistency.py` (outside the repository). I built `chi[y] = C((y_1-y)/delta_s)` from scratch and did not import the pack's builder.

1. **(L1) `sup|D chi| <= M_1/delta_s`.** Holds at 375 of my `(n, c, step)` settings. I also checked the thin-collar regime `delta_s < 2` that the pack skips, down to `delta_s = 0.3 n`: it holds there too, because any monotone step with `S(0)=0, S(1)=1` has `M_1 >= 1`, so `M_1/delta_s >= 1 >= |D chi|` when `delta_s <= 1`. The stated `n >= 3` threshold is unaffected.
2. **(L2) bulk.** Count `<= delta_s - 1` integers in `[y_0, y_1-2]` — confirmed; magnitude `<= M_2/delta_s^2` — confirmed at every bulk site.
3. **(L3) ends, and the tightness of `|E| <= 4`.** This is the claim the proposal asks me to test hardest. Over 690 of my settings (`n = 16…1024`, `c = 0.05…0.90`, three steps) the distribution of `|E|` is `{1: 6, 2: 81, 3: 12, 4: 591}`: **`max |E| = 4` is attained**, first at `n=16, c=0.15`, linear step. The bound is tight, not merely valid. Per-end magnitude `<= 2M_1/delta_s` confirmed; the observed maximum single end term is `0.500 x 2M_1/delta_s`, i.e. the shipped `8M_1` carries a factor-2 margin — consistent with the (L6) refinement to `6M_1` being recorded and not shipped.
4. **(L4) `||D^2 chi||_1 <= (M_2 + 8M_1)/delta_s`.** Holds at all 375 settings.
5. **(L5) the arithmetic.** Re-derived by hand: `2||Dh||_inf||Dh||_1 = 2(2M_1/delta_s)(2) = 8M_1/delta_s`; `2||h||_inf||D^2h||_1 = 2(1)(2(M_2+8M_1)/delta_s) = (4M_2+32M_1)/delta_s`; sum `= (40M_1+4M_2)/delta_s`. **`K = 40M_1 + 4M_2` is correct.** The chain `||D^2g||_1 <= K/delta_s` holds at 303 of my settings with H1 true, worst ratio `0.1967`.
6. **The counterexample, at off-default settings of my own choosing.** `n in {19,23,32,37,43,61,64,128,129,256,512,1024}`, `c in {0.15,0.25,0.50,0.60}`, linear step, 48 settings: PC-7a fires at every one (old bound `2M_2/delta_s = 0` against measured `4/delta_s`), PC-7b passes at every one (new bound `16/delta_s`, factor 4). `||D^2h||_1 delta_s = 4.0000` and `||D^2chi||_1 delta_s = 2.0000` are **exact**, as claimed. I also reproduced the round-2 review's table at `n = 32,64,128,256`, `c = 0.25, 0.50`.
7. **Envelope and reflection.** `|G(q)| <= ||D^2g||_1 (n+1)^2/(4q^2) <= A n/q^2` holds at 3,974 of my `(n,c,q)` triples, worst ratio `0.0258`. The threshold `n >= 3` is exactly where `(n+1)^2 <= 2n^2` starts to hold (`n >= 1/(sqrt2-1) = 2.414`); re-derived. `|G(q)| = |G(r(q))|` to `< 1e-12` on `q = 1…2n-1`.
8. **M-A, both readings, independently.** My literal-reading ratio at `n=64, c=0.25`, linear step is **108.5** — reproducing the researcher's number exactly, and 8103.6 at `n=256` against their 8103.8. The intended reading holds with worst ratio `0.0198 <= 1` over the whole reflected range. **The shipped sentence is now true.** The discrepancy with the r2 review's `184.9` is honestly recorded in three places in the proposal; see finding m-c below for one incomplete gloss on it.
9. **`Psi` constants.** Re-derived from the payload's own displays: `Psi_p = 4.250273`, `Psi_q` main `= 4.063440` plus `pi^2/256 = 0.038553` plus `8pi^2(5+4log3)/16 = 46.359748`, total `Psi_q = 50.461741`, `Psi = 54.712015`. Unchanged by the repair, as claimed.
10. **m-d.** `bound_321r3.py` L430 now divides by `r**5*th**4/32.0` and L431 prints `/32`; `out-bound-r3.txt` U-F reads `0.0903 / 0.0953 / 0.0979 / 0.0992`. This matches the `/32` ratios I derived by hand at r2. The r2 quotation of `0.1805…` (the `/64` ratios) is superseded. Fixed correctly.
11. **Constant consistency.** Literal-substring audit of the payload: `2M_2/\delta_s`, `8M_1+4M_2`, `physical collar width`, `\lfloor bn\rfloor`, `\mathrm{TV}(\chi)=2`, `with \(n\) replaced` all occur **0** times; `40M_1+4M_2`, `2(M_2+8M_1)/\delta_s`, `collar width in lattice sites`, `\operatorname{round}(bn)`, `with \(q\) replaced by \(r(q)\)`, `8M_1/\delta_s` each occur **exactly once**. Every computed `K` in all four r3 scripts is `40.0*M1 + 4.0*M2` and every `A` is `K/(2.0*c)`; the only remaining `8M_1+4M_2` mentions are comments and one print string that explicitly labels it "Round 2 shipped". No stale constant anywhere.

### C. The m-c extension (D3) — judged accurate

I measured the actual weights for the tridiagonal(2,−1) Dirichlet Laplacian with no upper bounds: `T_q/(q log q) -> 1.81` and `S_p/(p H_p) -> 0.997` as `p, q -> 2000`, so `T_q = Theta(q log q)` and `S_p = Theta(p H_p)`. Partial sums of `sum T_q/q^2` grow `3.39 -> 48.11` over `Q = 10…2000` and of `sum S_p/p^2` grow `5.06 -> 34.24`, both like `log^2`. A rigorous lower bound needs no asymptotics: `T_q >= W(lambda_1/lambda_{q-1})`, measured `0.9970 q` at `q=1000`, so `sum T_q/q^2 >= c sum 1/q` diverges. The `p`-diagonal claim matches `bound_321r2.py` L33–39 verbatim (`pi C^2 sum_p H_p/p DIVERGES (partial sums grow like (log N)^2/2)`), a file round 3 leaves byte-identical, and the r2 payload did cite the convergent `sum_p pi H_p/p^3` in its place. **The researcher's diagnosis is correct and the extension names both diagonals of `U-P1` accurately.** The shipped U-N1 paragraph is now reconstructable: it names the surviving first Abel term `O(n/q)`, the `p`-diagonal divergence and the `q`-diagonal divergence with the growth of `T_q`. It is a statement about the constant the method produces, not about `C_2`, and the payload does not say otherwise.

### D. Guard narrowing (D5) — legitimate, not a deadened control

- `git status --porcelain scripts/payload_kit.py` and `git diff --stat` are both **empty**: the kit is unmodified, as claimed.
- The narrowing lives in `proposals/321-a-c2-spectral-bound/make_payload_r3.py` L59–60 and is passed through `GuardConfig(process_words=PROCESS_WORDS_R3)` at L190. That is the kit's **own documented configuration field** (`scripts/payload_kit.py` L109, `process_words: bytes = PROCESS_WORDS`), consumed at L132 and control-injected at L203. This is the intended per-package mechanism, not a bypass.
- I diffed the two regexes: `PROCESS_WORDS_R3.replace(b'(?<!\\{)round', b'round') == pk.PROCESS_WORDS` is **True**. Everything else — the other seven words, the case-insensitivity, both word boundaries, the trailing `\b` — is byte-identical.
- The narrowing was genuinely needed: the kit default does **not** fire on the r2 payload (0 hits) and **does** fire on r3 (1 hit, `round` at byte 552 inside `\operatorname{round}`).
- **Teeth test, my own.** Every bare-word form still fires: ` round `, ` Round `, `ROUND `, `round 3`, `this round`, `in the round of`, `a round trip`, ` round.`, `(round)`. All seven other tokens fire. Only braced forms are exempt. **No realistic process language gets through.**
- **Controls fire in both directions.** The seven r3 content guards applied to the *actual r2 payload bytes* fail 6 of the 7 forbidden patterns plus all 5 token pins; the r3 payload triggers none. PC-6a, PC-6b, PC-7a fire; PC-7b, PC-7c pass. 23 kit controls plus 22 r3 controls, no DEAD.

Residual, and why I do not make it blocking: the lookbehind exempts any `{round`, which also covers `\mbox{round}` and `\text{round}`. Those would render "round" in the PDF. But reaching them requires deliberately wrapping the word in a box macro, and *any* byte-regex guard of this shape is circumventable by inserting a command (e.g. `ra\hspace{0pt}ound` contains no substring `round`). The narrowing is therefore not materially weaker than the guard's inherent limit. An optional tightening is `(?<!operatorname\{)round`, which is fixed-width and legal in Python `re`.

### E. Splice accounting and certificate (recomputed by me, not read from the pack)

Re-pinned `PRE` from live bytes and re-ran the kit's own `to_crlf_payload` / `splice_before`:

- `INS` 6,893 B, sha1 `4282fc05…`, sha256 `ca4d0ed5…`, CRLF 41 — matches.
- `POST = PRE + 6,893` **exactly** (1,804,399 + 6,893 = 1,811,292), asserted by slicing as well as by `replace`.
- The spliced file on disk is **byte-identical** to my recomputed splice; sha1 `f4f130e1…`.
- Anchor unique at byte 469775, PRE line 3167 → POST line 3208; payload occupies POST lines 3167–3207 (41 lines); preceded by a CRLF blank line; payload not already present in PRE.
- CRLF 10,795 + 41 = 10,836 = the spliced file's count. Bare LF 0, bare CR 0.
- Escape survival: 468 backslashes in and out, identical command multiset (item-144 guard).
- **CERT PASS**: `rc = [0,0,0,0]`; undefined citations 0, undefined references 0, multiply defined 0; `bibtex Warning--: 0`; Overfull hbox total 1, **above 2pt: 0**, max `0.245pt`; 712 pages; all five probes found; `git diff --check` rc = 0 with the injected trailing-space control **FIRED**; scratch trees removed.

### F. Content checks on the payload

- **Census unchanged.** `Status:` / `Priority:` / `Completion:` / `CRITICAL PATH` counts in PRE and POST are identical (delta 0 for all four). No status, priority or completion label changes.
- **0 `\cite`, 0 `\label`.** The three `\ref` targets `def:rhoD`, `ass:dictionary`, `sec:status-A` are all defined (I collected labels across all 30 chapter files). No duplicate is possible.
- **One scoped closer.** `PROGRAMME CONDITIONAL` occurs exactly once, at the end; no repeated closing status line.
- **No process language** other than the operator name `\operatorname{round}`.
- **No overclaim.** "both convergent" scopes to the two displayed `Psi` series; the payload then says explicitly "not a proof of convergence of \(C_2(n)\) to a continuum value, and it does not identify the limit" and "nothing here closes Problem~A". The demoted-dichotomy clause ("a guide … not asserted here as a theorem about any family … no claim is made that the estimate fails outside the compactly supported family") is present. The bound-not-limit clause is present.
- **Scope honestly limited.** The m-e clause names the smooth profile of the preceding paragraph as not covered. I verified the reference is accurate: after the splice the immediately preceding paragraph is appH L3147–3165, the `tanh` profile `chi_s[y] = (1/2)(1 - tanh((y-n/2)/delta_s))`, whose endpoint values are attained only in the limit, and which closes at L3165 with "None of this controls the growth, derives a bound or a cancellation mechanism…". No contradiction is created.
- **M-B aligned.** appH L3149 reads "The width \(\delta_s\) is measured in lattice sites, so a fixed \(\delta_s\) has physical width \(\delta_s/n\to0\) under refinement, and \(\delta_s\) proportional to \(n\) is the fixed-physical-width family." The payload now reads "the collar width in lattice sites … so that the physical width \(\delta_s/n=c\) is fixed under refinement". Consistent.
- **Right margin.** 97 inline math bodies, longest **66 bytes** against the `max_inline=90` guard; 9 display bodies. No inline formula that cannot fit a line. Certificate confirms 0 Overfull above 2pt.
- **Citations.** No new or changed BibTeX entry ships; `scripts/citecheck.py` has nothing to check and I make no claim of having checked any literature record this round.

### G. Supersession convention

Every r1 and r2 file is byte-identical to its recorded pin, and the r3 table records **both** hashes for every changed script:

- r1 set per `review-r1.md`: `proposal-r1.md e2efcd53…/31,061`; `sme-consult-r1.md ccdc19bf…/26,728` — both match live. The remaining r1 files (`review-r1.md 94f3de3b…/36,100`, `review-r1-provisional.md a734b206…/30,464`, `explore_321.py cca2f1c0…/7,190`, `investigate_321.py 592f4acd…/5,617`, `verify_321.py 52dc0d98…/12,050`) match the r3 table.
- r2 set: `proposal-r2.md 091de3e9…/59,293`; `payload_src_r2.tex 50604627…/6,076`; `bound_321r2.py ede6bf3c…/29,826`; `make_payload_r2.py 73cc7f33…/3,041`; `explore_321r2.py 3106efc3…/14,976`; `investigate_321r2.py ff636171…/8,940`; `appH-spliced-r2.tex c7ccd143…/1,810,518` — all match live.
- **M-D closed.** `verify_321r2.py` live is `ff7e968f217352687182abb8d6121271e11e4f862f1beaa93cbf8c4aa562556e` / 22,027 B, exactly the value the r3 table re-pins, against the stale r2 record `a735f6ad…/21,950`. The live file reproduces both r2 captures byte-for-byte, which I confirmed indirectly this round via the r3 re-runs of the two unchanged r2 scripts.
- All 16 r3 files match their recorded bytes and hashes.

## Findings

### Major

**M-1 (record only, does not gate integration) — the D2 attribution of `S(0)=0, S(1)=1` is false.** *Location:* `proposal-r3.md` L333 ("Research and reasoning" §3) and L643–650 ("Decisions Taken" D2). *Finding:* §3 states "the boundary terms of the Abel summation vanish only if the collar glues, needing `S(0) = 0` and `S(1) = 1`". That is not so. *Reason:* I built an explicit counterexample inside the stated class — `S(t) = 0.9(3t^2-2t^3) + 0.05t`, which is monotone on `[0,1]`, satisfies `0 <= S <= 1` and `S(0)=0`, but has `S(1) = 0.95 != 1`. At `n = 64, 128, 256` and `c = 0.25, 0.50` the lattice-end data are **exactly** `g[0] = g[L-1] = Dg[0] = Dg[-1] = 0.0`, with H1 true. The vanishing follows from H1 (collar strictly inside) alone, which is what the payload itself says at line 27 ("Then \(g\) and its first difference vanish at both lattice ends") and what `proposal-r2.md` L315–317 already said. The gluing conditions are load-bearing, but for a different step: **(L1)**, the collar-end first-difference bound `sup|D chi| <= M_1/delta_s`, on which `||Dh||_inf <= 2M_1/delta_s` and hence the new `8M_1` collar-end term rest. I confirmed this too: with the same non-gluing step at `n=256, c=0.25`, `sup|D chi| = 0.0514 > M_1/delta_s = 0.0219`, so **(L1) fails** and `K = 40M_1+4M_2` would not be justified. The other two attributions in §3 are correct: `||h||_inf <= 1` does need `0 <= S <= 1`, and `TV(chi) <= 1` does need monotonicity (measured `TV(chi) = 1.000000` for both the gluing and the non-gluing step, since either is monotone from 1 to 0). *Why it matters:* D2's headline ("used implicitly by the round-2 chain") is true, but the stated reason would let a future agent drop `S(0)=0, S(1)=1` on the argument that the Abel terms do not need them — and that would break (L1) and the M-C repair. *Required action:* correct the attribution in §3 and D2 to (L1) / the collar-end first-difference bound. **No payload change; no new physics; no new assumption.** The payload text is correct as shipped.

### Minor

**m-1 — an unsourced number in `proposal-r3.md` L56.** "Result" says `C_2/bound` is "between `2.6e-09` and `2.1e-08` across every setting run this round". No `C_2/bound` value of `2.6e-09` exists in any r3 capture; the minimum over the 16 assembled settings is `2.864e-09` (`out-bound-r3.txt` L240, `out-mc-r3.txt` section (4)), which the proposal itself states correctly at L221. The `2.6e-09` at `out-bound-r3.txt` L299 is a `|G(q)|/n` value at `q=128`, a different quantity. CLAUDE.md rule 7 applies. *Required action:* change to `2.864e-09`. Record-only.

**m-2 — the M-A reconciliation gloss is incomplete.** `proposal-r3.md` L267–269 attributes the gap between the researcher's `108.5` and the r2 review's `184.9` to "my construction and the round-3 constant … differ from theirs, and the ratio scales as `1/A`". The scaling alone does not bridge them: at `n=64, c=0.25` the linear step has `A_old = 16.0` and `A_new = 80.0`, so `1/A` scaling alone predicts `108.5 x 5 = 542.5`, not `184.9`. The residual must therefore be a construction difference, which the sentence does say, but the `1/A` clause invites a false reconciliation. My own measurement at the r2 constant confirms `542.5`. *Required action:* none blocking; if the sentence is touched, drop the `1/A` clause or state that it accounts for only part of the gap. The honest core — "I do not claim to have reproduced the review's 184.9" — is correct and I record here that **my independent construction reproduces the researcher's `108.5` exactly**, so the r2 review's `184.9` was construction-dependent and should not be quoted as *the* factor. That is a correction to my own r2 number, recorded as a gatekeeper-side imprecision; it is **not** `PRIOR-CLAIM-ERROR`, since nothing merged or accepted was wrong (the r2 review's *finding* — that the literal reading fails by a large factor — is confirmed, and more strongly).

**m-3 — the shipped collar-end gloss omits the factor 2.** `payload_src_r3.tex` line 31: "at each collar end \(D\chi\) jumps by at most \(M_1/\delta_s\) and at most four lattice sites have a three-point stencil straddling a collar end, which contributes \(8M_1/\delta_s\) in total." Read literally, four sites at `M_1/delta_s` each give `4M_1/delta_s`, not `8M_1/delta_s`; the missing step is that each straddling site's second difference is a difference of two first differences, so it is bounded by `2M_1/delta_s`. The bound itself is correct (I verified it at 375 settings); only the explanatory gloss is compressed. *Not required.* Optional smallest correction, no new physics and no new assumption:

```tex
while \(\|D\chi\|_\infty\le M_1/\delta_s\), so that each of the at most four lattice
sites whose three-point stencil straddles a collar end contributes at most
\(2M_1/\delta_s\), giving \(8M_1/\delta_s\) in total.
```

I do **not** require this: forcing a payload-byte change and a full re-certification for a gloss that a reader can complete in one step is not proportionate. Flagged so the integrator and author can see it.

**m-4 — the m-e relative clause repeats (D4).** `proposal-r3.md` L305–311 flags that "whose ramp attains its endpoint values only in the limit" now appears twice within ~250 bytes on payload line 40. I rule on the question the researcher asked: **the repetition is acceptable as shipped and no revision is required.** The first occurrence is generic ("a family whose ramp attains…"), the second specific ("the smooth profile of the preceding paragraph"), and the generic-then-specific reading is coherent. The researcher was right to ship the snippet verbatim rather than edit a gatekeeper-supplied clause silently, and right to flag it. If the integrator prefers the trim, deleting the second relative clause is the integrator's call and needs no re-derivation.

**m-5 — `bound_321r3.py` states the round-2 H2.** `out-bound-r3.txt` U-T header lists "(H2) the step S is C^2 on [0,1]" without the three conditions round 3 adds. `mc_321r3.py` section (0) asserts all three for all five pack steps and `verify_321r3.py` C9 covers the counterexample, so coverage exists; this is a documentation lag in one script header. No action required.

### Round-2 findings: every one re-verified

| r2 | disposition claimed | my verification |
|---|---|---|
| **M-A** reflection fold: `n` → `q` | Snippet 1 verbatim; `184.9` not reproduced, recorded | **CLOSED.** Payload ships "with \(q\) replaced by \(r(q)\)". Intended reading holds, worst ratio `0.0198`; literal fails, `108.5` at `n=64` — I reproduce the researcher's number exactly. The shipped sentence is now **true**. Discrepancy honestly recorded in three places. |
| **M-B** lattice-sites vs physical width | Snippet 2 verbatim | **CLOSED.** Aligned verbatim with appH L3149, which I read. |
| **M-C** false fourth inequality | Option (a): `2(M_2+8M_1)/delta_s`, `K = 40M_1+4M_2` | **CLOSED.** I re-derived (L1)–(L5) independently: `|E| <= 4` and **tight** (max observed 4 in 591/690 settings); bulk `<= delta_s-1`; ends `<= 2M_1/delta_s`; factor 2 through `h = chi - chi[.+m]`; arithmetic to `40M_1+4M_2` confirmed by hand and at 303 settings. PC-7a fires / PC-7b passes at 48 off-default settings of my own choosing with both measured values exact. `|E| <= 4` tightness confirmed. |
| **M-D** stale `verify_321r2.py` pin | Re-pinned | **CLOSED.** Live `ff7e968f…`/22,027 B matches the r3 table exactly; both hashes recorded. |
| **m-a** separation rule | `\operatorname{round}(bn)` | **CLOSED.** Matches `m_of(n,b) = max(1, int(round(b*n)))`. I confirmed the researcher's rejection of the `\lfloor bn+1/2\rfloor` alternative is correct: `round(2.5) = 2` but `floor(3.0) = 3`, and `b=0.05, n=50` reaches the tie. |
| **m-b** `TV(chi) = 2` | `<= 2 TV(chi) <= 2` | **CLOSED**, and monotonicity (which makes `TV(chi) <= 1` true) is now stated in H2. |
| **m-c** U-N1 compressed | Snippet 8 plus the `p`-diagonal | **CLOSED.** I measured `T_q = Theta(q log q)` and `S_p = Theta(p H_p)` directly and confirmed both diagonals diverge; the extension is accurate and the paragraph is reconstructable. |
| **m-d** `/64` vs `/32` divisor | Divisor fixed | **CLOSED.** `bound_321r3.py` L430–431 consistent; `/32` ratios `0.0903/0.0953/0.0979/0.0992` match my r2 hand derivation. |
| **m-e** family separation clause | Snippet 7 verbatim | **CLOSED** (see m-4; repetition acceptable). |
| r1 findings (15) + SME (3) | none reopened | Consistent. No r1 file was modified; all byte-identical. |

**Open at r2: 0/4. Open at r3: 0/1** (M-1, record-only).

## Scope of what is established

**Established (verified identities and derivations, re-derived by me this round):**
- The closed form `C_2 = (1/2)[Tr(Xi^2) - Tr(D^{1/2} Xi D^{-1/2} Xi)] = (1/2) sum_{i<k} W(lambda_i/lambda_k)|Xi_ik|^2` is an identity under real antisymmetry of `Xi` and positive definiteness of `D` (verified at r2 to `4.37e-15`; unchanged in r3).
- The reflection identity `G(2(n+1)-q) = (-1)^{m+1} G(q)`, no smoothness input; `< 1e-12` in my own check.
- The discrete identity `D^2(h^2) = (Dh)^2 + (Dh[y+1])^2 + 2h[y+1]D^2h`, exact.
- **New this round: the collar-end decomposition (L1)–(L5).** `sup|D chi| <= M_1/delta_s`; bulk count `<= delta_s-1` with magnitude `<= M_2/delta_s^2`; at most four sites with a stencil straddling a collar end, each `<= 2M_1/delta_s`, and `|E| <= 4` is **tight**; `||D^2 chi||_1 <= (M_2+8M_1)/delta_s`; `||D^2 h||_1 <= 2(M_2+8M_1)/delta_s`; `||D^2 g||_1 <= (40M_1+4M_2)/delta_s`. **DERIVED**, and it holds down to `delta_s = 0.3n`, not only for `delta_s >= 2`.
- `Psi_p = 4.250273`, `Psi_q = 50.461741`, `Psi = 54.712015`, re-derived from the payload's own displays.
- The round-2 inequality `||D^2h||_1 <= 2M_2/delta_s` is false on `S(t)=t`, a `C^inf` member of the stated class: measured `4/delta_s` against a bound of `0`, exact, at 48 off-default settings.
- One integration by parts makes the envelope method's constant infinite on both diagonals: `sum_p H_p/p` and `sum_q T_q/q^2` diverge; `T_q = Theta(q log q)` and `S_p = Theta(p H_p)` measured, with the rigorous single-term lower bound `T_q >= W(lambda_1/lambda_{q-1}) ~ q`.

**Conditional (holds only under H1–H3 as stated; the hypotheses are checked, not assumed):**
- `C_2(n) <= A^2 Psi` for `n >= 3` on the compact-support family with a `C^2` **monotone** step, `S(0)=0`, `S(1)=1`, `0<=S<=1`, strictly interior collar at fixed physical width. The displayed chain now establishes its own conclusion for the whole stated class, which was the point of M-C.
- The envelope and the assembly depend on the **exact** vanishing of the lattice-end data, a property of the compact family (PC-6a: pushing the collar to the lattice end at `c=0.95` breaks H1 and the vanishing, and the control fires).
- `K = 32M_1+4M_2` (L6) is **recorded, not shipped, not asserted anywhere in the payload**. Correctly classified as a conjectural refinement of a constant.

**Open / not established:**
- Convergence of `C_2(n)` to a continuum value, and identification of the limit. The mode-cutoff observation is fit-grade, not a derivation. The payload says so.
- Anything about the `tanh` / smooth-profile family. The m-e clause keeps the two apart, and the dichotomy stays demoted to a guide.
- The mechanism behind the `C^inf`-vs-`C^1` direction (r1 M2, recomputed at r2, still unresolved).
- **The general matrix-to-modular map, which is Problem A's recorded gating step.** Nothing in this package touches it, and the proposal says so plainly.

**DERIVED, PROGRAMME CONDITIONAL, still OPEN.** Problem A remains `OPEN; CRITICAL PATH for the matrix-derived label.` / `PROGRAMME CONDITIONAL`. The payload's closer is consistent and changes nothing. No label change is proposed.

**Avenues that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive). This is a bounded conditional result, not a no-go, so I list the relaxations that could still help and rank them:

1. **A cancellation route for the `tanh` family.** Most promising and positive-aimed: it targets the family the integrated text already discusses, and the obstruction is precisely identified (non-vanishing end data of size independent of `n`, giving a surviving `O(n/q)` first Abel term). Round 3 sharpened this: the m-c sentence now names exactly which sums diverge, so the route a cancellation argument must beat is explicit. Success would give a uniform bound where the envelope method provably cannot go.
2. **The continuum question for the compact family.** Boundedness is established and the chain is now class-complete, so convergence plus identification of the limit is the next step that would actually feed `ass:dictionary`. Currently fit-grade only.
3. **Relaxing H1 (strictly interior collar).** Named because M-C's derivation shows the collar-end term is what H1 buys: the `8M_1` term is entirely a collar-end effect, and PC-6a shows it is exactly the hypothesis that fails at the lattice end. A variant of the argument that absorbs a collar reaching the end would widen the class materially. Within-core; I do not originate it.
4. **Relaxing the `C^2` clause.** The 400-point table step is `C^2` only up to the table (m10) and (L2) is not asserted for it. A `C^{1,1}` or bounded-variation-on-the-collar hypothesis would admit it; (L1), (L3) and (L4) need only `C^2` in the bulk, so the narrowing is local to (L2).
5. **Tightening the bound.** Real but lowest value per unit effort: the slack is in U-L3 (loose 40–140x) and in the un-optimized `K`, now larger by up to 5x. A tighter constant does not change the claim's scope.
6. **Avenue 1 itself**, the rank-1 relaxation for the infrared derivation (`A.omega-eps-compact-support-profile-fixed-width`, `frontier.yaml` L5550–5578, `state: untried`, `closure_relevance: gate`, `rank_post330: 2`). OPEN; R-1 is exactly the input it needs, and option (a) removes the extra hypothesis a later profile would otherwise have to re-check.

**None of these transfers to the gating matrix-to-modular map.** Stated plainly for the orchestrator: this package is not progress on A's gating step, and the frontier edge's `closure_relevance: gate` is about the parent edge's growth clause, not about `ass:dictionary`.

**On the frontier observation in `proposal-r3.md` L769–798.** I confirm the three scope conditions the researcher attaches are all necessary and all present. The payload does supply a conditional, hypothesis-bounded candidate discharge of both `requires_symbols` clauses *for the stated subfamily*, and the researcher makes no state change and defers to the planner and author. That is the correct handling. I add one condition the researcher does not list: the discharge is for the **repaired** constant `K = 40M_1+4M_2`, so any frontier note quoting an `A` must use the r3 value, not the r2 one.

## Recommended disposition

**Revise the record, then integrate. The payload itself may be integrated unchanged.**

- **Do not integrate before M-1 is corrected in `proposal-r3.md`.** The correction is to §3 and D2 only: replace "the boundary terms of the Abel summation vanish only if the collar glues, needing `S(0)=0` and `S(1)=1`" with the correct reason, (L1) / the collar-end first-difference bound `sup|D chi| <= M_1/delta_s` that `||Dh||_inf <= 2M_1/delta_s` and the `8M_1` term rest on. D2's headline ("used implicitly by the round-2 chain") stands. No payload byte changes, so the certificate chain does not need re-running.
- **m-1** should be corrected in the same edit (`2.6e-09` → `2.864e-09`), since CLAUDE.md rule 7 makes an unsourced number a standing defect.
- **Integrate as-is otherwise.** M-A, M-B, M-C, M-D and m-a…m-e are all closed and verified. The payload is the smallest accurate record of the result: one paragraph, no label change, no citation, one scoped closer, scope explicitly limited to the compact-support family with the smooth profile named as not covered, bound stated and not limit.
- **m-3 and m-4 are optional.** I do not require either. If the integrator applies m-3, the canonical CRLF form, the splice accounting (`POST = PRE + payload bytes`) and the compile certificate must all be recomputed against the new bytes; that is a real cost for a gloss, which is why I left it optional.
- **The text I would accept is exactly the revised payload**, spliced into `chapters/appH-microscopic-proofs.tex` at sha256 `ca2732c7…` / 1,804,399 B, canonical CRLF payload sha256 `ca4d0ed5…` / 6,893 B, POST sha256 `21f9e956…` / 1,811,292 B. This is a review verdict, not merge approval; only the author merges. The integrator must re-verify the anchor against the tree at integration time, since another chain may have moved it.
- **FLAGS: RESEARCHER-DECISION**, to route the two record corrections back. The questions, stated without choosing for the researcher:
  - *M-1 (required).* The attribution must change. The only choice is wording, and the mathematics is fixed: the gluing conditions serve (L1), not the Abel boundary terms.
  - *m-1 (required).* `2.6e-09` → `2.864e-09`, or delete the lower end of the range.
  - *m-3 / m-4 (optional, researcher or integrator).* Whether to apply the factor-2 gloss and whether to trim the repeated relative clause. Both favour the infrared derivation only insofar as they make the shipped text clearer; neither changes a constant.

**Blind second-gatekeeper step: not required.** My verdict is not `ACCEPT`, the flags contain neither `BREAKTHROUGH` nor `LABEL-CHANGE-PROPOSED`, and the milestone code is not M1.

## Corrected snippet

No new physics and no new assumption is needed for any of the following. The first two are corrections to `proposal-r3.md` (markdown, not manuscript); the third is an optional payload gloss.

**1. M-1 — `proposal-r3.md` L333 ("Research and reasoning" §3) and L645–647 (D2).** Replace the clause

```
the boundary terms of the Abel summation vanish only if the collar glues, needing
`S(0) = 0` and `S(1) = 1`
```

with

```
the collar-end first-difference bound `sup|D chi| <= M_1/delta_s`, which feeds
`||Dh||_inf <= 2 M_1/delta_s` and hence the new `8 M_1` collar-end term, needs the
collar to glue, i.e. `S(0) = 0` and `S(1) = 1`
```

and, in D2, replace "`vanishing Abel boundary terms`" with "`the collar-end first-difference bound (L1)`". The vanishing of the Abel boundary terms is a consequence of H1 alone and is attributed to H1 correctly in the payload; I verified this with the explicit non-gluing step `S(t) = 0.9(3t^2-2t^3) + 0.05t`, for which the end data are exactly `0.0` while (L1) fails at `n=256, c=0.25` (`sup|D chi| = 0.0514` against `M_1/delta_s = 0.0219`).

**2. m-1 — `proposal-r3.md` L56.** Replace `` `2.6e-09` `` with `` `2.864e-09` ``, matching L221 and `out-bound-r3.txt` L240.

**3. m-3 (optional) — `payload_src_r3.tex` line 31.** Replace

```tex
while at each collar end \(D\chi\) jumps by at most \(M_1/\delta_s\) and at most four
lattice sites have a three-point stencil straddling a collar end, which contributes
\(8M_1/\delta_s\) in total.
```

with

```tex
while \(\|D\chi\|_\infty\le M_1/\delta_s\), so that each of the at most four lattice
sites whose three-point stencil straddles a collar end contributes at most
\(2M_1/\delta_s\), giving \(8M_1/\delta_s\) in total.
```

Extra assumptions: none. New physics: none. If applied, the generator, the canonical CRLF form, the splice accounting and the compile certificate must all be re-run against the new bytes.