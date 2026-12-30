# Proposal 321-a-c2-spectral-bound, round 3

Round 3 of package 321. Revision round on `review-r2.md` (verdict: ACCEPT WITH
REQUIRED REVISIONS, MILESTONE none, FLAGS RESEARCHER-DECISION, PROGRESS
improving, OPEN 0/4). Nothing was integrated; no manuscript file was touched.

---

## Result

The round-2 core result stands unchanged and was independently re-derived and
confirmed by the gatekeeper: the exact lattice reduction of `C_2`, the
reflection identity, the two-fold Abel envelope, the corrected `Psi_q` tail and
the factor-2 sharpening. Round 3 does one mathematical thing and six editorial
things.

**The one mathematical thing (M-C, repair option (a)).** The round-2 displayed
chain contained the inequality

```
||D^2 h||_1 <= 2 M_2 / delta_s                                     (false)
```

which is false for the linear step `S(t) = t`, a `C^inf` member of the stated
class with `M_2 = 0`: the measured value is `||D^2 h||_1 = 4/delta_s`, because
`M_2` bounds only the *bulk* of the second difference of `chi` and not the pair
of collar-end jumps of `D chi`. I derive the replacement

```
||D^2 chi||_1 <= (M_2 + 8 M_1)/delta_s,    ||D^2 h||_1 <= 2(M_2 + 8 M_1)/delta_s,
||D^2 g||_1   <= K/delta_s,                K = 40 M_1 + 4 M_2,
```

from the collar structure alone (bulk `M_2/delta_s^2` per site over at most
`delta_s - 1` sites; at most four sites whose three-point stencil straddles a
collar end, each contributing at most `2M_1/delta_s`; the count `|E| <= 4` is
tight, observed `max |E| = 4`). Every step is asserted numerically at 84 and 100
settings, the counterexample is reproduced exactly, and the assembled bound
`C_2(n) <= A^2 Psi` with `A = K/(2c)` and `Psi = 54.712015` is re-asserted at
every setting including the one that falsified the round-2 chain.

**The repaired theorem.** For the box lattice of `n` sites, a region cut `chi`
with compact support, a collar of width `delta_s = cn` in lattice sites with
`c in (0,1)` fixed (so the physical width `delta_s/n = c` is fixed under
refinement), a monotone step `S` with `S(0)=0`, `S(1)=1`, `0 <= S <= 1` that is
twice continuously differentiable on the closed interval `[0,1]`, `M_1 = sup|S'|`,
`M_2 = sup|S''|`, and a collar strictly inside the box (`m+1 < y_0`,
`n-m-2 > y_1`): then `C_2(n) <= A^2 Psi` for every `n >= 3`, with
`A = K/(2c)`, `K = 40 M_1 + 4 M_2`, and `Psi = Psi_p + Psi_q = 54.712015`
independent of `n`.

**Honest scope, unchanged from round 2 and restated.** This is a uniform bound
on `C_2` for the compact-support family. It is **not** a proof of convergence of
`C_2(n)` to a continuum value, it does **not** identify the limit, and **nothing
here closes Problem A**. The bound is loose by seven orders of magnitude against
the measured values (`C_2/bound` between `2.6e-09` and `2.1e-08` across every
setting run this round), so it carries no information about the growth *rate*.

**The six editorial things** are the gatekeeper's findings M-A, M-B, m-a, m-b,
m-c, m-e, applied as corrected snippets, each verified against the payload
source before application. M-D is record-only. Snippet 5 (the M-C line) was
**not** shipped unchanged, as instructed; snippet 8 (m-c) was applied with one
addition, recorded and justified below; snippet 6 (the m-d divisor) is fixed in
`bound_321r3.py`.

The payload is re-certified out of repo: **CERT PASS**, 0 undefined references,
0 multiply-defined references, Overfull hbox above 2pt: **0** (max `0.245pt`),
all five probes found.

---

## Target and status

**Problem A** (`sec:status-A`, `chapters/appH-microscopic-proofs.tex` L12-24,
read live this round):

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it. Neither is achieved; the general
> matrix-to-modular map, a sub-problem of the second for the chains
> that use the algebra of Definition~\ref{def:rhoD}, remains unproved.

`chapters/ch17-agenda.tex` L387-392 (read live): `\emph{OPEN; CRITICAL PATH for
the matrix-derived label.}` A scope-limited Presentation-B model may retain
`ass:dictionary`; it then claims no derivation from the matrix model.

- **Original target:** `ass:dictionary` derived, or the other critical-path
  chains re-derived without invoking it.
- **Dependencies:** the general matrix-to-modular map; for the chains using the
  algebra of `def:rhoD`, that algebra.
- **Classification:** **PROGRAMME-CONDITIONAL**, not DERIVED. Round 3 changes
  no status, priority or completion classification, and proposes none.
- **Package state:** round 2 was accepted with required revisions and is *not*
  integrated. `chapters/appH-microscopic-proofs.tex` is at the ledger-230 POST
  (`ca2732c7...`, 1,804,399 B), which contains no part of package 321.

**Critical-path list re-derived from the current manuscript** (not copied from
this or any earlier package). The problem-ledger appendix has sections for
A (L12), B (L3551), C (L6963), D (L7199), E (L8247), F (L8500), G (L9798),
H (L10017), I (L10143), J (L10288), N (L10452). Their ledger labels are:

| Problem | ledger line | status line | priority |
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

**Discrepancy flagged, not resolved silently.** `CLAUDE.md` rule 1 and Chapter 17
state the required set as "A, B, C, D1, E, F, G-derived and N", where **D1**
(`ch17-agenda.tex` L345, L670, L732) and **G-derived** (L743) are Chapter 17
sub-items of the ledger's Problems D and G, which the appendix records as single
sections. The ledger appendix does not carry separate D1 / G-derived rows. I
report both namings and change nothing.

Package 321 bears on the frontier edge
`A.omega-eps-compact-support-profile-fixed-width` (`reports/graph/frontier.yaml`
L5550-5575, `rank_post329: 1`, `rank_post330: 2`, `state: untried`,
`closure_relevance: gate`). See "Milestone assessment" for what this package
does and does not supply to it.

---

## Source reading

**Digest + targeted reads. No full scan is claimed.** Protocol-3(a) literal full
scan: UNDISCHARGED (carried through ledger ordinal 230), so protocol-3(c) does
not apply here -- round 3 changes no definition, assumption, scope statement or
status passage in the manuscript; it changes the text of an unmerged payload.

The digest is compact. Per the standing instruction I did **not** rely on
`DIGEST CURRENT` for the load-bearing pin; I re-pinned from live bytes:

```
chapters/appH-microscopic-proofs.tex   1,804,399 B
  sha256 ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4
  sha1   7f8eb7e16ceaa95ea97631bae9e01908091c1a23
  CRLF 10,795   bare LF 0   bare CR 0   no BOM
  anchor unique at byte 469775, line 3167, preceded by a CRLF blank line
```

This matches ledger entry 230's recorded POST exactly, so `appH` has not moved
since the item-230 integration. `BASE = d7b6931` per ledger 230 and `git status`.

Read in full this round: `review-r2.md` (39,152 B); `proposal-r2.md` (59,293 B,
including its supersession table); `payload_src_r2.tex`; `make_payload_r2.py`;
`scripts/payload_kit.py` (`GuardConfig`, `guards`, `check_payload`,
`positive_controls`, `escape_survival`, `splice_before`, `splice_report`,
`compile_cert`, `read`); `chapters/appH-microscopic-proofs.tex` L10-25 and
L3140-3169; `chapters/ch17-agenda.tex` L380-397, L343-351, L668-745;
`reports/ledger.md` entry 230 (last block, L9918-9927);
`reports/graph/frontier.yaml` L5550-5575; and every r3 script I wrote.
No file was unreadable.

