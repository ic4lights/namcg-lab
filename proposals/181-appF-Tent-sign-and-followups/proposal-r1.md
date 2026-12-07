# Proposal 181-appF-Tent-sign-and-followups, round 1

## Result

1. **N1 is a real sign error (M3 candidate).** Appendix `app:field-eq`, `eq:appF-Tent` (appF L37-43), defines
   `T^ent = -(2/sqrt(-g)) dU_ent/dg^{mu nu}`. The book's stress convention, `eq:T-def` (ch02 L177), varies an
   *action*. Chapter 11, `eq:Tent-var` (ch11 L66), applies it to `S_ent[g] = -int dt U_ent[g]`. Since `U_ent` is a
   potential energy (Definition `def:Uent`, `lambda` of dimension energy), appF's rule equals **minus** the
   ch11 rule, identically for every functional `U_ent[g]`.
   - The missing `int dt` is not a second error. It only converts the equal-time (3d) functional derivative into
     the spacetime (4d) one.
   - The overall sign is the whole discrepancy, and ch11's sign is the correct one. For a local control
     potential `U = int d^3x sqrt(-g) V`, ch11 gives `T_00 = +V` (positive potential energy, positive energy
     density). appF gives `T_00 = -V`.
   - **Correction.** appF now uses `S_ent[g]` and points to `eq:Tent-var`. A sibling sentence in ch06 that says
     "variation of `U_ent` ... by the same rule as `eq:T-def`" gains the clause "applied to
     `S_ent = -int dt U_ent`".
   - **Downstream.** No other result inherits the sign. `eq:appF-Tent` is cited only at appF L86 and L89, both
     times negatively ("not tested by", "not derived from"). The sign of `rho_ent` in appF and ch13 is set by
     Assumption `ass:track` (`eq:rho-track`), not by the variational sign.
2. **C1 (ch06) and C2 (ch16).** Both are applied. The C1 snippet of review-180-r2 is used verbatim except for its
   first line, which carries the N1 sibling clause.
3. **N9 (appD).** `\cite{McGaugh2016}` is added. The key exists in `bib/namcg.bib`, and the record is
   citecheck-VERIFIED through its DOI on a scratch copy.
4. **N5 (ch02, ch04).** The "ultraviolet note" cannot be identified: there is no bib entry and no other
   repository occurrence. Both sites are reworded so nothing rests on it, and ch02 now states what Chapter 11
   proves: joint conservation, `thm:conservation`.
5. **N3 (appC).** The garbled toy-potential sentence is repaired. It is trivial and was checked against appC
   L84.

N4 and N7 are left out (see Decisions). Nothing closes, and no status label changes.

## Target and status

- **Type.** This is a correction and housekeeping package. It is not a critical-path derivation.
- **Affected problems.**
  - I: Chapter 11 drag, `sec:status-I`.
  - The infrared field equation `eq:appF-NAMCG`, which restates `eq:EFE-total` and `thm:conservation`.
- **Labels.** None change. Problem I is OPEN / OPTIONAL / PROGRAMME CONDITIONAL in the ledger, as recorded by
  review-180-r2. The critical-path set of the current Chapter 17 criterion (ch17 L696-735) is A, B, C, D1, E, F,
  G-derived and N, and it is untouched.
- **Classification.**
  - N1 corrects a merged equation's sign (M3 candidate).
  - C1 corrects a claim (same PRIOR-CLAIM-ERROR family as items 178 and 180).
  - C2, N9, N5 and N3 are housekeeping.
  - No DERIVED or PROGRAMME-CONDITIONAL output.

## Source reading

The reading was digest + targeted reads. It was not a full scan, and none was needed: no definition,
assumption, scope or status passage changes. `eq:appF-Tent` is a summary restatement. The full-scan record for
the surrounding text is scratch/gk180/scan-T5.md (29/29 files, item-180 POST state).

Read in full:
- appF (whole file);
- ch11 L1-145 and L160-240 (`eq:T-total-def`, `eq:Tent-var`, `thm:conservation`, `eq:Tent-split`,
  `eq:four-force` with `L_ent = -U_ent`);
