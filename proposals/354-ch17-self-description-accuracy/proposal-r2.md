# Proposal 354-ch17-self-description-accuracy, round 2

Round 2 applies the single required revision from `review-r1.md` (**MAJOR-1**), the two
optional record corrections (**MINOR-1**, **MINOR-2**), and restates the **F-13
severity**. **It changes no manuscript text.** The payload is byte-identical to
round 1; that is measured, not asserted, and the method and offsets are given under
"Payload identity" below.

`proposal-r1.md` is untouched and survives byte-identical: re-measured on this task at
**48384 B, sha1 `0582f4e04b0c95ed4a384b667791b3b9a3476139`**, LF only (0 CRLF).
`review-r1.md` is untouched: re-measured at **32222 B, sha1
`6d9c3cc97f50955ad833a3635e9452008c01c2aa`**. Both pins were verified before I began
and neither file was written to.

## Result

Two confirmed accuracy defects in `chapters/ch17-agenda.tex` are corrected by two
in-line replacements totalling **+107 bytes and +1 source line**. The correction is
unchanged from round 1 and is accepted; round 2 corrects the *proposal record* around
it.

1. **F-24 (verify-pass5 claim F), CONFIRMED on the merits, MAJOR.**
   `chapters/ch17-agenda.tex` L580-L581 asserts that the values `c_\star=1` and
   `c_\star=1/(2\pi)` "both appear in this manuscript". An exhaustive scan of the 35
   manuscript `.tex` files finds **no occurrence of `c_\star=1` anywhere except the
   claim itself**: the numeric-assignment scan returns exactly 2 hits book-wide,
   `chapters/ch17-agenda.tex` L580 and L581, both the claim. **F-24 is unaffected by
   MAJOR-1 and the edit stands.**

   **The narrowed claim (r2; replaces the false one).** *The only relation in the
   manuscript that purports to fix the order-one factor of `g_s` against
   `\kappa_{\mathrm{IR}}` is the proportionality `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`,
   stated as a working convention that appE explicitly does not fix (appE L179-L180).
   Elsewhere the manuscript fixes `g_s` to the empirical acceleration `g_\dagger` for
   comparison purposes only (appD L20, L42, L55, L65, L94; appE L184; ch13 L281;
   appH L11259-L11260), and appE L185-L186 states that this identification "is
   phenomenological and does not determine `g_s/\kappa_{\mathrm{IR}}`". None of these
   fixes a value of `c_\star`, and `\kappa_{\mathrm{IR}}` itself is unfixed
   (appE L176-L179, L241-L244).*

   This is the gatekeeper's corrected wording, with one addition I measured and one
   correction to a span, both flagged in "Response to review-r1": the site list has
   **eight** members, not six (appD L42 and appD L94 are additional), and the
   "`\kappa_{\mathrm{IR}}` is unfixed" span is appE **L176-L179**, not L177-L178.

   What the narrowed claim asserts, stated so it cannot be read as over-broad: an
   exhaustive scan of **every** manuscript line containing `2\pi` — 244 hits over 10
   files — restricted to the domain where `g_s` or `\kappa_{\mathrm{IR}}` appears,
   returns **exactly 3 hits**, and those 3 are the single relation
   `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)` (appE L174, appE L179, appH L11360). The
   domain is named, the predicate is exhaustive within it, and the 241 out-of-domain
   `2\pi` hits are listed. The claim does **not** assert that the proportionality is
   fixed — appE L179-L180 says the opposite — and it says nothing about `\kappa`
   without the `_{\mathrm{IR}}` subscript (the diamond Unruh surface gravity,
   appB L127/L207 and appE L145), which is a different object.

2. **F-13 (verify-pass5 claim E), CONFIRMED on the merits. Severity: MAJOR in r2; I
   withdraw my r1 MINOR.** `chapters/ch17-agenda.tex` L808-L809 states the unqualified
   universal "None of the appendices introduces a new physical hypothesis" immediately
   after enumerating Appendices A-D only. The book has 12 appendix chapters, and appE
   introduces a named physical assumption **and says so about itself in prose**
   (`chapters/appE-rar-bridge.tex` L7-L10: "It replaces an unspecified
   `\(\mu_{\mathrm{ent}}\)` with a single modular conjecture"). I now agree with the
   gatekeeper that this is MAJOR, for the two reasons it gives that I can verify, and
   I disagree with the third. The full argument, including the inconsistency in my r1
   reasoning that the gatekeeper identified, is under "F-13 severity" below. **The
   repair is unchanged: the 12-byte restrictor.**

Neither correction touches a status, priority or completion label, the completion
criterion, any assumption, definition or bridge axiom. The displayed criterion
equation `eq:gap-H` is **byte-identical** PRE vs POST (re-measured on this task,
155 B, sha1 `9f13fe9fe8109240e7bc98da548175d2c3c7fe42`).

**THE CORRECTION REACHES NO FILE OUTSIDE `chapters/`.** Carried from r1 and
re-affirmed: the r2 compile certificate reports `git diff --check rc=0, 0 lines` on
the out-of-repo copy, and `payload_identity_354_r2.py` Part A re-measures the live
`chapters/ch17-agenda.tex` at its PRE pin. Proposal 354 therefore does **not** carry
the write-scope question that blocks proposal 353, and I have not narrowed anything in
anticipation of it.

### Payload identity (the hard constraint, measured)

The two manuscript edits are unchanged. Verified four ways, all by
`payload_identity_354_r2.py`, all re-runnable:

1. **The payload is recovered from its source, not retyped.** `OLD1`, `NEW1`, `OLD2`,
   `NEW2` are extracted from `gen_354_r1.py` by AST walk and `exec` of the four
   `Assign` nodes in a namespace containing only `CRLF`. Lengths and hashes:
   `OLD1` 117 B `9ac57adea8170e15e38871116871bdee8ed443c1`, `NEW1` 212 B
   `e3f4a554b9ca9ebb29e2d9722cfa72bdd429aa03`, `OLD2` 61 B
   `9bff8a9ec765bffc32c51571291c6f4d8707c58d`, `NEW2` 73 B
   `b07bbf607f8eee9467bed21da5ee333743f499d8`. These match the figures the gatekeeper
   recorded independently.
2. **PRE is unchanged.** `chapters/ch17-agenda.tex` re-measured at **40850 B, sha1
   `6da033e1db39ac3b0a5363af4c6d7b52ae972359`**, 810 CRLF separators, 0 bare LF,
   811 source lines (the final line `belong in the book.` is unterminated).
3. **POST is re-derived, not recalled.** Slicing the live PRE bytes at the recovered
   offsets reproduces `ch17-spliced-r1.tex` byte for byte: **40957 B, sha1
   `6437b15a88b238c3d1fd60528e7f54d7524be3c5`, delta +107 B**, no bare LF, no BOM.
4. **The displayed blocks in this file are byte-identical to r1's.** Part C pairs the
   six fenced `latex` blocks of `proposal-r1.md` and `proposal-r2.md` by
   (nearest preceding heading, block sha1) and requires the multisets to be equal.

**Offsets, because a first-occurrence search gives a false span.** In PRE
(`chapters/ch17-agenda.tex`): `OLD1` begins at **byte 28921**, which is **26 bytes
into source line 580** (line 580 begins at byte 28895 and is 54 B long); `OLD2`
begins at **byte 40679**, which is **40 bytes into source line 808** (line 808 begins
at byte 40639 and is 62 B long), and ends at byte 40740. In `proposal-r1.md` the six
fenced blocks sit at md-byte-offsets **18463-18699** (236 B), **19538-19677** (139 B),
**23065-23207** (142 B), **23239-23475** (236 B), **24502-24629** (127 B),
**24661-24800** (139 B).

The multiplicity that makes a first-hit search unsafe is measured in the same output:
the phrase `and not from galaxy data` occurs **5** times in `proposal-r1.md`, at md
offsets **7769**, 18463, 23065, 23239, 23761 — the first hit is in "Research and
reasoning", quoting `chapters/ch17-agenda.tex` L580, and is **10694 bytes before** the
first payload block. `The values \(c_\star=1\) and` occurs **2** times (7795, 23091);
`None of the appendices` occurs **13** times (first at 957, inside "Result");
`introduces a new physical hypothesis` occurs **10** times; `no value of` occurs **5**
times. Every span used in this round is therefore taken by offset and by heading
context, never by first occurrence.

## Target and status

This is an **M3 / `PRIOR-CLAIM-ERROR`** correction, routed to the researcher by
`.claude/commands/run-cycle.md` L139. **Round 2 does not change the target, the
milestone class or the disposition**; it corrects the record around an accepted
payload.

It is **not** a derivation target and carries no critical-path problem with it. The
defects sit at:

- **F-24**, inside the Problem H criterion paragraph. `chapters/ch17-agenda.tex`
  L538 - '\emph{OPEN; OPTIONAL research within the theory.} The claim given' marks H
  as **OPTIONAL** at the current scope, not critical path.
- **F-13**, inside `\section{Bridge to the appendices}`
  (`chapters/ch17-agenda.tex` L799 - '\section{Bridge to the appendices}'), which is
  not a problem criterion at all.

**Current critical-path list, re-derived from the agenda chapter and unchanged from
r1.** Eleven `\paragraph{Problem ...}` entries: 8 critical-path (B L123, C L150,
D L340, A L388, E L412, F L421, G L492, N L515) and 3 optional (H L538, I L599,
J L614), matching CLAUDE.md hard rule 1 at the full-GR / matrix-derived scope. The
gatekeeper independently re-derived the same inventory and cross-checked it against
the problem-ledger appendix (`chapters/appH-microscopic-proofs.tex` L4746, L8158,
L8394, L9695, L10993, L16/L9442, L11684, L11249, L11375, L11520) and found **no
discrepancy**. I have not re-run that cross-check in r2; it is carried from the
review, attributed.

**Discrepancy flagged, not acted on, unchanged from r1.** CLAUDE.md hard rule 1 names
"D1"; `chapters/ch17-agenda.tex` L339 is `\paragraph{Problem D: ...}` and L757 reads
"Problem~D stays OPEN and CRITICAL PATH". `MILESTONE.md` trigger 1 (which I read in
full on this task, see "Source reading") also writes "matrix-derived local
Lorentz/frame dynamics (D1)". Hard rule 2 forbids touching a status-bearing label
here. Recorded under "Remaining open step".

**PROGRAMME-CONDITIONAL vs DERIVED:** neither correction is a derivation. No
problem's classification changes.

## Source reading

**Digest + targeted reads. Not a full scan.** Protocol 3(c) is not triggered: r2
changes no definition, no assumption, no programme-scope statement and no status
passage — it changes proposal-record prose only, and the manuscript payload is
byte-identical to an already-reviewed payload. I did not run `scripts/make_digest.py`
and did not read `scratch/digest.md`. Per the standing memory note that `--check` is
vacuous on this permanently-dirty tree, I pinned by hash instead:
`gs_sites_complete_354_r2.out` records the sha1 of **all 35** manuscript `.tex` files,
including `chapters/ch17-agenda.tex` at `6da033e1db39...`,
`chapters/appE-rar-bridge.tex` at `ceee49ea54a5...`,
`chapters/appD-empirical.tex` at `7344808b4854...`,
`chapters/ch13-cores-galaxies.tex` at `3995a0adb2ad...` and
`chapters/appH-microscopic-proofs.tex` at `2facdcda4aee...` (1886101 B, 12023 CRLF —
the POST-352 pin, not the stale 1885536 B / `5e68dd9d...` / 12013-line pin that
`scratch/scan-3a/verify-pass5-major.md` records).

Read in full on this task:

- `CLAUDE.md`.
- `MILESTONE.md`, all 52 lines. **This supersedes r1's disclosure.** r1 reported that
  it could not read this file and that its M3 quotation rested on `run-cycle` alone;
  the guard hook blocks *shell* reads, but the Read tool reads it fine. Trigger 3 is
  at L17-L18: "Finds that an **already merged or accepted claim is wrong** (error in a
  merged paragraph, a sign/factor error, a false implication). This stops the loop
  immediately, regardless of other progress." L24-L25 lists what is *not* a milestone,
  including "restatements with sharper scope" and "bookkeeping" — relevant to how r2
  itself should be read, addressed under "Milestone assessment".
