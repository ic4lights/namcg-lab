# JOURNAL - item 227 (B.nonblock-h2-induced-action-wald-side), round 1

## M0 - pins (verified live this task)

| file | sha1 | bytes | status |
|---|---|---|---|
| reports/graph/frontier.yaml | 7a0b76d594152d4554b1cc9dfc6628405003ab6d | 2,953,244 | MATCH dispatch |
| chapters/appH-microscopic-proofs.tex | 969868f3808857c3351b1ffa0e6d761311bc0b44 | 1,353,883 | MATCH dispatch (6,778 lines) |
| chapters/ch17-agenda.tex | 76e2d8bfbb938631eae3295fa3caef30097e6e34 | - | MATCH dispatch prefix |
| reports/ledger.md | 0a1bf3c8af654ed0897f370840cfeb59a47a1d58 | 1,095,890 | MATCH dispatch |

`make_digest --check` -> `DIGEST CURRENT`. NOTE (memory: make-digest-check-vacuous):
the tree is permanently dirty (`dirty-chapters: yes` in the digest header), so
DIGEST CURRENT is NOT evidence of freshness; every anchor-critical line number was
re-read against live bytes instead.

## M1 - source reading (what was read, and what it says)

Read in full:
- frontier edge record `B.nonblock-h2-induced-action-wald-side` (frontier.yaml L3984-4004
  plus post140/post143/post225/post226 notes). `state: untried`, `rank: 8`,
  `closable_now: conditional - a scoped package only if the originator states the
  induced-action functional with its src; otherwise an honest bounded or no-input outcome`.
  Recorded `missing_inputs` (2): (i) no source records the induced-action coefficients or a
  Wald-type functional for the emergent metric at the rank-4 background - the induced-EH
  coefficient is a Problem F output (F.coeff, F.eh-locked-tensor); (ii) the relation of the
  area contribution to the EMERGENT metric is part of the B Missing step (appH L2225) and
  needs `ass:emergent-op`.
- appH L2199-2234 (Problem B section head, ledger label, Missing step).
- ch17 L121-137 (Problem B criterion), L660-686 (ordering + alternate scope +
  the ass:dictionary gating at L671-676).
- appH L4552-4573 (Problem F section head, ledger label, Missing step).
- frontier F.coeff (state `closed-by-123-integrated`) and F.eh-locked-tensor
  (state `blocked-by:author-direction`, rank 30, item-128 PAUSED by author 2026-11-25/26).

Branch determination: the dispatch's Branch B expectation is CONFIRMED by the sources.
See M2 for the survey that decides it.

## M2 - the survey (induced-action / EH-coefficient mentions)

Grep over all `chapters/*.tex` for "induced action|Wald|Gibbons-Hawking":
only two files hit - appH (29 hits) and ch10 (1 hit). No chapter states an
induced-action functional.

The load-bearing passages found, and what each establishes / withholds:

1. **appH L2584-2592** (fibre-linear measure factors, Poisson limit). States a
   *substitution rule* `\Lambda^2_{UV,s} -> (1+2 sigma_s) Lambda^2_{UV,s}` and the
   resulting `1/G_A - 1/G_T = (1+2 sigma_v) 2 Lambda^2_{UV,v}/pi`, "which vanishes only
   for sigma_v = -1/2, where the LUV^2 contributions of the connection sector to the
   induced action and to the area term both vanish."
   WITHHOLDS (verbatim, same paragraph closer): "They do not establish fixed-volume
   stationarity of the tensor block, derive Assumption~\ref{ass:emergent-op}, or identify
   G with the emergent metric (Assumption~\ref{ass:emergent-op})."
   -> this is the passage that names the assumption the B Missing step needs, and it
   records that it is NOT derived.