- ch06 L280-352 (`def:Uent`, C1 site);
- ch02 L160-185 (`eq:T-def`) and L478-492;
- ch04 L52-68 and L268-282;
- ch13 L140-240 (`eq:rho-ent`, `eq:poisson`, `ass:track`);
- ch16 L150-165;
- appD L8-20;
- appC L20-35 and L80-110;
- ch08 L404-411 and ch09 L248-260 (N4 triage);
- bib entry McGaugh2016.

`label_index`:
- `eq:Tent-var` is defined at ch11:66 and used at ch04:276.
- `eq:appF-Tent` is defined at appF:37 and used at appF:86 and appF:89.

`eq:T-def` is used at ch02:177 (def), ch06:349, ch07:143 and ch11:45, found by grep. No `rho_ent` sign claim
was found outside appF/ch13.

## Research and reasoning

### N1 derivation

**Conventions.** The signature is (-,+,+,+). `eq:T-def` reads `T_{mu nu} = -(2/sqrt(-g)) dS_m/dg^{mu nu}`, with
`S_m` an action.

- **`U_ent` is a potential energy.** `eq:Uent-def` reads `U_ent = -lambda I(A:B)`, with `lambda > 0` of
  dimension energy and `I` dimensionless. ch06 L303-305 calls it the "potential", and ch11 `eq:four-force` uses
  the Lagrangian `L_ent = -U_ent`. The action of a potential is therefore `S_ent = int dt L_ent = -int dt U_ent`,
  which is `eq:Tent-var`.
- **appF's rule differs by exactly a sign.** appF writes `-(2/sqrt(-g)) dU_ent/dg^{mu nu}`. Read as a
  spacetime density, that is `-(2/sqrt(-g)) d(int dt U_ent)/dg^{mu nu}(x)` = `+(2/sqrt(-g)) dS_ent/dg^{mu nu}`
  = `-T^ent(ch11)`. Read as an equal-time derivative of the instantaneous `U_ent(t)`, it gives the same thing:
  with time discretised, `S = -sum_k dt U_k`, so `(1/dt) dS/dg_k = -dU_k/dg_k`. `int dt` therefore converts a
  3-density into a 4-density and changes nothing else.
- **Which sign is physical.** Take a local control potential `U = int d^3x sqrt(-g) V`, so that
  `int dt U = int d^4x sqrt(-g) V`. With `d sqrt(-g)/dg^{mu nu} = -(1/2) sqrt(-g) g_{mu nu}`:
  - the ch11 rule gives `T_{mu nu} = -V g_{mu nu}` and `T_00 = +V`, which is the standard scalar-potential
    stress (positive potential energy means positive energy density);
  - the appF rule gives `T_00 = -V`.

  ch11 is therefore consistent with `eq:T-def` applied to the matter Lagrangian convention, and appF is not.
- **Is a "U = Lagrangian" reading available?** No. appF writes `U_ent[I(A:B)]`, which is
  explicitly `def:Uent`'s potential (a function of `I(A:B)`). appF defines no other `U`. The only consistent
  reading of the present text is the sign error.