- `proposals/354-ch17-self-description-accuracy/review-r1.md`, all 163 lines.
- `proposals/354-ch17-self-description-accuracy/proposal-r1.md`, all 703 lines.
- `proposals/354-ch17-self-description-accuracy/gen_354_r1.py`, all 164 lines, and
  `accounting_354_r1.py`, all 66 lines, and `cert_354_r1.py`, all 37 lines.

Read by targeted range, with verbatim dumps saved in
`gs_sites_354_r2.out`, `gs_scan2_354_r2.out`, `gs_scan3_354_r2.out` and
`gs_sites_complete_354_r2.out`:

- `chapters/appD-empirical.tex` L14-L22, L36-L48, L52-L58, L62-L68, L74-L104.
- `chapters/appE-rar-bridge.tex` L1-L12, L66-L78, L138-L160, L172-L192, L238-L258,
  L268-L280, L296-L312.
- `chapters/ch13-cores-galaxies.tex` L277-L284.
- `chapters/ch17-agenda.tex` L569-L600, L799-L811, plus the `eq:gap-H` block.
- `chapters/appH-microscopic-proofs.tex` L11255-L11265, L11352-L11370.
- `chapters/appB-modular.tex` L127, L207 (single-line reads).

**Not read:** `scratch/digest.md`; `scratch/scan-3a/pass-5.md`;
`scratch/scan-3a/verify-pass5-major.md` (I rely on the gatekeeper's and r1's readings
of it and attribute every figure to them); the remaining ~97% of
`chapters/appH-microscopic-proofs.tex`; `reports/ledger.md` beyond what r1 quoted.

## Response to review-r1