2. **appH L2536-2545** (Moser/covariant variables; "Consequence"). The Iyer-Wald
   identity IS used for an induced density `L_r`, but the paragraph records that it
   "does not select r; the response T_eta to gamma is not identified here with
   T^op_{mu nu} of Equation~\eqref{eq:first-law}", and the closer: "use no metric other
   than the pull-back of the matrix contraction eta, and give no value or sign of
   G_eff." -> establishes that the Wald machinery is present as *comparison* only, and
   explicitly refuses the identification that the B Missing step would need.

3. **appH L5077-5090** ("What the two preceding results imply for Problem F").
   VERBATIM: "neither the displayed action nor its quantum corrections give the
   composite-metric fluctuation a linearized diffeomorphism invariance, an induced
   Einstein--Hilbert term, or the Fierz--Pauli block of hypothesis 5 of
   Theorem~\ref{thm:mT}; ... These structures need an ingredient that ties derivative
   indices to tangent indices. The operator~\eqref{eq:O-eta} on the emergent background,
   used in Theorem~\ref{thm:Geff}, is such an ingredient; it enters as
   Assumption~\ref{ass:emergent-op}, which is assumed, not derived."
   -> STRONGER than the frontier record states: the induced EH term is not merely a
   blocked F *output*; the manuscript records it as an ASSUMPTION (ass:emergent-op),
   and records a positive obstruction to generating it from the displayed action.

4. **appH L5205-5216** (LUV^2 quadratic form / induced EH sign). Gives the mode
   coefficients and the sign condition `N_tot > 24` for a positive induced EH term on
   the two transverse-traceless-type modes. This is a *sign/condition* statement on a
   Maxwell-kernel coefficient, not a functional.

5. **appH L3105-3112** (Problem C). "the induced Einstein--Hilbert term adds to the
   kinetic coefficient of sigma, so it does not fix a physical pole mass, mixing or
   Cassini coupling." + `Z = 2N - 3/(4 pi G_eff v^2)`, "conditional on the sign of
   (eq:Smicro) ... and on the declared curvature convention." -> conditional use, no
   functional.

6. **appH L3686-3690** (boost-invariant completed action). "Whether higher-order terms,
   a kinetic term for omega_mu, or an induced action change this is not examined." ->
   explicit non-treatment.

