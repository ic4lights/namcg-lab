# Proposal 177-ch01-ch04-tier-anchor-correction, round 1

## Result

Both ordinal-98 full-scan findings (scan-S5 items 12 and 13; review-174-r2 finding 7; frontier edge
`CORR.ch01-ch04-tier-anchor`) are **confirmed** as M3 prior-claim errors in merged text.

- **ch01 L58-66** calls three results "theorems *inside the framework*". The claim fails at three points:
  - the "explicit formula for \(\Geff\)" does not exist. Theorem `thm:Geff` is a conditional truncated identity and
    "supplies no physical value or sign". ch01's own checklist (L173-183) says the coefficient "is not yet evaluated",
    so the chapter contradicts itself.
  - m_T -> 0 holds only from named hypotheses, including Assumption `ass:EE`.
  - the sentence says that "the entanglement backreaction stress tensor remains covariantly conserved". Theorem
    `thm:conservation` proves conservation only of the **total** stress, and states that "Separate conservation of
    any one summand is not implied". This third defect was found during this re-check; the scan did not name it.
- **ch04 L330-333** says "What the book does derive, contingent on Assumption `ass:lorentzian`, is the dynamics of
  the resulting Lorentzian metric." This conditions the dynamics on one assumption only. The argument for those
  dynamics in fact rests on further named hypotheses: Assumption `ass:EE` enters Theorem `thm:mT`, and \(\Geff\) is
  uncomputed (Problem F). Chapter 17 classifies the relevant results only as closed conditionally
  (`sec:ch17-closed`), and the matrix-derived completion criterion (`sec:ch17-done`) is unmet.

The package swaps each passage for the smallest text that re-anchors it to its correct tier. The new text cites the
actual assumption and theorems, Problem F, the Chapter 17 "closed conditionally" list and completion criterion, and
the problem-ledger appendix. It repeats no fixed critical-problem list. No status, priority or completion label is
touched, and only ch01 and ch04 are edited. The compile certificate passes: 0 undefined references, 0 Overfull
\hbox.

## Target and status

- **Target:** a correction (M3 PRIOR-CLAIM-ERROR) of tier overstatements in `chapters/ch01-geometrogenesis.tex` and
  `chapters/ch04-vierbein-emergence.tex`. It is not a ledger problem. No derivation is claimed.
- **Status sources that the corrected text must match** (all verbatim, current tree):
  - ch17 L21-46, `sec:ch17-closed`, "What is closed conditionally inside the book": "The following are closed
    *as arguments from named hypotheses to named conclusions*. They are not closed as derivations from empty
    premises." The list includes:
    - "\(m_T=0\) from entanglement equilibrium plus Fierz--Pauli (Theorem~\ref{thm:mT})";
    - "The conditional, truncated heat-kernel identity for specified sectors and scheme (Theorem~\ref{thm:Geff});
      physical \(G_{\mathrm{eff}}\) remains open in Problem~F";
    - "Conservation of the total stress (Theorem~\ref{thm:conservation})".
  - ch17 L54-60, `sec:ch17-labels`: "Closed conditionally means proved from named hypotheses to named conclusions;
    it does not remove those hypotheses."
  - ch17 L694-736, `sec:ch17-done`: "The label *Completed infrared derivation (matrix-derived)* applies only if all
    the critical-path problems below are DERIVED." Item 2 requires that "Assumption~\ref{ass:EE} is no longer an
    assumption". Item 6 requires that \(G_{\mathrm{eff}}\) be "computed ... not an input".
  - ch17 status lines:
    - L123 (B): "CRITICAL PATH; OPEN."
    - L140 (C): "CRITICAL PATH; OPEN."
    - L404 (F): "CRITICAL PATH; OPEN. The conditional heat-kernel identity does not compute the physical coupling."
    - L498 (N): "CRITICAL PATH for the matrix-derived label; OPEN."
  - problem-ledger appendix, "Ledger label" lines:
    - `sec:status-B` L1184-1186: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
    - `sec:status-C` L1755-1757: the same.
    - `sec:status-F` L3288-3290: the same, plus "treating \(G_{\mathrm{eff}}\) as an input leaves F OPEN".
    - `sec:status-N` L5171-5173: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
      PROGRAMME CONDITIONAL."
  - No discrepancy was found between ch17 and the ledger on B, C, F or N.
