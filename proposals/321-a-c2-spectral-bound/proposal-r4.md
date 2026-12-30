# Proposal 321-a-c2-spectral-bound, round 4

Round 4 of package 321. Revision round on `review-r3.md` (verdict: ACCEPT WITH
REQUIRED REVISIONS, MILESTONE none, FLAGS RESEARCHER-DECISION, PROGRESS
improving, OPEN 0/1). This is a **record-only** round: **no payload byte
changes, no script changes, no manuscript changes.** The two required
corrections (M-1 and m-1) are applied to the record document below; every r1,
r2 and r3 file is kept byte-identical and `proposal-r3.md` is **not** edited in
place, because `review-r3.md` pins it at `1cbabea8...` / 57,121 B and an in-place
edit would stale that pin (the exact M-D failure mode).

---

## Result

**The mathematical content of the package is unchanged from round 3 and was
already verified by the gatekeeper this round.** Round 4 changes the record, not
the result.

**What the package establishes** (re-derived and independently confirmed by the
gatekeeper at r3, all of it carried forward unchanged): for the box lattice of
`n` sites, a region cut `chi[y] in [0,1]` with compact support, a monotone step
`S` with `S(0)=0`, `S(1)=1`, `0 <= S <= 1`, `C^2` on `[0,1]`,
`M_1 = sup|S'|`, `M_2 = sup|S''|`, collar width `delta_s = cn` in lattice sites
(`c in (0,1)` fixed, so the physical width `delta_s/n = c` is fixed under
refinement), collar strictly inside the box (`m+1 < y_0`, `n-m-2 > y_1`),
separation `m = max(1, round(bn))`:

```
C_2(n) <= A^2 (Psi_p + Psi_q)   for every n >= 3,
A = K/(2c),   K = 40 M_1 + 4 M_2,   Psi = 54.712015,   all independent of n.
```

**What round 4 corrects, and the one thing it adds.**

1. **M-1 (required, record only).** Round 3 attributed the gluing hypotheses
   `S(0)=0, S(1)=1` to the vanishing of the Abel boundary terms. That
   attribution is false, and the gatekeeper falsified it with an explicit
   counterexample inside the stated class. I have now **independently re-derived
   and re-measured both halves of the correction** with a new script
   (`check_321r4_m1.py`, `out-check-r4.txt`), reproducing the gatekeeper's
   numbers exactly:

   - the vanishing of the Abel boundary terms follows from **H1 alone** (the
     collar strictly inside the box), for *any* step, gluing or not;
   - the gluing conditions are load-bearing for a different step: **(L1)**, the
     collar-end first-difference bound `sup|D chi| <= M_1/delta_s`, on which
     `||Dh||_inf <= 2 M_1/delta_s` and hence the new `8 M_1` collar-end term
     rest. With the non-gluing step at `n = 256, c = 0.25`,
     `sup|D chi| = 0.051434` against `M_1/delta_s = 0.021875`, ratio `2.3512`,
     so (L1) fails and `K = 40 M_1 + 4 M_2` would not be justified.

   The corrected sentences are in "Research and reasoning" 1 and in "Decisions
   Taken" R4-D1. **The payload text is correct as shipped and is not changed.**

2. **m-1 (required, record only).** Round 3's "Result" quoted the
   `C_2/bound` range as starting at `2.6e-09`. No `C_2/bound` value of
   `2.6e-09` exists in any r3 capture. The corrected value is **`2.864e-09`**,
   the minimum over the 16 assembled settings, audited in "Research and
   reasoning" 2.

3. **New this round: a reproducible check of the corrected attribution.**
   `check_321r4_m1.py` is a new file; it modifies no existing script. It
   asserts seven controls (PC-9a ... PC-9g), each with teeth, and it records one
   nuance the counterexample alone does not show: **(L1) fails for the
   non-gluing step at 9 of the 12 settings tested, not at all 12**, because at a
   narrow collar the ramp slope `M_1/delta_s` already exceeds the non-gluing
   gap. The criterion and the exception are stated in "Research and reasoning" 1
   rather than hidden. This does not weaken the correction: gluing is what makes
   the gap vanish for *every* `delta_s`.

**Honest scope, unchanged from rounds 2 and 3 and restated.** This is a uniform
bound on `C_2` for the compact-support monotone-step family. It is **not** a
proof of convergence of `C_2(n)` to a continuum value, it does **not** identify
the limit, and **nothing here closes Problem A**. The bound is loose by seven
orders of magnitude against the measured values (`C_2/bound` between `2.864e-09`
and `2.112e-08` across the 16 assembled settings), so it carries no information
about the growth *rate*.

**Payload status for integration.** The payload is byte-identical to the r3
pins and may be integrated unchanged, exactly as the gatekeeper dispositioned:
*revise the record, then integrate*.

---

## Target and status

**Problem A** (`sec:status-A`, `chapters/appH-microscopic-proofs.tex` L12-24,
re-read live from the working tree this round):

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it. Neither is achieved; the general
> matrix-to-modular map, a sub-problem of the second for the chains
> that use the algebra of Definition~\ref{def:rhoD}, remains unproved. A
> scope-limited Presentation-B model may retain
> Assumption~\ref{ass:dictionary} and claims no derivation from the
> matrix model.

`chapters/ch17-agenda.tex` L388: `\emph{OPEN; CRITICAL PATH for the
matrix-derived label.}`

- **Original target:** `ass:dictionary` derived, or the other critical-path
  chains re-derived without invoking it.
- **Dependencies:** the general matrix-to-modular map; for the chains using the
  algebra of `def:rhoD`, that algebra.
- **Classification:** **PROGRAMME-CONDITIONAL**, not DERIVED. Round 4 changes no
  status, priority or completion classification, and proposes none.
- **Package state:** r3 was accepted with required revisions and is *not*
  integrated. `chapters/appH-microscopic-proofs.tex` is at the ledger-230 POST
  (`ca2732c7...`, 1,804,399 B, re-pinned live this round), which contains no
  part of package 321. `reports/ledger.md` L9926 records "Next free ledger
  ordinal 231; next proposal ID 321", consistent.

**Critical-path list re-derived from the current manuscript this round** (not
copied from this or any earlier package). The problem-ledger appendix has
sections for A (L12), B (L3551), C (L6963), D (L7199), E (L8247), F (L8500),
G (L9798), H (L10017), I (L10143), J (L10288), N (L10452). Their ledger labels,
read live:

| Problem | section line | status line | status line read |
|---|---|---|---|
| A | 12 | 16 | OPEN, CRITICAL PATH for the matrix-derived label |
| B | 3551 | 3555 | OPEN, CRITICAL PATH |
| C | 6963 | 6967 | OPEN, CRITICAL PATH |
| D | 7199 | 7203 | OPEN, CRITICAL PATH (D2 is the reduced-scope result; D remains OPEN) |
| E | 8247 | 8251 | OPEN, CRITICAL PATH for the matrix-derived label |
| F | 8500 | 8504 | OPEN, CRITICAL PATH |
| G | 9798 | 9802 | OPEN, CRITICAL PATH |
| H | 10017 | 10021 | OPEN, OPTIONAL within the phenomenological scope |
| I | 10143 | 10147 | OPEN, OPTIONAL falsifiable phenomenological |
| J | 10288 | 10292 | OPEN, OPTIONAL within the stated ECG model |
| N | 10452 | 10456 | OPEN, CRITICAL PATH for the matrix-derived label |

D read verbatim live at L7203-7206: `Status: OPEN. Priority: CRITICAL PATH.
Completion: PROGRAMME CONDITIONAL. Reduced-scope result: D2, imposed local
Lorentz symmetry, supports only a scope-limited Presentation-B model; D remains
OPEN and the matrix-derived criterion is unmet.`

**Discrepancy flagged, not resolved silently.** `CLAUDE.md` rule 1 and Chapter 17
state the required set as "A, B, C, D1, E, F, G-derived and N", where **D1**
(`ch17-agenda.tex` L345, L670, L732) and **G-derived** (L743) are Chapter 17
sub-items of the ledger's Problems D and G, which the appendix records as single
sections. The ledger appendix carries no separate D1 / G-derived rows. I report
both namings and change nothing.

Package 321 bears on the frontier edge
`A.omega-eps-compact-support-profile-fixed-width`
(`reports/graph/frontier.yaml` L5550-5575, read live this round: `rank_post329:
1`, `rank_post330: 2`, `state: untried`, `closure_relevance: gate`). See
"Milestone assessment" for what this package does and does not supply to it.

---

## Source reading