7. **ch17 L146 / L228**, **ch16 L178**: the induced EH contribution named as a
   *required* ingredient (Problem C target) and as a falsifier ("An induced
   Einstein--Hilbert term of the wrong sign"), never computed.

8. **ass:emergent-op** is DEFINED at `chapters/ch08-heat-kernel.tex:288`
   ("Fluctuation operator on the emergent background"), and is cited 20 times in appH.
   Read: it is an ASSUMPTION, not a theorem.
### The two decisive src passages (read verbatim)

**A. appH L5090-5097** ("What the two preceding results imply for Problem F"):
"...the scaffold contributes to the \LUV^2 and \ln\LUV coefficients \(A\) and \(B\) of
(eq:Geff-structure) only through the curvature of \(g^{(0)}\), not through that of the
composite metric; the missing step of Problem~F includes discharging
Assumption~\ref{ass:emergent-op}, or replacing it by another derived ingredient. ...
No value or sign of \(G_{\mathrm{eff}}\) follows. Problems~B, C, D and~F remain open."
-> THE GATING RELATION IS STATED IN THE MANUSCRIPT ITSELF.

**B. appH L2961-2962** (item-215 paragraph closer):
"They do not treat the induced-action side of these data, second order in \(t\),
non-radial backgrounds, Moyal corrections, the Lorentzian section or the emergent
metric. The wedge is a region of the chart of the Poisson limit, which uses
Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent
spacetime uses Assumption~\ref{ass:emergent-op}."
-> the comparison object's OWN source records both gaps.

**C. ch08 rem:ch8-scaffold-vs-emergent** (L296-317) - the mechanism:
"The displayed action~\eqref{eq:Smicro} does not supply the operator of
Assumption~\ref{ass:emergent-op}. With the operator built from \(g^{(0)}\) and the
internal connection held at a background value, no term of the one-loop action that
grows with \(\LUV\) ... contains a derivative of the condensate, so the \(\LUV^2\)
curvature term of~\eqref{eq:W-expand} multiplies the curvature of \(g^{(0)}\). ...
Discharging Assumption~\ref{ass:emergent-op} is part of Problem~F."

**D. ch06 L229-232**: "The area variation \(\delta A\) is computed from the emergent
metric. The identification of its prefactor with \(1/(4\Geff)\) is not justified in
this chapter; ... Until then, \(1/(4\Geff)\) is a name for the coefficient of
\(\delta A\)." -> the coefficient the wald-side edge needs is a NAME, not a derived
quantity.

**E. ch17 L226-235**: the induced EH density IS computed exactly for the Repair-II
trace class (\(\sqrt{-g}R=-6\Omega\Box\Omega=6(\partial\Omega)^2\) up to a total
derivative) BUT "that sign of \(G_{\mathrm{eff}}\) is a declared condition
(Chapter~8, Problem~F), not a derived result."

**F. ch04 L29-32**: "This chapter turns that vacuum into geometry conditionally: it
POSITS the Repair~II spacetime-dependent condensate as the frame ... No Einstein
equation is derived here." -> the index-tying ingredient routes through a POSITED
frame + ass:dictionary (Problem A, chain 4 PARKED).

## M3 - verification

`verify227_r1.py` (sha1 aa2315096d2b76e56eb549c17388509e3e92e9b6), output
`verify227_r1_output.txt` (sha1 57933d1006a1114e5cacb4815465aa3b387e8ede),
`python -I verify227_r1.py` -> **72 pass, 0 fail, VERIFY227R1 PASS**, exit 0.

Groups and their positive controls (all FIRE):
- P  pins (7) + P-CTRL wrong-sha control
- A  anchors, whitespace-normalised, each with a DECLARED expected count (28)
     + A-CTRL1 absent-string, A-CTRL2 multi-occurrence (status sentence x22)
- L  13 labels each defined exactly once (14) + L-CTRL fabricated label
- C1 A = -(1/8) int R_ijij da  (+ C1-CTRL wrong prefactor -1/4)
- C2 N_tot = N_s+2-4n_D = 0 at (6,2)  (+ C2-CTRL N_tot(6,1)=4 != 0)
- C3 fixed-state datum -4Y  (+ C3-CTRL1 periodic vanishes, C3-CTRL2 wrong content)
- C4a-d replica difference: tau (16A+2Y) + (-(3/2)a1bar) (-16A+2Y) = 4Y,
     area parts cancel, agrees with the replica difference at (6,2)
     (+ C4-CTRL1 identical contributions leave a nonzero A-coefficient)
- S  the branch-deciding search (6) + S-CTRL

Two failures found and FIXED during the run (recorded, not hidden):
1. five anchors failed because TeX wraps lines mid-quote -> switched to
   whitespace-normalised matching with declared expected counts;
2. five anchors failed on a halved backslash escape introduced by the patch
   heredoc -> re-extracted the exact bytes from the source and re-patched.
C4 initially failed on MY OWN arithmetic (I wrote the second contribution twice
with a spurious -3/2 factor); the record's two contributions are (16A+2Y) and
(-16A+2Y), summing to 4Y. Fixed and re-verified against the replica difference.

## M4 - branch determination

**BRANCH B.** The induced-action functional is NOT stated in any source. Confirmed
by a declared search protocol (group S) run over every `chapters/*.tex`:
- 42 mention sites of "induced action / Wald / Gibbons-Hawking" across 4 files;
  none states a functional of the emergent metric with a derived coefficient;
- the coefficient is recorded as a NAME (ch06) or a DECLARED CONDITION (ch17);
- the comparison object's own paragraph records that it does not treat the
  induced-action side and that the emergent identification uses ass:emergent-op;
- the manuscript states that discharging ass:emergent-op "is part of Problem F".

No manuscript payload is earned (item-225 precedent: a bounded/dependency result
may legitimately ship no text). See proposal-r1.md.

## M5 - proposal written and line references verified

`proposal-r1.md` sha1 714460c1c6280ea6f79705801c60e8297cff9cd8, 34,012 B.

Every cited line number was re-read against live bytes and corrected where the first
draft was off. Final corrected references:

| claim | src | line |
|---|---|---|
| B Missing step | appH | L2225-2234 (area clause L2228-2230; specified map L2233) |
| B ledger label | appH | L2202-2205 |
| F Missing step | appH | L4565-4572 |
| F "no induced EH ... assumed, not derived" | appH | L5078-5088 |
| F "missing step ... includes discharging ass:emergent-op" | appH | L5092-5095 |
| F "No value or sign of Geff follows" | appH | L5097-5098 |
| item-215 data A, Y, Z | appH | L2916-2919 |
| item-215 A = -1/8 int R_ijij da ; Y non-area part | appH | L2935 |
| item-215 closer (no induced-action side; emergent-op gate) | appH | L2961 |
| Iyer-Wald "does not select r" | appH | L2541 |
| measure-factor closer | appH | L2590-2592 |
| N_tot = N_s+2-4n_D | appH | L2358 |
| D "induced action ... not examined" | appH | L3686-3688 |
| B closure criterion | ch17 | L134-137 |
| induced EH density; declared condition | ch17 | L226-236 (density L228-230; declared L235-236) |
| ass:dictionary gating | ch17 | L671-676 |
| ass:emergent-op | ch08 | L287-294 |
| rem:ch8-scaffold-vs-emergent | ch08 | L296-315 (mechanism L298-303; discharge L313-314) |
| eq:W-expand | ch08 | L131-145 |
| "Scaffold error" exercise | ch08 | L381-385 |
| eq:first-law | ch06 | L218-224 |
| "1/(4Geff) is a name" | ch06 | L230-234 (name at L234) |
| frame POSITED | ch04 | L29-32 |

**Corrections made during the run** (recorded, not hidden): the first draft cited
ch08 L286-293 / L315-316, ch06 L227-232, appH L2934-2936 / L2960-2962 and ch17
L135-136; all were off by one to three lines and were replaced with the values above
after reading the live bytes. A second pass caught three stragglers the bulk replace
missed (L35, L186, L302 of the draft).

**Write scope:** only `proposals/227-b-pstar-induced-action-wald-side/` was written.
`git status --porcelain` after the run shows the same three pre-existing `M` entries
that were present at session start (appH, frontier.yaml, ledger.md) plus my new
untracked proposal folder; the appH pin re-verified in group P of the final run still
matches `969868f3...`, so the manuscript was not touched. No git write command run.

**Final state:** `python -I verify227_r1.py` -> 72 pass, 0 fail, `VERIFY227R1 PASS`,
exit 0. No manuscript payload; no label touched; Problem B stays
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

# ROUND 2 (gatekeeper review-r1: ACCEPT WITH REQUIRED REVISIONS, 0/2)

## R2-M1 - pins and review read

review-r1.md sha1 7ddc95030fa902b923e30d563f9ddf7e78bb0f4a, 15,484 B - MATCH dispatch.
Verdict: ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | FLAGS none | PROGRESS first |
OPEN 0/2. Read IN FULL (all 52 lines).

r1 artifacts stay byte-identical (frozen): proposal-r1.md 714460c1...,
verify227_r1.py aa231509..., verify227_r1_output.txt 57933d10....

## R2-M2 - reading the passages F1/F2 name (the r1 gap)

The r1 residual-risk note anticipated exactly this: the ch08 mechanism claim rested on
a full-chapter grep of ch04/ch08, and appH was read from L5014, not L4922. Reading the
named appH ranges now.

### R2-M3 - the F1 passage read in full (appH L4922-4979), and F1 CONFIRMED

The gatekeeper is right and my r1 claim is false as stated. appH L4922-4979
("Which metric the scaffold one-loop action induces (conditional; not closure)")
**derives** the mechanism:

- setting: the displayed action with potential (eq:V) on the **square locked
  block**, on the scaffold g^(0) of `ass:aux-metric`, after Wick rotation, with
  the **internal connection held at a background value Abar_mu and not integrated**;
- the fluctuation operator is `O_Phibar = -g^(0)mu nu Dbar_mu Dbar_nu + E(Phibar)`,
  E = half the Hessian of V, and **"E contains no derivative of Phibar"**;
- L4957-4959 (verbatim): "No LUV^4, LUV^2 or lnLUV term contains a derivative of
  Phibar outside a total derivative; terms with derivatives of Phibar have
  coefficients that are independent of LUV or vanish as LUV -> infinity.";
- the LUV^2 curvature term is the universal term with **N_0 = 32** for the scaffold
  metric, which `ass:aux-metric` holds fixed;
- L4965-4979 performs **the very comparison ch08 L381-385 poses as an exercise**:
  scaffold operator -> tr E(sigma) = 16 lambda (v^2 + 4 v sigma + 2 sigma^2),
  "contains no (partial sigma)^2"; operator built on g "instead, as in
  Assumption ass:emergent-op" -> `-N_0 LUV^2 (partial sigma)^2/(32 pi^2 v^2)`,
  "which is the induced term of eq:Z-sigma with
  1/(16 pi G_eff) = N_0 LUV^2/(192 pi^2)";
- closer: "The replacement supplies the whole LUV^2 coefficient for the composite
  metric; it does not correct a scaffold value."

So the mechanism IS derived, for a stated class (square locked block, connection
held and not integrated, one loop, the stated proper-time limits), and the
composite-metric coefficient is **conditional on `ass:emergent-op`** and on the
Repair-II trace class.

**NEW CROSS-CHECK I ran (becomes group C5 of verify227_r2.py).** The appH
L4976-4977 coefficient and the ch17 L232-233 induced Lagrangian term are
mutually consistent. appH gives the operator-on-g coefficient
`N_0 LUV^2/(32 pi^2 v^2)`; ch17 gives `+3 (partial sigma)^2/(8 pi G_eff v^2)`.
Since `3/(8 pi G_eff) / [1/(16 pi G_eff)] = 6` exactly (no pi factor), and
appH records `1/(16 pi G_eff) = N_0 LUV^2/(192 pi^2)`, the two coefficients are
equal iff `N_0 LUV^2/(32 pi^2) = 6 N_0 LUV^2/(192 pi^2)` - TRUE, both reduce to
`LUV^2/pi^2` at N_0 = 32. Verified symbolically (C5a-C5c) with two positive
controls (C5-CTRL1 wrong N_0 = 16; C5-CTRL2 wrong multiplier 3 instead of 6).
The SIGN is not checkable and is not asserted (ch17 L235-236: the sign of G_eff
is "a declared condition ... not a derived result").

Note on my own error: my first C5 draft reported a "factor 2 discrepancy". That
was an algebra slip in the exploratory code (an extra 1/pi and a doubled
multiplier), not a property of the manuscript. Caught by re-deriving before
writing; the clean check gives ratio exactly 1.

### R2-M4 - the F2 passages read

- **appH L5583-5604** (product backgrounds M x K): the two-derivative part of the
  induced action has **DERIVED** coefficients
  `W_R = int_0^inf ds/s^2 (v^K - tau^K)(s)` and `W_X = -(1/8) int ds/s^2 tau^K(s)`,
  both finite without a cutoff; `W_X < 0` for nonzero flux of K, `W_R` has no
  fixed sign. Closer (L5604, verbatim): "They do not construct K or fix the sign
  of W_R, so no value or sign of G_eff follows; they do not derive the replica
  selected by the matrix state, **identify G or ghat with the emergent metric of
  Chapter 4**, or treat Moyal corrections, non-product backgrounds or a finite
  fibre. Problems B and F remain open and PROGRAMME CONDITIONAL." -> strongest
  positive-looking record; does NOT violate Branch B because the emergent-metric
  identification is explicitly withheld and it is a different class (Poisson limit,
  product backgrounds, fuzzy K).
- **ch02 L162-164**: the GHY boundary term `eq:GHY`, added so the
  covariant-derivative boundary integral vanishes. A boundary-term construction.
- **ch10 L328**: "The induced action on g_mu nu is the Lie derivative
  (eq:lie-g)." -> a **transformation law**, not an effective-action functional.
- **ch12 L11, L87**: the GHY term for the HBEV boundary action (Problem G).

### R2-M5 - F3 and F4 verified independently

F3: I re-ran the scan. **42 total, 16 "Wald" inside "Osterwalder", 26 semantic.**
Per file: appH 38 (16 FP), ch02 1, ch10 1, ch12 2. MATCHES the review exactly.
The negative is a superset result, so it is unaffected.

F4: corrected offsets, read against live bytes.
- "ties derivative indices to tangent indices": appH **L5084-5085** (the review
  said L5083-5084; L5083 is the preceding line). The follow-up "such an
  ingredient ... assumed, not derived" is L5086-5088 - MATCHES the review.
- ch04 frame-positing: **L25-28** ("No Einstein equation is derived here" ends
  L28); the review said L25-27.
- rho^2 X sign: appH **L5213-5214** - MATCHES the review.
- row 7 exact text, appH **L2590** (single line, 1009 chars), verbatim:
  "they do not establish fixed-volume stationarity of the tensor block, derive
  Assumption~\ref{ass:EE}, or identify \(G\) with the emergent metric
  (Assumption~\ref{ass:emergent-op})."

### R2-M6 - verify227_r2.py built

Derived from the frozen r1 script (r1 artifacts untouched: proposal-r1.md
714460c1..., verify227_r1.py aa231509..., output 57933d10...). Eight r1 groups
kept with all positive controls; P extended with the four r1/review pins; A
extended with 22 new anchors for the F1/F2/F4 passages; new group **C5** (the
appH/ch17 coefficient identity, 3 checks + 2 controls); new group **F** (16
round-2 teeth for F1-F5 + 1 control). Source-side result before the proposal
existed: **110 pass, 14 fail**, all 14 failures being F-group probes on the
not-yet-written proposal-r2.md.

### R2-M7 - proposal-r2.md written; all five findings addressed

proposal-r2.md is a NEW FILE (r1 artifacts untouched, verified by group P).
It is the complete self-contained revised package plus a "Round-1 to round-2
change list" mapping F1-F5 to correction and location.

Findings disposition:
- **F1 (major)** ADDRESSED. Result 2 rewritten with the review's Corrected-snippet
  wording; survey row 3 expanded with the appH L4922-4979 derivation and its class
  scope; two new classification rows; AV-2's "mechanism undrived" justification
  DROPPED; AV-1's ranking KEPT on its stated success criterion and sharpened (the
  appH paragraph is the H2-fixed baseline). NEW group C5 cross-checks the appH
  L4976-4977 coefficient against ch17 L232-233: ratio exactly 1, both reduce to
  LUV^2/pi^2 at N_0=32.