- **Objects referred to by the claims** (each label read in full):
  - Assumption `ass:EE` (ch06 L70-82) is an assumption.
  - Proposition `prop:ward` (ch06 L382-399) holds "Under Assumptions~\ref{ass:EE} and~\ref{ass:dictionary}".
  - Theorem `thm:mT` (ch07 L275-300) has six hypotheses, including item 4, "entanglement equilibrium,
    Assumption~\ref{ass:EE}". It is a conditional theorem.
  - Theorem `thm:Geff` (ch08 L186-213) is "Coefficient map". For specified operators, weights, limits and scheme, it
    gives a truncated identity for \(C_R^E\). It ends: "this identity supplies no physical value or sign until the
    sector data, thresholds, counterterms, and continuation are specified and evaluated". Remark
    `eq:Geff-structure`, L215-228, adds: "The coefficients \(A,B,C\) are undetermined ... Problem~F remains open."
    The physical \(\Geff\) is therefore **open**.
  - Theorem `thm:conservation` (ch11 L115-138) assumes diffeomorphism invariance of \(S_{\mathrm{IR}}\) and takes
    the Einstein equation `eq:EFE-total` as a hypothesis. Its conclusion is conservation of the sum, and it states:
    "Separate conservation of any one summand is not implied." It is a conditional theorem about the **total**
    stress. ch11 `eq:exchange` (L309-316) explicitly permits exchange between matter and \(\Tent\).
- **Classification:** correction only. No completion classification is affected.

## Source reading

Targeted reads; this is not a full scan. I did not use the digest.

- Read in full: `chapters/ch01-geometrogenesis.tex` (388 lines) and `chapters/ch04-vierbein-emergence.tex` (441
  lines).
- ch17 ranges read: L1-80, L115-145, L390-410, L492-502 and L694-750.
- Ledger-label blocks of the problem-ledger appendix read for B, C, F and N.
- Other ranges read:
  - ch06 L60-95 and L375-410;
  - ch07 L265-310;
  - ch08 L175-240;
  - ch11 L1-160, L268-320;
  - appF L1-30;
  - ch13 L176-190 and L246-256.
- Finding sources read: `scratch/gk174/scan-S5.md` items 12-24, review-174-r2 finding 7, and frontier edge
  `CORR.ch01-ch04-tier-anchor`.
- `python scripts/label_index.py thm:conservation` was run. I read the use sites that bear on the claim: appF L5,
  ch13 L182/L251, ch17 L42.
- No file was unreadable.
- Protocol 3(c): the edits reword scope/tier sentences in two chapters. They change no definition, assumption or
  status passage. The gatekeeper decides whether 3(c) applies; this package did not perform a full scan.

## Research and reasoning

### Finding 1 (scan-S5 item 12): ch01 L58-66. CONFIRMED, MAJOR.

Verbatim PRE (ch01 L58-66):

> The later chapters argue that entanglement equilibrium on causal diamonds forces the infrared mass of the symmetric
> trace-free shear mode to vanish, that a heat-kernel expansion supplies an explicit formula for \(\Geff\), and that
> the entanglement backreaction stress tensor remains covariantly conserved.
>
> Those are theorems \emph{inside the framework}. This first chapter does not prove them. ...

The sentence makes three claims. Checked against their sources:

