I have completed all verification. Writing the review.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/0

## Verdict

The r3 record corrections are applied correctly and I re-derived both halves of M-1 with my own constructions — including a new right-end test that *strengthens* the correction — the payload and all four pins are byte-identical so the r3 certificate chain stands without re-running pdflatex, and every count, number and hash in `proposal-r4.md` that I could check reproduces; but the document states the narrow-collar exception as an exact "iff" that my sweep falsifies in 143 of 11,266 settings, and the same false r3 attribution survives unenumerated in a generator comment.

## Source reading

**Digest + targeted reads. No full scan performed and none claimed.**

`python scripts/make_digest.py --check` was not relied on. `git status --porcelain -- chapters` returns **0 lines**: `chapters/` is clean. The dirty state is `reports/graph/frontier.yaml`, `reports/ledger.md`, the untracked `proposals/321-a-c2-spectral-bound/` and `reports/sme-scout-20261229-1113.md`. Per the standing caveat I re-pinned every load-bearing file from live bytes myself.

Live pins I re-established this session:

| file | bytes | sha256 | sha1 |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | 1,804,399 | `ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4` | `7f8eb7e16ceaa95ea97631bae9e01908091c1a23` (CRLF 10,795, bare LF 0, bare CR 0, no BOM) |
| `payload_src_r3.tex` (LF) | 6,850 | `8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22` | — (39 LF, 40 content lines) |
| canonical CRLF `INS`, **recomputed by me** through the kit's own `to_crlf_payload` | 6,893 | `ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd` | `4282fc053025101d23db92e15f7aa8102fb353cb` (CRLF 41) |
| `appH-spliced-r3.tex` (POST), **recomputed by me** by slicing PRE | 1,811,292 | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` | `f4f130e1afbcb35ac0be1d6b03c934ebee9630f4` |
| `proposal-r3.md` | 57,121 | `1cbabea8fb5040df943b121ad570500b0a1a020deb5e041cfaaed72ea61ad58c` | **not edited in place** |
| `proposal-r4.md` | 69,567 | `36093e8646abd2bb…` (matches the dispatch) | — |

Read **in full** this round: `proposal-r4.md` (1,113 lines); `review-r3.md` (273 lines); `check_321r4_m1.py` (373 lines); `out-check-r4.txt` (247 lines); `payload_src_r3.tex` (grep-audited in full, lines 27/31/40 read); `out-ma-r3.txt` (all); `MILESTONE.md` (all).

Read by targeted range: `scripts/payload_kit.py` (`to_crlf_payload`, `splice_before`); `chapters/appH-microscopic-proofs.tex` L12–27, L3147, L3149, L3160–3170, L7199–7208 and the eleven problem section/status lines (L12/16, 3551/3555, 6963/6967, 7199/7203, 8247/8251, 8500/8504, 9798/9802, 10017/10021, 10143/10147, 10288/10292, 10452/10456); `chapters/ch17-agenda.tex` L345, L385–395, L670, L732, L743; `reports/ledger.md` L9915–9930; `reports/graph/frontier.yaml` L5550–5578; `make_payload_src_r3.py` L1–40; `mc_321r3.py` L95–184 and section (0); `explore_321r2.py` L98–142; `verify_321r3.py` L1–10, L41–49, L390, L489–490; `out-bound-r3.txt` L98–115, L231–264, L296–301; `out-mc-r3.txt` sections (4)–(5); `out-payload-r3.txt` L63–77; `out-verify-r3.txt` L111–120.

**Protocol 3(a) is UNDISCHARGED and I carry it forward as an OPEN AUTHOR QUESTION**, unchanged from r2, r3 and ledger entry 230 (`reports/ledger.md` L9924, quoted verbatim in `proposal-r4.md` L160–163 and verified accurate). I did not perform a full scan and do not claim one. No file was unreadable.

## Claim under review

**Round-4 claim (record only).** No payload, script or manuscript byte changes. Two required r3 corrections applied to the record: (M-1) the gluing conditions `S(0)=0, S(1)=1` are load-bearing for **(L1)**, the collar-end first-difference bound `sup|D chi| <= M_1/delta_s`, which feeds `||Dh||_inf <= 2 M_1/delta_s` and the `8 M_1` collar-end term and `K = 40 M_1 + 4 M_2` — **not** for the vanishing of the Abel boundary terms, which follows from **H1 alone**; and (m-1) `2.6e-09` → `2.864e-09`. Plus a new reproducible check `check_321r4_m1.py` and the honest refinement that (L1) fails for the non-gluing step at **9 of 12** settings, three narrow-collar survivors.

**Original target.** Problem A, the infrared dictionary. Quoted verbatim from `chapters/appH-microscopic-proofs.tex` L16–24 (re-read live, matches `proposal-r4.md` L91–100 exactly):

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. … Neither is achieved; the general
> matrix-to-modular map, a sub-problem of the second for the chains
> that use the algebra of Definition~\ref{def:rhoD}, remains unproved.

`Status: OPEN. Priority: CRITICAL PATH.` Classification `PROGRAMME CONDITIONAL`. **Affected labels: none** — confirmed by a PRE/POST census I recomputed: `Status:` 11/11, `Priority:` 11/11, `Completion:` 11/11, `CRITICAL PATH` 12/12, all delta 0; `PROGRAMME CONDITIONAL` +1 (the payload's single scoped closer). The D1 / G-derived naming discrepancy (CLAUDE.md rule 1 and `ch17-agenda.tex` L345/L670/L732 name D1, L743 names G-derived; the appendix carries single D and G sections) is real, re-flagged at `proposal-r4.md` L142–147 and correctly left for the author.

## Checks performed

### A. Reproduction pack — re-run, all byte-identical

`python -I scripts/payload_kit.py selftest` → **SELFTEST PASS (23 positive controls fired)**.

| script | rc | output vs recorded capture |
|---|---|---|
| `check_321r4_m1.py` | 0 | `out-check-r4.txt` **byte-identical** (16,996 B, `02036f94…`, CRLF 246, bare LF 0, bare CR 0) |
| `mc_321r3.py` | 0 | `out-mc-r3.txt` **byte-identical** (8,787 B) |
| `ma_321r3.py` | 0 | `out-ma-r3.txt` **byte-identical** (2,707 B) |
| `bound_321r3.py` | 0 | `out-bound-r3.txt` **byte-identical** (26,057 B) |
| `verify_321r3.py` | 0 | `out-verify-r3.txt` **byte-identical** (11,039 B) |
| `verify_321r3.py --off-default` | 0 | `out-verify-r3-offdefault.txt` **byte-identical** (10,933 B) |
| `make_payload_src_r3.py` | 0 | run in a **scratch copy outside the repository** (the script writes `payload_src_r3.tex`; I did not let it touch the repo). Six anchors, all "occurs 1 time", `+7/+141/+386/+0/+37/+203 B` at bytes 512/3071/3903/4797/5268/6195, wrote 6,850 B `8e71c16d…` — **byte-identical to the repo pin** |

`make_payload_r3.py` was **not** re-run: see the certificate reasoning in section E. `git status` is unchanged from the start of the session; `chapters/` still 0 lines. No repo drift, no mutation by me.

Every invariant listed in the r4 reproduction pack (L640–660) matches the capture: (0) `S(0)=0.000000`, `S(1)=0.950000`, `min S'=0.050000`, `M_1` 1.400000/1.400000, `M_2` 5.400000/5.400000; (1) 42 PC-9a rows, all `0.0 0.0 0.0 0.0`; (2) 12 gluing rows ratio 1.0000 True, **9** non-gluing False and **3** True, the `n=256, c=0.25` pair `0.015625/0.015625/1.0000/True` and `0.051434/0.021875/2.3512/False`, and `1 - S(63/64) = 0.051433563` vs `1.40/64 = 0.021875000`; (3) 12 gluing rows each exactly `0.5000`, **6** non-gluing False, worst `4.5930` at `n=512, c=0.50`; (4) 12 PC-9f rows, `TV(chi)=1.000000` on every one; (5) 40 PC-9g rows, worst ratio `0.0797`; (6) `16 values min 2.864e-09 (L240) max 2.112e-08 (L250)` and exactly one `2.6e-09` at L299. I recounted every one of these row counts programmatically from the capture bytes; all agree.