- **Not a convention difference.** Both chapters claim the same `eq:T-def` rule (ch02 L182-184: "The same
  definition will be used in Chapter 11 for the entropic contribution ... with `S_m` replaced by the
  entanglement functional"), and only ch11 implements it. For non-local `U_ent[g]`, where the metric enters
  through the regions and modular Hamiltonians (ch11 L74-78), the two rules still differ by an overall sign by
  linearity (script TEST2).

### N1 downstream check

- **appF L44-58.** `eq:appF-cons` and the rev/irrev split are sign-insensitive.
- **`eq:appF-NAMCG`.** It adds `T^ent` with `+`. With the corrected sign this matches ch11 `eq:T-total-def`.
  With the PRE sign, appF's `T^ent` was `-` ch11's, so the PRE appF equation silently disagreed with
  `eq:EFE-total`.
- **`eq:appF-Poisson`, `rho_ent = T_00^{ent,rev}`.** Its sign is never derived from the variational sign. ch13
  L182-204 and `ass:track` supply `rho_ent` through `eq:rho-track`, with `mu_ent` an assumed interpolating
  function. Neither appF L71-74 nor ch13 asserts `rho_ent >= 0` from `U_ent <= 0`. Nothing downstream changes.
- **Other sites.**
  - appF L86 and L89 cite `eq:appF-Tent` only to say what is *not* tested or derived. They are unchanged.
  - ch04 L276 cites `eq:Tent-var` and was already correct.
  - ch11 L9-10 (learning outcome "obtain `T^ent` by metric variation of `U_ent`") is informal and is resolved by
    `eq:Tent-var` four lines into the section. It is left alone.
  - ch02 L182-184 is correct as written.
  - ch06 L347-349 ("A covariant variation of `U_ent` ... defines a tensor `T^ent` by the same rule as
    `eq:T-def`") is the textual root of appF's error, because applying `eq:T-def` to `U_ent` itself gives appF's
    sign. It gets the clause.

### C1, C2, N9, N5, N3 evidence

- **C1.** `thm:conservation` (ch11 L115-138) concludes `nabla^mu(T^matter + T^tensor + T^ent) = 0` and states
  "Separate conservation of any one summand is not implied." The old ch06 sentence framed
  `nabla^mu T^ent_{mu nu} = 0` as the calculation "reserved for Chapter 11". The snippet now states exactly the
  joint result. Checked accurate against the current ch11 text.
- **C2.** The ch16 L159-164 body tests whether an extra acceleration can be written with `thm:conservation`
  intact, which is the joint reading. The old heading ("Non-conservation of the extra stress") implied
  separate conservation. The heading is replaced with the requested wording.
- **N9.**
  - appD L13-14 names the published RAR interpolator of McGaugh, Lelli & Schombert (2016) without `\cite`. Key
    `McGaugh2016` (bib L45) has authors McGaugh, Lelli, Schombert; title "The Radial Acceleration Relation in
    Rotationally Supported Galaxies"; PRL 117, 201101 (2016). ch13 L282 and appE L61 already cite it for the
    same interpolator.
  - `citecheck` on the repository entry returns `NO-IDENTIFIER` (the entry has no DOI field). A scratch copy
    with `doi = {10.1103/PhysRevLett.117.201101}` returns `VERIFIED doi ok`.
  - No bib edit is proposed. Adding the DOI field is optional and left to the author or integrator, since the
    entry is already in use.
- **N5.**
  - "Ultraviolet note" occurs only at ch02:490 and ch04:60. There is no bib entry, no `\cite`, and no
    definition of the note elsewhere. The book refers to the author's "source notes" generically and never
    cites them.
  - "Theorem 2 in the ultraviolet note" is unverifiable. No citation is invented.
  - ch02 overstated ch11: it said ch11 makes precise the remark that the variation "is not free to point in an
    arbitrary non-conservative direction". ch11 proves only joint conservation under the hypotheses of
    `thm:conservation`. The new text says exactly that.
  - At ch04, the attribution clause is dropped. Repair I is still attributed to the source notes at ch04 L116
    (Definition title), so no provenance is lost.
- **N3.** appC L102-104 read "`U_N=-\Geff`-less toy potential `-G_toy M mu/d`" (garbled). appC L84
  (`E_mech = (1/2) mu v^2 - G_toy M mu/d`) and L26 fix `U_N = -G_toy M mu/d`. The repaired sentence is: "minus
  the gradient of the toy potential `U_N = -G_toy M mu/d`".

### Literature

The only external record is McGaugh2016, DOI 10.1103/PhysRevLett.117.201101, verified through citecheck on a
scratch copy. No other citation is added.

## Claim classification

- **Established identity.**
  - appF PRE `eq:appF-Tent` equals minus ch11 `eq:Tent-var` for every `U_ent[g]` (linearity; TEST2).
  - The `int dt` only converts densities (TEST3).
  - The ch11 sign gives `T_00 = +V` for a local positive potential, and appF PRE gives `-V` (TEST1).
- **Established (textual).**
  - No downstream claim depends on appF's sign. The `rho_ent` sign comes from `ass:track` and `eq:rho-track`.
  - `thm:conservation` gives only joint conservation (C1, C2, N5a).
  - The "ultraviolet note" is unidentifiable in the repository (N5).
  - McGaugh2016 matches the appD attribution (N9).
  - The appC toy potential is `-G_toy M mu/d` (N3).
- **Input / conjecture / unresolved.** None is introduced. Whether `T^ent_{00}` from a genuine metric variation
  of the mutual-information functional is positive (dark-matter-like) is unresolved. It is set by `ass:track`,
  not derived, and this package does not change that.

## Proposed changes

All edits are exactly-once byte replacements (`edits181_r1_data.py`, applied by `edit181_r1.py`). All files are
CRLF, ASCII, without BOM. "Kept" means every other byte of the file.

### 1. chapters/appF-field-equation.tex (N1)

- **Anchor.** PRE L38-43 inside `eq:appF-Tent`. The label line and `\begin{equation}` are kept.
- **Text before.** "The extra source is" (L35) is kept.

Old:
```latex
  T_{\mu\nu}^{\mathrm{ent}}
  =-\frac{2}{\sqrt{-g}}
   \frac{\delta U_{\mathrm{ent}}[I(A:B)]}{\delta g^{\mu\nu}}
  =T_{\mu\nu}^{\mathrm{ent,rev}}
   +T_{\mu\nu}^{\mathrm{ent,irrev}}.
\end{equation}
```
New:
```latex
  T_{\mu\nu}^{\mathrm{ent}}
  =-\frac{2}{\sqrt{-g}}
   \frac{\delta S_{\mathrm{ent}}[g]}{\delta g^{\mu\nu}}
  =T_{\mu\nu}^{\mathrm{ent,rev}}
   +T_{\mu\nu}^{\mathrm{ent,irrev}},
\end{equation}
with \(S_{\mathrm{ent}}[g]=-\int\mathrm{d}t\,U_{\mathrm{ent}}[g]\) as
in~\eqref{eq:Tent-var}.
```

### 2. chapters/ch06-entanglement-equilibrium.tex (C1 + N1 sibling)

- **Anchor.** PRE L349-351.
- **Kept.** L346-348 ("The conservation question is already visible. ... defines a tensor").

Old:
```latex
\(\Tent_{\mu\nu}\) by the same rule as~\eqref{eq:T-def}. Whether
\(\nabla^\mu\Tent_{\mu\nu}=0\) holds on shell is not automatic from
the sign of \(\lambda\). It is a calculation, reserved for Chapter~11.
```
New. The first three lines are the N1 sibling clause; the rest is the review-180-r2 snippet verbatim.
```latex
\(\Tent_{\mu\nu}\) by the same rule as~\eqref{eq:T-def}, applied to
\(S_{\mathrm{ent}}=-\int\mathrm{d}t\,U_{\mathrm{ent}}\) as
in~\eqref{eq:Tent-var}. Whether
\(\Tent_{\mu\nu}\) enters a conserved total stress is not automatic
from the sign of \(\lambda\). Theorem~\ref{thm:conservation} gives
only joint conservation with the matter and tensor stresses, not
\(\nabla^\mu\Tent_{\mu\nu}=0\) separately.
```

### 3. chapters/ch16-falsifiers.tex (C2)

- **Anchor.** PRE L158, the heading only. The body L159-164 is kept.

Old: `\paragraph{Non-conservation of the extra stress.}`

New: `\paragraph{Extra stress outside a conserved total.}`

### 4. chapters/appD-empirical.tex (N9)

- **Anchor.** PRE L14.

Old:
```latex
McGaugh, Lelli \& Schombert (2016). Appendix~\ref{app:status}
```
New:
```latex
McGaugh, Lelli \& Schombert (2016)~\cite{McGaugh2016}.
Appendix~\ref{app:status}
```

### 5. chapters/ch02-preliminaries.tex (N5a)

- **Anchor.** PRE L489-491.
- **Kept.** The preceding sentence ("Because \(I(A:B)\) is built from ... non-conservative direction.").

Old:
```latex
Making this remark precise is the content of
Theorem~2 in the ultraviolet note, rewritten as a textbook proof in
Chapter~11.
```
New:
```latex
Chapter~\ref{ch:conservation} makes this remark precise only in
part: under its hypotheses, Theorem~\ref{thm:conservation} gives
joint conservation of the total stress, not separate conservation
of the entropic stress.
```

### 6. chapters/ch04-vierbein-emergence.tex (N5b)

- **Anchor.** PRE L60. `eq:polar` follows unchanged.

Old: `Write the field in polar form, as in the ultraviolet note,`

New: `Write the field in polar form,`

### 7. chapters/appC-integrator.tex (N3)

- **Anchor.** PRE L102-104.

Old:
```latex
because the Newtonian force is minus the gradient of
\(U_{\mathrm{N}}=-\Geff\)-less toy potential
\(-G_{\mathrm{toy}}M\mu/d\). Therefore
```
New:
```latex
because the Newtonian force is minus the gradient of the toy
potential \(U_{\mathrm{N}}=-G_{\mathrm{toy}}M\mu/d\). Therefore
```

### Stale passages elsewhere

Each of these was checked and left unchanged on purpose:
- ch11 L9-10, the learning outcome;
- ch02 L182-184;
- ch04 L276;
- ch10 L340-341 ("It does not conserve `T^ent`", a negation that review-180 recorded as harmless);
- the hard-coded "Chapter~11" at appF L44, recorded in the hard-coded-number family for a later sweep.

### Labels and citations

- **Labels verified, each defined once (make181):**
  - `eq:Tent-var` (ch11:66);
  - `eq:T-def` (ch02:177);
  - `thm:conservation` (ch11:116);
  - `ch:conservation` (ch11:2);
  - `app:status` (appH).
- **Labels.** No new or duplicate labels.
- **Citations.** The single cite key, `McGaugh2016`, is present in `bib/namcg.bib`.

### PRE / POST (sha1 / bytes)

| file | working-tree state | PRE sha1 / B | POST sha1 / B | spliced file |
|---|---|---|---|---|
| chapters/appF-field-equation.tex | modified vs HEAD (item 178, uncommitted) | ccbc82a191eb9d8798be13390f9cb631c7e58624 / 3333 | 383f4b7466d0b045743eefee9c26716a92f0c0ac / 3424 | appF-field-equation-spliced-r1.tex |
| chapters/ch06-entanglement-equilibrium.tex | modified (item 180 POST) | 693d82a1fe35cdf7d7b74c14e2476848246f9506 / 20182 | b16db838b69c2a9f1a163b7308db940ad5c42a3d / 20384 | ch06-entanglement-equilibrium-spliced-r1.tex |
| chapters/ch16-falsifiers.tex | = HEAD | 81b2f23ed40d57bb478c0c021065f8afd3c8e0cb / 16832 | b33a575f0930ab471d011042f56c497c670e3d9a / 16834 | ch16-falsifiers-spliced-r1.tex |
| chapters/appD-empirical.tex | = HEAD | 56f36208934f5ec06816b43c4ce7a7a250e4cf2b / 4630 | 7344808b485414f351c10c62a498e84ffe5d6153 / 4650 | appD-empirical-spliced-r1.tex |
| chapters/ch02-preliminaries.tex | modified (item 180 POST) | b009e50e31263479452dde65434c37eaa74e239b / 23627 | 955f856bd76c6f7074f9864737bdaf482a02a7e3 / 23722 | ch02-preliminaries-spliced-r1.tex |
| chapters/ch04-vierbein-emergence.tex | modified (item 178, uncommitted) | c17edefd44ad2e8b07d4ac2388d3401071231411 / 19956 | 8900666d5e0f35f59fab493ae64da8e7884b6f11 / 19928 | ch04-vierbein-emergence-spliced-r1.tex |
| chapters/appC-integrator.tex | modified (item 180 POST) | 0a88b1f183299d732528804a08aa2fb1cd91aeb8 / 7901 | 30d779bf2bb694bce81961c855925148b2e26da3 / 7888 | appC-integrator-spliced-r1.tex |

- **Item 178 and the appF edit.** Item 178's appF diff touches only the chapter title (L1) and the one-line
  summary (L92-96). Both are disjoint from the N1 site.
- **Not touched.** `chapters/appH-microscopic-proofs.tex` and `bib/`.

## Verification scripts

All scripts are in `proposals/181-appF-Tent-sign-and-followups/`. Run them from the repository root.

| script | checks | output file |
|---|---|---|
| `check_n1_sign.py` | sympy. TEST1: general symmetric inverse metric, `d sqrt(-g)/dg^{mn} = -(1/2) sqrt(-g) g_mn` identity at eta; ch11 rule `T00 = +V`, appF PRE rule `T00 = -V`. TEST2: arbitrary functional, `T_appF + T_ch11 = 0`. TEST3: discretised `int dt`. | `check_n1_sign.out` |
| `edits181_r1_data.py` | OLD/NEW raw-string table and STALE tokens | none |
| `edit181_r1.py` | PRE pins (sha1 + bytes); `pk.replace_once` per edit; stale-text controls (each token must be present in PRE, so the control has teeth, and absent in POST); CRLF/BOM checks; writes spliced files | `edit181-r1.out` |
| `make181.py` | see below | `make181-r1.out` |
| `fix_make181.py` | one-shot backslash repair of `make181.py` after a heredoc ate escapes. The current `make181.py` is the repaired version. Historical, not needed to re-run. | none |

`make181.py` checks:
- kit `check_payload` on all 7 NEW blocks, with every positive control: 141 CTRL-FIRED, 0 DEAD;
- kit `escape_survival`;
- raw-string survival. All 12 backslash literals are r-strings with source == value. The positive control is
  that the non-raw reading of the N1 block turns `\frac` into a formfeed.
- `\ref`, `\eqref` and `\cite` resolution over all POST files, with injected unknown-label and unknown-cite
  controls;
- the used labels are each defined exactly once;
- status vocabulary counts unchanged PRE->POST, with an injected-OPEN control;
- the spliced files equal the recomputed POST bytes.

`cert181-r1.out` is produced by `payload_kit.py cert` (out-of-repo full book, all 7 spliced files).

### Reproduction pack

```
python proposals/181-appF-Tent-sign-and-followups/check_n1_sign.py
  -> T00 (ch11 eq:Tent-var rule) = V ; T00 (appF PRE rule) = -V ; TEST1/2/3 PASS
  -> "N1 VERDICT: appF PRE eq:appF-Tent = -(ch11 eq:Tent-var); sign error in appF"
python proposals/181-appF-Tent-sign-and-followups/edit181_r1.py
  -> 9 STALE-CTRL lines, 7 PRE/POST lines as in the table, "EDIT181 OK"
python proposals/181-appF-Tent-sign-and-followups/make181.py
  -> payload guards: CLEAN (x7); escape_survival: CLEAN (x7); 141 CTRL-FIRED, 0 DEAD;
     "STATUS vocabulary counts unchanged PRE->POST in all 7 files"; "MAKE181 OK"
python scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/appF-field-equation.tex=proposals/181-appF-Tent-sign-and-followups/appF-field-equation-spliced-r1.tex \
  chapters/ch06-entanglement-equilibrium.tex=proposals/181-appF-Tent-sign-and-followups/ch06-entanglement-equilibrium-spliced-r1.tex \
  chapters/ch16-falsifiers.tex=proposals/181-appF-Tent-sign-and-followups/ch16-falsifiers-spliced-r1.tex \
  chapters/appD-empirical.tex=proposals/181-appF-Tent-sign-and-followups/appD-empirical-spliced-r1.tex \
  chapters/ch02-preliminaries.tex=proposals/181-appF-Tent-sign-and-followups/ch02-preliminaries-spliced-r1.tex \
  chapters/ch04-vierbein-emergence.tex=proposals/181-appF-Tent-sign-and-followups/ch04-vierbein-emergence-spliced-r1.tex \
  chapters/appC-integrator.tex=proposals/181-appF-Tent-sign-and-followups/appC-integrator-spliced-r1.tex \
  --probe "Extra stress outside a conserved total" \
  --probe "joint conservation of the total stress, not separate conservation"
```

Kit lines pasted from the run:
```
payload guards: CLEAN            (each of N1, C1, C2, N9, N5a, N5b, N3)
CTRL-FIRED ... (141 total)       CTRL-DEAD: 0
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 513 pages, 3713968 bytes
probe 'Extra stress outside a conserved total': 1
probe 'joint conservation of the total stress, not separate conservation': 1
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
citecheck (scratch copy with DOI): McGaugh2016  VERIFIED  doi ok
citecheck (bib/namcg.bib as is):  McGaugh2016  NO-IDENTIFIER  not independently verified
```

## Decisions Taken

- **C1 first line extended (deviation from "verbatim").** The review-180-r2 snippet keeps "by the same rule as
  `eq:T-def`" applied to `U_ent`, and that phrase is the textual source of the N1 sign error. Leaving it would
  re-seed the error next to the corrected appF. I added only "applied to `S_ent = -int dt U_ent` as in
  `eq:Tent-var`". The remaining four lines are verbatim.
  - Rejected: verbatim with a separate ch06 edit (same bytes, two anchors on adjacent lines); leaving ch06
    ambiguous.
- **N1 fix form.** Write `delta S_ent[g]` and point to `eq:Tent-var`, as T5 and the orchestrator asked.
  - Rejected: flipping the prefactor to `+2/sqrt(-g) dU/dg`. That would leave the time integral implicit and
    the rule inconsistent in form with `eq:T-def`.
  - The second equality (rev + irrev split) is kept. ch11 `eq:Tent-split` and appF L87-89 already scope the
    irreversible part as phenomenological.
- **N9 bib.** Cite only. Adding a DOI field to the existing entry is not needed for correctness, because the
  record is verified on a scratch copy. That is left out to keep the package minimal and `bib/` untouched.
- **N5.** Reworded, not cited. The note is unidentifiable, and inventing a citation is prohibited.
- **Included N3**, which is trivial and verified.
- **Left out N4.** The fix needs a judgement on how ch09 frames the ghost-freedom of the ECG completion
  (ch09 L248-260), which goes beyond a one-word repair.
- **Left out N7.** The stale gradient-vierbein definitions span ch01, ch02 and ch03 and need a design-level
  sweep.
- **Not done here.** N2, N6, N8, the Problem G off-by-one references, and the hard-coded chapter numbers.

## Milestone assessment

**MILESTONE.md trigger 3 applies in form.** An already merged equation (`eq:appF-Tent`) carries a sign error:
it defines `T^ent` as minus the book's own definition `eq:Tent-var`, so PRE `eq:appF-NAMCG` silently disagreed
with ch11 `eq:EFE-total`.

The impact is limited. appF is a summary appendix ("introduces no new hypothesis"). The only derivations that
use `T^ent` (ch11 `thm:conservation`) use the correct `eq:Tent-var`, and no sign of `rho_ent` is inferred from
appF. The gatekeeper should therefore decide between M3, as an error in a merged defining display of a field-
equation source, and the routine exception for "sign corrections to non-load-bearing text". My assessment is
M3 (trigger 3), low impact. Not a breakthrough. The rest of the package is routine housekeeping.

## Status-label recommendation

- **Current critical-path list** (ch17 L696-735, cross-checked with the scan-T5 record of ch17 statuses): A, B,
  C, D1, E, F, G-derived and N. H, I and J are optional.
- **Affected labels.** None. Problem I (`sec:status-I`) is untouched.

## Author decision needed

None.

## Remaining open step

- **Not closed by this package.** Evaluating `T^ent_{mu nu}` from an actual metric variation of the
  mutual-information functional (its sign and form, including whether `T_00^{ent,rev} >= 0`) remains open. It
  is not derived anywhere. `ass:track` supplies it, and Problem H (interpolator) and Problem I record the gaps.
- **Follow-ups not done.**
  - N4 (ch08 L409-411);
  - N7 (gradient-vierbein definitions);
  - N2, N6, N8;
  - the Problem G n-th-preceding-paragraph references;
  - hard-coded chapter numbers;
  - optionally a DOI field for McGaugh2016;
  - S5 #11 (G label wording), which remains an author item.

## Special instructions for the gatekeeper

- **Re-derive N1 independently.** Confirm:
  - that `eq:T-def` varies an action;
  - that `U_ent` is a potential energy (`def:Uent`, `eq:four-force` with `L_ent = -U_ent`);
  - that appF PRE is minus ch11 for every `U[g]`;
  - that the `int dt` is density bookkeeping only.

  Run `check_n1_sign.py` at off-default inputs if desired: the identities are linear and hold for any `V`.
- **Do not let the text assert:**
  - that `T^ent_00` is positive, or that `rho_ent >= 0` follows from either sign;
  - separate conservation of `T^ent`;
  - that the "ultraviolet note" exists as a citable source.
- **Re-check the C1 first-line deviation** from the review-180-r2 snippet (Decisions Taken).
- **Re-hash the PRE pins** before integrating. ch06, ch02 and appC carry uncommitted item 180, and appF and ch04
  carry uncommitted item 178. Another chain owns appH, and this package does not touch it.