| Finding | Disposition |
|---|---|
| **MAJOR-1** (Result L13-L15, Measurement 3, Claim row 2 over-broad and classified Established) | **Applied.** The gatekeeper's corrected wording is applied verbatim to the Result section and to Claim row 2, and Measurement 3's heading and body are narrowed to match. I verified the six sites before applying, as instructed; **the gatekeeper is right on the substance of all six**, and MAJOR-1 stands. My verification also found the site list is *incomplete in the other direction* (8 sites, not 6) and that one cited span is one line short; both are recorded as refinements, not as grounds to soften the correction. |
| **MINOR-1** (Decision 4's stated reason does not distinguish the chosen variant) | **Applied.** Decision 4 now gives the two reasons that actually distinguish them and drops the one that did not. |
| **MINOR-2** (117 B / 212 B presented against a displayed block that is not them) | **Applied**, with the byte figures corrected: the review's 143 B / 238 B are the CRLF-normalised displayed-block lengths; the markdown file stores LF and the raw blocks are 142 B / 236 B including each block's trailing newline (141 B / 235 B of content). The kit anchor is 117 B / 212 B. Delta is +95 B in CRLF, which is what the splice uses. |
| **MINOR-3** (r1 did not read the digest or `MILESTONE.md`; M3 rested on `run-cycle` alone) | **Closed on my side.** I read `MILESTONE.md` in full on this task and quote trigger 3 from L17-L18 directly. The gatekeeper's independent read agrees. |
| **F-13 severity** (review files MAJOR; r1 filed MINOR) | **Revised to MAJOR.** I withdraw my MINOR. I accept the review's reasons (i) and (ii) and reject its reason (iii) as non-discriminating. Full argument under "F-13 severity". |
| **No blocking findings** | Acknowledged. |

**What I did not do.** I did not delete the narrowed claim, did not weaken it into
vagueness, and did not use the quote-anchor drift I found in the review to avoid
applying the correction. The drift is real, it is recorded with line numbers, and it
changes nothing about MAJOR-1.

## Research and reasoning

### F-24 is unchanged, and here is why MAJOR-1 cannot touch it

F-24 rests on the **absence** of `c_\star=1` anywhere in the manuscript. The
numeric-assignment scan (`c_\star` followed by `=` or `\rightarrow` and a digit)
returns exactly **2** hits over all 35 manuscript files, both in
`chapters/ch17-agenda.tex` at L580 and L581 — the claim itself. That figure is
re-measured on this task in `gs_sites_complete_354_r2.out` and is independent of every
`g_s` finding below. MAJOR-1 is about a *different* symbol's relations. The edit
stands.

### MAJOR-1: I verified the six sites before applying the correction

The dispatch instruction was to measure, not transcribe. I read every site the review
names. **All six genuinely fix `g_s` to an empirical or numerical value, and the
gatekeeper is right.** Verbatim, from `gs_sites_354_r2.out` Part 1:

| Site | Verbatim line | Fixes `g_s`? |
|---|---|---|
| appD L20 | `\(g_s=g_\dagger=1.20\times10^{-10}\,\mathrm{m\,s^{-2}}\),` | yes, with L19 "single scale fixed at the published value" |
| appD L55 | `\(\nu_{\sqrt{}}\) (fixed \(g_s=g_\dagger\)) & 0 & ...` | yes, table row |
| appD L65 | `\(g_s=1.20\times10^{-10}\,\mathrm{m\,s^{-2}}\). Relative to the` | yes, with L64 "the free fit returns" |
| appE L184 | `empirical comparison, setting \(g_s=g_\dagger\) reproduces` | yes |
| ch13 L281 | `\(g_s=g_\dagger=1.20\times 10^{-10}\,\mathrm{m\,s^{-2}}\)` | yes, with L280 "scale is the published SPARC value" |
| appH L11259-L11260 | `against SPARC with \(g_s\) fixed to the empirical value` / `\(g_\dagger\). This is a coefficient-level consistency check, not` | yes |

**Five of the review's quoted phrases are anchored one or two lines off from the line
number cited.** This is a transcription detail, not a substantive error, and I record
it only so the corrected wording's own citations are right:

- appD **L20** is quoted as 'single scale fixed at the published value'; that phrase
  is at **L19**. L20 carries the value.
- appD **L65** is quoted as 'the free fit returns'; that phrase is at **L64**. L65
  carries the value.
- ch13 **L281** is quoted as 'The default scale is the published SPARC value'; that
  phrase spans **L279-L280**. L281 carries the value.
- appE **L184** is quoted with a leading "the"; the line reads
  `  empirical comparison, setting \(g_s=g_\dagger\) reproduces` and "For the" ends
  L183.
- The review's corrected snippet cites appE **L177-L178** for "`\kappa_{\mathrm{IR}}`
  itself is unfixed". L177-L178 give "infrared boundary, not a new galactic parameter.
  The manuscript does" and the clause completes on **L179** ("not supply a specific
  boundary geometry from which it is defined,"). The accurate span is **L176-L179**,
  reinforced at **L241-L244** ("nor this appendix specifies a stationary boundary
  geometry from which `\(\kappa_{\mathrm{IR}}\)` is defined or normalized; constructing
  it is part of Problem~H.").

In each case the cited *line number* is the line carrying the fixing and the cited
*phrase* is the sentence-initial line of the sentence whose value sits on it. The
pattern is the same one the review itself flags in `scratch/scan-3a/verify-pass5-major.md`
(stale appH cites). It does not touch MAJOR-1's substance, and I applied the
correction regardless.

### My scan finds more than six sites, which strengthens MAJOR-1

The review's predicate is `g_s = <non-backslash>`, and it reports "8 manuscript hits,
not 1". **I reproduce that figure exactly**: `gs_sites_354_r2.py` Part 3 returns
**8 hits over 5 files** (appD L20, L55, L65; appE L184, L250; appH L11362; ch13 L281;
ch17 L577). But that predicate is wrong in *both* directions for the question MAJOR-1
asks:

- It **over-includes**: 3 of the 8 are the *relational* sites `g_s=c_\star\kappa_IR`
  (appE L250, appH L11362, ch17 L577), where `c_\star` is undetermined. Those are not
  fixings of `g_s` to a value.
- It **under-includes**: it cannot see a fixing written without an equals sign. Two
  exist, and the review does not name them:
  - `chapters/appD-empirical.tex` **L42** -
    '\item \(\nu_{\sqrt{}}\) with \(g_s\) fixed at \(g_\dagger\)' (the itemize entry
    for the model scored in the table at L55);
  - `chapters/appD-empirical.tex` **L94** - `def v_namcg(r, vb, gs=G_DAGGER):`, the
    default argument of the reference implementation printed in appD's `lstlisting`
    (L74-L96), with `G_DAGGER = 1.20e-10` at **L77**.

So the complete count of sites where the manuscript sets `g_s` to the empirical
`g_\dagger` is **8 sites in 4 files**, not 6. `gs_sites_complete_354_r2.py` CLASS A
asserts each of the 8 by exact substring and passes. **This makes r1's broad claim
more false than the review measured, not less**, and it is the reason the narrowed
claim's site list carries eight members.

The value `g_\dagger` itself is defined empirically at
`chapters/appE-rar-bridge.tex` L72 - 'with \(g_\dagger=(1.20\pm 0.02)\times 10^{-10}\,\mathrm{m\,s^{-2}}\)'.
That is a definition of `g_\dagger`, not a fixing of `g_s`; I keep the two apart.

### Measurement 3, narrowed (replaces r1's Measurement 3 in full)

r1's Measurement 3 was headed "what does appear" and opened "The only numerical
relation anywhere in the manuscript is the proportionality". **That heading and that
sentence are withdrawn.** The narrowed Measurement 3 classifies every relation the
manuscript writes between `g_s`, `g_\dagger` and `\kappa_{\mathrm{IR}}`, by kind. All
quotes are exact substrings asserted by `gs_sites_complete_354_r2.py`, which passes
with 0 failures over all 35 manuscript files.

**Class C — a definite numerical order-one factor for `g_s` against `\kappa_{\mathrm{IR}}`.
Exactly three lines, all one relation.**

- `chapters/appE-rar-bridge.tex` L174 - '    \frac{\kappa_{\mathrm{IR}}}{2\pi},'
  (inside `eq:appE-y`, within `ass:sqrt-mod`; the equation spans L172-L175)
- `chapters/appE-rar-bridge.tex` L179 - 'and the order-one factor in \(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\)'
- `chapters/appH-microscopic-proofs.tex` L11360 - '\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) in'

and appE says of it, `chapters/appE-rar-bridge.tex` L180 - 'is a working convention of
this assumption, not fixed here; both are'.

**Exhaustiveness of Class C.** `gs_scan3_354_r2.py` SCAN 5 lists *every* manuscript
line containing `2\pi` with no second predicate: **244 hits over 10 files**. Filtering
to the domain where `g_s` or `\kappa_{\mathrm{IR}}` appears leaves **exactly 3**, and
they are exactly the three Class C lines. `gs_sites_complete_354_r2.py` asserts this
as an equality of line sets and passes.

**Class B — relational, `c_\star` undetermined. Three sites.**

- `chapters/ch17-agenda.tex` L577 - 'g_s=c_\star\,\kappa_{\mathrm{IR}},' — **inside
  the criterion equation `eq:gap-H`** (ch17 L571-L578, 155 B, sha1 `9f13fe9f...`),
  which the accepted edit does not touch. Verified: the block contains
  `g_s=c_\star\,\kappa_{\mathrm{IR}}`.
- `chapters/appE-rar-bridge.tex` L250 - '\(g_s=c_\star\kappa_{\mathrm{IR}}\) and \(c_\star\) fixed by the'
  (completing at L251 'calculation. Then \(g_s\) is not a SPARC fit, and')
- `chapters/appH-microscopic-proofs.tex` L11362 - '\(g_s=c_\star\kappa_{\mathrm{IR}}\) in Chapter~\ref{ch:agenda} before claiming'

**Class A — `g_s` set to the empirical `g_\dagger`. Eight sites in 4 files** (table
above, plus appD L42 and appD L94).

**Class D — `\kappa_{\mathrm{IR}}` itself is unfixed.**
`chapters/appE-rar-bridge.tex` L176-L179 and L241-L244, quoted above.

**Class E — `2\pi`-bearing numerical relations outside the domain.** These are what
made r1's claim false beyond the `g_s` fixings, and neither review records them:

- `chapters/appE-rar-bridge.tex` L149-L156, the labelled equation
  `eq:appE-coinc`: L151 '2\pi g_\dagger', L155 'c^2\sqrt{\Lambda/3},', introduced at
  L157 'says that the SPARC scale sits, to a factor of order \(2\pi\),'. This is a
  numerical relation between `g_\dagger`, `cH_0` and the cosmological `\Lambda` — not
  between `g_s` and `\kappa_{\mathrm{IR}}`.
- `chapters/appE-rar-bridge.tex` L272-L274 - 'The numerical coincidence' /
  '\(cH_0/2\pi\sim g_\dagger\) may be recorded after' / '\(\Delta k\) is computed, not
  used to fix \(g_s\).' The manuscript itself says this coincidence is **not used to
  fix `g_s`**.
- `chapters/appE-rar-bridge.tex` L306 - 'Compare with \(g_\dagger\). This is a
  coincidence' (completing L307 'check, not a derivation.').
- `\kappa` **without** the `_{\mathrm{IR}}` subscript — the diamond Unruh surface
  gravity — also carries `2\pi`: `chapters/appB-modular.tex` L127 - '=\frac{2\pi}{\kappa}',
  L207 - '\(\kappa/2\pi\). Match the factor in~\eqref{eq:appB-BW}.', and
  `chapters/appE-rar-bridge.tex` L145 - '\(T_{\mathrm{Unruh}}=\kappa/2\pi\) and a
  modular Hamiltonian'. **These are a different object.** appE L157-L159 links them to
  the SPARC scale as a coincidence "of order \(2\pi\)", not as an identity. A reader
  who conflated `\kappa` with `\kappa_{\mathrm{IR}}` would wrongly count appB L127 as
  a fourth Class C site; the scans keep them apart by requiring the
  `_{\mathrm{IR}}` subscript.

**Class F — the manuscript's own rule that Class A is not a solution. Neither review
records this, and it is the strongest internal support for the narrowed claim.**

- `chapters/ch17-agenda.tex` L592-L596, **inside the very Problem H criterion
  paragraph that F-24 sits in**: L592 'nonlocal kernel instead. Refitting \(\alpha\),
  \(r_s\), or' / L593 '\(g_s\) to rotmod files is not a solution. Identifying' /
  L594 '\(g_s\) with \(g_\dagger\) inside the replica calculation is' /
  L595 'not allowed; compare \(\kappa_{\mathrm{IR}}\) to \(g_\dagger\)' /
  L596 'only after the source-dependent gap and response are calculated.'
- `chapters/appE-rar-bridge.tex` L274 - '\(\Delta k\) is computed, not used to fix
  \(g_s\).'
- `chapters/appH-microscopic-proofs.tex` L11357-L11358 - 'weight from the microscopic
  theory. Fix the normalization relating' / '\(g_s\) to \(\kappa_{\mathrm{IR}}\)
  independently of galaxy data.' — the Problem H missing step, naming exactly what is
  unfixed.

So the narrowed claim is not merely *true*; the chapter containing the false claim
already contains the rule that makes the empirical fixings non-constitutive, 13 lines
below the sentence being corrected. r1 did not see this because r1 scanned for the
symbol `c_\star` and never scanned `g_s`.

**Why the defect still matters, unchanged from r1.** The sentence sits inside the
Problem H completion criterion and its stated purpose is to disclose an ambiguity a
reader would otherwise have to find. A reader sent to look for `c_\star=1` will not
find it, and an agent citing ch17 L580-L581 would be citing a two-valued convention
that the manuscript does not contain.

### F-13 severity: I withdraw my MINOR and file MAJOR

**The gatekeeper identified an inconsistency in my r1 reasoning. It is real. I accept
the correction.**

My r1 filed F-13 MINOR on four grounds. Two of them I now think were wrong, one was
mis-directed, and one is about the repair rather than the severity.

**What I withdraw.**

- *r1 reason 1 — "the predicate is one the named appendices assert about themselves,
  verbatim, so this is a missing restrictor on a true subset claim, not an invented
  universal; that is a different kind of error from F-24."* **This collapses.** It
  requires the excluded appendix to be *neutral* with respect to the predicate. appE
  is not neutral. I verified its opening paragraph verbatim on this task:
  `chapters/appE-rar-bridge.tex` L4-L10 - 'This appendix states the strongest logical
  contact between NAMCG' / 'and the SPARC radial acceleration relation that the book
  can' / 'currently defend. It does not solve Problem~H. It does not' /
  'derive \(g_\dagger\) from \(\Phi^I{}_A\). It replaces an' / 'unspecified
  \(\mu_{\mathrm{ent}}\) with a single modular' / 'conjecture whose failure would leave
  Appendix~\ref{app:empirical}' / 'as a coefficient ranking and nothing more.' The
  excluded appendix asserts, in prose, that it introduces a conjecture. The universal
  is contradicted by the excluded member's own self-description, so F-13 and F-24 are
  the *same* defect class — a false statement about the manuscript's own contents —
  and my "different kind of error" distinction does not survive.
- *r1 reason 3 — "no reader is misled about physics, because ch17 L588 cites the
  assumption by label."* **This cuts the other way.** `chapters/ch17-agenda.tex` L588
  - 'Assumption~\ref{ass:sqrt-mod}.' — verified verbatim. The fact that the chapter
  already contains the counterexample 220 lines earlier does not make the universal
  harmless; it makes the universal a statement the chapter itself contradicts. And
  r1's own F-24 severity argument was about *agents*, not readers: "an agent citing
  ch17 L580-L581 would be citing a two-valued convention that the manuscript does not
  contain". An agent doing a targeted read of the Bridge section is told that no
  appendix introduces a hypothesis and stops, while the same chapter's discipline
  sentence at L585-L588 rests on that very assumption.

**The inconsistency, stated plainly.** In r1 I graded F-24 MAJOR on this ground: "a
false statement about the manuscript's own contents, in the chapter CLAUDE.md hard
rule 1 names as controlling scope and status", whose propagation mechanism is that an
agent trusting the chapter is misled. F-13 is a false statement about the manuscript's
own contents, in the *same chapter*, with the *same* propagation mechanism. I applied
the first standard to F-24 and a more forgiving one to F-13, and the only thing that
produced the difference was my framing of F-13 as a "missing restrictor on a true
subset claim" — a framing reason 1 above does not support. **Consistency of the
standard, not inflation of the label, is why I move to MAJOR.**

**What I do not accept.** The gatekeeper's reason (iii) — that the residual it exposes
is live, because the norm sentence at L810-L811 still binds appE and is still violated.
**This does not discriminate between the two severities.** F-24's residual is equally
live and equally left open by this package: `chapters/appH-microscopic-proofs.tex`
L11359-L11363 still instructs the reader to "reconcile the convention
`\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\)` in Appendix~\ref{app:rar-bridge} with the
undetermined factor \(g_s=c_\star\kappa_{\mathrm{IR}}\) in Chapter~\ref{ch:agenda}",
and Problem H remains OPEN. If "a live residual left open" raised F-13 to MAJOR, it
would raise every MINOR in the package. I record (iii) as non-discriminating rather
than adopt it, so the gatekeeper can see I engaged with all three reasons rather than
taking the label.

**What changes and what does not.** MAJOR is a record label on a pass-5 finding. It is
**not** a manuscript status, priority or completion classification (CLAUDE.md hard
rule 2), it is not a problem's completion label, and I change no label anywhere in the
manuscript or in `reports/`. It changes **no action**: the repair stays the 12-byte
restrictor; Decision 2's refusal to name appE as an exception stays (it would require
adjudicating appF-appL and appH inside a wording correction); Decision 3's refusal to
scope the norm sentence stays; the package is not extended. Routing item 10 — whether
`ass:sqrt-mod` belongs in the main text under ch17's own rule — stays open and is, if
anything, more clearly the substantive residue of this package now that F-13 is MAJOR.

### The correction

Two `replace_once` edits, both anchored on text verified to occur exactly once.
**Byte-identical to r1; see "Payload identity" above for the measurement and the
offsets.**

**Edit 1 (F-24).** Replaces the **117 B kit anchor** that begins mid-L580 at
`The values` (PRE byte offset **28921**) and ends at L582, with a **212 B payload**.
The displayed three-line block below is *not* the anchor: it is the same text plus the
26-byte prefix `and not from galaxy data. `, which is common to both sides and is not
part of `OLD1`. Its content is 141 B (LF) / 143 B (CRLF-normalised); the displayed
four-line replacement is 235 B (LF) / 238 B (CRLF). The payload delta is **+95 B in
CRLF**, which is what the splice uses; the displayed-block delta reads +94 in the LF
markdown only because `NEW1` has one more line than `OLD1` and LF saves one extra
byte. **The resulting POST is byte-identical either way** — verified by re-deriving it
from the live PRE and comparing to the saved candidate.

```latex
and not from galaxy data. Appendix~\ref{app:rar-bridge} states
\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) and calls its order-one factor
a working convention that it does not fix; no value of
\(c_\star\) is fixed in the book, and a scaling
```

The first two words are unchanged from the original line. The resulting sentence reads
in full: "...with the order-one constant `c_\star` obtained from the calculation and
not from galaxy data. Appendix E states `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)` and calls
its order-one factor a working convention that it does not fix; no value of `c_\star`
is fixed in the book, and a scaling `\Delta k\propto\sqrt{g_{\mathrm{N}}/\kappa_{\mathrm{IR}}}`
alone does not fix `c_\star`." Every clause is sourced: the proportionality and the
"not fixed" are appE L174/L179-L180; "no value is fixed" is appE L250 ("fixed by the
calculation", i.e. by the future Problem H calculation) and appH L11361 ("the
undetermined factor"). **The replacement makes no exhaustiveness claim about `g_s`** —
it claims only that "no value of `c_\star` is fixed in the book", which the
numeric-assignment scan verifies in the POST state (0 hits).

**Edit 2 (F-13).** Replaces ch17 L808-L809 (61 B) with 73 B — the insertion of the
three words "named above". `OLD2` begins at PRE byte offset **40679**, 40 bytes into
source line 808, and ends at byte 40740.

```latex
the RAR, simple MOND, and baryons-only. None of the appendices named above
introduces a new physical hypothesis. If an appendix appears to
```

Only the first line changes; the norm sentence is byte-identical.

### Comparison with the original target

The original target of this package is accuracy, not derivation. Neither correction
advances a missing step of any problem. Under the derivation-first dispatch priority
this is a correction package, and I claim no derivation value for it. Its value is
that CLAUDE.md hard rule 1 makes the agenda chapter the text other agents are told to
trust, so a false self-description inside it propagates.

Round 2 adds one measured input that a future derivation package will consume, and I
record it as an input, not a derivation: **appE L176-L181 localises the obstacle
inside the manuscript itself.** `\kappa_{\mathrm{IR}}` is "a putative surface gravity
of an infrared boundary", the manuscript "does not supply a specific boundary geometry
from which it is defined", and *both* that geometry and the order-one factor "are part
of Problem~H". appH L11357-L11358 states the same work as the Problem H missing step:
"Fix the normalization relating `\(g_s\)` to `\(\kappa_{\mathrm{IR}}\)` independently
of galaxy data." So the reconciliation appH L11359-L11363 asks for reduces, on the
manuscript's own account, to supplying a boundary geometry that defines
`\kappa_{\mathrm{IR}}`, or otherwise fixing the ratio. That is a target statement for
the Problem H chain; it is not progress on it.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | `c_\star=1` occurs in the manuscript only at ch17 L580, the claim itself | **Established** (exhaustive machine scan; re-measured on this task: exactly 2 numeric `c_\star` assignments book-wide, both ch17 L580-L581, `gs_sites_complete_354_r2.py`) |
| 2 | **NARROWED in r2.** The only relation fixing the order-one factor of `g_s` against `\kappa_{\mathrm{IR}}` is `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`, a proportionality appE calls a working convention it does not fix; the empirical `g_s=g_\dagger` fixings do not determine `g_s/\kappa_{\mathrm{IR}}` (appE L185-L186) | **Established** (appE L174/L176-L180/L184-L186, appH L11259-L11260 and L11357-L11362, appD L19-L20/L42/L55/L64-L65/L77/L94, ch13 L279-L281, ch17 L577/L592-L596, all quoted verbatim; exhaustive `2\pi` scan gives 244 hits, exactly 3 in domain) |
| 3 | Therefore ch17 L580-L581 is false as to `c_\star=1` | **Established** (follows from 1; **independent of 2**, which is why MAJOR-1 does not touch F-24) |
| 4 | The book has 12 appendix chapters and ch17 names 4 of them | **Established** (r1 Measurement 4; carried, not re-run) |
| 5 | appE introduces a named physical assumption not implied by `thm:mT`, **and self-describes as introducing "a single modular conjecture"** | **Established** (appE L161, L189-L190 and L7-L10, quoted verbatim on this task) |
| 6 | Therefore ch17 L808-L809's unqualified universal is false | **Established** (follows from 4 and 5) |
| 7 | appA, appB, appC each self-describe as introducing no new physical hypothesis; appF likewise | **Established** (r1 Measurement 6, quoted) |
| 8 | appD introduces no new physical hypothesis | **Established by scan, not by self-description** — zero regex hits over 123 lines plus title and L30. Weaker than 7; recorded as such |
| 9 | The scoped claim "None of the appendices named above introduces a new physical hypothesis" is true | **Conditional** on 7 and 8 |
| 10 | **F-13 is MAJOR (r2: revised from my r1 MINOR).** The gatekeeper's reasons (i) and (ii) hold; its reason (iii) does not discriminate | **Judgement**, revised; both arguments and the reason for the revision are recorded under "F-13 severity" |
| 11 | The correction reaches no file outside `chapters/` | **Established** (r1 postcheck P5; re-affirmed by the r2 certificate's `git diff --check rc=0` on the out-of-repo copy) |
| 12 | The candidate adds no Overfull \hbox and no page | **Established** (r2 certificate re-run on this task: rc `[0,0,0,0]`, 0 undefined, 0 bibtex `Warning--`, Overfull total 1 / >2.0pt **0** / max 0.245pt, 734 pages, 5075316 B, both probes 1 — identical to the r1 candidate run) |
| 13 | **NEW.** The payload is byte-identical between r1 and r2 | **Established** (`payload_identity_354_r2.py` Parts A and C: AST-recovered payload, POST re-derived from the live PRE = the saved candidate, displayed blocks matched by heading and sha1) |
| 14 | That appE's assumption should be moved to the main text, or that appE's status relative to the proved chain should be restated in ch17 | **Unresolved** — explicitly out of scope here; see "Remaining open step" |
| 15 | **NEW.** ch17 L592-L596, inside the Problem H criterion paragraph, states that refitting `g_s` to rotmod files "is not a solution" and that identifying `g_s` with `g_\dagger` inside the replica calculation "is not allowed" | **Established** (verbatim, re-measured on this task; **neither review records it**) |
| 16 | **NEW.** The manuscript contains **8** sites where `g_s` is set to the empirical `g_\dagger`, not the 6 the review names; appD L42 and appD L94 are additional | **Established** (exhaustive scan, CLASS A, exact-substring asserted) |
| 17 | **NEW.** The manuscript contains `2\pi`-bearing numerical relations outside the `g_s`/`\kappa_IR` domain — `eq:appE-coinc` (appE L149-L156) and appE L273 — so r1's broad claim was false for more than one reason | **Established** (SCAN 5: 244 `2\pi` lines over 10 files; 3 in domain, 241 out, all listed) |
| 18 | **NEW.** `\kappa` (diamond Unruh surface gravity, appB L127/L207, appE L145) and `\kappa_{\mathrm{IR}}` (appE L176-L177) are different objects, and appE L157-L159 links them as a coincidence of order `2\pi`, not an identity | **Established** (verbatim) |

## Proposed changes

**One file, unchanged from r1: `chapters/ch17-agenda.tex`. No file outside
`chapters/` is edited. The payload is byte-identical to round 1.** No status, priority
or completion label is touched. No equation is removed or replaced. The completion
criterion is not restated, narrowed, widened or reinterpreted.

The only changes in round 2 are to `proposal-r2.md` itself (a new file) and to the
verification folder. **`proposal-r1.md` is not edited.**

### Change 1 — `chapters/ch17-agenda.tex`, the F-24 clause

**Anchor.** The kit anchor `OLD1` is **117 B**, beginning mid-L580 at `The values`
(PRE byte offset **28921**, i.e. 26 bytes into a 54 B line 580 that starts at byte
28895) and ending at the end of L582. **It is not the three displayed source lines**:
those lines, shown as a block, are 143 B CRLF-normalised (142 B as stored in this LF
markdown file, including the block's trailing newline) because they carry the extra
26-byte prefix `and not from galaxy data. `. The displayed four-line replacement is
238 B CRLF-normalised (236 B as stored). The **delta is +95 B in CRLF either way** and
the resulting POST is byte-identical either way, because the 26-byte prefix is common
to both sides. This is the MINOR-2 correction.

The sentence *before* the anchor, ending
`chapters/ch17-agenda.tex` L579 - 'with the order-one constant \(c_\star\) obtained from the calculation'
is **kept byte-identical**. The sentence *after* it, beginning
`chapters/ch17-agenda.tex` L584 - 'not fix \(c_\star\). A computed spectrum that does not reproduce'
is **kept byte-identical**. The displayed equation `eq:gap-H` (ch17 L571-L578,
155 B, sha1 `9f13fe9fe8109240e7bc98da548175d2c3c7fe42`, and it contains
`g_s=c_\star\,\kappa_{\mathrm{IR}}` at L577) is **kept byte-identical**, re-measured
on this task.

**Replaced (exactly the 117 B kit anchor, and it stays replaced):**

```latex
and not from galaxy data. The values \(c_\star=1\) and
\(c_\star=1/(2\pi)\) both appear in this manuscript; neither is
adopted, and a scaling
```

**Replacement:**

```latex
and not from galaxy data. Appendix~\ref{app:rar-bridge} states
\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) and calls its order-one factor
a working convention that it does not fix; no value of
\(c_\star\) is fixed in the book, and a scaling
```

**Kept, and what is not claimed.** The criterion sentence "Problem H is solved if the
response ... reproduces `\eqref{eq:nu-target}` with no SPARC input. In the
single-ladder case this requires `\eqref{eq:gap-H}` with the order-one constant
`c_\star` obtained from the calculation and not from galaxy data" is untouched. The
discipline sentences at ch17 L584-L588 and L590-L596 are untouched. Nothing here
claims that `c_\star` has been computed, or that Problem H is any closer to solution,
or that `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)` is fixed.

**Label.** `\ref{app:rar-bridge}` is verified: defined once at
`chapters/appE-rar-bridge.tex` L2, previously used twice, now three times. No new
label is introduced. No duplicate label is created.

### Change 2 — `chapters/ch17-agenda.tex`, the F-13 universal

**Anchor.** `chapters/ch17-agenda.tex` L808 - 'the RAR, simple MOND, and baryons-only. None of the appendices'
and `chapters/ch17-agenda.tex` L809 - 'introduces a new physical hypothesis. If an appendix appears to'.
The kit anchor `OLD2` is **61 B**, beginning at PRE byte offset **40679** (40 bytes
into a 62 B line 808 that starts at byte 40639) and ending at byte 40740.

**Replaced (exactly these two lines):**

```latex
the RAR, simple MOND, and baryons-only. None of the appendices
introduces a new physical hypothesis. If an appendix appears to
```

**Replacement:**

```latex
the RAR, simple MOND, and baryons-only. None of the appendices named above
introduces a new physical hypothesis. If an appendix appears to
```

**Kept.** The norm sentence L809-L811 is byte-identical and remains **generic** —
"If an appendix appears to do so", not "if one of the appendices named above appears
to do so". The enumeration L802-L807 is untouched. Nothing here claims that appE
through appL are free of new physical elements; the scoped sentence simply no longer
denies it.

**Stale passages elsewhere.** Carried from r1 and re-affirmed by the r2 certificate:
the strings "both appear in this manuscript", "None of the appendices" and
"introduces a new physical hypothesis" occur **only** in `chapters/ch17-agenda.tex`
across all compiled-book files. No frontmatter, figure or bib file mirrors either
passage.

## Verification scripts

All scripts live in `proposals/354-ch17-self-description-accuracy/`. All were run from
the repository root under `scripts/run_capped.py` with an explicit timeout. **Every
run on this task terminated; none was capped; nothing is left running.** The
repository was not modified: after all runs `chapters/ch17-agenda.tex` is still at its
PRE pin `6da033e1db39ac3b0a5363af4c6d7b52ae972359` / 40850 B, re-measured.

### Round 2 additions to the folder

Scripts: `gs_sites_354_r2.py`, `gs_scan2_354_r2.py`, `gs_scan3_354_r2.py`,
`gs_sites_complete_354_r2.py`, `payload_identity_354_r2.py`, `cert_354_r2.py`,
`accounting_354_r2.py`, `patch_gs_scan2_354_r2.py`, `patch_gs_complete_354_r2.py`,
`patch_ident_354_r2.py`, `patch_partc_354_r2.py`, `patch_r2doc_354_r2.py`,
`patch_r2doc2_354_r2.py` (this listing names itself, so it is closed).
Records: `gs_sites_354_r2.out`, `gs_scan2_354_r2.out`, `gs_scan3_354_r2.out`,
`gs_sites_complete_354_r2.out`, `output_gs_sites_354_r2_console.txt`,
`output_gs_scan2_354_r2_console.txt`, `output_gs_scan3_354_r2_console.txt`,
`output_gs_sites_complete_354_r2_console.txt`,
`output_payload_identity_354_r2.txt`,
`output_payload_identity_354_r2_console.txt`, `output_cert_354_r2.txt`,
`output_accounting_354_r2.txt`.

### Round 2 script table

| Script | What it checks | Output |
|---|---|---|
| `gs_sites_354_r2.py` | Verbatim dumps of the six MAJOR-1 sites with 3 lines of context each, and of the appE passages the corrected wording rests on (L172-L192, L246-L252); the `g_s = <non-backslash>` scan (reproduces the review's 8); the `g_s=g_\dagger` scan; the numeric `c_\star` scan; the F-13 severity evidence (ch17 L583-L590, appE L1-L12, L158-L165, L187-L192, ch17 L799-L811); the live appH pin | `gs_sites_354_r2.out`, `output_gs_sites_354_r2_console.txt` |
| `gs_scan2_354_r2.py` | Broader predicates, because MAJOR-1 is about an over-broad exhaustive claim: SCAN 1 every line with `g_s` **and** fixing vocabulary (20 hits / 5 files); SCAN 2 every line with `\kappa_IR` **and** proportionality vocabulary (10 hits / 3 files); SCAN 3 every `g_\dagger` with a number or `=` (4 hits); SCAN 4 every `2\pi` line with `g_s` or `\kappa_IR` (3 hits). Plus the site-classification check against the review's six | `gs_scan2_354_r2.out`, `output_gs_scan2_354_r2_console.txt` |
| `gs_scan3_354_r2.py` | **Exhaustive** `2\pi` scan with no second predicate (SCAN 5: 244 hits / 10 files), the relation-symbol scan (SCAN 6: 12 hits), and the domain split that decides the narrowed claim (SCAN 7: 3 in domain, 241 out). **Carries one FAIL, disclosed below** | `gs_scan3_354_r2.out`, `output_gs_scan3_354_r2_console.txt` |
| `gs_sites_complete_354_r2.py` | **The definitive classification.** Six classes A-F, every quote an exact-substring assertion against a live line, over all 35 manuscript files with their sha1s. `GS SITES COMPLETE PASS`, 0 failures | `gs_sites_complete_354_r2.out`, `output_gs_sites_complete_354_r2_console.txt` |
| `payload_identity_354_r2.py` | **The hard constraint.** Part A: AST-recover the payload from `gen_354_r1.py`, re-derive POST from the live PRE by slicing, compare to the saved candidate and to all four recorded pins. Part B: enumerate every fenced `latex` block **with md byte offsets** and every occurrence offset of each anchor phrase, so no span is taken by first occurrence. Part C: pair r1 and r2 blocks by (heading, sha1) and require the multisets equal | `output_payload_identity_354_r2.txt` |
| `cert_354_r2.py` | Out-of-repo compile certificate re-run on this task, writing to a **different** scratch directory and a **different** output file from `cert_354_r1.py` so the r1 record is not overwritten | `output_cert_354_r2.txt` |
| `accounting_354_r2.py` | Supersede `accounting_354_r1.py`, which is r1-scoped by design and now reports the r2 files as unaccounted. Tests the union: every `.py` and every record in the folder is named in `proposal-r1.md` **or** `proposal-r2.md`; no stray files; and the r1-only invariant still holds | `output_accounting_354_r2.txt` |
| `patch_gs_scan2_354_r2.py`, `patch_gs_complete_354_r2.py`, `patch_ident_354_r2.py`, `patch_partc_354_r2.py`, `patch_r2doc_354_r2.py`, `patch_r2doc2_354_r2.py` | One-shot editors, not re-runnable by design: each asserts its anchor occurs exactly once, so a second run raises `AssertionError`. In order: the first corrects my own transcription of the review's appH line range into the `SIX` set; the second corrects three mis-anchored quotes in `gs_sites_complete_354_r2.py` **before its first run**; the third makes an unrun Part C a FAIL instead of a PASS and normalises its argument to a basename; the fourth fixes the CRLF-versus-LF fragment comparison and the vacuous empty-list pass, and reverts this file's `### The correction` heading to round 1's exact text; the fifth adds the vacuous-guard disclosure to this file; the sixth names the fifth and the sixth and the missing console record, because `accounting_354_r2.py` caught both omissions | (no output file; each prints its edit count to stdout, captured in the console records above) |

**A FAIL I am disclosing rather than hiding.** `gs_scan3_354_r2.out` ends
`SCAN3 FAILURES: 1 ... GS SCAN3 FAIL`. The single failure is a **mis-specified test of
mine**, not a defect in the scan: the test required `chapters/appD-empirical.tex` L42
to match SCAN 6's relation-symbol predicate, but L42 reads
'\item \(\nu_{\sqrt{}}\) with \(g_s\) fixed at \(g_\dagger\)' — "fixed at", with no
symbol — so SCAN 6 cannot catch it. SCAN 1, whose predicate is fixing *vocabulary*,
does catch it, and that is exactly why I ran two predicates. I did **not** edit
`gs_scan3_354_r2.py` after the run, so the record shows the error;
`gs_sites_complete_354_r2.py` re-tests the same site under the right predicate and
passes. This is the same class of defect as MAJOR-1's own mis-anchored quotes, which
is why the assert-teeth exist.

**Two defects in my own round-2 check, found by running it, and fixed.** Neither is a defect in the payload, and both are the vacuous-guard class the generator-join-guard note warns about, so I record them rather than quietly re-running.

*(a) A skipped Part C still printed PASS.* `payload_identity_354_r2.py` was first run with the repo-relative path from the reproduction pack; its existence test then looked for `<proposal folder>/proposals/.../proposal-r2.md`, found nothing, printed `Part C ... SKIPPED` and still ended `PAYLOAD IDENTITY FAILURES: 0` / `PAYLOAD IDENTITY PASS`. A guard that cannot fail is not a guard. `patch_ident_354_r2.py` normalises the argument to a basename, makes an unrun Part C a FAIL, and the tally now prints `(Part C ran: yes|NO - not a PASS)`.

*(b) The fragment test compared CRLF bytes against LF bytes and passed on empty lists.* The manuscript payload is CRLF-joined; the markdown blocks are LF-joined, so every `NEW1`/`OLD1`/`NEW2`/`OLD2` fragment test found **0** blocks on both sides and the multiset equality then passed with two empty lists. `patch_partc_354_r2.py` normalises both to LF and makes an empty match a FAIL rather than a pass. The same patch reverts this file's heading `### The correction (payload unchanged from round 1)` to round 1's exact `### The correction`, because Part C pairs blocks by (nearest preceding heading, block sha1) and the suffix broke the pairing for two blocks whose sha1s were in fact identical. The unchanged-payload note is already in the body of that subsection, so nothing is lost.

After both fixes, with Part C actually run: `PAYLOAD IDENTITY FAILURES: 0`, `(Part C ran: yes)`, `every r1 (heading, block sha1) pair occurs in r2: ALL MATCH`, and each payload core is found on both sides with an equal sha1 multiset - `NEW1` in 2 blocks (`7932dad3324c`), `OLD1` in 1 (`de4ec4bc6fca`), `NEW2` in 2 (`9c2552aac8f9`), `OLD2` in 1 (`df0763d0da76`).

### Round 1 scripts, carried

The r1 table in `proposal-r1.md` L440-L457 is carried unchanged and I do not restate
it. Every r1 script still exists in the folder and every r1 record still exists. The
r1 scripts that remain load-bearing for r2 are `gen_354_r1.py` (the payload source
that `payload_identity_354_r2.py` reads), `needle_354_r1.py`, `cites_354_r1.py`,
`cites2_354_r1.py`, `postcheck_354_r1.py` and `cert_354_r1_baseline.py`.

**I did not re-run the r1 certificate pair on this task, deliberately.** The
certificate is a deterministic function of (PRE bytes, payload bytes). Part A
re-measures both: PRE at `6da033e1...` / 40850 B and POST at `6437b15a...` / 40957 B,
the latter byte-identical to the candidate `cert_354_r1.py` was run on. A re-run
therefore cannot differ. `cert_354_r2.py` re-runs the *candidate* certificate anyway,
in a separate scratch directory, and `cert_354_r1_baseline.py` needs no re-run because
the baseline input is the unchanged PRE. **The gatekeeper may demand a full re-run of
both r1 certificates; I will comply, and the cost is about 45 s.**

### Reproduction pack — round 2

Run from the repository root. Every command below completed on this task; none was
capped.

```
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/gs_sites_354_r2.py
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/gs_scan2_354_r2.py
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/gs_scan3_354_r2.py
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/gs_sites_complete_354_r2.py
python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/payload_identity_354_r2.py proposals/354-ch17-self-description-accuracy/proposal-r2.md
python scripts/run_capped.py --timeout 400 -- python -I proposals/354-ch17-self-description-accuracy/cert_354_r2.py
python scripts/run_capped.py --timeout 120 -- python -I proposals/354-ch17-self-description-accuracy/accounting_354_r2.py
```

The six `patch_*.py` scripts are **not** in the pack: they are one-shot, already
applied, and re-running them raises `AssertionError` by design. To reproduce the
pre-patch state, delete the patched lines and re-apply by hand; each patch prints
its edit count.

The round 1 pack (`proposal-r1.md` L463-L479) is unchanged and still valid; I do not
restate it. **`verify_354.py` and `consistency_354_r1.py` are r1-scoped**: the first
reports repository-wide totals that grow when a proposal quotes the searched strings,
and the second checks `proposal-r1.md` against the r1 outputs. Neither is a round 2
gate.

**Expected invariant outputs — round 2.**

- `gs_sites_354_r2.out`: `manuscript .tex files: 35`;
  `g_s = <non-backslash, non-space> hits in the manuscript: 8 over 5 files` — the
  review's figure, reproduced; `g_s = g_dagger hits: 4`;
  `numeric c_star assignments in the manuscript: 2`, both `chapters/ch17-agenda.tex`
  L580 and L581. Pins: ch17 `6da033e1db39...` 40850 B; appE `ceee49ea54a5...` 14068 B;
  appD `7344808b4854...` 4650 B; ch13 `3995a0adb2ad...` 17374 B; appH `2facdcda4aee...`
  1886101 B / 12023 CRLF.
- `gs_scan2_354_r2.out`: `hits: 20 over 5 files` (SCAN 1), `hits: 10 over 3 files`
  (SCAN 2), `hits: 4` (SCAN 3), `hits: 3` (SCAN 4),
  `all six MAJOR-1 sites appear in SCAN 1`, `SCAN 1 sites beyond the six: 14`,
  `SCAN 1 FAILURES: 0`, `GS SCAN2 PASS`.
- `gs_scan3_354_r2.out`: `hits: 244 over 10 files` (SCAN 5), `hits: 12 over 5 files`
  (SCAN 6), `SCAN 5 hits inside the g_s / kappa_IR domain: 3`,
  `SCAN 5 hits OUTSIDE that domain ...: 241`, then `SCAN3 FAILURES: 1` and
  `GS SCAN3 FAIL` — **the disclosed mis-specified test above**. The three decision
  tests that matter all pass: `exactly 3 manuscript lines write a 2pi factor inside
  the g_s/kappa_IR domain (found 3)`, `all 3 in-domain 2pi lines mention kappa_IR`,
  `at least one 2pi line lies outside the domain ... (found 241)`.
- `gs_sites_complete_354_r2.out`: `CLASS A total: 8 sites in 4 files`;
  `CLASS A has 8 sites (the review names 6; appD L42 and appD L94 are additional and
  were found by this scan)`; `eq:gap-H is 155 B / sha1 9f13fe9f... and contains
  g_s=c_\star\,\kappa_{\mathrm{IR}}`; `exhaustive 2pi scan restricted to the g_s /
  kappa_IR domain: 3 hits`; `the 3 in-domain 2pi lines are exactly CLASS C`;
  `exactly 2 numeric c_star assignments (found 2)`; `both are ch17 L580-L581, i.e. the
  false claim itself`; `FILES READ: 35`; `GS SITES COMPLETE FAILURES: 0`;
  `GS SITES COMPLETE PASS`.
- `payload_identity_354_r2.py` (with `proposal-r2.md` as the argument):
  `OLD1   117 B`, `NEW1   212 B`, `OLD2    61 B`, `NEW2    73 B`;
  `PRE chapters/ch17-agenda.tex  40850 B  sha1 6da033e1db39ac3b0a5363af4c6d7b52ae972359`;
  `OFFSETS in PRE: OLD1 at byte 28921, OLD2 at byte 40679`;
  `OLD1 starts on line 580, OLD2 starts on line 808`;
  `POST re-derived by slicing: 40957 B  sha1 6437b15a88b238c3d1fd60528e7f54d7524be3c5`;
  `re-derived POST is byte-identical to the saved candidate`; `delta is +107 B`;
  `eq:gap-H byte-identical at 155 B / 9f13fe9f...`;
  `proposal-r1.md: 48384 B  sha1 0582f4e04b0c95ed4a384b667791b3b9a3476139`;
  `fenced ```latex blocks: 6`; then for `proposal-r2.md` the same six block lengths
  and sha1s, and `PAYLOAD IDENTITY FAILURES: 0` / `PAYLOAD IDENTITY PASS`.
  The Part C verdict lines to check are `(Part C ran: yes)`,
  `same number of fenced latex blocks (6 vs 6)`,
  `every r1 (heading, block sha1) pair occurs in r2: ALL MATCH`, and
  `NEW1-core: both sides non-empty before comparing (r1 2, r2 2)`, with the same
  shape for `OLD1` (1, 1), `NEW2` (2, 2) and `OLD2` (1, 1). **If the tally does
  not print `(Part C ran: yes)`, the run is not a pass** - see the vacuous-guard
  disclosure under "Verification scripts".
- `cert_354_r2.py` / `output_cert_354_r2.txt`, compared against the r1 candidate run
  recorded in `output_cert_354_r1.txt`:

| metric | r1 candidate | r2 candidate (re-run) | delta |
|---|---|---|---|
| candidate ch17 hash printed by the kit | `6437b15a...` 40957 B | `6437b15a88b238c3d1fd60528e7f54d7524be3c5` (40957 B) | none |
| pdflatex/bibtex return codes | `[0, 0, 0, 0]` | `[0, 0, 0, 0]` | none |
| undefined citations / references / multiply defined | 0 / 0 / 0 | 0 / 0 / 0 | none |
| bibtex `Warning--` | 0 | 0 | none |
| Overfull \hbox total / above 2.0pt / max | 1 / 0 / 0.245pt | 1 / **0** / 0.245pt | none |
| pages | 734 | 734 | none |
| PDF bytes | 5075316 | 5075316 | none |
| probes | 1 / 1 | 1 / 1 | none |
| `git diff --check` | rc=0, 0 lines | rc=0, 0 lines | none |
| trailing-space control | FIRED (rc=2) | FIRED (rc=2) | none |
| scratch trees removed | True | True | none |
| wall clock | 20.5 s | 20.5 s | none |

  `CERT PASS`. The single Overfull \hbox is pre-existing and identical in both runs;
  the correction adds nothing above the 2pt fail threshold.
- `accounting_354_r2.py`: `ACCOUNTING FAILURES: 0`, `ACCOUNTING PASS`,
  `stray files: NONE`. Its per-file tally is in `output_accounting_354_r2.txt` and is
  deliberately not quoted here.
- Post-run repository state: `chapters/ch17-agenda.tex` re-hashes to
  `6da033e1db39ac3b0a5363af4c6d7b52ae972359`, 40850 B — the PRE pin. `proposal-r1.md`
  re-hashes to `0582f4e04b0c95ed4a384b667791b3b9a3476139`, 48384 B. `review-r1.md`
  re-hashes to `6d9c3cc97f50955ad833a3635e9452008c01c2aa`, 32222 B.

## Decisions Taken

1. **Bundle F-24 and F-13 into one package.** *Unchanged from r1.* They share the
   file, the evidence base, the kind of defect and the single-file manuscript update;
   `reports/ledger.md` L11467 routes them as one item. Rejected: two separate
   packages.

2. **Scope the F-13 universal rather than delete it or name the exception.**
   *Unchanged from r1, and now backed by a MAJOR severity rather than a MINOR.*
   *Chosen:* insert "named above" (+12 B). *Rejected:* deleting the sentence, which
   would remove a true subset claim and lose the appendix self-description convention
   that appA/appB/appC/appF carry. *Rejected:* adding "Appendix E states one,
   `Assumption~\ref{ass:sqrt-mod}`", which would require adjudicating whether appF,
   appG, appH, appI, appJ, appK and appL each introduce a new physical element.
   **The severity revision does not reopen this decision**: the gatekeeper states, and
   I agree, that MAJOR "changes no action because the restrictor is still the right
   repair". Raising the label without raising the edit would be the inverse of the
   closure-by-scope error.

3. **Leave the norm sentence unscoped.** *Unchanged from r1.* The generic "If an
   appendix appears to do so" is the book's discipline and is not the defect.
   Rejected: scoping it too.

4. **Wording of the F-24 replacement — payload unchanged; the *reason* corrected
   (MINOR-1).** *Chosen:* "no value of `c_\star` is fixed in the book".
   *Rejected:* "no value of `c_\star` is adopted anywhere in this manuscript".
   **r1's stated reason was bad and I replace it.** r1 said the variant was rejected
   "because it would introduce a fresh unqualified manuscript-wide universal into the
   very chapter being corrected for one" — but the chosen variant is the same kind of
   unqualified book-wide universal, so that reason distinguishes nothing. The review is
   right. The two reasons that *do* distinguish them:
   (a) `fixed` is the predicate appE and appH themselves use for `c_\star` —
   `chapters/appE-rar-bridge.tex` L250 '\(g_s=c_\star\kappa_{\mathrm{IR}}\) and
   \(c_\star\) fixed by the' and `chapters/appH-microscopic-proofs.tex` L11361
   'Appendix~\ref{app:rar-bridge} with the undetermined factor' — so the chosen wording
   inherits the manuscript's own predicate instead of introducing a new one; `adopted`
   is not a predicate the manuscript uses for `c_\star` anywhere.
   (b) The chosen wording is **exhaustively verified in the POST state** by the same
   scan that establishes F-24: postcheck P2 records 0 numeric `c_\star` assignments
   book-wide in POST against 2 in PRE, both the false claim. The rejected variant was
   dropped before generation and was never POST-tested.
   *Rejected:* a variant that keeps "the values ... both appear", which cannot be made
   true. *Rejected:* deleting the clause with no replacement, which is smaller but
   discloses nothing. **The gatekeeper has now ruled on this** (review-r1.md
   "Recommended disposition": "Prefer the chosen F-24 variant over the deletion
   variant"), so the offer r1 made to regenerate is closed.

5. **Do not bundle F-04, F-15 or F-46.** *Unchanged from r1.* Recorded under
   "Remaining open step".

6. **Do not act on the D / D1 discrepancy.** *Unchanged from r1.* CLAUDE.md hard rule
   1 and `MILESTONE.md` trigger 1 both say "D1"; ch17 L339 says "Problem D". Changing
   it would touch a status-bearing label, which hard rule 2 forbids without author
   approval for that exact change.

7. **Severity of F-13: MAJOR. REVISED in r2 from my r1 MINOR.** *Chosen:* MAJOR, on
   the gatekeeper's reasons (i) and (ii), which I verified myself (appE L4-L10 and
   ch17 L588, both quoted above). *Rejected alternative, with reason:* keeping MINOR.
   I could not sustain it, because its load-bearing premise — that F-13 is a different
   *kind* of error from F-24 — fails once appE's own self-description is read, and
   because keeping it would mean applying one standard to a false self-description in
   ch17 and another to a second false self-description in the same chapter.
   *Also rejected:* adopting the gatekeeper's reason (iii), which does not discriminate
   (F-24's residual is equally live and equally open). **This is a record label on a
   pass-5 finding. It is not a manuscript status, priority or completion
   classification, and no label anywhere was changed.**

8. **Apply the gatekeeper's corrected wording verbatim, and put my measured refinement
   beside it rather than substituting it.** *Chosen:* the review's "Corrected snippet"
   (a) text appears in the Result section as supplied, with the eight-member site list
   and the appE L176-L179 span added and flagged; Claim row 2 uses the review's
   replacement cell. *Rejected alternative:* replacing the supplied wording with my own
   sharper three-class formulation. Rejected because the supplied wording is the
   *required action* and silently substituting my own would hide which text the
   gatekeeper authored; the refinement is additive and is labelled as mine in
   "Response to review-r1" and in Claim rows 15-18.

9. **Do not silently adopt either F-13 severity, and do not edit any severity label
   outside this proposal.** *Chosen:* state the disagreement, give both arguments, say
   which I now think is right and why, and change nothing else. The pass-5 severity
   fields live in `scratch/scan-3a/verify-pass5-major.md`, which is outside my write
   scope; I record the revision here only. *Rejected:* editing the scan report.

10. **Do not re-run the r1 certificate pair, but re-run the candidate certificate.**
    *Chosen:* `cert_354_r2.py` in a separate scratch directory and output file, so
    r2 is self-certifying and the r1 record is not overwritten. *Rejected:* re-running
    `cert_354_r1.py`, which would overwrite `output_cert_354_r1.txt` and destroy the
    r1 evidence record for a result that Part A shows cannot differ. *Rejected:*
    running nothing, which would leave r2's certification resting on r1's record. The
    gatekeeper may demand the full re-run; I will comply.

## Milestone assessment

**M3 / `PRIOR-CLAIM-ERROR`, unchanged.** I read `MILESTONE.md` in full on this task,
so the label is now grounded in the trigger text and not in `run-cycle` alone
(closing r1's MINOR-3). Trigger 3, L17-L18: "Finds that an **already merged or
accepted claim is wrong** (error in a merged paragraph, a sign/factor error, a false
implication). This stops the loop immediately, regardless of other progress." F-24 is
a false implication about the manuscript's own contents inside the chapter that
controls scope and status, so trigger 3 applies to the item.

**How r2 itself should be read.** L24-L25 lists what is *not* a milestone:
"consistency checks, toy-model calculations, **restatements with sharper scope**,
dimensional or sign corrections to non-load-bearing text, bookkeeping." The r2
*revision* — narrowing an over-broad claim in the proposal record — falls inside that
exclusion, and I do not claim milestone status for it. What keeps the item at M3 is
the manuscript correction it wraps, which was already accepted. The new measurements
in r2 (Claims 15-18) are evidence about the manuscript, not new derivations, and none
of them triggers 1, 2, 4 or 5: no remaining step is derived, no class of routes is
ruled out, no status/priority/completion change is proposed, and no structural change
to the NAMCG core is proposed.

No other trigger applies. Trigger 3's "stops the loop immediately" is the orchestrator's
to act on, not mine.

## Status-label recommendation

**None. No label change is proposed and none was made.**

The critical-path list was re-derived from the agenda chapter in r1 and is unchanged:
8 critical-path (B, C, D, A, E, F, G, N) and 3 optional (H, I, J), consistent with
CLAUDE.md hard rule 1. Neither defect touches a problem entry, a status line, a
priority or a completion classification.

Measured in r1 and carried: inside `chapters/ch17-agenda.tex` the byte counts of the
label strings are identical PRE and POST — `OPEN` 16/16, `CRITICAL PATH` 11/11,
`PROGRAMME CONDITIONAL` 2/2, `COMPLETION` 0/0, `Status:` 0/0, `Priority:` 0/0,
`Completion:` 0/0 — and the gatekeeper's independent whole-chapter census on this
review extends it to `assumption` 15/15, `Assumption` 34/34, `hypothesis` 3/3,
`criterion` 6/6, `scope` 24/24, `\label` 18/18, `\eqref` 27/27, `\cite` 1/1, with
only `\ref{` moving 95 -> 96. **r2 changes none of this**, because r2 changes no
manuscript byte: the payload is byte-identical and the chapter is still at its PRE pin.
I did not recount the problem-ledger appendix in r2 and make no claim about it.

The F-13 severity revision is **not** a status-label change. It is a severity label on
a pass-5 finding in a scratch report, and I changed nothing outside this proposal.

## Author decision needed

**None.** In particular, the write-scope question that blocks proposal 353 **does not
arise here**, and I have not narrowed anything in anticipation of it: postcheck P5
measures that the only file in the compiled book that differs is
`chapters/ch17-agenda.tex`, and the r2 certificate re-confirms
`git diff --check rc=0, 0 lines` on the out-of-repo copy. The integrator can apply
this package inside the existing `chapters/` write scope.

## Remaining open step

For the two findings in this package: **nothing.** Both corrections are complete,
certified and ready for integration; the round 2 record correction is complete.

Recorded as open, not acted on:

1. **The residual tension F-13 exposes — now MAJOR, so this is the substantive residue
   of the package.** ch17's own rule, L810-L811 - 'do so, the hypothesis belongs in
   the main text or it does not' / 'belong in the book.' says a new physical hypothesis
   in an appendix belongs in the main text. `ass:sqrt-mod` is in appE. This package
   scopes the descriptive claim so the chapter no longer denies it, but it does
   **not** resolve whether the assumption should be moved, re-scoped, or left where it
   is. Resolving that would move or restate an assumption, which is outside an M3
   wording correction. **Routing candidate, and the gatekeeper ranks it first among
   the avenues that could favour the infrared / full-GR derivation.** Round 2 supplies
   one measured input to it: appE L176-L181 localises the obstacle inside the
   manuscript (no boundary geometry defines `\kappa_{\mathrm{IR}}`; both it and the
   order-one factor "are part of Problem~H"), and appH L11357-L11358 names the same
   work as the Problem H missing step.
2. **appD carries no self-description sentence** of the kind appA, appB, appC and appF
   carry. The scoped universal is supported for appD by scan rather than by a
   self-description. A separate change would be needed.
3. **ch17 L804-L805 places appB "at the thickness used in Chapter~6"** while appB L5
   says "Chapters~6, 11, and~12". Incomplete, not false. Not acted on.
4. **Three ch17 MINOR findings from pass 5 remain unverified and unbundled:** F-04,
   F-15, F-46. **Routing candidates for the orchestrator.**
5. **The verify report's appH citations are stale by +10 past PRE L4469.** Any future
   package citing appH must re-anchor on content. **The gatekeeper asks that this be
   recorded in the ledger so no later package re-anchors on L11350-L11352.** I cannot
   write to `reports/`; the request is routed to the integrator or orchestrator.
6. **`scratch/scan-3a/verify-pass5-major.md`'s `c_\star` occurrence list is internally
   inconsistent** ("8 occurrences in 3 files" over 7 listed lines, because appE L250
   carries two). Same routing.

### Avenues that could still favour the infrared / full-GR derivation, ranked

Per the 2026-11-20 directive. None originates in this package; none is a defect of it.
Ranked derivation-first: avenues whose exploration could yield positive
derivation-grade data for a named missing step come first; avenues whose only
plausible outcome is a further no-go go last and are not proposed while anything
positive-aimed is open.

- **(1, positive-aimed) Routing item 1 above: settle whether `ass:sqrt-mod` moves to
  the main text, is restated in ch17, or stays in appE under an explicit scope
  qualifier.** This is the only live logical tension the package exposes, it sits
  inside the Problem H criterion chain, and appH L11359-L11363 already names the
  concrete work. Round 2's measured input is that the obstacle is localised in the
  manuscript itself (appE L176-L181, appH L11357-L11358), so the work is bounded:
  supply a boundary geometry defining `\kappa_{\mathrm{IR}}`, or otherwise fix the
  ratio. That is a derivation-grade target statement, not a derivation.
- **(2, positive-aimed, upstream and gating) Problem B, fixed-volume stationarity.**
  CLAUDE.md's derivation-first priority and the ledger both put B ahead of dependent
  edges. Nothing in this package touches it. Per the directive, attack the gating
  problem before running further edges on dependent ones.
- **(3) The Problem H missing step itself** (appH L11352-L11363): construct the
  regulated modular operator for a weak-field causal diamond containing a baryonic
  source, derive `\(\Delta k(g_{\mathrm N},\kappa_{\mathrm{IR}})\)` and its spectral
  weight, and fix the `g_s`-to-`\kappa_{\mathrm{IR}}` normalization independently of
  galaxy data. This is the step item 1's residue feeds into.
- **(4, lowest, no-go-shaped) Extending the `g_s`/`\kappa_{\mathrm{IR}}` classification
  to a wider class of backgrounds or sectors.** Its only plausible outcome is the same
  classification in a further named class. **Recorded at the bottom and not proposed
  as the next package**, per the directive. Round 2's Classes A-F are complete for the
  current manuscript at the current scope; widening them would sharpen a statistic of
  an object the integrated text already records as carrying no data for the target.

## Special instructions for the gatekeeper

**Scope limits — what must not be asserted.**

- Do not assert that either correction changes a completion criterion, a scope
  statement, an assumption, a definition or a bridge axiom. It changes none.
  `eq:gap-H` is byte-identical (155 B, sha1 `9f13fe9f...`), re-measured on this task.
- Do not assert that round 2 changed any manuscript byte. It did not; the payload is
  byte-identical and the chapter is at its PRE pin.
- Do not assert that the F-13 fix narrows the book's discipline. The norm sentence at
  ch17 L809-L811 is byte-identical and remains generic.
- Do not assert that appE through appL are free of new physical elements. The scoped
  sentence says nothing about them.
- Do not assert that `c_\star` has been computed, that Problem H advanced, or that
  `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)` is fixed. appE L179-L180 says the opposite.
- Do not read my F-13 severity revision as a status-label change. It is not one, and
  no label anywhere was touched.
- Do not read Claim 15 or the Class F quotation as a derivation. It is a verbatim
  quotation of a rule the manuscript already states.

**What to re-check, in the order I would check it.**

1. **The payload identity first**, because everything else depends on it:
   `payload_identity_354_r2.py proposals/354-ch17-self-description-accuracy/proposal-r2.md`.
   Check `PAYLOAD IDENTITY FAILURES: 0`, the four payload lengths/hashes, the PRE and
   POST pins, `OFFSETS in PRE: OLD1 at byte 28921, OLD2 at byte 40679`, and the Part C
   lines `same number of fenced latex blocks (6 vs 6)` and `ALL MATCH`. **Do not
   extract the payload span by first-occurrence search**: `and not from galaxy data`
   occurs 5 times in `proposal-r1.md`, the first at md offset 7769, which is 10694
   bytes before the first payload block at 18463.
2. **`gs_sites_complete_354_r2.py`** — the definitive classification. It asserts every
   quote as an exact substring against a live line over all 35 manuscript files, so a
   mis-quoted line fails. Check `GS SITES COMPLETE PASS`, `CLASS A total: 8 sites in 4
   files`, and `the 3 in-domain 2pi lines are exactly CLASS C`.
3. **My verification of the six MAJOR-1 sites.** I was instructed to measure before
   applying. I did; the gatekeeper is right on all six. Check the table under "MAJOR-1:
   I verified the six sites" against `gs_sites_354_r2.out` Part 1. **Check my five
   quote-anchor corrections too** (appD L19 vs L20, appD L64 vs L65, ch13 L279-L280 vs
   L281, appE L183 vs L184, appE L176-L179 vs L177-L178). If any is wrong I want to
   know, but none of them touches MAJOR-1's substance and I applied the correction
   regardless.
4. **The two sites the review does not name** — appD L42 and appD L94 — and the claim
   that they are fixings of `g_s`, not merely mentions. appD L94 is a Python default
   argument inside a `lstlisting` (L74-L96) with `G_DAGGER = 1.20e-10` at L77. If you
   judge a code default argument not to be a manuscript "fixing", say so and I will
   drop it from the list; the narrowed claim does not depend on the count 8 versus 6.
5. **The disclosed FAIL in `gs_scan3_354_r2.out`.** Confirm you agree it is a
   mis-specified test of mine and not a scan defect, and confirm that leaving the
   failing record in place rather than editing the script was the right call.
6. **Claim 15 / Class F**: ch17 L592-L596. Verify verbatim, and verify that it is
   inside the Problem H criterion paragraph and not somewhere else. Neither review
   records it; if it is wrong the narrowed claim loses its strongest internal support,
   though it does not lose appE L185-L186.
7. **The F-13 severity.** I now file MAJOR and I withdraw my MINOR. Weigh my rejection
   of the gatekeeper's reason (iii) — that it does not discriminate, because F-24's
   residual is equally live and equally open. If you think (iii) does discriminate,
   tell me and I will record the disagreement rather than adopt the label silently.
8. **MINOR-2's byte figures.** The review says the displayed block is 143 B / 238 B; I
   measure 142 B / 236 B as stored in this LF markdown file and 143 B / 238 B
   CRLF-normalised. Confirm which convention you used, so the record is unambiguous.
9. **The r1 certificate pair.** I re-ran the candidate certificate only
   (`cert_354_r2.py`, separate scratch and output file). If you want `cert_354_r1.py`
   and `cert_354_r1_baseline.py` re-run as well, say so; I declined only because the
   first would overwrite the r1 record, and Part A shows its input is unchanged.
10. **`proposal-r1.md` and `review-r1.md` must still be byte-identical.** Re-hash
    both: `0582f4e04b0c95ed4a384b667791b3b9a3476139` / 48384 B and
    `6d9c3cc97f50955ad833a3635e9452008c01c2aa` / 32222 B.