1. **m_T -> 0.**
   - Theorem `thm:mT` exists, but it holds only under six hypotheses. One of them is Assumption `ass:EE`, which is
     load-bearing; ch17 L125 says "Assumption~\ref{ass:EE} is the physical engine of Theorem~\ref{thm:mT}".
   - Calling it a "theorem inside the framework" is defensible only if "framework" includes the assumptions.
   - Chapter 17's vocabulary for this tier is "closed conditionally ... from named hypotheses". It is never "theorem"
     unqualified, and it never says the hypotheses are removed.
   - ch01 itself, at L257-262, already states the conditional tier for the same step ("load-bearing hypothesis",
     "conditional entanglement Ward identity", "derivation from the matrix theory remains open"). L64 is therefore
     also inconsistent with the same chapter.
   - Tier: conditional.
2. **"supplies an explicit formula for \(\Geff\)": false.**
   - Theorem `thm:Geff` is a truncated identity with unspecified sector inputs, and it supplies "no physical value or
     sign".
   - The parameterization `eq:Geff-structure` has undetermined \(A,B,C\).
   - Problem F is OPEN in both sources (ch17 L404; appH L3288).
   - ch01 L176-183 says the same coefficient "is not yet evaluated", so the chapter contradicts itself.
   - Tier: conditional identity; the physical value is open.
3. **"the entanglement backreaction stress tensor remains covariantly conserved": misstates the theorem.**
   - Theorem `thm:conservation` concludes that the **sum** \(T^{\mathrm{matter}}+T^{\mathrm{tensor}}+\Tent\) is
     conserved. It states that separate conservation of any summand is not implied.
   - ch11 `eq:exchange` makes the exchange explicit.
   - The theorem is conditional: it assumes `eq:EFE-total`, whose coefficient \(\Geff\) is open, and diffeomorphism
     invariance of \(S_{\mathrm{ent}}[g]\), which ch11's remark "The real hypothesis" identifies as the real
     hypothesis.
   - ch01's own preview equation `eq:conservation-preview` (L187-194) is correctly the total. Only the L61-62
     wording is wrong.
   - Tier: conditional, for the total stress.

**Correction.**
- Name each object by its label, with its correct tier:
  - Assumption `ass:EE` with Theorem `thm:mT`;
  - Theorem `thm:Geff` as a conditional identity, with the physical \(\Geff\) open in Problem F;
  - Theorem `thm:conservation` for the total stress.
- Replace "Those are theorems" with Chapter 17's own tier wording, "closed conditionally ... proved from named
  hypotheses and do not remove them", pointing to `sec:ch17-closed`.
- The sentences "This first chapter does not prove them ..." are kept verbatim, apart from reflow.

### Finding 2 (scan-S5 item 13): ch04 L330-333. CONFIRMED, MAJOR.

Verbatim PRE (ch04 L330-333):

> A reader looking for a derivation of Lorentzian signature from nothing will not find it in this book. What the book
> does derive, contingent on Assumption~\ref{ass:lorentzian}, is the dynamics of the resulting Lorentzian metric.

**Check.**
- The sentence is not literally unconditional: it conditions on `ass:lorentzian`. It is still materially false.
- It says that, given one assumption, the book **derives** the metric dynamics. The book's argument for the metric
  dynamics uses further hypotheses:
  - `ass:EE`, through Theorem `thm:mT`, item 4;
  - `ass:dictionary`, through `prop:ward`;
  - `ass:nondeg`, `ass:locked-block` and Fierz--Pauli, through `thm:mT`, items 2, 3 and 5;
  - the Einstein equation `eq:EFE-total` taken as a hypothesis, in `thm:conservation`.
- The Einstein--Hilbert coefficient \(\Geff\) is not computed (Problem F OPEN).
- Chapter 17 lists these results only as "closed conditionally", and `sec:ch17-done` withholds the derived label
  while critical-path problems are open.
- Against ch17's definition (L57-60), "derive" is the wrong tier word: "Derived means that the problem's target has
  no remaining assumed premise in the claimed chain". The scan's reading ("unconditional ... while B, C, F, N are
  open") is therefore correct in substance. Precisely, the sentence names one condition where several are required,
  and it uses the derivation tier for a conditionally closed argument.