### B. M-1 re-derived independently — my own construction, my own code

I wrote `C:\Users\redgi\gk321r4\gk_m1.py`, `gk_crit.py`, `gk_right.py`, `gk_final.py`, `gk_final2.py`, `gk_b.py`, `gk_super2.py` (outside the repository). I built `chi` from scratch and did **not** import the pack's builder. I used **three** non-gluing steps, none of them the researcher's: `A(t) = 0.93(3t^2-2t^3)` (`C^inf`, `A(1)=0.93`, `M_1=1.395`, `M_2=5.58`), `B(t) = 0.70t` (strictly monotone, `B(1)=0.70`, `M_1=0.70`, `M_2=0`), and `R(t) = 0.2 + 0.8(3t^2-2t^3)` (`R(1)=1` but `R(0)=0.2`), plus a deliberately wild non-monotone out-of-range step for the S-independence test.

1. **The Abel boundary terms vanish from H1 alone, for any step.** I re-derived it analytically and independently of the script: with `u(y)=(y_1-y)/\delta_s`, `u>=1 ⟺ y<=y_0` and `u<=0 ⟺ y>=y_1`, so `chi ≡ 1` on `[0,y_0]` and `chi ≡ 0` on `[y_1,n-1]` **independently of `S`**. H1 (`m+1<y_0`, `n-m-2>y_1`) with `m>=1` gives `m<=y_0`, `m+1<=y_0`, `n-m-2>=y_1`, `n-m-1>=y_1`, hence `g[0]=g[L-1]=0`; and `y_0>2` gives `chi[0]=chi[1]=1` while `n-3>y_1` gives `chi[n-1]=chi[n-2]=0`, hence `g[1]=g[L-2]=0` and `Dg[0]=Dg[-1]=0`. **No value of `S` enters.** Measured: all four end data **exactly `0.0`** at **1,029** H1-true settings (`n ∈ {17,…,1024}`, `c ∈ {0.05,…,0.70}`, `b ∈ {0.02,0.05,0.10,0.20}`) for the gluing, `A` and `B` steps; and at **52 of 52** settings for the wild step `7sin(13t)-2cos(5t)+0.5`, which is non-monotone and leaves `[0,1]` entirely. **The vanishing is S-independent.** This confirms the correction's first half and confirms it more strongly than the pack's 42-setting grid.
2. **(L1) is what gluing serves.** `A` fires at **13 of 15** (worst ratio 25.70), `B` at **15 of 15** (worst ratio **220.43**), the researcher's step at **9 of 12** (worst 2.3512 at `n=256,c=0.25`). On the gluing linear step (L1) holds at every setting with worst ratio **1.000000** — equality attained, so (L1) is sharp, not slack, across the stated class.
3. **New: `S(0)=0` is load-bearing at the *right* collar end, confirming the r4 parenthetical.** `proposal-r4.md` L289–293 says the right end needs `S(0)=0` "for the same reason". I tested it: `R(t)` glues at `S(1)=1` but not at `S(0)=0`, and (L1) then fails at **15 of 15** settings with the argmax at the **RIGHT** end in every case and **0** at the left (e.g. `n=256, c=0.25`: `sup|D chi| = 0.200580` against `M_1/ds = 0.018750`). Analytically: the last in-collar site has `u ∈ (0,1/ds]`, so the jump is `R(u) >= R(0+) = 0.2` independent of `delta_s` while `M_1/delta_s → 0`. **Both gluing conditions are load-bearing, one per end.** This strengthens the correction; it is a fact the r4 document asserts but does not measure.
4. **The MVT mechanism, verified.** With `S(1)=1` and `S` Lipschitz `M_1`: `1 - S(u) = S(1)-S(u) <= M_1(1-u)` and `1-u = (1-frac(y_0))/delta_s <= 1/delta_s`, so the left-end jump `<= M_1/delta_s` for **every** `delta_s`. Measured 0 violations in 5,840 settings. Without gluing the jump tends to `1-S(1) > 0` while `M_1/delta_s → 0`, so failure is forced asymptotically. This is the precise sense in which gluing is a hypothesis and not a coincidence, and it is what `proposal-r4.md` L324–326 claims.
5. **The two other attributions, with negative controls of my own.** Dropping `0<=S<=1` (`S(1)=3`) makes the *input* of the `||h||_inf<=1` derivation fail: `||chi||_inf = 2.999863 > 1`. Dropping monotonicity (a `sin` ramp) breaks `TV(chi) <= 1`: `TV = 1.987728 > 1`, hence `||Dh||_1 <= 2TV(chi) <= 2` fails. With `0<=S<=1` and monotone, `TV(chi) = 1.000000` and `||h||_inf <= 1` for the gluing, `A` and `B` steps alike. **Both attributions are correct and neither uses gluing**, so neither can be the step M-1 is about.
6. **The shipped chain is intact.** I re-derived the arithmetic by hand: `2||Dh||_inf||Dh||_1 = 2(2M_1/ds)(2) = 8M_1/ds`; `2||h||_inf||D^2h||_1 = 2(1)(2(M_2+8M_1)/ds) = (4M_2+32M_1)/ds`; sum `(40M_1+4M_2)/ds`, so **`K = 40M_1+4M_2` is correct**. The `K` values in PC-9g check out analytically: linear 40.000 (`M_1=1, M_2=0`), cubic 84.000 (`M_1=1.5, M_2=6`), quintic 98.095 (`M_1=1.875, M_2≈5.774`).
7. **`||Dh||_inf` at the worst setting, resolved.** `proposal-r4.md` L310 claims worst ratio `4.5930` at `n=512, c=0.50`. I first mis-predicted `4.27` by assuming the argmax sat at the collar-end site; the true argmax is at `k = 128 - m = 77`, where `D chi[77] = 0` (flat left plateau) and `D chi[128] = -0.0502364`, so `||Dh||_inf = sup|D chi|` exactly and `0.0502364/0.0109375 = 4.5930`. **The researcher's number is right**; my initial hand estimate was wrong, and I record that here.
8. **The `0.5000` factor-2 margin.** All 12 gluing rows of PC-9d read exactly `0.5000`, matching r3's independent measurement and the (L6) refinement being recorded-not-shipped.