- **F2 (major)** ADDRESSED. Survey table completed AND scoped: 17 rows, adding
  row 14 (appH L5583-5604, derived W_R/W_X with the emergent identification
  withheld at L5604), rows 15-17 (ch02 eq:GHY, ch10 L328 Lie derivative = a
  transformation law, ch12 eq:GHY-again). Heading scoped to "the mentions relevant
  to the edge's functional criterion".
- **F3 (minor)** ADDRESSED. Result 1 states 42 total / 16 Osterwalder-Schrader
  false positives / 26 semantic, lists the appH lines, notes ch10 L328, and records
  that the scan is a SUPERSET so the negative is unaffected. Reproduced live by me
  independently before writing (MATCHES the review). Probe F3b re-checks it.
- **F4 (minor)** ADDRESSED, with ONE reported deviation: the "ties derivative
  indices" phrase spans appH **L5084-5085**, not the review's L5083-5084 (L5083 is
  the preceding line). I cite the live value; F4a accepts either. ch04 cited as
  L25-28 (so "No Einstein equation is derived here", ending L28, is in range)
  rather than L25-27. rho^2 X at L5213-5214 MATCHES. Row 7 now carries the exact
  appH L2590 text.
- **F5 (minor)** ADDRESSED. Softened to "the same emergent-metric specification gap
  (two sides of one missing ingredient)" with the operator-vs-metric-map
  qualification inline; the dependency chain's "==" carries an explicit interpretive
  note; classification KEPT at documentary consistency, not upgraded.