---

## Research and reasoning

### 1. M-C: the defect, the derivation of the repair, and the choice

**The defect.** `M_2 = sup|S''|` controls the bulk of the second difference of
`chi` but is blind to the collar ends. Write the cut as

```
chi[y] = C((y_1 - y)/delta_s),   C(u) = 1 for u >= 1,  S(u) on [0,1],  0 for u <= 0,
```

which is the pack's `compact_chi` exactly, provided `S(0) = 0` and `S(1) = 1`
(asserted for all five pack steps, `mc_321r3.py` section (0)). With
`h = 1/delta_s`:

- **(L1)** `chi` is `M_1/delta_s`-Lipschitz, so `sup|D chi| <= M_1/delta_s`.
- **(L2)** *bulk.* The stencil `{y, y+1, y+2}` lies inside the collar iff
  `y in [y_0, y_1 - 2]`, an interval of length `delta_s - 2` containing at most
  `delta_s - 1` integers. There the second divided difference gives
  `|D^2 chi[y]| <= h^2 M_2 = M_2/delta_s^2`, so the bulk contributes at most
  `M_2/delta_s`.
- **(L3)** *ends.* `E` = sites with `D^2 chi != 0` whose stencil is not contained
  in `[y_0, y_1]` forces `y_0 - 2 < y < y_0` or `y_1 - 2 < y <= y_1`, hence
  **`|E| <= 4`** (two per collar end). Each such site has
  `|D^2 chi| <= 2M_1/delta_s`, so the ends contribute at most `8M_1/delta_s`.
  The count is tight: `max |E| = 4` observed at every setting of both verify
  modes.
- **(L4)** `||D^2 chi||_1 <= (M_2 + 8M_1)/delta_s` and, through
  `h = chi - chi[. + m]` (triangle inequality, no disjointness needed),
  `||D^2 h||_1 <= 2(M_2 + 8M_1)/delta_s`. **This replaces the false
  `2M_2/delta_s`.**
- **(L5)** `||D^2 g||_1 <= 2||Dh||_inf ||Dh||_1 + 2||h||_inf ||D^2h||_1
  <= (8M_1 + 4M_2 + 32M_1)/delta_s`, i.e. **`K = 40 M_1 + 4 M_2`** in place of
  `8 M_1 + 4 M_2`. The envelope `|G(q)| <= A n/q^2` with `A = K/(2c)` and the
  threshold `n >= 3` from `(n+1)^2 <= 2n^2` are unchanged in form.
- **(L6)** A case-by-case refinement gives `6M_1` instead of `8M_1`, i.e.
  `K = 32M_1 + 4M_2`. **Recorded, not shipped**: it would replace the two-line
  argument with a case analysis for a constant that is already loose by seven
  orders of magnitude.

**Measured confirmation** (`mc_321r3.py`, `out-mc-r3.txt`). The linear step
reproduces the review's table exactly at `n = 32, 64, 128, 256` times
`c = 0.25, 0.50`: `||D^2 chi||_1 delta_s = 2.0000`, `||D^2 h||_1 delta_s =
4.0000`, against an old bound of `0` and a new bound of `16` -- PC-7a fires,
PC-7b passes with a factor-4 margin. Step constants (`M_1`, `M_2`, `K_old`,
`K_new`): linear `1.000000 / 0 / 8.0000 / 40.0000`; quintic
`1.875000 / 5.773659 / 38.0946 / 98.0946`; cubic `1.500000 / 5.999941 /
35.9998 / 83.9998`; exact `C^inf` mollifier `2.000000 / 9.841064 / 55.3643 /
119.3643` (the `K_old = 55.364` quoted in round 2); 400-point table
`2.605341 / 4926.06 / 19725.09 / 19808.46` (not `C^2` -- `m10`). The full chain
is asserted at 100 settings with H1 true; the worst
`||D^2g||_1 delta_s / K_new = 0.1299`, and the linear ramp -- the member that
falsified the round-2 chain -- sits at `2.5-3.2` against `K_new = 40`. The
envelope and assembled bound are re-asserted at 16 settings: `A_new = 80.0`
against `A_old = 16.0` (linear, `c = 0.25`), `238.729` against `110.73`
(mollifier); `C_2/bound` between `2.864e-09` and `2.112e-08`; `Psi_inf =
54.712015` unchanged, because the repair changes `K`, not the weights.

**The choice: option (a), carry the collar-end boundary term.** Reasons, in the
order that decided it:

1. **It keeps H2 exactly as stated**, so the theorem covers the *whole* stated
   class -- including near-linear ramps. Option (b) adds a hypothesis on `S`
   controlling the collar-end jumps, which narrows the class.
2. **The narrowed class is the one avenue 1 needs.** The frontier edge
   `A.omega-eps-compact-support-profile-fixed-width` requires "a compactly
   supported profile `chi` at fixed physical width (`delta_s = c n`; `chi`
   exactly 1 away from the boundary and exactly 0 beyond a thin collar)". Any
   profile a later package builds to that specification -- in particular a
   near-linear ramp, the cheapest way to make `M_2` small -- would have to
   re-check the option-(b) hypothesis before the bound could be cited for it.
   Option (a) removes that obligation permanently.
3. **The cost of (a) is a constant, and the constant is not load-bearing.**
   `K` grows by at most a factor 5 (linear) and 2.16 (mollifier); `A^2 Psi`
   grows by 25x and 4.7x; `C_2/bound` stays at `1e-8 ... 1e-9`. No shipped
   number for any family actually computed changes by more than a factor 5, and
   the qualitative conclusion (`C_2` uniformly bounded in `n`) is identical.
4. **Option (b) would narrow the class in the direction the author directive
   warns against.** A no-go or a restriction is not progress unless it redirects
   a target; here the restriction buys nothing that (a) does not give more
   cheaply.

**Rejected alternative (b).** Rejected for reasons 1-4. It was not implemented
in any form; no hypothesis-level control for it exists in the r3 pack, because
under (a) no such hypothesis is needed.

### 2. The six editorial corrections

Each was checked against the payload source before application; the anchors all
occur exactly once (asserted in `make_payload_src_r3.py`, which prints the byte
accounting: `m-a` +7 B at byte 512, `M-B` +141 B at 3071, `M-C/m-b` +386 B at
3903, `M-A` +0 B at 4797, `m-c` +37 B at 5268, `m-e` +203 B at 6195).

- **M-A** (snippet 1). `with \(n\) replaced by \(r(q)\)` -> `with \(q\)
  replaced by \(r(q)\)`. I did not accept the review's factor: `ma_321r3.py`
  measures both readings on the full reflected range `q in [1, 2n-1]` at 16
  settings. PC-8a: the reflection identity `|G(q)| = |G(r(q))|` holds to
  `6.79e-13`. PC-8b: the intended reading holds, worst ratio `0.0198`. PC-8c:
  the literal reading fails, worst ratio `8103.8` (`n = 256`, `c = 0.25`,
  linear); at `n = 64`, `c = 0.25` it is `108.5` (linear) and `65.9` (mollifier).
  **I do not claim to have reproduced the review's `184.9` at `n = 64`**: my
  construction and the round-3 constant `K = 40M_1 + 4M_2` differ from theirs,
  and the ratio scales as `1/A`. Both numbers exceed 1 by a large factor, so the
  finding and the fix are unaffected.