**Digest + targeted reads. No full scan is claimed.** Protocol-3(a) literal full
scan: **UNDISCHARGED**, carried through ledger ordinal 230 (`reports/ledger.md`
L9924: "last literal scan ordinal 222 / gk310 ... the structural-issue author
decision (a purpose-built chunked scan agent or an accepted substitute protocol)
remains open"). That is an author question and I do not adjudicate it here.

`python scripts/make_digest.py --check` printed `DIGEST CURRENT`. Per the
standing caveat this carries no freshness evidence on this permanently-dirty
tree, so I re-pinned every load-bearing file from live bytes myself.
`git status --porcelain -- chapters` returns **0 lines**: `chapters/` is clean.
The dirty state is `reports/graph/frontier.yaml`, `reports/ledger.md`, the
untracked `proposals/321-a-c2-spectral-bound/` and the untracked
`reports/sme-scout-20261229-1113.md`.

Live pins I re-established this round:

| file | bytes | sha256 |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | 1,804,399 | `ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4` (sha1 `7f8eb7e1...`; CRLF 10,795, bare LF 0, bare CR 0, no BOM) |
| `payload_src_r3.tex` (LF source) | 6,850 | `8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22` |
| canonical CRLF `INS`, recomputed by me from the LF source via the kit's own `to_crlf_payload` | 6,893 | `ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd` (sha1 `4282fc05...`; CRLF 41) |
| `appH-spliced-r3.tex` (POST), recomputed by me by slicing | 1,811,292 | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` |
| `proposal-r3.md` | 57,121 | `1cbabea8fb5040df943b121ad570500b0a1a020deb5e041cfaaed72ea61ad58c` |

`PRE + INS = POST` exactly (1,804,399 + 6,893 = 1,811,292), asserted by slicing
as well as by `replace`; the spliced file on disk is **byte-identical** to my
recomputed splice; the anchor occurs exactly once, at byte 469775 (line 3167).

Read **in full** this round: `review-r3.md` (273 lines); `proposal-r3.md` (919
lines, all of it); `payload_src_r3.tex` (all 39 lines); `reports/ledger.md`
entry 230 (L9916-9927); `reports/graph/frontier.yaml` L5550-5581;
`chapters/appH-microscopic-proofs.tex` L12-27 and L7199-7208;
`chapters/ch17-agenda.tex` L345, L347-349, L502, L670, L697, L732, L743, L746;
`out-bound-r3.txt` L235-245 and L294-304; `out-mc-r3.txt` sections (4) and (5);
`explore_321r2.py` L101-137 (`_collar`, `compact_chi`, `m_of`); `mc_321r3.py`
L103-162 and L200-315 (imports, step table, `compact_chi_step`, `m1m2`, the
`g`/`h` construction and the `ends0` check); `scripts/payload_kit.py`
(`to_crlf_payload`).

Targeted by grep: the eleven problem sections and their status lines in
`chapters/appH-microscopic-proofs.tex`; every occurrence of `2.6e-09` and of
`C_2/bound` in the r3 captures; `D1` / `G-derived` / `G-external` in
`chapters/ch17-agenda.tex`; `321` in `reports/ledger.md`.

`reports/sme-scout-20261229-1113.md` (untracked, 372 lines) was skimmed for
bearing on this package. Its rank-1 route R1 serves the **sibling** edge
`A.omega-eps-C2-spectral-bound-or-nonconvergence` ("a bound on `C_2` from the
spectral form"), which `frontier.yaml` L5574 explicitly separates from this
package's edge and records as "SIBLINGS that must never be merged or dispatched
as one". No cited claim from it is imported here and none was verified; round 4
is a record-only revision of an assigned package and does not re-choose a
target. **No file was unreadable.**

---

## Research and reasoning

### 1. M-1: the corrected attribution of `S(0)=0, S(1)=1` (required)

**What round 3 said, and why it is false.** `proposal-r3.md` L331-333 reads:

> The round-2 chain already used three facts about `S` without stating them:
> `||h||_inf <= 1` needs `0 <= S <= 1`; the boundary terms of the Abel summation
> vanish only if the collar glues, needing `S(0) = 0` and `S(1) = 1`; and
> `TV(chi) <= 1` needs `S` monotone.

The middle clause is false, and D2 at L643-650 repeats it ("vanishing Abel
boundary terms"). The gatekeeper's counterexample is a member of the stated
class except for gluing:

```
S(t) = 0.9(3t^2 - 2t^3) + 0.05 t
```

with `S'(t) = 5.4 t(1-t) + 0.05 >= 0.05 > 0`, so `S` is strictly monotone
increasing on `[0,1]`; `S([0,1]) = [0, 0.95] subset [0,1]`; `S(0) = 0`;
`S(1) = 0.95 != 1`; `C^inf` on `[0,1]` with `M_1 = 5.4/4 + 0.05 = 1.40` at
`t = 1/2` and `M_2 = sup|5.4 - 10.8 t| = 5.4`. I re-derived every one of these
analytically and measured them on a 400,001-point grid
(`out-check-r4.txt` section (0): `S(0) = 0.000000`, `S(1) = 0.950000`,
`min S' = 0.050000 > 0`, range `[0.000000, 0.950000]`, `M_1` analytic 1.400000 /
measured 1.400000, `M_2` analytic 5.400000 / measured 5.400000).

**The correct reason the Abel boundary terms vanish: H1 alone.** Write
`u(y) = (y_1 - y)/delta_s`. The pack's builder
(`mc_321r3.py` L146-152, `compact_chi_step`) sets `chi[y] = 1` whenever
`u(y) >= 1` and `chi[y] = 0` whenever `u(y) <= 0`, **independently of the values
`S` takes inside the collar**. With `L = n - m` and `g = (chi[:L] - chi[m:])^2`:

```
g[0]   = (chi[0]   - chi[m])^2     = 0  iff  m     <= y0
g[1]   = (chi[1]   - chi[m+1])^2   = 0  iff  m+1   <= y0
g[L-2] = (chi[L-2] - chi[L-2+m])^2 = 0  iff  n-m-2 >= y1
g[L-1] = (chi[L-1] - chi[L-1+m])^2 = 0  iff  n-m-1 >= y1
```

The four displayed conditions also rest on two facts about `chi` outside the
collar, both of which H1 supplies: `chi[0] = chi[1] = 1`, because the left
condition `y0 >= 1` follows from `y0 > m+1 >= 2` (the pack has `m >= 1`); and
`chi[n-1] = chi[n-2] = 0`, because the right condition `n-2 >= y1` follows
from `n-3 >= n-m-2 > y1`. With those, H1 -- `m+1 < y0` and `n-m-2 > y1` --
implies all four displayed conditions, and `Dg[0] = g[1]-g[0]` and
`Dg[-1] = g[L-1]-g[L-2]` vanish with them. **No value of `S` enters.** This
is what the payload itself already says at line 27 ("Then `g` and its first
difference vanish at both lattice ends, the boundary terms of the two-fold Abel
summation are exactly zero"), stated immediately after the H1 clause, and what
`proposal-r2.md` L315-317 already said.

Measured (PC-9a, `out-check-r4.txt` section (1)): at all **42** settings
(`n in {19, 32, 64, 128, 256, 512, 1024}` x `c in {0.15, 0.25, 0.50}`, H1 true
at every one) and for **both** the gluing linear step and the non-gluing step,
`g[0] = g[L-1] = Dg[0] = Dg[-1] = 0.0` **exactly**, not merely small. The
non-gluing step is included precisely to show that the vanishing cannot depend
on gluing.

**What the gluing conditions actually serve: (L1).** The collar-end
first-difference bound

```
sup|D chi| <= M_1/delta_s                                                        (L1)
```

is what feeds `||Dh||_inf <= 2 M_1/delta_s` and hence the shipped `8 M_1`
collar-end term and `K = 40 M_1 + 4 M_2`. At the left collar end the lattice
stencil straddles the drop from the constant `1` to `S(1 - 1/delta_s)`, so

```
sup|D chi| >= 1 - S(1 - 1/delta_s),
```

which vanishes for every `delta_s` **only if `S(1) = 1`**. (The right collar
end needs `S(0) = 0` for the same reason in the continuum cut `C(u)`; in the
pack's lattice builder the `u <= 0` branch already returns `0.0` at `u = 0`,
so the measured failure is entirely at the left end. Both conditions are in
H2 as stated and both are kept.) Measured
(PC-9b / PC-9c, section (2)), at the gatekeeper's setting `n = 256, c = 0.25`:

```
gluing  linear S=t     sup|D chi| = 0.015625   M_1/ds = 0.015625   ratio 1.0000   (L1) holds
NON-GLUING S(1)=0.95   sup|D chi| = 0.051434   M_1/ds = 0.021875   ratio 2.3512   (L1) FAILS
```

and the analytic identity behind the failure is exact:
`1 - S(63/64) = 0.051433563` against `M_1/delta_s = 1.40/64 = 0.021875000`,
asserted to `< 1e-12` in the script. These are the gatekeeper's `0.0514` and
`0.0219` to the digits quoted.

The downstream bound fails with it (PC-9d / PC-9e, section (3)): at
`n = 256, c = 0.25` the non-gluing step gives `||Dh||_inf = 0.051434` against
`2 M_1/delta_s = 0.043750`, ratio `1.1756`, so the bound on which the `8 M_1`
term rests is violated. Across the 12 non-gluing settings the worst ratio is
`4.5930` (`n = 512, c = 0.50`).

**A nuance the counterexample alone does not show, recorded rather than hidden.**
PC-9c fires at **9 of the 12** non-gluing settings, not all 12. The three that
do not fire are `n=64, c=0.15`; `n=64, c=0.25`; `n=128, c=0.15`. At a narrow
collar the lattice slope of the ramp, `M_1/delta_s`, already exceeds the
non-gluing gap `1 - S(1 - 1/delta_s)`, so the jump is not the largest first
difference and (L1) survives by accident. The criterion is therefore

```
(L1) fails  iff  1 - S(1 - 1/delta_s) > M_1/delta_s,
```

which for this step holds once `delta_s` is large enough that the gap approaches
`1 - S(1) = 0.05` while `M_1/delta_s -> 0`. Gluing is what makes the left-hand
side vanish for *every* `delta_s`, which is why it is a hypothesis and not a
coincidence. Correspondingly PC-9e fires at 6 of the 12: the three where (L1)
itself survived, plus three where the factor 2 absorbs the excess. On the gluing
linear step `||Dh||_inf` is exactly `0.5000 x 2 M_1/delta_s` at all 12 settings,
which is the factor-2 margin the gatekeeper measured against the shipped `8 M_1`
and the (L6) refinement.

**The two other attributions in round 3 are correct and are kept.** `||h||_inf
<= 1` needs `0 <= S <= 1` (both `chi` and its shift lie in `[0,1]`), and
`TV(chi) <= 1` needs monotonicity (the cut descends monotonically from 1 to 0,
so its total variation is exactly 1). Both hold for the non-gluing step
(PC-9f, section (4)): `TV(chi) = 1.000000` for the gluing and the non-gluing
step alike at all 12 settings, and `||h||_inf` is `0.375000` / `0.501270` at
`n=64, c=0.25` and `0.187500` / `0.259534` at `n=64, c=0.50`, all `<= 1`.
Neither uses gluing, which is why neither can be the step M-1 is about.

**The shipped chain is unaffected.** PC-9g re-asserts
`||D^2 g||_1 delta_s <= K` with `K = 40 M_1 + 4 M_2` at all **40** `C^2` gluing
settings of the r4 grid (`n in {32,...,512}` x `c in {0.25, 0.50}` x the four
`C^2` pack steps), worst ratio `0.0797`. The correction is to the *reason* the
gluing conditions are stated, not to the constant, the bound or the payload.

**The corrected sentences** (gatekeeper corrected snippet 1, applied to this
record document; the payload is not touched):

- Replace, in the H2-clarification passage, the clause

  ```
  the boundary terms of the Abel summation vanish only if the collar glues,
  needing `S(0) = 0` and `S(1) = 1`
  ```

  with

  ```
  the collar-end first-difference bound `sup|D chi| <= M_1/delta_s`, which feeds
  `||Dh||_inf <= 2 M_1/delta_s` and hence the new `8 M_1` collar-end term, needs
  the collar to glue, i.e. `S(0) = 0` and `S(1) = 1`
  ```

- And in D2, replace "`vanishing Abel boundary terms`" with "`the collar-end
  first-difference bound (L1)`".

The corrected H2-clarification passage, in full as it stands in round 4:

> The round-2 chain already used three facts about `S` without stating them:
> `||h||_inf <= 1` needs `0 <= S <= 1`; the collar-end first-difference bound
> `sup|D chi| <= M_1/delta_s`, which feeds `||Dh||_inf <= 2 M_1/delta_s` and
> hence the new `8 M_1` collar-end term, needs the collar to glue, i.e.
> `S(0) = 0` and `S(1) = 1`; and `TV(chi) <= 1` needs `S` monotone. The vanishing
> of the Abel boundary terms is a consequence of H1 alone (the collar strictly
> inside the box), not of gluing, and the payload attributes it to H1 correctly.

**Why the correction matters.** D2's headline ("used implicitly by the round-2
chain") is true, but the r3 reason would let a future agent drop `S(0)=0,
S(1)=1` on the argument that the Abel terms do not need them -- and that would
break (L1) and with it the M-C repair and the whole `K = 40 M_1 + 4 M_2` chain.

### 2. m-1: the unsourced number (required)

`proposal-r3.md` L56 quoted the `C_2/bound` range as "between `2.6e-09` and
`2.1e-08`". Audit performed this round (`out-check-r4.txt` section (6), and a
direct string search):

- The string `2.6e-09` occurs **exactly once** in `out-bound-r3.txt`, at **L299**,
  inside a `|G(q)|/n` line (`n=1024`, compact, `c=0.25`, exact `C^inf` mollifier,
  `q=128:2.6e-09`). It is a **different quantity**, not a `C_2/bound` value.
- The 16 `C_2/bound` values in `out-bound-r3.txt` run from a minimum of
  **`2.864e-09`** at **L240** (`n=64`, `c=0.50`, linear step) to a maximum of
  **`2.112e-08`** at **L250** (`n=256`, `c=0.25`, exact `C^inf` mollifier).
- `out-mc-r3.txt` section (4) carries the same 16-setting table and the same
  minimum `2.864e-09` at the `n=64, c=0.50` linear row.
- `proposal-r3.md` L221 already stated `2.864e-09` correctly; only L56 was wrong.

**Correction applied in this record:** the range is `2.864e-09` to `2.112e-08`.
CLAUDE.md rule 7 is engaged (a number appearing nowhere else in the package's
own captures as a `C_2/bound` value is unsourced). I correct rather than delete
the lower end of the range, because the value exists and is sourced at a
specific line of a specific capture.

### 3. m-2: the M-A reconciliation gloss (optional; dispositioned)

`proposal-r3.md` L266-269 attributes the gap between my `108.5` and the r2
review's `184.9` to "my construction and the round-3 constant ... differ from
theirs, and the ratio scales as `1/A`". The gatekeeper is right that the `1/A`
clause invites a false reconciliation: at `n=64, c=0.25` the linear step has
`A_old = 16.0` and `A_new = 80.0` (both read from `out-mc-r3.txt` section (4)),
so `1/A` scaling alone predicts `108.5 x 5 = 542.5`, not `184.9`. The `1/A`
factor accounts for **part** of the gap at most; the residual is a construction
difference.

**Disposition (R4-D3).** I restate that bullet in this document (it is part of
the M-A record), so per the gatekeeper's instruction I **drop the `1/A` clause**
and state that it accounts for only part of the gap. The corrected bullet reads:

> **M-A** (snippet 1). `with \(n\) replaced by \(r(q)\)` -> `with \(q\) replaced
> by \(r(q)\)`. I did not accept the review's factor: `ma_321r3.py` measures both
> readings on the full reflected range `q in [1, 2n-1]` at 16 settings. PC-8a:
> the reflection identity `|G(q)| = |G(r(q))|` holds to `6.79e-13`. PC-8b: the
> intended reading holds, worst ratio `0.0198`. PC-8c: the literal reading fails,
> worst ratio `8103.8` (`n = 256`, `c = 0.25`, linear); at `n = 64`, `c = 0.25`
> it is `108.5` (linear) and `65.9` (mollifier). **I do not claim to have
> reproduced the review's `184.9` at `n = 64`**: the two constructions differ,
> and the constant differs; the `1/A` scaling between `A_old = 16.0` and
> `A_new = 80.0` accounts for only part of the gap, since it alone would predict
> `542.5`. Both numbers exceed 1 by a large factor, so the finding and the fix
> are unaffected.

I also record, per the gatekeeper's own note in review-r3 m-2: their independent
construction reproduces my `108.5` exactly (and `8103.6` against my `8103.8` at
`n=256`), so the r2 figure `184.9` was **construction-dependent** and should not
be quoted as *the* factor. That is a gatekeeper-side imprecision in their own r2
number, explicitly **not** `PRIOR-CLAIM-ERROR`: nothing merged or accepted was
wrong, and the r2 finding -- that the literal reading fails by a large factor --
is confirmed and confirmed more strongly.

### 4. m-3 and m-4: the two optional edits (dispositioned, not applied)

**m-3 (the factor-2 gloss on payload line 31). NOT APPLIED. Decision R4-D4.**
The shipped gloss reads "at each collar end `D chi` jumps by at most
`M_1/delta_s` and at most four lattice sites have a three-point stencil
straddling a collar end, which contributes `8M_1/delta_s` in total". Read
literally, four sites at `M_1/delta_s` each give `4M_1/delta_s`; the missing step
is that each straddling site's second difference is a difference of *two* first
differences, so it is bounded by `2M_1/delta_s`. The bound itself is correct --
the gatekeeper verified it at 375 settings and my PC-9g re-asserts the chain at
40 -- only the explanatory gloss is compressed.

Reasons for not applying it, all recorded here so the decision is auditable:

1. The gatekeeper explicitly ruled it **not required** and disproportionate:
   applying it changes a payload byte, which forces the generator, the canonical
   CRLF form, the splice accounting (`POST = PRE + payload bytes`) and the
   out-of-repo compile certificate to be recomputed against new bytes. That is a
   real cost for a gloss a reader completes in one step.
2. A payload byte change would invalidate the four hashes the gatekeeper's
   disposition names as the text they would accept (`8e71c16d...` / `ca4d0ed5...`
   / `21f9e956...` / `ca2732c7...`), and would require a fresh review round for
   the package.
3. It changes no constant, no hypothesis and no scope.

The gap is therefore **recorded in this document, not shipped**. The integrator
and author can see it; if the integrator later applies it, the full
re-certification chain must be re-run, as the gatekeeper states.

**m-4 (the repeated relative clause on payload line 40). NOT APPLIED. Decision
R4-D5.** The gatekeeper ruled the repetition **acceptable as shipped and no
revision required**: the first occurrence is generic ("a family whose ramp
attains..."), the second specific ("the smooth profile of the preceding
paragraph"), and the generic-then-specific reading is coherent. Round 3's D4
(shipping snippet 7 verbatim rather than editing a gatekeeper-supplied clause
silently) is confirmed correct by that ruling and stands. If the integrator
prefers the trim, deleting the second relative clause is the integrator's call
and needs no re-derivation.

### 5. m-5: the round-2 H2 in one script header (dispositioned)

`out-bound-r3.txt`'s U-T header lists "(H2) the step S is C^2 on [0,1]" without
the three conditions round 3 adds. The gatekeeper ruled **no action required**:
coverage exists elsewhere -- `mc_321r3.py` section (0) asserts all three for all
five pack steps, and `verify_321r3.py` C9 covers the counterexample. **Decision
R4-D6:** recorded, not edited. `bound_321r3.py` is a pinned r3 artifact whose
bytes are recorded in the r3 supersession table and re-verified by the
gatekeeper; editing a header comment for a documentation lag would change its
hash and force a re-pin for no mathematical gain.

### 6. What round 4 does not change

`Psi_p = 4.250273`, `Psi_q = 50.461741`, `Psi = 54.712015`; `K = 40 M_1 +
4 M_2`; `A = K/(2c)`; the envelope `|G(q)| <= A n/q^2`; the threshold `n >= 3`;
the closed form of `C_2`; the reflection identity; the collar-end decomposition
(L1)-(L5); the dichotomy statement; the closing scope sentences. **The r3 -> r4
payload delta is `0 B`.** No r3 script or capture is modified; the only new
files are `check_321r4_m1.py` and `out-check-r4.txt`.

---

## Disposition of the round-3 findings

| Finding | Severity | Gatekeeper's required action | Round-4 disposition | Where |
|---|---|---|---|---|
| **M-1** | Major, record only, does not gate integration | Correct the attribution in section 3 and D2 to (L1) / the collar-end first-difference bound; keep the D2 headline; no payload change | **APPLIED.** Corrected attribution restated in full in "Research and reasoning" 1 with the gatekeeper's snippet-1 wording; D2 headline kept; both correct attributions (`||h||_inf <= 1` needs `0<=S<=1`; `TV(chi) <= 1` needs monotonicity) kept. Independently re-derived and re-measured: PC-9a (42 settings, end data exactly 0.0 for the non-gluing step), PC-9b/9c (`sup|D chi| = 0.051434` vs `0.021875` at `n=256, c=0.25`), PC-9d/9e (`||Dh||_inf` fails), PC-9g (chain intact at 40 settings). **No payload byte changed.** | "Research and reasoning" 1; D2 rewritten in "Decisions Taken" R4-D1; `check_321r4_m1.py`; `out-check-r4.txt` |
| **m-1** | Minor, record only | `2.6e-09` -> `2.864e-09`, or delete the lower end | **APPLIED as a correction**, not a deletion. Audited: `2.6e-09` occurs exactly once in `out-bound-r3.txt`, at L299, as a `|G(q)|/n` value; the 16-setting minimum is `2.864e-09` at L240, maximum `2.112e-08` at L250 | "Research and reasoning" 2; "Result"; `out-check-r4.txt` section (6) |
| **m-2** | Minor, optional | If the sentence is touched, drop the `1/A` clause or say it accounts for only part of the gap | **APPLIED.** I restate the M-A bullet in this document, so I drop the `1/A` clause and state that it accounts for only part of the gap (`1/A` alone predicts `542.5`, not `184.9`). The gatekeeper's reproduction of `108.5` and the construction-dependence of `184.9` are recorded as a gatekeeper-side imprecision, **not** `PRIOR-CLAIM-ERROR` | "Research and reasoning" 3; R4-D3 |
| **m-3** | Minor, optional, gatekeeper: "not required" | None | **NOT APPLIED.** Payload ships unchanged. The compressed gloss and its missing step (each straddling site is a difference of two first differences, `<= 2M_1/delta_s`) are recorded here so the integrator and author can see it. Reasons 1-3 in "Research and reasoning" 4 | "Research and reasoning" 4; R4-D4 |
| **m-4** | Minor, optional, gatekeeper: "acceptable as shipped" | None | **NOT APPLIED.** Repetition stands as shipped; r3's D4 is confirmed correct by the ruling. Trimming, if ever, is the integrator's call and needs no re-derivation | "Research and reasoning" 4; R4-D5 |
| **m-5** | Minor, gatekeeper: "no action required" | None | **RECORDED, NOT EDITED.** `bound_321r3.py` is a pinned r3 artifact; coverage already exists in `mc_321r3.py` section (0) and `verify_321r3.py` C9 | "Research and reasoning" 5; R4-D6 |
| r2 findings M-A, M-B, M-C, M-D, m-a ... m-e | -- | -- | All **CLOSED** and re-verified by the gatekeeper at r3 (their table, "Round-2 findings: every one re-verified"). Round 4 reopens none of them and changes no payload byte | review-r3.md |
| r1 findings (15) and SME dispositions (3) | -- | -- | Unchanged; no r1 file was modified; all byte-identical | Supersession record |

**Open at r3: 0/1** (M-1, record-only). **Open at r4: 0/0.** No finding is
ignored; none is disputed.

---

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | Closed form `C_2 = (1/2)Tr(Xi^2) - (1/2)Tr(D^{1/2} Xi D^{-1/2} Xi)`; hypotheses real antisymmetry of `Xi` and positive definiteness of `D` | established identity (re-derived and confirmed by the gatekeeper at r2 and r3) |
| 2 | Reflection identity `G(2(n+1)-q) = (-1)^{m+1} G(q)` | established identity; measured to `6.79e-13` at every `q` of 16 settings (PC-8a) |
| 3 | Exact discrete identity `D^2(h^2) = (Dh)^2 + (Dh[y+1])^2 + 2 h[y+1] D^2 h` | established identity |
| 4 | Weight estimates U-L2, U-L3, reflected `T_{2(n+1)-r} <= r^5 theta^4/32` | established; re-measured at `/32` with ~10x margin |
| 5 | Convergence of `Psi_p`, `Psi_q` | established |
| 6 | (L1)-(L5) collar-end decomposition, `||D^2 chi||_1 <= (M_2+8M_1)/delta_s`, `K = 40M_1+4M_2` | **established derivation** (r3), independently re-derived by the gatekeeper at r3 and re-asserted here at 40 settings (PC-9g) |
| 7 | `|E| <= 4` is tight (`max |E| = 4` attained) | established, measured by the gatekeeper at 690 settings |
| 8 | The round-2 inequality `||D^2h||_1 <= 2M_2/delta_s` is false on `S(t)=t` | established counterexample; measured `4/delta_s` against a bound of `0` |
| 9 | **The vanishing of the Abel boundary terms follows from H1 alone, for any step** | **established derivation and measurement (corrected this round).** Inequality chain `m <= y0`, `m+1 <= y0`, `n-m-2 >= y1`, `n-m-1 >= y1` implied by H1; measured exactly `0.0` at 42 settings including a non-gluing step (PC-9a) |
| 10 | **`S(0)=0, S(1)=1` are load-bearing for (L1), the collar-end first-difference bound, and through it for `||Dh||_inf <= 2M_1/delta_s` and the `8M_1` term** | **established derivation and measurement (corrected this round).** `sup|D chi| >= 1 - S(1-1/delta_s)`; fails at 9 of 12 non-gluing settings; exact at `n=256, c=0.25`: `0.051434` vs `0.021875` (PC-9b/9c/9d/9e) |
| 11 | `(L1)` fails iff `1 - S(1-1/delta_s) > M_1/delta_s`; at a narrow collar it can survive for a non-gluing step | established measurement, recorded as a nuance (3 of 12 settings) |
| 12 | `||h||_inf <= 1` needs `0 <= S <= 1`; `TV(chi) <= 1` needs monotonicity | established and measured (PC-9f, 12 settings; `TV(chi) = 1.000000` for both steps) |
| 13 | `C_2(n) <= A^2 Psi` for `n >= 3` on the stated class | **conditional result**: conditional on H1-H3 as stated (compact support, `C^2` monotone step with `S(0)=0, S(1)=1, 0<=S<=1`, strictly interior collar at fixed physical width) |
| 14 | The literal reading of the M-A clause fails | established measurement (PC-8c); the review's exact factor `184.9` is **not** reproduced by my construction and is construction-dependent (gatekeeper r3, m-2) |
| 15 | (L6) `K = 32M_1 + 4M_2` | conjectural refinement of a constant; **recorded, not shipped, not asserted in the payload** |
| 16 | The 400-point table step is `C^2` | **false as stated**; it is `C^2` only up to the table (`m10`), and (L2) is not asserted for it |
| 17 | One integration by parts makes the U-P1 constant infinite on both diagonals | established (about the method's constant, not about `C_2`) |
| 18 | `C_2` converges to a continuum value | **unresolved**; not claimed |
| 19 | The limit is identified | **unresolved**; not claimed |
| 20 | Anything about Problem A's target | **unresolved**; nothing here closes it |

No citation is shipped in this payload; there are no new BibTeX entries, so
`scripts/citecheck.py` has nothing to check and I make no claim of having
checked any literature record this round. The r3 certificate reported
`undefined citations: 0` and `bibtex Warning--: 0`; round 4 ships no new payload
bytes, so that certificate is unchanged and need not be re-run for the record
corrections.

---

## Proposed changes

**No manuscript change is proposed or made by round 4.** Round 4 is a record
correction to this package's own document. The integration target is exactly the
one round 3 specified and the gatekeeper accepted, unchanged in every byte:

**One file, one contiguous block.** `chapters/appH-microscopic-proofs.tex`,
inserted immediately before the unique anchor

```
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
```

which occurs exactly once (byte 469775, line 3167) and is preceded by a CRLF
blank line. After the splice the anchor moves to line 3208 and the payload
occupies POST lines 3167-3207.

**This is a replacement of the round-2 payload block, not an addition.** Package
321 was never integrated, so no r2 text exists in the manuscript. The integrator
splices `payload_src_r3.tex` (canonical CRLF, 6,893 B) in place of the r2 block;
the r2 block must not also be spliced.

**Payload bytes for integration, re-verified from live sources this round:**

```
PRE  chapters/appH-microscopic-proofs.tex   1,804,399 B  ca2732c7...   (unchanged)
SRC  payload_src_r3.tex     LF     6,850 B  8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22
INS  canonical CRLF              6,893 B  ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd
                                          sha1 4282fc053025101d23db92e15f7aa8102fb353cb   CRLF 41
POST appH-spliced-r3.tex    1,811,292 B  21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083
                                          sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4
```

`INS` was recomputed by me from the LF source through the kit's own
`to_crlf_payload`, and `POST` recomputed by me by slicing `PRE`; both match the
pins and `PRE + INS = POST` exactly. The passage-by-passage account of which
sentences are kept and which are replaced is in `proposal-r3.md`
"Proposed changes" items 1-10 and is **unchanged**, because no payload byte
changes.

**The two record corrections live in this document**, in "Research and
reasoning" 1 (M-1, with the corrected H2-clarification passage quoted in full)
and "Research and reasoning" 2 (m-1), plus the rewritten D2 in "Decisions
Taken". They are markdown in a proposal file, not manuscript text, and they
produce no LaTeX payload.

**Right-margin discipline.** Not engaged this round: no new manuscript text is
proposed, and the r3 certificate scan reported `Overfull hbox: total 1, > 2.0pt
0, max 0.245pt` for the whole book with this payload spliced. No inline formula
in the payload exceeds 90 bytes (kit guard `long-inline`, `max_inline=90`,
CLEAN; longest inline body 66 bytes, measured by the gatekeeper at r3).

---

## Verification scripts

All under `proposals/321-a-c2-spectral-bound/`. Run from the repository root.
Every script inserts its own directory into `sys.path`, so `-I` is safe.

**New this round (one file; no existing script is modified):**

| Script | What it checks | Output |
|---|---|---|
| `check_321r4_m1.py` | The M-1 attribution correction, measured independently with the pack's own builders imported from `mc_321r3.py` (no builder re-implemented): the counterexample's constants; PC-9a the four lattice-end data are exactly 0.0 for a non-gluing step with H1 true (42 settings); PC-9b/9c (L1) holds for gluing, fails for non-gluing; PC-9d/9e `||Dh||_inf <= 2M_1/delta_s` holds for gluing, fails for non-gluing; PC-9f `||h||_inf <= 1` and `TV(chi) <= 1` for both; PC-9g the `K = 40M_1+4M_2` chain at 40 `C^2` gluing settings; and the m-1 audit of `2.6e-09` / `C_2/bound` in the r3 captures | `out-check-r4.txt` |

**Carried from round 3, re-run byte-identical by the gatekeeper at r3 and not
modified this round:**

| Script | What it checks | Output |
|---|---|---|
| `mc_321r3.py` | The M-C derivation: step endpoints and `M_1, M_2`; the counterexample (PC-7a/PC-7b); (L1)-(L4) at 84 settings; the full chain at 100 settings; the envelope and assembled bound at 16 settings | `out-mc-r3.txt` |
| `ma_321r3.py` | The M-A fold: PC-8a reflection identity, PC-8b intended reading holds, PC-8c literal reading fails | `out-ma-r3.txt` |
| `bound_321r3.py` | The U-F `/32` divisor, the `K = 40M_1+4M_2` chain, all four bounds asserted, PC-7a | `out-bound-r3.txt` |
| `verify_321r3.py` | C7, C9 (PC-7a/7b/7c), the off-default grid | `out-verify-r3.txt`, `out-verify-r3-offdefault.txt` |
| `make_payload_src_r3.py` | Builds `payload_src_r3.tex` from `payload_src_r2.tex` by six asserted exactly-once replacements | stdout |
| `make_payload_r3.py` | Kit guards + 23 kit controls + round-3 content guards + token pins + escape survival + canonical splice + out-of-repo compile certificate | `out-payload-r3.txt` |
| `explore_321r2.py`, `investigate_321r2.py` | Unchanged r2 scripts, re-run for the record | `out-explore-r3.txt`, `out-investigate-r3.txt` |

### Reproduction pack

Exact re-run commands and the invariant output each must produce.

```
cd <repo root>

python -I proposals/321-a-c2-spectral-bound/check_321r4_m1.py
#   rc = 0.  Invariants, in order:
#   (0) S(0) = 0.000000, S(1) = 0.950000, min S' = 0.050000 > 0,
#       range [0.000000, 0.950000], M_1 analytic 1.400000 / measured 1.400000,
#       M_2 analytic 5.400000 / measured 5.400000.
#   (1) PC-9a: "PASSES at all 42 settings"; every row reads 0.0 0.0 0.0 0.0 for
#       BOTH "gluing linear S=t" and "NON-GLUING S(1)=0.95".
#   (2) PC-9b: 12 gluing rows all True, worst ratio 1.0000;
#       PC-9c: "FIRES at 9 of the 12 non-gluing settings"; the n=256 c=0.25 rows
#       read 0.015625 / 0.015625 / 1.0000 / True  and
#            0.051434 / 0.021875 / 2.3512 / False;
#       and "1 - S(63/64) = 0.051433563   against   M_1/delta_s = 1.40/64 = 0.021875000".
#   (3) PC-9d: 12 gluing rows all True, each ratio exactly 0.5000;
#       PC-9e: "FIRES at 6 of the 12 non-gluing settings"; the table's worst
#       non-gluing ratio is 4.5930, on the n=512 c=0.50 row.
#   (4) PC-9f: "PASSES at all 12 settings"; TV(chi) = 1.000000 on every row.
#   (5) PC-9g: "=> PC-9g PASSES at all 40 C^2 gluing settings; worst ratio
#       0.0797.".
#   (6) the line "    out-bound-r3.txt     16 values   min 2.864e-09 (L240)
#              max 2.112e-08 (L250)"; and "exactly one occurrence, at L299, and
#       it is a |G(q)|/n entry, not a C_2/bound entry.".
#   Final line: "ALL ROUND-4 CHECKS PASS."
#
#   Teeth: PC-9a, PC-9b, PC-9d, PC-9f, PC-9g are assertions that FAIL the script
#   if the corrected attribution were wrong in either direction; PC-9c and PC-9e
#   are `assert fire` / `assert fire2` that FAIL if (L1) or ||Dh||_inf were to
#   hold for the non-gluing step.  The m-1 audit asserts
#   len(hits) == 1 and hits[0][0] == 299.

python -I scripts/payload_kit.py selftest
#   expect: SELFTEST PASS (23 positive controls fired)

python -I proposals/321-a-c2-spectral-bound/make_payload_src_r3.py
#   expect six lines, one per r3 finding, each "anchor occurs 1 time" asserted:
#     m-a      at byte 512      +7 B  (45 B -> 52 B)
#     M-B      at byte 3071   +141 B  (291 B -> 432 B)
#     M-C/m-b  at byte 3903   +386 B  (232 B -> 618 B)
#     M-A      at byte 4797     +0 B  (59 B -> 59 B)
#     m-c      at byte 5268    +37 B  (349 B -> 386 B)
#     m-e      at byte 6195   +203 B  (65 B -> 268 B)
#   and: WROTE payload_src_r3.tex  sha256 8e71c16d714f19a7...  6850 B

python -I proposals/321-a-c2-spectral-bound/mc_321r3.py     # rc 0, out-mc-r3.txt byte-identical
python -I proposals/321-a-c2-spectral-bound/ma_321r3.py     # rc 0, out-ma-r3.txt byte-identical
python -I proposals/321-a-c2-spectral-bound/bound_321r3.py  # rc 0, out-bound-r3.txt byte-identical
python -I proposals/321-a-c2-spectral-bound/verify_321r3.py            # rc 0
python -I proposals/321-a-c2-spectral-bound/verify_321r3.py --off-default   # rc 0
#   the two verify runs must end "ALL CHECKS PASS (DEFAULTS)" / "(OFF-DEFAULT)".

python -I proposals/321-a-c2-spectral-bound/make_payload_r3.py
#   NOT required for the record corrections (no payload byte changes), but it is
#   the certificate the integrator relies on; the gatekeeper re-ran it at r3 and
#   got CERT PASS with:
#     PRE  1804399 B  sha1 7f8eb7e16ceaa95ea97631bae9e01908091c1a23
#     INS  6893 B     sha1 4282fc053025101d23db92e15f7aa8102fb353cb  CRLF=41
#     POST 1811292 B  sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4
#     payload guards: CLEAN;  23 CTRL-FIRED + all CTRL321 controls
#     rc=[0,0,0,0]; undefined citations 0; undefined references 0;
#     multiply defined 0; bibtex Warning--: 0
#     Overfull hbox: total 1, > 2.0pt 0, max 0.245pt;  712 pages
#     five probes found;  git diff --check rc=0 with the trailing-space control FIRED
#     CERT PASS
```

**POST accounting, recomputed independently by me this round by slicing:**
`1,804,399 + 6,893 = 1,811,292` = `len(post)` exactly; the spliced file on disk
is byte-identical to the recomputed splice; CRLF `10,795 + 41 = 10,836`.

---

## Supersession record

**Convention.** Every r1, r2 and r3 file is kept byte-identical; they are pinned
records and control targets. `proposal-r3.md` is **not** edited in place:
`review-r3.md` pins it at `1cbabea8...` / 57,121 B, and an in-place edit would
stale that pin -- the exact M-D failure mode the gatekeeper closed at r3. Round
4 is a new full document; the two corrected passages are superseded by this file
and nowhere else. Any new script exists as a new `_r4`-tagged file.

All hashes below are sha256 of the live bytes, recomputed this round after every
r4 write, and every one matches its recorded pin.

### Round-4 files (new)

| File | Bytes | sha256 |
|---|---|---|
| `check_321r4_m1.py` | 18,967 | `4ffaeec0f296a52b74b823dd08e4d3cbd44e0325258abd5415a1b0bad18c8993` |
| `out-check-r4.txt` | 16,996 | `02036f946389b089cdd3b2374f9bdd8903ae7f4be9a73a7cbcc4122d37e524c1` (CRLF 246, bare LF 0) |
| `proposal-r4.md` | (this file; hashed after write) | (recorded by the orchestrator) |

### Round-3 files: pinned, byte-identical, superseded only by this document

| File | Bytes | sha256 | Status |
|---|---|---|---|
| `proposal-r3.md` | 57,121 | `1cbabea8fb5040df943b121ad570500b0a1a020deb5e041cfaaed72ea61ad58c` | **byte-identical, never overwritten.** L56 (`2.6e-09`) and L331-333 / L643-650 (the Abel attribution) are **superseded by this document**; the rest stands |
| `payload_src_r3.tex` | 6,850 | `8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22` | **byte-identical. The integration payload. Not superseded.** |
| `appH-spliced-r3.tex` | 1,811,292 | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` | **byte-identical. The POST the integrator splices. Not superseded.** |
| `review-r3.md` | 38,959 | `983f42b12dc14fa6761d0a1a50083ab86b861ff22f32c49a9128fcc884269ab6` | gatekeeper record, untouched |
| `make_payload_src_r3.py` | 7,467 | `e2444b00199b8a53b547af18e877cc6e334860178a8cf2da16652d2c7f36efa7` | byte-identical |
| `make_payload_r3.py` | 10,303 | `323483c1c827f2048e7a1ddb8c3a621649be126cb5cd8b354aaaccebe2ca1020` | byte-identical |
| `mc_321r3.py` | 20,333 | `37c37728aa6488e7f662d28fde034a0ca27a49df3ef9d4200c3223b9f270c667` | byte-identical |
| `ma_321r3.py` | 5,312 | `c60ece140144ae002311d48a29af8969f8544f6d8167ffa64af9fb2a78d3a1b2` | byte-identical |
| `bound_321r3.py` | 33,084 | `4da2addd283097fee12137dea04689adc3304f3f8d495ed256f8d413acce95a8` | byte-identical (m-5 recorded, not edited) |
| `verify_321r3.py` | 28,186 | `22d42ce8f3efebbb7812abb6cf2ff26e59d74144c59fc85f8ad03d0fddcd2f7f` | byte-identical |
| `out-mc-r3.txt` | 8,787 | `78a772c34a2f5aec47cfa488d4a8f4692877e102ab03ae1fb98ed8c99f46fecd` | byte-identical |
| `out-ma-r3.txt` | 2,707 | `e955ce01827707e21f329ebb99bd90669b23cc90ad2d2c9f2e01d540cf5ca372` | byte-identical |
| `out-bound-r3.txt` | 26,057 | `7d9a35face3aff002e901bb8b5af2471e7e7d61c61f64841dd9873fd578d1e6d` | byte-identical |
| `out-verify-r3.txt` | 11,039 | `d32bdf7ece73c503a3b54414cdd52cbaf53a728cbd34bfa448a6471aa43f1276` | byte-identical |
| `out-verify-r3-offdefault.txt` | 10,933 | `0dff399e8d3bbdf09c53e1eea7f6df304cf20921d9d3e66bdda8cf67459ace17` | byte-identical |
| `out-explore-r3.txt` | 9,116 | `3922298fdc5b92ec4dd473d3819d1d152157438ae1dd1f05c3e50792c2c9842b` | byte-identical |
| `out-investigate-r3.txt` | 3,896 | `726e4a4bf615588528d8b2b1fdb3c8566f05e626897dc1d34c8bd64cea3433bc` | byte-identical |
| `out-payload-r3.txt` | 3,841 | `3d21aea6bc033d18e9d711e0ef162d949d5c09c21969b1f8eff76a68394812c6` | byte-identical |

### Round-2 files: both hashes (superseded -> live), byte-identical

| File | r2 recorded | live (re-hashed this round) | Bytes | Status |
|---|---|---|---|---|
| `verify_321r2.py` | `a735f6ad...` / 21,950 | `ff7e968f217352687182abb8d6121271e11e4f862f1beaa93cbf8c4aa562556e` | 22,027 | M-D closed at r3; the r2 row was stale, the live value re-pinned there and re-confirmed here |
| `bound_321r2.py` | `ede6bf3c...` / 29,826 | `ede6bf3c73d4fd41709afe13cffe95752d72fdd75bbbacb697a3a15eca9d1672` | 29,826 | byte-identical; superseded by `bound_321r3.py` |
| `payload_src_r2.tex` | `50604627...` / 6,076 | `50604627cd72211abb0a11a0322c061f4f4b6a5e562b75870c32f4d2927c26a5` | 6,076 | byte-identical; superseded by `payload_src_r3.tex` |
| `make_payload_r2.py` | `73cc7f33...` / 3,041 | `73cc7f33d09940802cc06afefe35fa3e42af80ef4695e49bc25909338ab1b0b4` | 3,041 | byte-identical; superseded by `make_payload_r3.py` |
| `explore_321r2.py` | `3106efc3...` / 14,976 | `3106efc316a20e1d2c10f1c6243bb9f35463d47510c331b5c14f0deaf1e4044c` | 14,976 | byte-identical, **unchanged** (still imported by `check_321r4_m1.py` through `mc_321r3`) |
| `investigate_321r2.py` | `ff636171...` / 8,940 | `ff636171c9f5a343301d34bbfc5da2d52996996910eef534c5bd418dc6c6bd33` | 8,940 | byte-identical, **unchanged** |
| `appH-spliced-r2.tex` | `c7ccd143...` | `c7ccd143142fb61518a92744aeb4463e247f6a9e0e4fbac182a43673289d3367` | 1,810,518 | byte-identical; superseded by `appH-spliced-r3.tex` |
| `proposal-r2.md` | `091de3e9...` | `091de3e9535128a7db28c2a6eb045cd81cfb55dcdbe137f2bd28d90d3ba3b24a` | 59,293 | byte-identical, never overwritten |
| `review-r2.md` | -- | `944821cd3e6aebdc2fd24926965525095cbe4544a75056628acd61c6f2941f8b` | 39,152 | gatekeeper record, untouched |
| `out-bound-r2.txt` | -- | `822d3f66bbd6586e2cca9a0845bc91e9455c3b649c7277dd4e25ea9e838d3cec` | 23,380 | byte-identical |
| `out-verify-r2.txt` | -- | `4f526274e224af7695ca95a5dcec581e2a936387f3ac7d9fe20bc8e1d7856c27` | 9,225 | byte-identical |
| `out-verify-r2-offdefault.txt` | -- | `2e20df1d442ab4c1935a47116156e879e8436081d5174ed777d1dcc9a5e2379b` | 9,117 | byte-identical |
| `out-explore-r2.txt` | -- | `3922298fdc5b92ec4dd473d3819d1d152157438ae1dd1f05c3e50792c2c9842b` | 9,116 | byte-identical to `out-explore-r3.txt` (determinism) |
| `out-investigate-r2.txt` | -- | `726e4a4bf615588528d8b2b1fdb3c8566f05e626897dc1d34c8bd64cea3433bc` | 3,896 | byte-identical to `out-investigate-r3.txt` (determinism) |

### Round-1 files: byte-identical, untouched

`proposal-r1.md` `e2efcd533fbc87a3d01c8de55b65d9b412e54ac6e3bb25eb493cc96f2e26392b` /
31,061; `review-r1.md` `94f3de3b5236d5be4606725454c09b5a2433acb1ba81bb4fbc4e67ad1f9c4b76` /
36,100; `review-r1-provisional.md` `a734b20662bc930529efc21f5b20002e7b64827a01b657ed0442524f43b1a1de` /
30,464; `sme-consult-r1.md` `ccdc19bf6bb2115714abd53ca9f150554dccbe84bb74228330adbdc91e275e58` /
26,728; `explore_321.py` `cca2f1c072a0fc2c28abbc7f652778e7b00fd2473ca0f356ae58abb07228b264` /
7,190; `investigate_321.py` `592f4acdb40003050cc649cb0c8e3d99ea1c664d6b3f45062938b0e5f5bbd6bb` /
5,617; `verify_321.py` `52dc0d98d1e24f97cea290fcc61f69e60b0edcd810db8bcbb1e49e19b6a6e89b` /
12,050.

---

## Decisions Taken

All of the following are `RESEARCHER-DECISION` items routed by review-r3's
FLAGS, resolved here in favour of the NAMCG infrared derivation and the
full-GR (matrix-derived) derivation. None changes a status, priority or
completion label, Chapter 17 scope, the critical-path set or a core assumption.

**R4-D1 (M-1, required): correct the attribution to (L1), keep the D2 headline,
change no payload byte.** The gatekeeper's corrected snippet-1 wording is
applied verbatim to this record document, and D2 is rewritten below. Reasons for
the two alternatives I rejected:
- *Editing `proposal-r3.md` in place* -- rejected. It would stale the pin
  `1cbabea8...` / 57,121 B recorded in `review-r3.md`, which is the exact M-D
  failure mode the gatekeeper closed at r3. A new full document supersedes the
  two passages instead.
- *Also correcting the payload* -- rejected. The payload is correct as shipped:
  line 27 already attributes the vanishing of the boundary terms to the H1 clause
  ("the collar lies strictly inside the box ... Then `g` and its first difference
  vanish at both lattice ends, the boundary terms of the two-fold Abel summation
  are exactly zero"). There is nothing to correct there, and a byte change would
  force a full re-certification and a fresh review round for no gain.

**Rewritten D2 (supersedes `proposal-r3.md` D2 at L643-650).**

> **D2: state the H2 gluing, range and monotonicity conditions explicitly.**
> They were already used implicitly by the round-2 chain: `||h||_inf <= 1` needs
> `0 <= S <= 1`; **the collar-end first-difference bound (L1)**,
> `sup|D chi| <= M_1/delta_s`, which feeds `||Dh||_inf <= 2 M_1/delta_s` and
> hence the `8 M_1` collar-end term and `K = 40 M_1 + 4 M_2`, needs the collar to
> glue, i.e. `S(0) = 0` and `S(1) = 1`; and `TV(chi) <= 1` needs monotonicity.
> The vanishing of the Abel boundary terms is **not** among them: it follows from
> H1 alone and the payload attributes it to H1 correctly. Alternatives rejected:
> leaving the conditions implicit (the gatekeeper's r2 m-b finding shows the
> cost), or dropping monotonicity and writing `||Dh||_1 <= 2 TV(chi)` without
> evaluating it (weakens the shipped constant for no gain). All five pack steps
> satisfy the three added conditions, asserted numerically in `mc_321r3.py`
> section (0); the `C^2` clause is unchanged and four of the five steps satisfy
> it.

**R4-D2 (m-1, required): correct `2.6e-09` to `2.864e-09`, do not delete the
lower end of the range.** Rejected alternative: deleting the lower end. The
value exists, is sourced at `out-bound-r3.txt` L240 and is already stated
correctly at `proposal-r3.md` L221, so a correction is strictly more informative
than a deletion and removes the rule-7 defect completely.

**R4-D3 (m-2): drop the `1/A` clause in the restated M-A bullet and state that
it accounts for only part of the gap.** Rejected alternative: leaving the clause
as written. I restate that bullet in this document, so the gatekeeper's
conditional instruction applies; leaving a clause that invites a false
reconciliation (`1/A` alone predicts `542.5`, not `184.9`) would be a defect I
am introducing, not preserving. The honest core -- "I do not claim to have
reproduced the review's 184.9" -- is kept, and the gatekeeper's reproduction of
`108.5` is recorded with the `184.9` figure marked construction-dependent and
explicitly **not** `PRIOR-CLAIM-ERROR`.

**R4-D4 (m-3): the payload ships unchanged; the factor-2 gloss is not applied.**
Rejected alternative: applying the gatekeeper's snippet. It changes a payload
byte, which forces the generator, the canonical CRLF form, the splice accounting
and the out-of-repo compile certificate to be recomputed, and invalidates the
four hashes the gatekeeper's disposition names as the text they would accept --
a real cost for a gloss a reader completes in one step, which is why the
gatekeeper left it optional. The gap and its missing step are recorded in
"Research and reasoning" 4 so the integrator and author can see it. Favouring
the infrared derivation does not license a payload change that the accepting
verdict did not ask for.

**R4-D5 (m-4): the repeated relative clause is not trimmed.** The gatekeeper
ruled the repetition acceptable as shipped; r3's D4 (ship a gatekeeper-supplied
snippet verbatim rather than edit it silently) is confirmed correct by that
ruling. Any trim is the integrator's call and needs no re-derivation.

**R4-D6 (m-5): recorded, not edited.** `bound_321r3.py` is a pinned r3 artifact
whose hash is recorded in two places and was re-verified by the gatekeeper;
editing a header comment for a documentation lag would change that hash and
force a re-pin for no mathematical gain. Coverage already exists in
`mc_321r3.py` section (0) and `verify_321r3.py` C9.

**R4-D7: the corrected attribution is made reproducible, not merely asserted.**
A record correction about *why* a hypothesis is load-bearing is exactly the kind
of claim that should not rest on a quoted number. `check_321r4_m1.py` is a new
file that imports the pack's own builders and measures both halves of the
correction with assertions that fail in either direction. Rejected alternative:
citing the gatekeeper's measurement without an independent check. Rule: tool
output is a check, not a proof, and the gatekeeper's numbers should be
reproduced, not inherited.

**R4-D8: record the narrow-collar exception rather than overstate the
counterexample.** PC-9c fires at 9 of 12 non-gluing settings, not 12. Stating
"the bound fails without gluing" without qualification would be a stronger claim
than the measurement supports; the criterion `1 - S(1-1/delta_s) > M_1/delta_s`
and the three surviving settings are recorded in "Research and reasoning" 1.
This does not weaken the correction: gluing makes the gap vanish for every
`delta_s`, which is what a hypothesis is for.

**Carried forward unchanged from round 3** (all re-verified by the gatekeeper at
r3, none reopened): D1 (M-C repair option (a), carry the collar-end boundary
term); D3 (extend snippet 8 with the `p`-diagonal clause); D4 (ship snippet 7
verbatim); D5 (narrow the kit's `process-language` word list through the kit's
own `process_words` field); D6 (output-file naming `out-<tag>-r3.txt`);
D7 (the (L6) refinement `K = 32M_1 + 4M_2` is recorded, not shipped).

---

## Milestone assessment

**MILESTONE: none. Routine record-only revision round.** No `MILESTONE.md`
trigger fires: no status, priority or completion classification changes; no
definition, assumption or scope statement in the manuscript changes; nothing is
derived toward `ass:dictionary`; the package remains a conditional bound on one
constructed family. Round 4 adds no new mathematics at all -- it corrects a
wrong *reason* attached to an existing hypothesis and fixes one unsourced number.
The gatekeeper assessed MILESTONE none at r2 and at r3, and round 4 adds nothing
above that.

**Recorded observation for the orchestrator and pathfinder -- no action taken by
me, carried forward from round 3 with the gatekeeper's added condition.** The
frontier edge `A.omega-eps-compact-support-profile-fixed-width`
(`reports/graph/frontier.yaml` L5550-5575, re-read live this round) lists two
`requires_symbols` clauses: (1) a compactly supported profile at fixed physical
width with `Xi = [T, chi]` real antisymmetric, and (2) "a bound, or a
sub-polynomial growth, of the corresponding `C_2` under refinement -- the
undischarged second clause of the parent edge, and its stated success
criterion". Its `post330_note` records `state: untried` and rank 1 -> 2 behind
`A.omega-eps-C2-spectral-bound-or-nonconvergence`.

If this package is integrated, the payload supplies a **conditional,
hypothesis-bounded candidate discharge of both clauses for the stated
subfamily**: the profile is constructed (clause 1) and `C_2(n) <= A^2 Psi`
uniformly in `n` for `n >= 3` (clause 2). I make **no** state change, propose
**no** label change, and attach four scope conditions that any such update must
carry:

- the bound is conditional on H1-H3 as stated, in particular the `C^2` monotone
  step with `S(0)=0, S(1)=1, 0<=S<=1` and the strictly interior collar; it is
  not a bound for an arbitrary compactly supported profile;
- it is loose by seven orders of magnitude (`C_2/bound` between `2.864e-09` and
  `2.112e-08` over the 16 assembled settings), so it settles boundedness and
  says nothing about the growth rate; the measured compact-support exponents
  (C8: `alpha(16..1024)` = `+0.108`, `+0.056`, `+0.036` at `b = 0.05, 0.10,
  0.20`) are consistent with it but are not derived from it;
- it does not touch Problem A's target, and the edge's `closure_relevance: gate`
  is about the parent edge's growth clause, not about `ass:dictionary`;
- **(gatekeeper's addition at r3, carried here)** the discharge is for the
  **repaired** constant `K = 40 M_1 + 4 M_2`, so any frontier note quoting an
  `A` must use the r3 value, not the r2 one.

Whether that discharges the edge is the planner's and the author's call, not
mine.

**Avenues that could still favour the infrared / full-GR derivation, ranked.**
This is a bounded conditional result, not a no-go, so the list records the
relaxations that could still help, ranked derivation-first per the 2026-11-20
directive. Round 4 changes no rank: it produced no new positive derivation data
for any of them.

1. **A cancellation route for the `tanh` family.** Most promising and
   positive-aimed: it targets the family the integrated text already discusses,
   and the obstruction is precisely identified (non-vanishing end data of size
   independent of `n`, giving a surviving `O(n/q)` first Abel term). The r3 m-c
   sentence names exactly which sums diverge, so the route a cancellation
   argument must beat is explicit. Round 4 sharpens the *reason* a cancellation
   argument would have to work: it must overcome the fact that the Abel boundary
   terms already vanish for the compact family (H1 alone), so any gain must come
   from the interior of the collar, not from the ends.
2. **The continuum question for the compact family.** Boundedness is established
   and the chain is class-complete, so convergence plus identification of the
   limit is the next step that would actually feed `ass:dictionary`. Currently
   fit-grade only.
3. **Relaxing H1 (strictly interior collar).** Round 4 makes this more concrete:
   the `8 M_1` term is entirely a collar-end effect and is bought by gluing
   through (L1), while PC-6a shows H1 is exactly the hypothesis that fails at the
   lattice end. A variant absorbing a collar reaching the end would widen the
   class materially. Within-core; I do not originate it.
4. **Relaxing the `C^2` clause.** The 400-point table step is `C^2` only up to
   the table (`m10`) and (L2) is not asserted for it. A `C^{1,1}` or
   bounded-variation-on-the-collar hypothesis would admit it; (L1), (L3) and
   (L4) need only `C^2` in the bulk, so the narrowing is local to (L2).
5. **Tightening the bound.** Real but lowest value per unit effort: the slack is
   in U-L3 (loose 40-140x) and in the un-optimized `K`. A tighter constant does
   not change the claim's scope.
6. **Avenue 1 itself**, the rank-1 relaxation for the infrared derivation
   (`A.omega-eps-compact-support-profile-fixed-width`, `frontier.yaml`
   L5550-5575, `state: untried`, `closure_relevance: gate`, `rank_post330: 2`).
   OPEN; R-1 is exactly the input it needs, and option (a) removes the extra
   hypothesis a later profile would otherwise have to re-check.

**None of these transfers to the gating matrix-to-modular map.** Stated plainly
for the orchestrator: this package is not progress on A's gating step.

---

## Status-label recommendation

**Affected labels: none.** No status, priority or completion classification is
proposed or changed anywhere, in the manuscript or in the frontier record.

- Problem A: `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
  label. Completion: PROGRAMME CONDITIONAL.` -- unchanged, and unchanged by this
  package. Re-read live this round at `chapters/appH-microscopic-proofs.tex`
  L16-24.
- The critical-path list re-derived from the current manuscript is in "Target
  and status": A, B, C, D, E, F, G, N are OPEN/CRITICAL PATH; H, I, J are
  OPEN/OPTIONAL within their stated scopes. The naming discrepancy between the
  ledger appendix (single D and G sections) and `CLAUDE.md` rule 1 / Chapter 17
  (D1, G-derived) is flagged there and left for the author.
- The payload's own closing status line is `PROGRAMME CONDITIONAL.`, occurring
  exactly once (kit guard `closer-count`, positive control fired). Round 4
  changes no payload byte, so the census is unchanged: `Status:` / `Priority:` /
  `Completion:` / `CRITICAL PATH` counts in PRE and POST are identical, delta 0
  for all four (gatekeeper r3 check F).

---

## Author decision needed

**None from this round.** The three routed `RESEARCHER-DECISION` items (M-1,
m-1, and the optional m-3 / m-4 pair) are resolved in "Decisions Taken"
R4-D1 ... R4-D6 in favour of the infrared derivation; m-2 and m-5 are routine
record choices. Nothing in this package touches the NAMCG core, and spacetime and
the metric remain emergent.

One item is **carried, not raised**: the protocol-3(a) literal full scan is
UNDISCHARGED (last literal scan ordinal 222 / gk310, carried through ordinal
230), and `reports/ledger.md` L9924 records the structural-issue author decision
-- a purpose-built chunked scan agent or an accepted substitute protocol -- as
**open**. That is an author question about review capacity, not about this
package's mathematics, and I do not adjudicate it.

---

## Remaining open step

The original target of Problem A is: **`ass:dictionary` derived, or the chains of
the other critical-path problems re-derived without invoking it.** Neither is
advanced by this package, and nothing here closes it.

What would still be needed:

1. **For the target itself:** a derivation of the general matrix-to-modular map
   -- the `[\hat X_\mu, \Phi]` correspondence of `ass:dictionary` from the matrix
   algebra and condensate -- or a re-derivation of the dependent critical-path
   chains (B, C, D1, E, F, G-derived, N) that invokes neither `ass:dictionary`
   nor the unproved map. This is the gating upstream problem; the ledger records
   it as unproved.
2. **For the frontier edge** `A.omega-eps-compact-support-profile-fixed-width`:
   nothing further is needed *from this package* if the observation above is
   accepted; what remains is (i) the growth *rate*, which the bound does not
   give, and (ii) the sharp-region admissibility question (`appH` L3164: the
   tension is conditional on the dictionary consuming only sharp regions, which
   is not established).
3. **Within this package, if it is to be integrated:** nothing further from me.
   The gatekeeper's disposition is *revise the record, then integrate*, the
   record is revised by this document, and the payload is byte-identical to the
   pins the gatekeeper named. The remaining steps are the gatekeeper's r4 check
   and the integrator's splice, both of which must re-verify the anchor against
   the tree at integration time.
4. **Not open, but recorded so it is not lost:** the (L6) refinement
   `K = 32M_1 + 4M_2` (recorded, not shipped); the m-3 gloss gap (recorded, not
   shipped); the m-4 repetition (accepted as shipped); the m-5 header lag
   (recorded); the 400-point table step is `C^2` only up to the table (`m10`) and
   (L2) is not asserted for it; the mechanism behind the measured compact-support
   exponents remains unresolved (r1 finding M2, recomputed at r2).

---

## Special instructions for the gatekeeper

**Scope limits -- what must not be asserted.**

- The payload establishes a **uniform bound** on `C_2` for the compact-support
  monotone-step family. It is **not** a convergence proof, does **not** identify
  the limit, and **closes nothing in Problem A**. The payload says so itself in
  its closing sentences; do not let an integration drop them.
- The bound is conditional on H1-H3. Do not state it for arbitrary compactly
  supported profiles, and do not state it for the `tanh` profile of `appH`
  L3147-3165 -- the m-e clause exists precisely to keep those apart.
- `K = 40M_1 + 4M_2` is the shipped constant. `K = 32M_1 + 4M_2` (L6) is
  recorded and **not** asserted anywhere in the payload.
- **The corrected attribution must not be over-read in either direction.** The
  gluing conditions `S(0)=0, S(1)=1` are load-bearing for (L1) and the `8M_1`
  term; they are **not** needed for the vanishing of the Abel boundary terms,
  which follows from H1 alone. Equally, (L1) does **not** fail for every
  non-gluing step: it fails at 9 of the 12 settings tested, and the criterion is
  `1 - S(1-1/delta_s) > M_1/delta_s`. Do not state "the bound fails without
  gluing" without that qualification.
- The m-c sentence is a statement that the *constant produced by the one-difference
  envelope method* is infinite. It is **not** a statement that `C_2` is
  unbounded, and the `tanh` `C_2` is empirically bounded.
- The `184.9` factor is **construction-dependent** and should not be quoted as
  *the* literal-reading factor; the reproducible values are `108.5` (`n=64,
  c=0.25`, linear) and `8103.8` (`n=256, c=0.25`, linear).
- No status, priority, completion classification or frontier state is changed.

**What to re-check.**

1. **The corrected attribution, in both directions.** That the Abel boundary
   terms really do vanish from H1 alone for a non-gluing step (PC-9a: exactly
   `0.0`, 42 settings, including the counterexample), and that (L1) really does
   fail for it (PC-9c: `0.051434` against `0.021875` at `n=256, c=0.25`; the
   analytic identity `1 - S(63/64) = 0.051433563`). The chain
   `sup|D chi| <= M_1/delta_s` -> `||Dh||_inf <= 2M_1/delta_s` -> `8M_1` ->
   `K = 40M_1 + 4M_2` is the load-bearing one, and PC-9d/9e show the second
   link breaks without gluing.
2. **The narrow-collar exception.** Three of the twelve non-gluing settings do
   not fire PC-9c. If you think the recorded criterion is stated too strongly or
   too weakly, say so; I would rather narrow it than overstate it (R4-D8).
3. **The m-1 audit.** That `2.6e-09` occurs exactly once in `out-bound-r3.txt`,
   at L299, as a `|G(q)|/n` entry, and that `2.864e-09` at L240 is the minimum
   of the 16 `C_2/bound` values.
4. **The supersession discipline.** That no r1, r2 or r3 file changed: every
   hash in the supersession record is recomputed from live bytes after the r4
   writes, and `proposal-r3.md` is still `1cbabea8...` / 57,121 B.
5. **That the payload really is unchanged.** `payload_src_r3.tex`
   `8e71c16d...` / 6,850 B; canonical CRLF `INS` `ca4d0ed5...` / 6,893 B, which
   I recomputed from the LF source through the kit's own `to_crlf_payload`; POST
   `21f9e956...` / 1,811,292 B, which I recomputed by slicing `PRE`
   `ca2732c7...` / 1,804,399 B. `PRE + INS = POST` exactly. No certificate re-run
   was needed for the record corrections; if you want one anyway,
   `make_payload_r3.py` reproduces `CERT PASS`.
6. **The three optional dispositions.** m-3, m-4 and m-5 are recorded and not
   applied, for the reasons in "Decisions Taken" R4-D4 ... R4-D6. If you disagree
   with any of them, the cost of m-3 specifically is a full re-certification,
   which you judged disproportionate at r3.

**Reproduction.** Everything in "Reproduction pack" above is re-runnable from a
clean checkout of the proposal folder. `check_321r4_m1.py` imports the pack's
own builders and writes nothing outside
`proposals/321-a-c2-spectral-bound/`. No script in this package writes outside
that folder; the r3 certificate builds in a throwaway directory outside the
repository and removes it.