**Correction.**
- Keep the first sentence verbatim.
- Replace "does derive ... is the dynamics" with "develops ... is an argument for the dynamics".
- State that the argument is closed only conditionally, from further named hypotheses such as `ass:EE`
  (`sec:ch17-closed`), and that \(\Geff\) is not computed (Problem F, `sec:status-F`).
- State that derivation from the matrix theory is decided by the completion criterion `sec:ch17-done` and the
  problem-ledger appendix `app:status`.
- No fixed problem list is repeated. Problem F is named singly, because the passage is specifically about the
  dynamics' coupling. This matches ch04's own L372-373 ("requires the specified sector calculation of Problem~F").

### Other tier statements in ch01/ch04 (scanned; not fixed: minor or accurate)

- **ch01 L168, L171-172, L195, L199-200, L204-205** ("That is Chapter N" in the checklist): the list is headed "not
  complete unless all of the following are obtained, not assumed" (L157-158). The pointers name where each item is
  addressed; they do not claim that the item is obtained. Minor; not fixed.
- **ch01 L217-237 spine and L242 caption** ("derivation spine"): these give the logical order. L249-262 states the
  conditional tier of the load-bearing step. Accurate as an ordering; not fixed.
- **ch01 L301-304** ("The same conserved extra tensor sources ..."): this repeats the book-wide shorthand (appF title
  "Einstein Gravity Plus a Conserved Extra Tensor"). Strictly, `thm:conservation` gives joint conservation only
  (ch11 `eq:exchange`). Minor, and consistent with the appF usage it shares. Not fixed, so that ch01 does not diverge
  from appF. If corrected, the appF title should be considered too, which is outside the scope of this package.
- **ch01 L324-326** ("Chapter~16 restates ... Chapter~17 lists what would falsify"): this is a cross-reference error
  of a different class (scan-S5 item 19); ch16 is `ch:falsifiers` and ch17 is `ch:agenda`. Recommended for a
  housekeeping package. Not a tier statement; not fixed here.