### R2-M8 - defects found and fixed this round (recorded, not hidden)

1. **My own algebra slip in the first C5 draft**: reported a "factor 2
   discrepancy" between the appH and ch17 coefficients. Wrong - an extra 1/pi and a
   doubled multiplier in the exploratory code. Clean re-derivation: the ratio
   3/(8 pi G_eff) / [1/(16 pi G_eff)] is exactly 6, and the two records agree with
   ratio exactly 1. The clean check ships; C5-CTRL1/2 give it teeth.
2. **Four r2 anchors failed on first run**: wrong expected counts and two
   mismatches ("have coefficients..." not "has..."; \((\partial\sigma)^2\) with the
   parens inside the math; two sites for the W_R closer). Fixed against live bytes.
3. **My own F1b probe false-positived**: it tested literal absence of the retracted
   string, but the proposal legitimately QUOTES that string when describing the
   retraction. Fixed two ways - the proposal was reworded so the literal does not
   recur, and the probe was strengthened to require BOTH the absence of the literal
   AND the presence of a retraction AND the absence of "is asserted, not derived".
   Added F1b-CTRL, which appends an ASSERTING document and proves the test fires.

### R2-M9 - final state

`python -I verify227_r2.py` -> **125 pass, 0 fail, VERIFY227R2 PASS**, exit 0,
174 lines. Saved to verify227_r2_output.txt
(sha1 e4efb6acd378dd8f720022e4a7ad392dbd3092a3).