- **M-B** (snippet 2). `Let the physical collar width be` -> `Let the collar
  width in lattice sites be \(\delta_s=cn\) with \(c\in(0,1)\) fixed, so that the
  physical width \(\delta_s/n=c\) is fixed under refinement`. This aligns the
  payload verbatim with `appH` L3149, which is integrated and load-bearing.
- **m-a** (snippet 3). `\lfloor bn\rfloor` -> `\operatorname{round}(bn)`,
  matching the pack's `m_of(n, b) = max(1, int(round(b*n)))`
  (`explore_321r2.py` L131-132, re-read this round).
- **m-b** (snippet 4). `\|Dh\|_1\le2\,\mathrm{TV}(\chi)=2` ->
  `\|Dh\|_1\le2\,\mathrm{TV}(\chi)\le2\) for a cut with
  `\(\chi[y]\in[0,1]\)`.
- **m-c** (snippet 8, **with one addition**). The round-2 sentence cited the
  convergent *second-order* `Psi_p = sum pi H_p/p^3` as though it were the object
  produced by one integration by parts. Snippet 8 names the `q`-diagonal
  divergence. I additionally name the `p`-diagonal, because that is the sum
  `bound_321` carried explicit partial sums for and because the round-2 error
  was citing a convergent sum in its place:

  > One integration by parts is provably insufficient for this argument: the
  > first Abel term survives as \(O(n/q)\), and the constant the resulting
  > envelope produces is infinite, \(\sum_p H_p/p\) on the \(p\)-diagonal and
  > \(\sum_q T_q/q^2\) on the \(q\)-diagonal with \(T_q\) growing like
  > \(q\log q\), so the second-order Abel step and the vanishing of the
  > lattice-end data are both needed.

  The claim is about the *constant the method produces*, which is rigorous:
  `S_p <= pi p H_p` and `T_q <= (2pi^2/3)q + (8pi^2/3)q(1+log(q/2))` are upper
  bounds, so `sum_p pi p H_p / p^2 = pi sum_p H_p/p` and
  `sum_q U-L3(q)/q^2 ~ sum (8pi^2/3) log q / q` both diverge. It is not a claim
  that `C_2` is unbounded, and the payload does not say so.
- **m-e** (snippet 7), shipped verbatim:

  > The bound is a statement about the compactly supported family defined above;
  > it does not apply to the smooth profile of the preceding paragraph, whose
  > ramp attains its endpoint values only in the limit.

  Inserted immediately before `The result above is a bound on \(C_2\) uniform in
  the refinement,`. Note the stylistic consequence, flagged for the gatekeeper:
  the preceding sentence already contains "a family whose ramp attains its
  endpoint values only in the limit", so the clause repeats. I shipped the
  snippet verbatim rather than deviate for cosmetics; the generic-then-specific
  reading is coherent, but the integrator may prefer to drop the repeated
  relative clause.
- **m-d** (snippet 6), record and script only. `bound_321r3.py` L412-413 divisor
  mismatch fixed: the code now divides by `r**5 * th**4 / 32.0` and prints the
  `/32` label. `out-bound-r3.txt` U-F now reads

  ```
  max T_{2(n+1)-r} / (r^5 theta^4/32) over 3<=r<=(n+1)/2 = 0.0903   (n=64)
                                                         = 0.0953   (n=128)
                                                         = 0.0979   (n=256)
                                                         = 0.0992   (n=512)
  ```

  matching the gatekeeper's independent hand derivation. The round-2 proposal's
  quoted `0.1805, 0.1907, 0.1959, 0.1985` were the `/64` ratios and are
  **superseded**; the payload inequality `T_{2(n+1)-r} <= r^5 theta^4/32` was
  and remains correct, with about a 10x margin.

### 3. One clarification to H2, and one guard collision

**H2 clarification.** The round-2 chain already used three facts about `S`
without stating them: `||h||_inf <= 1` needs `0 <= S <= 1`; the boundary terms
of the Abel summation vanish only if the collar glues, needing `S(0) = 0` and
`S(1) = 1`; and `TV(chi) <= 1` needs `S` monotone. Round 3 states them
explicitly in H2 ("a monotone step `S` satisfying `S(0)=0`, `S(1)=1` and
`0 <= S <= 1`"). This is a clarification of what "region cut ... with a step"
already meant, not a new restriction: all five pack steps satisfy the three
added conditions, asserted on a 200001-point grid (`mc_321r3.py` section (0),
columns `mono` and `range01`, all `True`). The `C^2` clause of H2 is unchanged
from round 2 and is satisfied by four of the five steps; the 400-point table step
is `C^2` only up to the table (`m10`) and (L2) is not asserted for it. The M-C
derivation (L1)-(L4) needs `S(0)=0`, `S(1)=1` and `C^2`, not monotonicity.
Flagged for the gatekeeper because it touches the hypothesis block.

**Guard collision.** The kit's `process-language` guard is the byte regex
`(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal|as proposed|this
package|round)\b` and it fires on this payload at byte 552 -- on the token
`round` inside `\operatorname{round}(bn)`, which is the separation rule
prescribed verbatim by snippet 3. That is a mathematics function name, not
process language; the guard is a blunt byte regex and cannot see the
difference. I used the kit's own `process_words` configuration field to narrow
exactly that one token with a lookbehind:

```
(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal|as proposed|
       this package|(?<!\{)round)\b
```

Every other word, the case-insensitivity, the word boundaries and the trailing
`\b` are unchanged, and the kit's own positive control for this guard injects
` b' as proposed '`, which still fires (`CTRL-FIRED process-language`). My own
controls prove the narrowing has teeth and is narrow: prose `researcher`,
`gatekeeper`, `integrator`, `orchestrator`, `proposal`, `as proposed`,
`this package` and `round` all still fire, prose `ROUND` still fires
(case-insensitive), and only the braced form is exempt (negative control). The
kit itself was not modified.

### 4. Two self-caught documentation defects in my own r3 scripts

Found while checking the r3 copies against their r2 originals, before any review:

- `verify_321r3.py` carried the round-2 C7 description ("the constant
  `K = 8 M1 + 4 M2`") and the round-2 usage lines, both contradicting the code
  directly below them (`K = 40.0 * M1 + 4.0 * M2`). Fixed; the C7 entry now
  names `K = 40 M1 + 4 M2` and records that round 2 shipped `8 M1 + 4 M2` with
  the collar-end term dropped.
- `bound_321r3.py` carried the round-2 usage line `bound_321r2.py`. Fixed
  (byte-neutral: `r2` -> `r3`).

Neither fix changes any computed number: `out-verify-r3.txt`,
`out-verify-r3-offdefault.txt` and `out-bound-r3.txt` are byte-identical before
and after, which is itself a check that the edits were documentation-only. Both
script hashes are updated in the supersession record.

A third, separate edit followed: `mc_321r3.py` section (0) now also asserts the
three conditions round 3 adds to H2 (monotonicity, `0 <= S <= 1`, and the gluing
`S(0)=0, S(1)=1`) for all five pack steps, because this proposal claims they are
satisfied and a claim needs a reproducible check. That edit changes
`out-mc-r3.txt` (7,872 -> 8,787 B) and `mc_321r3.py`; no other output changes,
and every invariant quoted elsewhere in this proposal is unchanged.

### 5. What the repair does not change

`Psi_p = 4.250273`, `Psi_q = 50.461741`, `Psi = 54.712015`; the three weight
estimates U-L2, U-L3 and the reflected bound; the envelope form
`|G(q)| <= A n/q^2`; the threshold `n >= 3`; the closed form of `C_2`; the
reflection identity; the dichotomy statement; the closing scope sentences. The
r2 -> r3 payload delta is `+774 B` (6,119 -> 6,893 canonical CRLF bytes), all of
it in the six passages above.

---

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | Closed form `C_2 = (1/2)Tr(Xi^2) - (1/2)Tr(D^{1/2} Xi D^{-1/2} Xi)`; hypotheses real antisymmetry of `Xi` and positive definiteness of `D` | established identity (re-derived and confirmed by the gatekeeper at r2) |
| 2 | Reflection identity `G(2(n+1)-q) = (-1)^{m+1} G(q)` | established identity; re-measured this round to `6.79e-13` at every `q` of 16 settings (PC-8a) |
| 3 | Exact discrete identity `D^2(h^2) = (Dh)^2 + (Dh[y+1])^2 + 2 h[y+1] D^2 h` | established identity |
| 4 | Weight estimates U-L2, U-L3, reflected `T_{2(n+1)-r} <= r^5 theta^4/32` | established; the reflected bound re-measured at `/32` with ~10x margin (m-d) |
| 5 | Convergence of `Psi_p`, `Psi_q` | established |
| 6 | (L1)-(L5) collar-end decomposition, `||D^2 chi||_1 <= (M_2+8M_1)/delta_s`, `K = 40M_1+4M_2` | **established derivation** (new this round), asserted numerically at 84 and 100 settings |
| 7 | `||D^2 chi||_1 <= (M_2+8M_1)/delta_s` is tight in the count: `\|E\| <= 4`, observed `max \|E\| = 4` | established, measured |
| 8 | The round-2 inequality `||D^2h||_1 <= 2M_2/delta_s` is false on `S(t)=t` | established counterexample; measured `4/delta_s` against a bound of `0` at 8 settings |
| 9 | `C_2(n) <= A^2 Psi` for `n >= 3` on the stated class | **conditional result**: conditional on H1-H3 as stated (compact support, `C^2` monotone step with `S(0)=0, S(1)=1, 0<=S<=1`, strictly interior collar at fixed physical width) |
| 10 | The literal reading of the M-A clause fails | established measurement (PC-8c); the review's exact factor `184.9` is **not** reproduced by my construction |
| 11 | (L6) `K = 32M_1 + 4M_2` | conjectural refinement of a constant; **recorded, not shipped, not asserted in the payload** |
| 12 | The 400-point table step is `C^2` | **false as stated**; it is `C^2` only up to the table (`m10`), and (L2) is not asserted for it |
| 13 | One integration by parts makes the U-P1 constant infinite on both diagonals | established (about the method's constant, not about `C_2`) |
| 14 | `C_2` converges to a continuum value | **unresolved**; not claimed |
| 15 | The limit is identified | **unresolved**; not claimed |
| 16 | Anything about Problem A's target | **unresolved**; nothing here closes it |

No citation is shipped in this payload; there are no new BibTeX entries, so
`scripts/citecheck.py` has nothing to check. The certificate reports
`undefined citations: 0` and `bibtex Warning--: 0`.

---

## Proposed changes

**One file, one contiguous block.** `chapters/appH-microscopic-proofs.tex`,
inserted immediately before the unique anchor

```
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
```

which occurs exactly once (byte 469775, line 3167) and is preceded by a CRLF
blank line. After the splice the anchor moves to line 3208 and the payload
occupies POST lines 3167-3207 (41 lines).

**This is a replacement of the round-2 payload block, not an addition.** Package
321 was never integrated, so no r2 text exists in the manuscript. The integrator
splices `payload_src_r3.tex` (canonical CRLF, 6,893 B) in place of the r2 block;
the r2 block must not also be spliced.

Passage-by-passage, with the boundaries that are **kept**:

1. **Payload line 1** (paragraph title) -- unchanged.
2. **Line 2**, m-a. Kept: `For a region cut \(\chi[y]\in[0,1]\) at separation`
   and everything from `, the weight \(w[y]=-\tfrac12(\chi[y]-\chi[y+m])\)` to
   the end of the line. Replaced substring:
   `\(m=\max(1,\lfloor bn\rfloor)\)` -> `\(m=\max(1,\operatorname{round}(bn))\)`.
3. **Lines 3-26** -- unchanged.
4. **Line 27**, M-B + H2 clarification. Replaced substring:
   `Let the physical collar width be \(\delta_s=cn\) with \(c\in(0,1)\) fixed, and let the cut have compact support with a step \(S\) that is twice continuously differentiable on the closed interval \([0,1]\), so that \(M_1=\sup|S'|\) and \(M_2=\sup|S''|\) are finite by compactness, and suppose`
   -> the round-3 opening (quoted in "Proposed changes" source below). Kept:
   `the collar lies strictly inside the box, \(m+1<y_0\) and \(n-m-2>y_1\). Then \(g\) and its first difference vanish at both lattice ends, ...` to the end of the line.
5. **Lines 28-30** (the discrete identity display) -- unchanged.
6. **Line 31**, M-C + m-b. Kept: `gives \(\|D^2g\|_1\le2\|Dh\|_\infty\|Dh\|_1+2\|h\|_\infty\|D^2h\|_1\),` and from `Since \(\sin x\ge2x/\pi\) on \([0,\pi/2]\)` to the end of the line. Replaced: the four-bounds clause, and one new sentence inserted before `Since`.
7. **Lines 32-34** (the envelope display) -- unchanged. `A = K/(2c)` is unchanged in form; only `K` changes.
8. **Line 35**, M-A. Kept: `valid for \(q\le n+1\) and, by the reflection identity, for every \(q\in[1,2n-1]\) with` and `replaced by \(r(q)\). Combining with \(B(n)\), ...` to the end of the line. Replaced substring: `\(n\)` -> `\(q\)`.
9. **Lines 36-39** (the `Psi_p`, `Psi_q` display) -- unchanged.
10. **Line 40**, m-c and m-e. Kept: `both convergent, hence \(C_2(n)\le A^2\Psi\) for every \(n\ge3\) ...` and `The dichotomy between cut families is therefore located ...` through `... outside the compactly supported family.` and `The result above is a bound on \(C_2\) uniform in the refinement, ...` to the closing `PROGRAMME CONDITIONAL.` Replaced: the one-sentence U-N1 clause (m-c). Inserted before `The result above is a bound`: the m-e sentence.

The complete round-3 payload text is `payload_src_r3.tex` (LF source) and the
canonical CRLF form is the `INS` payload of the certificate below. No equation
already in the manuscript is removed or replaced anywhere; the block is wholly
new text relative to the integrated tree.

**Right-margin discipline.** The certificate scan reports
`Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` for the whole book with the
payload spliced. No inline formula in the payload exceeds 90 bytes (kit guard
`long-inline`, `max_inline=90`, CLEAN).

---

## Verification scripts

All under `proposals/321-a-c2-spectral-bound/`. Run from the repository root.
Every script inserts its own directory into `sys.path`, so `-I` is safe.

| Script | What it checks | Output |
|---|---|---|
| `mc_321r3.py` | The M-C derivation: step endpoints and `M_1, M_2`; the counterexample (PC-7a/PC-7b); (L1)-(L4) at 84 settings; the full chain with `K = 40M_1+4M_2` at 100 settings; the envelope and assembled bound at 16 settings; the slack of the shipped constant | `out-mc-r3.txt` |
| `ma_321r3.py` | **New.** The M-A fold: PC-8a reflection identity, PC-8b intended reading holds, PC-8c literal reading fails; both readings over the whole reflected range | `out-ma-r3.txt` |
| `bound_321r3.py` | Copy of `bound_321r2.py` with the m-d divisor fix, the `K = 40M_1+4M_2` chain, an inner loop over the exact `C^inf` and linear steps, `M_1/M_2` computed from the step rather than hardcoded, all four bounds asserted, PC-7a asserted | `out-bound-r3.txt` |
| `verify_321r3.py` | Copy of `verify_321r2.py` plus **C9**: PC-7a (the old bound must FAIL on `S(t)=t`, with `||D^2h||_1 delta_s == 4` and `||D^2chi||_1 delta_s == 2` exactly), PC-7b (the new bound passes), PC-7c ((L1) `sup|Dchi| <= M_1/delta_s`, `|E| <= 4`, bulk count `<= delta_s-1`, (L4)); C7 restructured with the step loop; a new off-default grid | `out-verify-r3.txt`, `out-verify-r3-offdefault.txt` |
| `make_payload_src_r3.py` | Builds `payload_src_r3.tex` from `payload_src_r2.tex` by six asserted exactly-once replacements with byte accounting | stdout |
| `make_payload_r3.py` | Kit guards + 23 kit positive controls + 7 round-3 content guards with positive controls + 5 token pins + the process-language override controls + escape survival + canonical splice + out-of-repo compile certificate | `out-payload-r3.txt` |
| `explore_321r2.py`, `investigate_321r2.py` | Unchanged r2 scripts, re-run for the record | `out-explore-r3.txt`, `out-investigate-r3.txt` (byte-identical to the r2 captures, a determinism check) |

### Reproduction pack

Exact re-run commands and the invariant output each must produce.

```
cd <repo root>

python -I scripts/payload_kit.py selftest
#   expect: SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)

python -I proposals/321-a-c2-spectral-bound/make_payload_src_r3.py
#   expect six lines, one per finding, each "anchor occurs 1 time" asserted:
#     m-a      at byte 512      +7 B  (45 B -> 52 B)
#     M-B      at byte 3071   +141 B  (291 B -> 432 B)
#     M-C/m-b  at byte 3903   +386 B  (232 B -> 618 B)
#     M-A      at byte 4797     +0 B  (59 B -> 59 B)
#     m-c      at byte 5268    +37 B  (349 B -> 386 B)
#     m-e      at byte 6195   +203 B  (65 B -> 268 B)
#   and: WROTE payload_src_r3.tex  sha256 8e71c16d714f19a7...  6850 B

python -I proposals/321-a-c2-spectral-bound/mc_321r3.py
#   invariants: section (0) shows mono=True and range01=True for all five steps,
#   S(0)=0.0e+00 and S(1)=1.000000000000 for all five, and C^2=False only for
#   the 400-point table step;
#   section (1) table shows ||D2chi||_1*ds = 2.0000 and
#   ||D2h||_1*ds = 4.0000 at all 8 settings, OLD 2M2*ds = 0.0000,
#   NEW 2(M2+8M1) = 16.0000, PC-7a True, PC-7b True at every row;
#   section (0) linear row M1=1.000000 M2=0.000012 K_old=8.0000 K_new=40.0000
#   and mollifier row K_old=55.3643 K_new=119.3643;
#   section (2) "asserted at 84 ... settings"; section (3) "asserted at 100 ...
#   settings", worst ratio 0.1299; section (4) Psi_inf = 54.712015;
#   section (5) linear max 2.0000 against M2+8M1 = 8.000.

python -I proposals/321-a-c2-spectral-bound/ma_321r3.py
#   invariants: PC-8a worst 6.79e-13; PC-8b worst 0.0198; PC-8c worst 8103.8;
#   the n=64 c=0.25 rows read 108.5 (linear) and 65.9 (mollifier).

python -I proposals/321-a-c2-spectral-bound/bound_321r3.py
#   invariants: U-F prints max T_{2(n+1)-r}/(r^5 theta^4/32) =
#   0.0903 / 0.0953 / 0.0979 / 0.0992 at n = 64 / 128 / 256 / 512;
#   U-T prints K = 119.364 (exact C^inf) and K = 40.000 (linear) and
#   "all inequalities asserted at every setting".

python -I proposals/321-a-c2-spectral-bound/verify_321r3.py
python -I proposals/321-a-c2-spectral-bound/verify_321r3.py --off-default
#   both must end: ALL CHECKS PASS (DEFAULTS) / (OFF-DEFAULT), with
#   "PC-6b and PC-7a fire; PC-7b and PC-7c pass. The M-C repair is in force:
#   K = 40 M_1 + 4 M_2."  rc = 0 in both modes.
#   Off-default grid (chosen here, not the r2 grid):
#     n=19 b=0.03 c=0.20 | n=23 b=0.25 c=0.15 | n=29 b=0.07 c=0.30
#     n=37 b=0.12 c=0.45 | n=43 b=0.02 c=0.25 | n=61 b=0.15 c=0.55

python -I proposals/321-a-c2-spectral-bound/make_payload_r3.py
#   expect, in order:
PRE   chapters/appH-microscopic-proofs.tex  sha1 7f8eb7e16ceaa95ea97631bae9e01908091c1a23  1804399 B
anchor unique at byte 469775 (line 3167), preceded by a blank line
SRC   sha1 a4efa18e727bd0d61d918899921bfbe2630277d8  6850 B  (LF, ASCII, no BOM)
INS   sha1 4282fc053025101d23db92e15f7aa8102fb353cb  6893 B  CRLF=41
payload guards: CLEAN
CTRL-FIRED  x23   (bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws,
                   label:no-such-label-kit, display-balance, inline-balance,
                   brace-balance, long-inline, non-ascii, start, closer,
                   closer-count, closure-claim, process-language, new-label,
                   escape-tail, inline-split, double-backslash-cmd, orphan-name,
                   token-count:40M_1+4M_2)
CTRL321-FIRED  mb-tv-equality, mc-false-fourth-bound, mc-old-constant, ma-fold-n,
               mb-physical-width, ma-floor-separation, mc-second-order-citation
CTRL321-FIRED  token-count: x5  (40M_1+4M_2 | 2(M_2+8M_1)/\delta_s |
               \operatorname{round}(bn) | collar width in lattice sites |
               The bound is a statement about the compactly supported family)
CTRL321-FIRED  override passes \operatorname{round} (no false positive)
CTRL321-FIRED  payload really contains the token round
CTRL321-FIRED  prose x8  (researcher, gatekeeper, integrator, orchestrator,
               proposal, as proposed, this package, round) + ROUND case-insensitive
CTRL321-PASS   braced round exempt (negative control: must NOT fire)
CTRL321 all round-3 controls fired
escape-survival: identical backslash-command multiset and count (468 backslashes, item-144 guard)
PRE   sha1 7f8eb7e16ceaa95ea97631bae9e01908091c1a23  1804399 B
INS   sha1 4282fc053025101d23db92e15f7aa8102fb353cb  6893 B  CRLF=41
POST  sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4  1811292 B
anchor PRE line 3167, POST line 3208
payload POST lines 3167-3207
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 1, > 2.0pt 0, max 0.245pt
Output written: 712 pages, 4946128 bytes
probe 'Exact lattice reduction of the first-order mean number': 1
probe 'compactly supported cuts (not closure)': 1
probe 'collar width in lattice sites': 1
probe 'smooth profile of the preceding paragraph': 1
probe 'is provably insufficient for this argument': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

**POST accounting, recomputed independently by slicing:**
`1,804,399 + 6,893 = 1,811,292` = `len(post)` exactly, asserted in the
generator. CRLF count `10,795 + 41 = 10,836` = the spliced file's CRLF count.

**Payload hashes.**

```
payload_src_r3.tex   LF   6,850 B   sha256 8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22
INS (canonical CRLF)      6,893 B   sha1   4282fc053025101d23db92e15f7aa8102fb353cb
                                    sha256 ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd
                                    CRLF 41
appH-spliced-r3.tex  POST 1,811,292 B   sha1   f4f130e1afbcb35ac0be1d6b03c934ebee9630f4
                                    sha256 21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083
r2 payload for comparison: 6,119 B  sha1 294c0b875821be1e0d09597a02d547a7c193c647
                                    sha256 b45114efc2eb9d856f1a775db359d7125bf4ba346ab851f4b5f7b874a781d598
```

---

## Disposition of the round-2 findings

| Finding | Required action | What round 3 did | Where |
|---|---|---|---|
| **M-A** | change `n` to `q` in the reflection clause | Snippet 1 applied verbatim. Independently measured: PC-8a identity to `6.79e-13`, PC-8b intended holds (worst `0.0198`), PC-8c literal fails (worst `8103.8`; `108.5` at `n=64`). The review's `184.9` is **not** reproduced -- different construction and constant; recorded, not claimed | payload line 35; `ma_321r3.py` |
| **M-B** | relabel as the lattice-sites width, state the physical width | Snippet 2 applied verbatim, aligned with `appH` L3149 | payload line 27 |
| **M-C** | researcher choice: carry the collar-end term, or tighten H2 | **Option (a)** chosen and implemented: (L1)-(L5) derived and asserted; the fourth bound is now `2(M_2+8M_1)/delta_s` and `K = 40M_1+4M_2`; PC-7a fires on the counterexample, PC-7b passes; the envelope and assembled bound re-asserted at 100 and 16 settings; (L6) recorded but not shipped | payload line 31; `mc_321r3.py`; `bound_321r3.py` U-T; `verify_321r3.py` C7, C9 |
| **M-D** | re-pin the `verify_321r2.py` row from live bytes | **Re-pinned.** Live is `ff7e968f21735268...` / 22,027 B / 444 lines / LF / no BOM. The r2 table's `a735f6ad...` / 21,950 B is stale. Every other r1/r2 row matches live bytes exactly, so those files are untouched | Supersession record below |
| **m-a** | state `round`, or state the rule abstractly | Snippet 3 applied verbatim (`\operatorname{round}(bn)`), matching `m_of`. Required a scoped narrowing of the kit's `process-language` guard; see below | payload line 2; `make_payload_r3.py` |
| **m-b** | state `TV(chi) <= 1` or write `<= 2 TV(chi) <= 2` | Snippet 4 applied. The `<= 2 TV(chi) <= 2` form is shipped; the monotonicity that makes `TV(chi) <= 1` true is now stated in H2 | payload lines 27, 31 |
| **m-c** | one sentence naming the divergent sum | Snippet 8 applied **plus** the `p`-diagonal clause. The round-2 payload cited the convergent second-order `sum_p pi H_p/p^3` while `bound_321r2.py` L33-39 (byte-identical, unchanged) already named `pi C^2 sum_p H_p/p` as the divergent object; the payload contradicted its own pack. Justified in "Decisions Taken" D3 | payload line 40 |
| **m-d** | fix the print string or the divisor, and the proposal's quotation | Divisor fixed in `bound_321r3.py`; the corrected `/32` ratios `0.0903, 0.0953, 0.0979, 0.0992` are quoted here; the r2 quotation is superseded | `bound_321r3.py` U-F; `out-bound-r3.txt` |
| **m-e** | one clause separating the bounded family from the tanh profile | Snippet 7 applied verbatim, inserted immediately before the closing scope sentence. The adjacent repetition of "whose ramp attains its endpoint values only in the limit" is flagged for the gatekeeper | payload line 40 |
| r1 findings (15) and SME dispositions (3) | none reopened | Unchanged; the gatekeeper re-verified all 18 at r2 and no r1 file was modified | -- |

**Open at r2: 0/4.** All four major findings are dispositioned; all six minor
findings are dispositioned. No finding is ignored and none is disputed, except
that M-A's numeric factor is reported as *not* reproduced rather than accepted.

---

## Decisions Taken

**D1 (RESEARCHER-DECISION, M-C): option (a), carry the collar-end boundary
term.** Reasons and the rejected alternative (b) are in "Research and reasoning"
1. The deciding considerations are that (a) keeps H2 exactly as stated and so
covers the whole stated class including the near-linear ramps that frontier edge
`A.omega-eps-compact-support-profile-fixed-width` would use, while (b) imposes
an extra hypothesis on `S` that every later profile must re-check; and that the
cost of (a) is a constant against a bound already loose by seven orders of
magnitude. Rejected: (b) in any form; no hypothesis-level control for (b) exists
in the r3 pack, because under (a) no such hypothesis is needed.

**D2: state the H2 gluing, range and monotonicity conditions explicitly.**
They were already used implicitly by the round-2 chain (`||h||_inf <= 1`,
vanishing Abel boundary terms, `TV(chi) <= 1`). Alternatives rejected: leaving
them implicit (the gatekeeper's m-b finding shows the cost), or dropping
monotonicity and writing `||Dh||_1 <= 2 TV(chi)` without evaluating it (weakens
the shipped constant for no gain). All five pack steps satisfy the three added
conditions, asserted numerically in `mc_321r3.py` section (0); the `C^2` clause
is unchanged and four of the five steps satisfy it.

**D3: extend snippet 8 (m-c) with the `p`-diagonal clause.** Alternative
rejected: shipping snippet 8 verbatim, which would leave the sentence naming one
of the two divergent sums while the round-2 defect was citing a convergent sum
from the other diagonal. The extension is one clause and changes no constant.
Decisive evidence found while verifying the snippet against the pack: the
round-2 script's own U-N1 documentation -- `bound_321r2.py` L33-39, in a file
that round 3 leaves byte-identical -- already names the divergent object
correctly:

```
U-N1 (rigorous insufficiency of ONE integration by parts).  ... so phi(q) = C/q.
Then sum_p pi p H_p (C/p)^2 = pi C^2 sum_p H_p/p
DIVERGES (partial sums grow like (log N)^2/2).
```

The round-2 *payload* cited `\sum_p\pi H_p/p^3` instead, i.e. the payload
contradicted its own pack. Naming both diagonals makes the payload agree with
the script that produced it.

**D4: ship snippet 7 (m-e) verbatim despite the adjacent repetition.**
Alternative rejected: trimming the repeated relative clause. A stylistic edit to
a gatekeeper-supplied snippet is the integrator's or gatekeeper's call, not a
silent researcher edit; it is flagged instead.

**D5: narrow the kit's `process-language` word list through the kit's own
`process_words` field rather than reword the mathematics.** Alternatives
rejected: (i) replacing `\operatorname{round}(bn)` with `\lfloor bn+\tfrac12\rfloor`
-- inaccurate, since the pack's `int(round(b*n))` is round-half-to-even and the
two differ at exact ties; (ii) stating the rule abstractly as "a separation
`m = m(n)` with `m/n -> b`" -- true but weaker than the pack's rule and a
deviation from snippet 3; (iii) modifying `scripts/payload_kit.py` -- outside my
write scope. The kit itself was not modified. Nine controls (8 positive, 1
negative) prove the narrowing is exactly the braced form.

**D6: output-file naming.** The r3 captures are named `out-<tag>-r3.txt` to
match the r2 convention (`out-explore-r2.txt`), not `out-<script>-r3.txt`. Two
stray files created under the second convention were removed; no r1/r2 file was
touched.

**D7: the (L6) refinement to `K = 32M_1 + 4M_2` is recorded, not shipped.**
Alternative rejected: shipping it. It replaces a two-line argument with a case
analysis and buys a constant that is not load-bearing.

---

## Supersession record

**Convention.** Every r1 and r2 file is kept byte-identical; they are control
targets and the round-2 controls fire on them. Any script changed for round 3
exists as a new `_r3` file, and **both** hashes are recorded below.

### Round-3 files (new)

| File | Bytes | sha256 |
|---|---|---|
| `payload_src_r3.tex` | 6,850 | `8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22` |
| `make_payload_src_r3.py` | 7,467 | `e2444b00199b8a53b547af18e877cc6e334860178a8cf2da16652d2c7f36efa7` |
| `make_payload_r3.py` | 10,303 | `323483c1c827f2048e7a1ddb8c3a621649be126cb5cd8b354aaaccebe2ca1020` |
| `mc_321r3.py` | 20,333 | `37c37728aa6488e7f662d28fde034a0ca27a49df3ef9d4200c3223b9f270c667` |
| `ma_321r3.py` | 5,312 | `c60ece140144ae002311d48a29af8969f8544f6d8167ffa64af9fb2a78d3a1b2` |
| `bound_321r3.py` | 33,084 | `4da2addd283097fee12137dea04689adc3304f3f8d495ed256f8d413acce95a8` |
| `verify_321r3.py` | 28,186 | `22d42ce8f3efebbb7812abb6cf2ff26e59d74144c59fc85f8ad03d0fddcd2f7f` |
| `appH-spliced-r3.tex` | 1,811,292 | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` |
| `out-mc-r3.txt` | 8,787 | `78a772c34a2f5aec47cfa488d4a8f4692877e102ab03ae1fb98ed8c99f46fecd` |
| `out-ma-r3.txt` | 2,707 | `e955ce01827707e21f329ebb99bd90669b23cc90ad2d2c9f2e01d540cf5ca372` |
| `out-bound-r3.txt` | 26,057 | `7d9a35face3aff002e901bb8b5af2471e7e7d61c61f64841dd9873fd578d1e6d` |
| `out-verify-r3.txt` | 11,039 | `d32bdf7ece73c503a3b54414cdd52cbaf53a728cbd34bfa448a6471aa43f1276` |
| `out-verify-r3-offdefault.txt` | 10,933 | `0dff399e8d3bbdf09c53e1eea7f6df304cf20921d9d3e66bdda8cf67459ace17` |
| `out-explore-r3.txt` | 9,116 | `3922298fdc5b92ec4dd473d3819d1d152157438ae1dd1f05c3e50792c2c9842b` |
| `out-investigate-r3.txt` | 3,896 | `726e4a4bf615588528d8b2b1fdb3c8566f05e626897dc1d34c8bd64cea3433bc` |
| `out-payload-r3.txt` | 3,841 | `3d21aea6bc033d18e9d711e0ef162d949d5c09c21969b1f8eff76a68394812c6` |

### Round-2 files: both hashes (superseded -> live)

| File | r2 recorded | live (re-hashed this round) | Bytes | Status |
|---|---|---|---|---|
| `verify_321r2.py` | `a735f6ade3ae97f416f0c754c7f761c4b99350d963c6c070c45091c7ed696bb3` / 21,950 | `ff7e968f217352687182abb8d6121271e11e4f862f1beaa93cbf8c4aa562556e` | 22,027 | **M-D: the r2 row was stale.** Live re-pinned here. The live file reproduces both r2 captured outputs byte-for-byte (the gatekeeper verified this at r2; `out-explore-r3.txt` and `out-investigate-r3.txt` are byte-identical to the r2 captures again this round) |
| `bound_321r2.py` | `ede6bf3c...` / 29,826 | `ede6bf3c73d4fd41709afe13cffe95752d72fdd75bbbacb697a3a15eca9d1672` | 29,826 | byte-identical; superseded by `bound_321r3.py` (`4da2addd...` / 33,084) for the m-d divisor and the M-C chain |
| `payload_src_r2.tex` | `50604627...` / 6,076 | `50604627cd72211abb0a11a0322c061f4f4b6a5e562b75870c32f4d2927c26a5` | 6,076 | byte-identical; superseded by `payload_src_r3.tex` (`8e71c16d...` / 6,850) |
| `make_payload_r2.py` | `73cc7f33...` / 3,041 | `73cc7f33d09940802cc06afefe35fa3e42af80ef4695e49bc25909338ab1b0b4` | 3,041 | byte-identical; superseded by `make_payload_r3.py` (`323483c1...` / 10,303) |
| `explore_321r2.py` | `3106efc3...` / 14,976 | `3106efc316a20e1d2c10f1c6243bb9f35463d47510c331b5c14f0deaf1e4044c` | 14,976 | byte-identical, **unchanged** (control target; still imported by the r3 scripts) |
| `investigate_321r2.py` | `ff636171...` / 8,940 | `ff636171c9f5a343301d34bbfc5da2d52996996910eef534c5bd418dc6c6bd33` | 8,940 | byte-identical, **unchanged** |
| `appH-spliced-r2.tex` | `c7ccd143...` | `c7ccd143142fb61518a92744aeb4463e247f6a9e0e4fbac182a43673289d3367` | 1,810,518 | byte-identical; superseded by `appH-spliced-r3.tex` (`21f9e956...` / 1,811,292) |
| `proposal-r2.md` | `091de3e9...` | `091de3e9535128a7db28c2a6eb045cd8...` | 59,293 | byte-identical, never overwritten (round discipline) |

### Round-2 output captures: byte-identical, untouched

`out-bound-r2.txt` `822d3f66bbd6586e2cca9a0845bc91e9...` / 23,380 B;
`out-verify-r2.txt` `4f526274e224af7695ca95a5dcec581e...` / 9,225 B;
`out-verify-r2-offdefault.txt` `2e20df1d442ab4c1935a47116156e879...` / 9,117 B;
`out-explore-r2.txt` `3922298fdc5b92ec4d...` / 9,116 B;
`out-investigate-r2.txt` `726e4a4bf615588528d8b2b1fdb3c8...` / 3,896 B.
The last two are byte-identical to the round-3 re-runs
(`out-explore-r3.txt`, `out-investigate-r3.txt`), a determinism check on the two
unchanged r2 scripts.

### Round-1 files: byte-identical, untouched

`proposal-r1.md` `e2efcd53...` / 31,061; `review-r1.md` `94f3de3b...` / 36,100;
`review-r1-provisional.md` `a734b206...` / 30,464; `sme-consult-r1.md`
`ccdc19bf...` / 26,728; `review-r2.md` `944821cd3e6aebdc2fd2492696552509...` /
39,152; `explore_321.py` `cca2f1c0...` / 7,190; `investigate_321.py`
`592f4acd...` / 5,617; `verify_321.py` `52dc0d98...` / 12,050 (CRLF 273).

All hashes are sha256 of the live bytes, computed this round.

---

## Milestone assessment

**MILESTONE: none. Routine revision round.** No `MILESTONE.md` trigger fires:
no status, priority or completion classification changes; no definition,
assumption or scope statement in the manuscript changes; nothing is derived
toward `ass:dictionary`; the package remains a conditional bound on one
constructed family. The gatekeeper assessed MILESTONE none at r2 and round 3
adds no new mathematics beyond repairing an inequality inside an existing chain.

**Recorded observation for the orchestrator and pathfinder -- no action taken by
me.** The frontier edge `A.omega-eps-compact-support-profile-fixed-width`
(`reports/graph/frontier.yaml` L5550-5575) lists two `requires_symbols` clauses:
(1) a compactly supported profile at fixed physical width with `Xi = [T, chi]`
real antisymmetric, and (2) "a bound, or a sub-polynomial growth, of the
corresponding `C_2` under refinement -- the undischarged second clause of the
parent edge, and its stated success criterion". Its `post330_note` still records
`state: untried` and "success criterion NOT met".

If this package is integrated, the payload supplies a **conditional,
hypothesis-bounded candidate discharge of both clauses for the stated
subfamily**: the profile is constructed (clause 1) and `C_2(n) <= A^2 Psi`
uniformly in `n` for `n >= 3` (clause 2). I make **no** state change, propose
**no** label change, and attach three scope conditions that any such update must
carry:

- the bound is conditional on H1-H3 as stated, in particular the `C^2`
  monotone step with `S(0)=0, S(1)=1, 0<=S<=1` and the strictly interior collar;
  it is not a bound for an arbitrary compactly supported profile;
- it is loose by seven orders of magnitude (`C_2/bound` ~ `1e-8 ... 1e-9`), so
  it settles boundedness and says nothing about the growth rate; the measured
  compact-support exponents (C8: `alpha(16..1024)` = `+0.108`, `+0.056`,
  `+0.036` at `b = 0.05, 0.10, 0.20`) are consistent with it but are not
  derived from it;
- it does not touch Problem A's target, and the edge's `closure_relevance: gate`
  is about the parent edge's growth clause, not about `ass:dictionary`.

Whether that discharges the edge is the planner's and the author's call, not
mine, and the edge is currently ranked 2 behind a source-named object
("a bound on `C_2` from the spectral form") that this package does not address.

---

## Status-label recommendation

**Affected labels: none.** No status, priority or completion classification is
proposed or changed anywhere, in the manuscript or in the frontier record.

- Problem A: `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
  label. Completion: PROGRAMME CONDITIONAL.` -- unchanged, and unchanged by this
  package.
- The critical-path list re-derived from the current manuscript is in "Target
  and status": A, B, C, D, E, F, G, N are OPEN/CRITICAL PATH; H, I, J are
  OPEN/OPTIONAL within their stated scopes. The naming discrepancy between the
  ledger appendix (single D and G sections) and `CLAUDE.md` rule 1 / Chapter 17
  (D1, G-derived) is flagged there and left for the author.
- The payload's own closing status line is `PROGRAMME CONDITIONAL.`, occurring
  exactly once (kit guard `closer-count`, positive control fired).

---

## Author decision needed

**None.** The M-C repair was a `RESEARCHER-DECISION` and is resolved in "Decisions
Taken" D1 in favour of the infrared derivation. The H2 clarification (D2), the
m-c extension (D3), the m-e verbatim choice (D4) and the guard narrowing (D5)
are routine choices that change no status, priority, completion label, Chapter 17
scope, critical-path set or core assumption. Nothing in this package touches the
NAMCG core, and spacetime and the metric remain emergent.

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
3. **Within this package, if it is to be integrated:** the only open item is the
   gatekeeper's ruling on D3, D4 and D5 and on the H2 clarification (D2). No
   further computation is required from me for the payload as it stands.
4. **Not open, but recorded so it is not lost:** the (L6) refinement
   `K = 32M_1 + 4M_2`; the 400-point table step is `C^2` only up to the table
   (`m10`) and (L2) is not asserted for it; the mechanism behind the measured
   compact-support exponents remains unresolved (r1 finding M2, recomputed at
   r2, mechanism explicitly not explained).

---

## Special instructions for the gatekeeper

**Scope limits -- what must not be asserted.**

- The payload establishes a **uniform bound** on `C_2` for the compact-support
  family. It is **not** a convergence proof, does **not** identify the limit,
  and **closes nothing in Problem A**. The payload says so itself in its closing
  sentences; do not let an integration drop them.
- The bound is conditional on H1-H3. Do not state it for arbitrary compactly
  supported profiles, and do not state it for the `tanh` profile of `appH`
  L3147-3165 -- the m-e clause exists precisely to keep those apart.
- `K = 40M_1 + 4M_2` is the shipped constant. `K = 32M_1 + 4M_2` (L6) is
  recorded and **not** asserted anywhere in the payload.
- The m-c sentence is a statement that the *constant produced by the
  one-difference envelope method* is infinite. It is **not** a statement that
  `C_2` is unbounded, and the `tanh` `C_2` is empirically bounded (~`1e-4`).
- No status, priority, completion classification or frontier state is changed.

**What to re-check.**

1. **(L1)-(L5), independently.** The repair is the only new mathematics. In
   particular: the bulk count `delta_s - 1` (not `delta_s - 2` integers); the
   end count `|E| <= 4` and its tightness; the factor 2 in
   `2(M_2+8M_1)/delta_s` coming from `h = chi - chi[.+m]`; and the arithmetic
   `2(2M_1/ds)(2) + 2(1)(2(M_2+8M_1)/ds) = (40M_1+4M_2)/ds`.
2. **The M-C counterexample at off-default settings.** PC-7a is asserted at
   `n = 32, 64, 128, 256` times `c = 0.25, 0.50` in `mc_321r3.py` and at three
   further settings in `verify_321r3.py` C9 (off-default `n = 37, 43, 61`). The
   measured `||D^2h||_1 delta_s = 4` and `||D^2chi||_1 delta_s = 2` are exact,
   not approximate; the symmetric second difference of `S(t)=t` measures
   `5.6e-11` where exact arithmetic gives `0`, which is finite-difference
   cancellation roundoff, and `mc_321r3.py` asserts `< 1e-9` with a comment
   saying so.
3. **The D5 guard narrowing.** Confirm that `(?<!\{)round` cannot be used to
   smuggle prose past the guard in any realistic LaTeX text, and that the kit
   file is unmodified (`git diff --stat scripts/payload_kit.py` should be empty;
   I did not write to it).
4. **The D3 extension of snippet 8.** Confirm that naming both divergent sums is
   accurate and that "the constant the resulting envelope produces is infinite"
   is not an overstatement -- the sums are upper bounds on the method's constant,
   and their divergence makes the method's constant infinite.
5. **The D2 H2 clarification.** Confirm that `||h||_inf <= 1`, the vanishing of
   the Abel boundary terms and `TV(chi) <= 1` really did require `0 <= S <= 1`,
   `S(0)=0, S(1)=1` and monotonicity in the round-2 chain, so that stating them
   is a clarification and not a narrowing. The numeric side is asserted for all
   five pack steps in `mc_321r3.py` section (0); note that only four of the five
   are genuinely `C^2`, and the payload's H2 still requires `C^2`, so the table
   step remains outside the theorem exactly as it was at round 2.
6. **The M-A factor.** I report `108.5` at `n = 64, c = 0.25` (linear, round-3
   constant) against the review's `184.9`. If you want the review's exact
   number reproduced, your construction and constant are needed; I have not
   guessed at them and do not claim to have matched them.
7. **The m-e repetition** (D4) and whether the integrator should trim it.

**Reproduction.** Everything in "Reproduction pack" above is re-runnable from a
clean checkout of the proposal folder; the certificate builds in a throwaway
directory outside the repository and removes it (`scratch trees removed: True`).
No script in this package writes outside `proposals/321-a-c2-spectral-bound/`.