### C. m-1 — verified against the captures

`out-bound-r3.txt` carries **exactly 16** `C_2/bound` values (L234–264), minimum **`2.864e-09` at L240** (`n=64, c=0.50`, linear) and maximum **`2.112e-08` at L250** (`n=256, c=0.25`, exact `C^inf`). The string `2.6e-09` occurs **exactly once**, at **L299**, inside a `|G(q)|/n` line (`n=1024`, compact, `c=0.25`, exact `C^inf`, `q=128`) — a different quantity. `out-mc-r3.txt` section (4) carries the same 16-setting table with the same minimum at the `n=64, c=0.50` linear row (verified by reading the table directly; note the r4 script's regex does not match it because the value is in a separate column, so section (6) prints only the `out-bound-r3.txt` line — the claim is nonetheless true). `proposal-r3.md` L56 carried the defect and L221 already had `2.864e-09` correctly. **The r4 Result line (L76–77) reads `2.864e-09` / `2.112e-08`; `2.6e-09` appears in `proposal-r4.md` only inside passages that quote-and-correct it** (L57–58, 199, 385–391, 507, 617, 733, 823, 1090). CLAUDE.md rule 7 is discharged.

### D. m-2 … m-5 dispositions — consistent with review-r3.md

- **m-2** (`proposal-r4.md` L405–439, R4-D3): the `1/A` clause is dropped *and* qualified, satisfying r3's conditional instruction. Every number in the restated bullet checks out against `out-ma-r3.txt`: `6.79e-13`, `0.0198`, `8103.8` (`n=256,c=0.25`, linear), `108.5` and `65.9` (`n=64,c=0.25`), and the capture's own note "review-r2 M-A measured 184.9 at n=64". `A_old = 16.0`, `A_new = 80.0` are read from `out-mc-r3.txt` section (4) as claimed, and `108.5 × 5 = 542.5` is correct. The `184.9` figure is marked construction-dependent and explicitly **not** `PRIOR-CLAIM-ERROR` — I agree with that classification: nothing merged or accepted was wrong, and the r2 *finding* is confirmed more strongly.
- **m-3 / m-4** (L441–478, R4-D4/R4-D5): not applied, recorded. This matches r3 exactly ("not required", "disproportionate", "acceptable as shipped and no revision required"). The three stated reasons are accurate, and I confirm the cost claim: a payload byte change would invalidate all four pins and force generator + CRLF + splice + compile re-certification. The compressed gloss is present verbatim at `payload_src_r3.tex` line 31 as described.
- **m-5** (L480–489, R4-D6): recorded, not edited. Coverage verified: `mc_321r3.py` section (0) asserts monotonicity, range in `[0,1]`, `S(0)=0` and `S(1)=1` for all five pack steps on a 200,001-point grid, and `verify_321r3.py` C9 (L489–490) asserts the M-C repair in both directions. r3 said "no action required"; recording rather than editing a pinned artifact is the consistent handling.

### E. Payload identity and the certificate — the reasoning, stated explicitly

All four pins are byte-identical, and I recomputed two of them rather than reading them:

- `INS = to_crlf_payload(payload_src_r3.tex)` → 6,893 B, `ca4d0ed5…`, sha1 `4282fc05…`, CRLF 41. **Matches.**
- `POST = splice_before(PRE, ANCHOR, INS)` → 1,811,292 B, `21f9e956…`, sha1 `f4f130e1…`, and **byte-identical to `appH-spliced-r3.tex` on disk**. `POST == PRE[:i] + INS + PRE[i:]` by slicing as well as by `replace`; `len(POST) == len(PRE) + len(INS)` exactly (1,804,399 + 6,893); anchor unique at byte 469775 = PRE line 3167, preceded by a CRLF blank line; CRLF 10,795 + 41 = 10,836; bare LF 0, bare CR 0; backslash delta 98,638 − 98,170 = **468** (the item-144 escape guard); the payload occurs verbatim in POST at lines 3167–3207 with the anchor at POST line 3208, exactly as `proposal-r4.md` L567–569 states.

**Therefore re-running pdflatex is not required, and I did not run it.** The reasoning: the compile certificate is a deterministic function of the spliced bytes together with the unchanged preamble and the unchanged `chapters/` tree. Every input to it (PRE, ANCHOR, INS) and its output (POST) are pinned and verified byte-identical this session, no script byte changed, and `chapters/` is clean at 0 lines. A re-run could only reproduce the recorded result. The recorded certificate is present and complete in `out-payload-r3.txt` L63–77: `rc=[0,0,0,0]`; undefined citations 0, undefined references 0, multiply defined 0; `bibtex Warning--: 0`; Overfull hbox total 1, **above 2.0pt: 0**, max `0.245pt`; 712 pages; all five probes found; `git diff --check` rc=0 with the injected trailing-space control **FIRED**; `CERT PASS`. Right-margin discipline is therefore unaffected this round, and no new manuscript text is proposed.

### F. Content, labels and payload invariants (re-verified on the unchanged payload)

0 `\label`, 0 `\cite`; the three `\ref` targets `ass:dictionary` (`ch03-matrix-action.tex`), `def:rhoD` (`ch06-entanglement-equilibrium.tex`), `sec:status-A` (`appH`) are all defined, so no undefined and no duplicate reference is possible. `PROGRAMME CONDITIONAL` occurs exactly once, at the end; no repeated closing status line. No process language other than the operator name `\operatorname{round}` (one occurrence, at byte 552 inside `\operatorname{round}(bn)`). `40M_1+4M_2` exactly once; `32M_1` (the L6 refinement) **zero** times — correctly recorded, not shipped. All stale r2 strings (`2M_2/\delta_s`, `8M_1+4M_2`, `physical collar width`, `\lfloor bn\rfloor`) occur **zero** times. Payload line 27 attributes the vanishing to the H1 clause exactly as `proposal-r4.md` L799–804 claims, so **there is nothing to correct in the payload** and R4-D1's rejection of "also correcting the payload" is right. Line 40 carries the demoted-dichotomy clause, the bound-not-limit clause, the m-e family-separation clause and "nothing here closes Problem~A"; `appH` L3147/L3149/L3164/L3165 are as cited.

### G. Supersession — verified file by file from live bytes

I hashed all 40 folder files and cross-checked every 64-hex token in `proposal-r4.md`:

- **Every** folder file other than `proposal-r4.md` itself has its full live sha256 recorded in the supersession tables, and **every recorded hash matches the live bytes** (40/40). `proposal-r4.md` records its own row as "(this file; hashed after write) … recorded by the orchestrator", which is correct.
- The only two 64-hex tokens in `proposal-r4.md` matching no folder file are the manuscript `PRE` hash `ca2732c7…` and the canonical `INS` hash `ca4d0ed5…` — both verified against live manuscript bytes / my own recomputation. **No stale and no invented hash anywhere.**
- **M-D stays closed:** the `verify_321r2.py` row records *both* hashes, the stale r2 record `a735f6ad…` / 21,950 and the live `ff7e968f217352687182abb8d6121271e11e4f862f1beaa93cbf8c4aa562556e` / 22,027.
- **`proposal-r3.md` was NOT edited in place:** still `1cbabea8…` / 57,121 B, and its L56 (`2.6e-09`), L331–333 and D2 at L643–650 ("vanishing Abel boundary terms") are intact and marked superseded. The convention is applied correctly and is the right one.
- Every r1 and r2 pin recorded in `review-r3.md` section G matches live (`proposal-r1.md e2efcd53…/31,061`, `review-r1.md 94f3de3b…/36,100`, `review-r1-provisional.md a734b206…/30,464`, `sme-consult-r1.md ccdc19bf…/26,728`, `explore_321.py cca2f1c0…/7,190`, `investigate_321.py 592f4acd…/5,617`, `verify_321.py 52dc0d98…/12,050`, `proposal-r2.md 091de3e9…/59,293`, `payload_src_r2.tex 50604627…/6,076`, `bound_321r2.py ede6bf3c…/29,826`, `make_payload_r2.py 73cc7f33…/3,041`, `explore_321r2.py 3106efc3…/14,976`, `investigate_321r2.py ff636171…/8,940`, `appH-spliced-r2.tex c7ccd143…/1,810,518`).
- Determinism re-confirmed: `out-explore-r2.txt` and `out-explore-r3.txt` are byte-identical (`3922298f…`), as are `out-investigate-r2.txt` / `out-investigate-r3.txt` (`726e4a4b…`).

### H. Numbers audit (CLAUDE.md rule 7)

Every specific number I could trace is sourced: `2.864e-09`/`2.112e-08`/L240/L250/L299 (C); `108.5`, `65.9`, `8103.8`, `6.79e-13`, `0.0198`, `184.9`, `16.0`, `80.0`, `542.5` (D); `+0.108`, `+0.056`, `+0.036` at `b=0.05,0.10,0.20` (sourced at `out-verify-r3.txt` L118–120, section C8); "U-L3 loose by a factor 40-140" (sourced at `out-bound-r3.txt` L106, L115); "seven orders of magnitude"; `42`, `40`, `9`, `3`, `6`, `12`, `0.0797`, `4.5930`, `2.3512`, `1.1756`, `0.5000`, `0.051433563`, `0.021875000`, `1.40`, `5.4`, `0.95` (A/B above); `712 pages`, `0.245pt`, `23 controls`, `468 backslashes`, all four hashes and both sha1s (A/E); ordinal 231 and proposal ID 321 (`reports/ledger.md` L9926, verified); "last literal scan ordinal 222 / gk310" and the structural-issue wording (ledger L9924, verbatim). **No invented number found.**

### I. Milestone — triggers assessed freshly against `MILESTONE.md`

1. **Derives an important remaining step** for a current critical-path problem? **No.** Round 4 adds no new mathematics: it corrects a *reason* attached to an existing hypothesis and fixes one number. The package remains a conditional bound on one constructed family; nothing touches `ass:dictionary` or the matrix-to-modular map.
2. **New no-go ruling out a class of routes the manuscript keeps open?** **No.** The (L1)-failure results are about steps *outside* H2 and clarify why hypotheses are stated. They rule out no route the manuscript keeps open. (My `R(t)` right-end result is a strengthening of an attribution, not a no-go.)
3. **An already merged or accepted claim is wrong?** **No.** `chapters/` is clean and contains no part of package 321; the false attribution lived in an unmerged proposal record and in a generator comment, both handled inside the package before integration, and r3's verdict was ACCEPT WITH REQUIRED REVISIONS, so nothing was accepted as correct on this point. I also concur with r3's ruling that the `184.9` imprecision is a gatekeeper-side imprecision, **not** `PRIOR-CLAIM-ERROR`.
4. **Proposes a status, priority or completion-classification change?** **No.** "Affected labels: none"; my PRE/POST census deltas are 0 for all four markers.
5. **Structural change to the NAMCG core, or a scope change making a critical-path dependency optional?** **No.**

**MILESTONE: none.** I agree with the researcher's assessment.

## Findings

### Major

**None.** M-1 is closed and verified in both directions on my own constructions; m-1 is closed and sourced; all four r2 majors and all r2/r3 minors remain closed and were not reopened.

### Minor

**m-A (new, r4) — the stated (L1)-failure criterion is not an "iff"; it is a conservative one-sided bound.**
*Location:* `proposal-r4.md` L319–321 ("Research and reasoning" 1), L534 (claim-classification row 11, classed **"established measurement"**), L872–874 (R4-D8), L1066–1068 (Special instructions).
*Finding:* the document states "`(L1)` fails iff `1 - S(1 - 1/delta_s) > M_1/delta_s`" and classifies it as established.
*Reason:* I measured it. Over **11,266** H1-true settings (`n = 16…399`, `c ∈ {0.05,…,0.77}`, two of my own non-gluing steps `A` and `B`), the stated criterion disagrees with the measured (L1) outcome in **143** cases — always in the direction "criterion says fails, (L1) actually holds" (e.g. `n=16, c=0.05`, `B`: criterion 0.0781 vs `M_1/ds = 0.0764`, measured holds). The exact criterion uses the *actual* left-end stencil argument `u* = (y_1 - (floor(y_0)+1))/delta_s ∈ [1 - 1/delta_s, 1)`: `(L1)` fails iff `1 - S(u*) > M_1/delta_s`, and that form had **0 disagreements in 11,266**. Cause: `S` increasing gives `1 - S(u*) <= 1 - S(1-1/delta_s)`, with equality iff `y_0` is an integer, so the stated form uses the worst-case jump over the fractional part of `y_0`. **Every number the document reports is nevertheless correct**: on its own 12-setting grid both forms match the measurement in 12 of 12 (the disagreement needs the criterion's upper bound to clear `M_1/delta_s` while the true jump does not, and the nine reported fires have comfortable margin). The defect is the generalisation, not the data. It matters because row 11 is classed "established", and because this round exists precisely to correct an over-generalised statement about a hypothesis.
*Required action:* narrow the wording (no new physics, no new assumption). Smallest accurate form:

```
(L1) fails  iff  1 - S(u*) > M_1/delta_s,   u* = (y_1 - (floor(y_0)+1))/delta_s
```

with one sentence noting `u* ∈ [1 - 1/delta_s, 1)` and that `1 - S(1 - 1/delta_s) >= 1 - S(u*)` is the worst case over the fractional part of `y_0`, attained with equality when `y_0` is an integer — which is why the conservative form and the exact form agree on all 12 reported settings. Row 11's class should then read "established measurement (exact form; the conservative `1-1/delta_s` form agrees on the reported grid)".

**m-B (new, r4) — the same false r3 attribution survives in a generator comment that the supersession record does not enumerate.**
*Location:* `proposals/321-a-c2-spectral-bound/make_payload_src_r3.py` **L33–35**; and `proposal-r4.md` L506 (the M-1 disposition row's "Where" column) and L737 (the supersession row for `make_payload_src_r3.py`, which says only "byte-identical").
*Finding:* the comment block above `E_MB_OLD`/`E_MB_NEW` reads "the round-2 chain already used `||h||_inf <= 1` (needs `0<=S<=1`), **the boundary terms of the Abel summation vanish only if the collar glues (needs S(0)=0, S(1)=1)**, and `TV(chi) <= 1` needs monotonicity." That is verbatim the claim M-1 falsifies. `proposal-r4.md` enumerates the false attribution's locations as `proposal-r3.md` L331–333 and D2 L643–650 only.
*Reason:* a repository-wide grep for the clause returns exactly three hits outside `proposal-r4.md`/`review-r*.md`: `proposal-r3.md` L332 (superseded ✓), `make_payload_src_r3.py` L34 (**not** superseded, not noted), and `check_321r4_m1.py` L11 (which states the *corrected* version ✓). So the record correction is incomplete by one location. It is a Python comment: it is never rendered, it does not affect the generator's output (`E_MB_NEW` is correct, and I re-ran the generator to confirm the pinned payload reproduces byte-identically), and it affects no constant, hypothesis or scope.
*Required action:* a **one-line record note**, applying the convention r4 already uses for `proposal-r3.md` — keep `make_payload_src_r3.py` byte-identical and record that its L33–35 comment carries the superseded r3 attribution. **Do not edit the pinned script**: that would stale a hash recorded in two places for no mathematical gain, exactly the reason R4-D6 gives for m-5. No payload byte changes, so no re-certification.

**m-C (new, trivial) — the reproduction pack's "Teeth" description overstates what the asserts enforce.**
*Location:* `proposal-r4.md` L662–666.
*Finding:* the pack says PC-9c and PC-9e "are `assert fire` / `assert fire2` that FAIL if (L1) or `||Dh||_inf` were to hold for the non-gluing step".
*Reason:* `assert fire` and `assert fire2` require **at least one** firing setting, not all 12; and the denominator "12" and the three named survivors ("`n=64 c=0.15`, `n=64 c=0.25`, `n=128 c=0.15`") are hardcoded strings in `check_321r4_m1.py` L208–209 rather than derived from the loop, so a grid change would silently stale them. The numerator *is* printed dynamically (`len(ng2)`, `len(fire2)`), and I verified 9 and 6 independently. The controls are **not dead** — they fire, and they would fail if the phenomenon disappeared entirely.
*Required action:* optional. If the line is touched, say "at least one setting" or derive the counts and the survivor names from the loop. Not gating.

**Trivial, no action required** (recorded so the author sees them; none affects a claim): `proposal-r4.md` L188 says "`payload_src_r3.tex` (all 39 lines)" — the LF source has 39 LF and 40 content lines (the canonical `INS` is 41 CRLF-terminated lines, which is the figure r3 used); L203 says the sme-scout file is "372 lines" (373 by the same convention); L189 cites ledger entry 230 as "L9916-9927" (the block is L9920–9926 under `sed` line numbering — the file carries legacy bare CRs, so a universal-newline split shifts it by ~5; the quoted *text* is verbatim correct at either numbering); and `frontier.yaml` is cited as L5550–5575 at L151/L966 but L5550–5581 at L189, the latter spilling into the next edge.

### Round-3 findings: every one re-verified

| r3 | r4 disposition | my verification |
|---|---|---|
| **M-1** (major, record only) | APPLIED, attribution corrected to (L1) in both locations; D2 headline kept; payload untouched | **CLOSED and confirmed independently.** Both halves re-derived with my own constructions: the vanishing is S-independent at 1,029 + 52 settings including a wild non-monotone out-of-range step; (L1) is what gluing serves, firing at 13/15 (`A`), 15/15 (`B`) and 9/12 (the researcher's step), with (L1) sharp (ratio 1.000000) across the gluing class. **New supporting fact I measured:** `S(0)=0` is load-bearing at the *right* end (`R(t)` fails 15/15, all at the right end, 0 at the left), which the r4 document asserts but does not test. The two other attributions confirmed with negative controls. |
| **m-1** | APPLIED as a correction, not a deletion | **CLOSED.** `2.864e-09` at L240 is the minimum of exactly 16 values, `2.112e-08` at L250 the maximum, `2.6e-09` exactly once at L299 as a `|G(q)|/n` entry; the r4 Result line no longer carries it. |
| **m-2** | APPLIED: `1/A` clause dropped and qualified | **CLOSED.** Every figure traced to `out-ma-r3.txt` / `out-mc-r3.txt`; `542.5 = 108.5 × 5` correct; `184.9` marked construction-dependent, not `PRIOR-CLAIM-ERROR` — I concur. |
| **m-3** | NOT APPLIED (optional) | **Consistent with the r3 disposition.** Gloss verified present verbatim at payload line 31; the re-certification cost claim is accurate. |
| **m-4** | NOT APPLIED (optional) | **Consistent.** r3 ruled the repetition acceptable; r4's D4 confirmation stands. |
| **m-5** | RECORDED, NOT EDITED | **Consistent.** Coverage verified in `mc_321r3.py` section (0) and `verify_321r3.py` C9. |
| r2 M-A…M-D, m-a…m-e; r1 (15) + SME (3) | all CLOSED, none reopened | Consistent. No r1/r2 file modified; all byte-identical. |

**Open at r3: 0/1. Open at r4: 0/0** (no blocking, no major). Three minor findings, all record-only, none gating integration.

## Scope of what is established

**Established (verified identities and derivations; re-derived by me this round):**
- The vanishing of the lattice-end data — and hence of the boundary terms of the two-fold Abel summation — **follows from H1 alone, for any step**, including steps that are not monotone and leave `[0,1]`. I re-derived the implication chain analytically and measured it at 1,029 settings (three steps) plus 52 settings (a wild step), all exactly `0.0`. **DERIVED.** This is the corrected M-1 attribution and it is now established on my own construction, not inherited.
- **(L1) `sup|D chi| <= M_1/delta_s` is sharp on the stated class** (worst ratio 1.000000, equality attained on the linear step) and **is what the gluing conditions buy**: with `S(1)=1` the MVT gives `1-S(u) <= M_1(1-u) <= M_1/delta_s` for every `delta_s` (0 violations in 5,840 settings); with `S(1)<1` the jump tends to `1-S(1)>0` while `M_1/delta_s → 0`. **DERIVED.**
- **New this round: both gluing conditions are load-bearing, one per collar end.** `S(1)=1` serves the left end; `S(0)=0` serves the right end, where the last in-collar site has `u ∈ (0,1/ds]` so the jump is `>= S(0+)` independent of `delta_s`. Measured with `R(t) = 0.2+0.8(3t^2-2t^3)`: (L1) fails at 15/15, argmax at the right end in every case, 0 at the left. **DERIVED and measured.**
- `||h||_inf <= 1` uses `0<=S<=1` (dropping it: `||chi||_inf = 2.9999`); `TV(chi) <= 1` uses monotonicity (dropping it: `TV = 1.9877`), hence `||Dh||_1 <= 2TV(chi) <= 2`. **DERIVED, with negative controls.**
- `K = 40M_1 + 4M_2` and `A = K/(2c)`: arithmetic re-derived by hand and the per-step `K` values (40.000 / 84.000 / 98.095) checked analytically. **DERIVED** (carried from r3, unchanged).
- All r3 established items carry forward unchanged: the closed form of `C_2`, the reflection identity, `D^2(h^2) = (Dh)^2 + (Dh[y+1])^2 + 2h[y+1]D^2h`, (L1)–(L5), `|E| <= 4` tight, the falsity of the round-2 `||D^2h||_1 <= 2M_2/delta_s`, `Psi = 54.712015`, and the divergence of both diagonals of the one-difference envelope constant.

**Conditional (holds only under H1–H3 as stated; the hypotheses are checked, not assumed):**
- `C_2(n) <= A^2 Psi` for `n >= 3` on the compact-support family with a `C^2` **monotone** step, `S(0)=0`, `S(1)=1`, `0<=S<=1`, strictly interior collar at fixed physical width. **PROGRAMME CONDITIONAL**, not DERIVED.
- The exact form of the narrow-collar criterion is `(L1)` fails iff `1 - S(u*) > M_1/delta_s` with `u* = (y_1 - floor(y_0) - 1)/delta_s`. The conservative `1-1/delta_s` form the document states agrees with it on all 12 reported settings but is **not** an iff in general (finding m-A). The survivor count is construction- and grid-dependent — 3 of 12 for the researcher's step, 2 of 15 for my `A`, 0 of 15 for my `B` — which is why R4-D8's refusal to overstate is the correct handling.

**Open / not established:** convergence of `C_2(n)` to a continuum value and identification of the limit (fit-grade only); anything about the `tanh` / smooth-profile family; the mechanism behind the measured compact-support exponents (r1 M2, still unresolved); and **the general matrix-to-modular map, which is Problem A's recorded gating step.** Nothing in this package touches it, and `proposal-r4.md` says so plainly at L970–971 and L1016–1018.

**DERIVED-in-part, PROGRAMME CONDITIONAL, still OPEN.** Problem A remains `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` / `Completion: PROGRAMME CONDITIONAL.` No label change is proposed and none is made. Spacetime and the metric remain emergent; nothing in this package touches the NAMCG core.

**Avenues that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive). This is a bounded conditional result, not a no-go, so the relaxations that could still help are listed and ranked. I confirm the researcher's r4 ranking (L933–968) and change no rank — round 4 produced no new positive derivation data:

1. **A cancellation route for the `tanh` family.** Still most promising and positive-aimed. Round 4 sharpens it in one specific and correct way (L944–947): since the Abel boundary terms already vanish for the compact family from H1 alone, a cancellation argument for the `tanh` family must overcome non-vanishing end data of size independent of `n` and gain from the **interior** of the collar, not from the ends. That is an accurate reading of my verification and it narrows the search space usefully.
2. **The continuum question for the compact family.** Boundedness established, chain class-complete; convergence plus identification of the limit is the next step that would actually feed `ass:dictionary`. Currently fit-grade.
3. **Relaxing H1 (strictly interior collar).** Round 4 makes this more concrete and I confirm the sharpening (L952–956): the `8M_1` term is entirely a collar-end effect bought by gluing through (L1), and my `R(t)` test adds that a collar reaching the end would break *both* ends' gluing arguments at once, so a variant absorbing it must handle the left-end jump `1-S(u*)` and the right-end jump `S(u*)` separately. Within-core; I do not originate it.
4. **Relaxing the `C^2` clause.** A `C^{1,1}` or bounded-variation-on-the-collar hypothesis would admit the 400-point table step; (L1), (L3), (L4) need only `C^2` in the bulk, so the narrowing is local to (L2).
5. **Tightening the bound.** Real but lowest value per unit effort; the slack is in U-L3 (loose 40–140x, sourced) and in the un-optimized `K`. Does not change the claim's scope.
6. **Avenue 1 itself**, the rank-1 relaxation `A.omega-eps-compact-support-profile-fixed-width` (`frontier.yaml` L5550–5576, `state: untried`, `closure_relevance: gate`, `rank_post330: 2`). I re-read the edge live and confirm the researcher's four scope conditions (L916–928), including the r3 addition that any frontier note quoting an `A` must use the **repaired** `K = 40M_1+4M_2`.

**None of these transfers to the gating matrix-to-modular map.** Stated plainly for the orchestrator, as at r3: this package is not progress on A's gating step, and the edge's `closure_relevance: gate` concerns the parent edge's growth clause, not `ass:dictionary`.

## Recommended disposition

**The payload may be integrated unchanged; the two record corrections (m-A, m-B) are one-line markdown notes and do not gate that integration.**

- **Integration target is unchanged and re-verified by me from live bytes.** Splice `payload_src_r3.tex` (canonical CRLF, 6,893 B, `ca4d0ed5…`) into `chapters/appH-microscopic-proofs.tex` at PRE `ca2732c7…` / 1,804,399 B, immediately before the unique anchor `\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}` at byte 469775 (line 3167), preceded by a CRLF blank line; POST `21f9e956…` / 1,811,292 B. This is a **replacement of the r2 block, not an addition** — package 321 was never integrated, so no r2 text exists in the manuscript. This is a review verdict, not merge approval; only the author merges. The integrator must re-verify the anchor against the tree at integration time, since another chain may have moved it.
- **No certificate re-run is needed** for the record corrections, for the reason stated in section E: PRE, ANCHOR, INS and POST are all pinned and byte-verified, no script byte changed, `chapters/` is clean, and the recorded certificate is complete (`CERT PASS`, 0 undefined refs/citations, 0 Overfull above 2pt, max 0.245pt, 712 pages, `git diff --check` clean with control fired).
- **m-A and m-B should be applied to `proposal-r4.md` as record notes** (markdown only; no payload, script or manuscript byte; no re-certification; no re-pin of any existing file beyond adding the note). The exact wordings are supplied in the findings. Both are `RESEARCHER-DECISION` items and I state the questions without choosing for the researcher:
  - *m-A.* Whether to (i) replace the "iff" with the exact `u*` form plus one sentence on the conservative bound, or (ii) keep the conservative form and relabel row 11 from "established measurement" to "established on the reported grid; conservative in general". Option (i) is the smaller accurate record and matches R4-D8's own stated preference to narrow rather than overstate; option (ii) preserves the current bytes of the narrative. Either favours the infrared derivation equally, since no constant, hypothesis or scope changes.
  - *m-B.* Whether to (i) add a one-line note to the M-1 disposition row and the `make_payload_src_r3.py` supersession row recording that its L33–35 comment carries the superseded r3 attribution, or (ii) leave the enumeration at the two `proposal-r3.md` locations. I recommend (i): it costs one line, keeps the pinned script byte-identical (the R4-D6 convention), and closes the last place a future agent could re-encounter the false reason. Option (ii) leaves that path open.
- **m-C is optional** and I do not require it.
- **Do not edit `proposal-r3.md`, `make_payload_src_r3.py`, `bound_321r3.py` or any other pinned artifact in place.** The supersession convention r4 adopts is correct and I verified it holds for all 40 files.
- **Blind second-gatekeeper step: not required.** My verdict is not a bare `ACCEPT`, the flags contain neither `BREAKTHROUGH` nor `LABEL-CHANGE-PROPOSED`, and the milestone code is not M1.
- **Round accounting for the orchestrator:** this is round 4 on the item. `PROGRESS: improving` (r3 had 0 blocking + 1 major; r4 has 0 blocking + 0 major; M-1 and m-1 closed, nothing reopened), so the `MAX_ROUNDS` extension remains available under `MILESTONE.md` if the two one-line record notes are applied and a round 5 confirms them. If the author prefers, the payload can be integrated now on the strength of the r3 ACCEPT WITH REQUIRED REVISIONS disposition plus this round's verification, with m-A and m-B logged as record notes in the same commit — the payload does not depend on either.

## Corrected snippet

No new physics and no new assumption is needed. Both corrections are to `proposal-r4.md` (markdown, not manuscript); no payload, script or manuscript byte changes.

**1. m-A — `proposal-r4.md` L319–321 ("Research and reasoning" 1).** Replace

```
(L1) fails  iff  1 - S(1 - 1/delta_s) > M_1/delta_s,
```

with

```
(L1) fails  iff  1 - S(u*) > M_1/delta_s,   u* = (y_1 - (floor(y_0)+1))/delta_s,
```

and add after the existing sentence at L323–324:

```
Here `u*` is the argument the left-end lattice stencil actually evaluates, and
`u* in [1 - 1/delta_s, 1)`, with equality on the left attained when `y_0` is an
integer. Since `S` is increasing, `1 - S(u*) <= 1 - S(1 - 1/delta_s)`, so the
conservative form `1 - S(1 - 1/delta_s) > M_1/delta_s` is sufficient to predict
failure but not necessary; it agrees with the exact form on all 12 settings
reported above, where `y_0` is an integer at eight and the nine failures clear
`M_1/delta_s` by a wide margin.
```

and relabel claim-classification row 11 (L534) from "established measurement" to "established measurement (exact `u*` form; the conservative `1-1/delta_s` form agrees on the reported grid)".

**2. m-B — `proposal-r4.md` L506 (M-1 disposition row) and L737 (supersession row).** In the M-1 row's "Where" column append:

```
; the same superseded attribution also occurs in a comment at
`make_payload_src_r3.py` L33-35, recorded here and in the supersession table
```

and change the `make_payload_src_r3.py` supersession row's Status from "byte-identical" to:

```
byte-identical. Its L33-35 comment carries the superseded round-3 attribution
("the boundary terms of the Abel summation vanish only if the collar glues");
superseded by this document, not edited in place (the same convention as
`proposal-r3.md`). The generator's output is unaffected.
```

Extra assumptions: none. New physics: none.