- **ch04 L270-274** ("Chapters~8 and~11 compute pieces of it: the Einstein--Hilbert term from the heat kernel, and
  the entropic stress tensor from mutual information"): this slightly overstates ch08, which gives a conditional
  identity, not the computed term. It is hedged by the next sentence ("Until those calculations exist") and by ch04
  L372-373. Minor; not fixed.
- **ch04 L326-327** ("Chapter~10 shows how local \(\mathrm{SO}(3,1)\) can arise \emph{given} this \(\eta_{AB}\)"): it
  is conditional ("given"), and it matches ch17's "Lorentz locking in unitary gauge (Theorem~\ref{thm:locking})" in
  the closed-conditionally list. Accurate; not fixed.
- **ch04 L24-29, L98-114, L302-311, L364-387**: these already carry the correct conditional tier. No change.
- **Outside scope** (scan-S5 item 14): ch02 L454-457, ch05 L417-419, ch09 L179/328/387 and ch12 L398-400 are not
  touched. ch12 may overlap chain 2.

### Literature

None needed. The correction is internal consistency with the manuscript's own theorems and Chapter 17.

## Claim classification

| Claim | Class |
|---|---|
| Theorem `thm:mT` holds under Assumption `ass:EE` (and five further hypotheses) | conditional result (as stated in ch07) |
| Theorem `thm:Geff` is a truncated identity; the physical \(\Geff\) is not computed | established identity (conditional on specified inputs); physical value unresolved (Problem F) |
| Theorem `thm:conservation` gives conservation of the total stress only | conditional result (assumes `eq:EFE-total` and diffeomorphism invariance of \(S_{\mathrm{ent}}[g]\)) |
| ch01 L58-66 overstates the tier, and L61-62 misstates the conservation theorem | established (textual comparison; merged-claim error) |
| ch04 L330-333 overstates the tier of the metric dynamics | established (textual comparison against ch17 L57-60, `sec:ch17-closed`, `sec:ch17-done`) |
| The metric dynamics are derived from the matrix theory | unresolved (Chapter 17 completion criterion unmet) |

## Proposed changes

### `chapters/ch01-geometrogenesis.tex`

- **Replace** PRE L58-66, the whole two-paragraph block from "The later chapters argue that entanglement equilibrium
  on causal" through "the obvious scalar shortcuts fail.".
  - The old block occurs once. It equals PRE lines 58-66 byte-for-byte (493 B, sha1 b5737b7a...).
  - The preceding `\end{equation}` + blank line and the following blank line + `\section{Analog gravity...}` are
    kept.
- **POST:** lines 58-72.

```latex
The later chapters argue that entanglement equilibrium on causal
diamonds, taken as Assumption~\ref{ass:EE}, forces the infrared mass
of the symmetric trace-free shear mode to vanish
(Theorem~\ref{thm:mT}); that a truncated heat-kernel expansion gives
a conditional identity for the curvature coefficient
(Theorem~\ref{thm:Geff}), while the physical value of \(\Geff\)
remains open in Problem~F (Section~\ref{sec:status-F}); and that the
total stress, including the entanglement backreaction stress, is
covariantly conserved (Theorem~\ref{thm:conservation}).

Those results are closed conditionally \emph{inside the framework}:
they are proved from named hypotheses and do not remove them
(Section~\ref{sec:ch17-closed}). This first chapter does not prove
them. It makes precise what would count as a proof, and why the
obvious scalar shortcuts fail.
```

### `chapters/ch04-vierbein-emergence.tex`

- **Replace** PRE L330-333, from "A reader looking for a derivation of Lorentzian signature from" through "the
  resulting Lorentzian metric.".
  - The old block occurs once (232 B, sha1 dd6b9f1d...).
  - The first sentence is kept verbatim.
  - The preceding `\end{assumption}` + blank line and the following blank line + `\section{Worked example...}` are
    kept.
- **POST:** lines 330-340.

```latex
A reader looking for a derivation of Lorentzian signature from
nothing will not find it in this book. What the book develops,
contingent on Assumption~\ref{ass:lorentzian}, is an argument for the
dynamics of the resulting Lorentzian metric. That argument is closed
only conditionally, from further named hypotheses such as
Assumption~\ref{ass:EE} (Section~\ref{sec:ch17-closed}); the physical
value of \(\Geff\) is not computed (Problem~F,
Section~\ref{sec:status-F}). Whether those dynamics are derived from
the matrix theory is decided by the completion criterion of
Section~\ref{sec:ch17-done} and the problem ledger of
Appendix~\ref{app:status}.
```

### Verification of the new text

- **Labels:** every `\ref` was verified by grep and by the generator against all chapter labels.

  | Label | Defined at |
  |---|---|
  | `ass:EE` | ch06:71 |
  | `thm:mT` | ch07:276 |
  | `thm:Geff` | ch08:187 |
  | `thm:conservation` | ch11:116 |
  | `sec:status-F` | appH:3286 |
  | `sec:ch17-closed` | ch17:21 |
  | `sec:ch17-done` | ch17:694 |
  | `ass:lorentzian` | ch04:322 |
  | `app:status` | appH:2 |

- `\Geff` is the preamble macro (namcg-book7.tex:54).
- No new `\label`.
- Style: the "Problem~F (Section~\ref{sec:status-F})" form follows the ch04 L105 / L133 pattern ("Appendix~\ref{app:status}
  (Section~\ref{sec:status-C})"), so the problem letter prints. It does not use ch01 L262's
  "Problem~\ref{sec:status-B}", which prints the section number.
- **Stale passages elsewhere:** none in ch01/ch04 require consequential edits. The minor items are listed above.

## Verification scripts

All scripts are in `proposals/177-ch01-ch04-tier-anchor-correction/` and are run from the repo root.

- `old_ch01_r1.tex`, `old_ch04_r1.tex` hold the verbatim old blocks; `new_ch01_r1.tex`, `new_ch04_r1.tex` hold the
  replacement blocks. All four were written with the Write tool, so no heredoc is involved.
- `edit177_r1.py` performs the byte edits:
  1. Pins the PRE sha1.
  2. Asserts that each old block equals the PRE line slice and occurs exactly once.
  3. Applies `pk.replace_once`.
  4. Runs the stale-text guard, with a positive control that fires on PRE and finds 0 hits in POST.
  5. Runs an exactly-once control: a second replace on POST must be rejected.
  6. Checks that prefix and suffix bytes are unchanged.
  7. Writes `ch01-spliced-r1.tex` and `ch04-spliced-r1.tex`.
- `make177.py` is the generator:
  1. Runs the kit `check_payload` on each block (start/closer guards off because these are in-line blocks; all
     other kit guards and positive controls on).
  2. Checks backslash survival (`pk.escape_survival`) and the backslash-command inventory.
  3. Checks exact `\ref` pins per block.
  4. Calls `edit177_r1.run()`.
  5. Checks that every `\ref` in POST resolves, with control `\ref{no-such-label-177}` that must FIRE.
  6. Checks that the status/priority/completion vocabulary counts (OPEN, CLOSED CONDITIONALLY, CRITICAL PATH, OPTIONAL,
     PROGRAMME CONDITIONAL, DERIVED) are unchanged PRE to POST, with an injected control that must FIRE.
  7. Checks that no BOM, no bare LF and no new `\label` were introduced.
- `make177-r1.out` and `cert177-r1.out` are the recorded outputs.

### Reproduction pack

```
python proposals/177-ch01-ch04-tier-anchor-correction/make177.py
python scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/ch01-geometrogenesis.tex=proposals/177-ch01-ch04-tier-anchor-correction/ch01-spliced-r1.tex \
  chapters/ch04-vierbein-emergence.tex=proposals/177-ch01-ch04-tier-anchor-correction/ch04-spliced-r1.tex \
  --probe "closed conditionally inside the framework" --probe "is an argument for the dynamics"
```

Expected invariant output (recorded):

```
payload guards: CLEAN            (x2; every CTRL-FIRED, 19 controls each, 0 DEAD)
backslash survival (src vs payload): OK   (x2)
backslash commands: \Geff x1, \emph x1, \ref x6   (ch01)  /  \Geff x1, \ref x6  (ch04)
ref pins: OK   (x2)
ch01 PRE   sha1 d7c1ca4e4652856dada16d7fa89738763f14ab77  16547 B  lines 388
ch01 OLD   sha1 b5737b7a652f8760a50ab98f01d5b9507f5f3b28  493 B  PRE lines 58-66
ch01 NEW   sha1 a833005c007b4769d5a09c0cbd7b2277b039b691  866 B  CRLF=15
ch01 POST  sha1 d823e999acd49774a63a10a13f3e9eec7de5baac  16920 B  lines 394  (delta +373 B)
ch04 PRE   sha1 d97143034e45f34740cbec47217ac2615bf4f35a  19141 B  lines 441
ch04 OLD   sha1 dd6b9f1d91be360eb2b417b8312a02705ffb084f  232 B  PRE lines 330-333
ch04 NEW   sha1 78a5436d39a09403f44043e400cc5a55360b4c83  661 B  CRLF=11
ch04 POST  sha1 8c812aee6f8e70e9cdb58ece21240af65a2171e4  19570 B  lines 448  (delta +429 B)
CTRL-FIRED stale-text on PRE (3 / 2 phrases); POST stale count 0
CTRL-FIRED exactly-once (second replace rejected)
unresolved \ref PRE 0 POST 0; CTRL-FIRED ref-resolution        (x2)
label vocabulary PRE [0,0,0,0,0,0] POST [0,0,0,0,0,0] UNCHANGED; CTRL-FIRED label-vocabulary  (x2)
MAKE177 PASS
CERT: rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0;
      bibtex Warning-- 0; Overfull hbox total 0, > 2.0pt 0, max 0.000pt; 507 pages;
      probes 1 / 1; git diff --check rc=0; trailing-space control FIRED; CERT PASS
```

- **PRE pins:** re-hashed before editing. `git diff --stat -- chapters/ch01-geometrogenesis.tex
  chapters/ch04-vierbein-emergence.tex` printed nothing, so both files are clean against HEAD cdfaecd.
  The HEAD blobs are stored LF (core.autocrlf=input): `git show HEAD:<file>` hashes to f80dc037... / d0764e83...,
  and its LF->CRLF conversion hashes exactly to the PRE pins d7c1ca4e... / d9714303..., so the working-tree CRLF bytes
  equal HEAD.
- **Certificate tree:** the full book with the two POST files over the current working tree, which includes the
  uncommitted appH, ch13 and bib changes of other chains.

## Decisions Taken

- **Fix the additional conservation misstatement (L61-62) inside the same block.** It sits in the sentence being
  rewritten, so fixing it costs no extra edit, and leaving it would keep a false statement of Theorem
  `thm:conservation`. Rejected alternative: keeping "the entanglement backreaction stress tensor remains covariantly
  conserved", which contradicts the theorem's last line.
- **Do not fix ch01 L302 ("conserved extra tensor").** It shares book-wide shorthand with the appF title. Changing
  ch01 alone would create a new inconsistency, and the appF title is out of scope.
- **Name Problem F singly in both blocks; reference the criterion rather than a problem list.** The orchestrator
  forbids a repeated fixed list. F is the specific open item behind "\(\Geff\)" in both passages. B (via `ass:EE`) is
  reached through the assumption label rather than as a list entry.
- **Use Chapter 17's own tier word "closed conditionally"** instead of introducing new tier vocabulary, so that the
  text matches `sec:ch17-closed` and `sec:ch17-labels` exactly. It is not a ledger status label for any problem: the
  generator confirms that the uppercase label vocabulary count is unchanged.
- **Leave the minor items and the chapter-role swap (scan item 19) unfixed.** This keeps the package purely
  corrective in the tier class, per the dispatch.

## Milestone assessment

**Trigger 3 (M3, PRIOR-CLAIM-ERROR) applies:** two merged passages make false tier claims.

- An "explicit formula for \(\Geff\)" is asserted while Problem F is OPEN.
- The metric dynamics are said to be "derive[d]" while Chapter 17 records only conditional closure.
- One sentence misstates Theorem `thm:conservation` (separate versus total conservation).

This is a correction, not a derivation, and it advances no critical-path step.

## Status-label recommendation

No label change.

- The current critical-path set is re-derived from ch17 `sec:ch17-done` (A, B, C, D1, E, F, G-derived, N) and the
  ledger. No label is affected.
- B, C, F and N remain OPEN / CRITICAL PATH (N: for the matrix-derived label) / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

None for this correction.

- **Minor same-family items, not fixed:** ch01 L302 together with the appF title, ch04 L270-274, and scan-S5
  item 14 in ch02, ch05, ch09 and ch12. ch12 is to be serialised after chain 2.
- **Cross-reference swap:** scan-S5 item 19, ch01 L324-325.
- **Underlying problems:** B, C, F, N and the remaining Chapter 17 items stay open as recorded.

## Special instructions for the gatekeeper

- Do not read the new text as asserting that any result is derived or closed beyond "closed conditionally" in the
  sense of ch17 L57-58.
- Check that "closed conditionally" for the \(\Geff\) item refers to the identity of `thm:Geff`, as in the ch17 L36-39
  list entry, and not to the physical coupling. The text says the physical value remains open.
- Re-check the ch04 claim "further named hypotheses such as Assumption `ass:EE`" against `thm:mT` item 4.
- Re-check the conservation correction against `thm:conservation`'s last sentence and ch11 `eq:exchange`.
- Protocol 3(c): the edits reword tier sentences and touch no definition, assumption or status passage. You decide
  whether a full scan is required.
- Re-hash the PRE pins before acceptance, because other chains are active. ch01 and ch04 were clean against HEAD at
  dispatch.