Frozen r1 artifacts re-hashed by group P and confirmed byte-identical:
proposal-r1.md 714460c1c6280ea6f79705801c60e8297cff9cd8,
verify227_r1.py aa2315096d2b76e56eb549c17388509e3e92e9b6,
verify227_r1_output.txt 57933d1006a1114e5cacb4815465aa3b387e8ede.
review-r1.md 7ddc95030fa902b923e30d563f9ddf7e78bb0f4a.

Final pins: proposal-r2.md 6619d589850417ef3a05fd071373903fec280197, 43,424 B;
verify227_r2.py 3a18ca6141a0927004ed92ee6ffdb3136294a473.
(The pin table inside proposal-r2.md carries the pre-final-edit sha1 of that file,
since editing the table changes the file; this entry is the authoritative final
pin.)

Manuscript pins worked against (unchanged since r1, re-verified by group P):
appH 969868f3808857c3351b1ffa0e6d761311bc0b44 (1,353,883 B);
ch17 76e2d8bfbb938631eae3295fa3caef30097e6e34;
ledger 0a1bf3c8af654ed0897f370840cfeb59a47a1d58;
frontier 7a0b76d594152d4554b1cc9dfc6628405003ab6d.

No manuscript payload; no integration ordinal consumed; accepted counter stays 7;
next integrated item remains ordinal 150; periodic 3(a) scan stays due at
ordinal 153. No label touched. Problem B remains OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL. Write scope: only this proposal folder.
