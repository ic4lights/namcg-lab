# Proposal 184-varying-Uent-and-ecg-overstatement, round 1

## Result

This is a housekeeping and correction package with three in-line edits in three chapter files. It changes no equation, label, status, priority or completion classification.

1. **ch11 L9-10 (learning outcome) and ch10 L409-410 (bridge).** Both said that \(\Tent_{\mu\nu}\) comes from varying \(U_{\mathrm{ent}}\). The defining equation `eq:Tent-var` (ch11 L65-73) varies \(S_{\mathrm{ent}}[g]=-\int\mathrm{d}t\,U_{\mathrm{ent}}[g]\) under the rule of `eq:T-def`. Applying that rule to \(U_{\mathrm{ent}}\) itself gives the opposite sign; this was the textual root of the appF sign slip corrected in item 181. Both phrases now name \(S_{\mathrm{ent}}=-\int\mathrm{d}t\,U_{\mathrm{ent}}\), and ch10 adds a pointer to `eq:Tent-var`. **Real; kept.**
   - This is a precision fix, not a sign error. Neither passage displayed a formula, and both defer to Chapter 11 (review-181 finding 2).
2. **N4, ch08 L409-411.** The text said "the Einsteinian cubic completion used later to regularize curvature singularities without reopening the ghost problem". **Real; kept.** It overstated two things:
   - ch09 L246-257, the ch13 remark at L122-133 and Problem J (appH L5228-5234 and following) all record that the regular-core profile is a phenomenological model. It is not derived from `eq:S-ECG`, and singularity resolution is not derived.
   - ch09 L258-274 supports only this ghost statement: around flat space with \(\Lambda_{\mathrm{eff}}=0\), the cubic term adds nothing at quadratic order. It explicitly disclaims general nonlinear or non-vacuum ghost freedom.

   The sentence now calls ECG a model (Assumption~\ref{ass:ECG}), states only the quadratic-order flat-space fact, and says that later chapters use it alongside a phenomenological regular-core profile not derived from it.

No item was dropped. Two further informal "varying \(U_{\mathrm{ent}}\)" phrases exist at ch13 L184 and L358. They are outside this package's file scope and are recorded under Remaining open step.

## Target and status

- **Frontier edges.**
  - CORR.ch10-ch11-informal-varying-Uent. Source: proposals/181-appF-Tent-sign-and-followups/review-r1.md, finding 2 (L103-106).
  - CORR.scan103-minor-N3-N4-N7, part N4 only. Source: scratch/gk180/scan-T5.md L20.
- **Problems touched indirectly.**
  - The \(\Tent\) definition feeds the Problem I / conservation bookkeeping (ch10 L415 refers to `sec:status-I`).
  - The ECG sentence concerns Problem J. Its ledger label, read at appH L5231-5234, is "Status: OPEN. Priority: OPTIONAL within the stated ECG model. Completion: PROGRAMME CONDITIONAL."
- **Labels.** No critical-path problem is closed or relabelled.
- **Classification.** These are correction and consistency edits, so neither DERIVED nor PROGRAMME-CONDITIONAL applies.

## Source reading

Digest + targeted reads; this is not a full scan. No definition, assumption, scope statement or status passage is changed, so no full scan is required.

Files read in full at the relevant ranges:
- ch11 L1-94: the learning outcomes, `eq:T-total-def` and `eq:Tent-var`.
- ch10 L395-415.
- ch08 L395-411.
- ch09 L205-290: `eq:ECG`, `eq:S-ECG`, the two-property list and `ass:ECG`.
- ch13 L58-87 and L110-133 (the remark), plus L176-190 and L350-362.
- ch02 L175-183 (`eq:T-def`).
- ch06 L292-299 (`def:Uent`) and L350-351.
- appH L5228-5300 (Problem J entry; read only).
- proposals/181 review-r1 findings.
- scratch/gk180/scan-T5.md N4.

`python scripts/label_index.py ass:ECG eq:Tent-var` lists these use sites:
- `ass:ECG`: defined at ch09:278; used at ch09:285, ch09:332, ch12:393, ch13:64 and ch16:97.
- `eq:Tent-var`: defined at ch11:66; used at appF:45, ch04:276 and ch06:351.

**PRE state.**
- `git diff --stat` on the three files is empty, so the working tree equals HEAD d61f8db.
- d61f8db contains the item-180 edits in ch10 and ch11: the `Problem~I (Section~\ref{sec:status-I})` rewordings.

## Research and reasoning

**Item 1 (sign).**
- `eq:T-def`: \(T_{\mu\nu}=-\frac{2}{\sqrt{-g}}\,\delta S_{\mathrm m}/\delta g^{\mu\nu}\).
- `eq:Tent-var` applies the same rule to \(S_{\mathrm{ent}}=-\int\mathrm dt\,U_{\mathrm{ent}}\), giving
  \(\Tent_{\mu\nu}=+\frac{2}{\sqrt{-g}}\,\delta(\int\mathrm dt\,U_{\mathrm{ent}})/\delta g^{\mu\nu}\).
- Applying `eq:T-def` literally to \(U_{\mathrm{ent}}\) gives \(-\frac{2}{\sqrt{-g}}\,\delta(\int\mathrm dt\,U_{\mathrm{ent}})/\delta g^{\mu\nu}\), the negative of the above.
- make184.py checks the ratio \(-1\) symbolically. The check is trivial, but it is recorded.

The phrase "variation of \(U_{\mathrm{ent}}\)" is therefore ambiguous up to sign. Naming \(S_{\mathrm{ent}}\) removes the ambiguity. ch06 L350-351 and appF L44-45 already use the same wording, "\(S_{\mathrm{ent}}=-\int\mathrm{d}t\,U_{\mathrm{ent}}\) as in~\eqref{eq:Tent-var}", so the new text matches existing usage.

**Item 2 (N4).**
- ch09 L253-255: the profile "is a phenomenological regular-core model with \(r_0^3=2\beta M\) a model parametrization, not derived from~\eqref{eq:S-ECG}". L256-257 add that it has nonzero residual in the first integral.
- ch13 remark L122-133: "Whenever a later section uses~\eqref{eq:f-reg}, it is using this model, not a theorem that ECG produces \(r^3/(r^3+r_0^3)\)."
- Problem J (appH L5233-5234): "The reduced results do not derive singularity resolution from the matrix theory." Its L5295-5297 states that the rational profile is not an exact vacuum solution when \(Mr_0\ne0\).
- `ass:ECG` (ch09 L277-283) is titled "Cubic completion". It is a model assumption whose coupling and \(r_0\) are "not derived or matched to the matrix theory".

"Used later to regularize curvature singularities" therefore overstates what the manuscript supports.

The ghost clause:
- ch09 item 2 (L258-266) assumes \(\Lambda_{\mathrm{eff}}=0\) (or a specified cancellation). Then \(\mathcal P\), being cubic in curvature, adds no quadratic term around flat space.
- Item 3 (L267-274) cites the Bueno-Cano maximally symmetric linear spectrum and says it is "not a claim of general nonlinear or non-vacuum ghost freedom".
- "Without reopening the ghost problem" is broader than this, so it is replaced by the flat-space quadratic-order statement. That statement is elementary: on flat space each curvature tensor is \(O(h)\), so a cubic invariant is \(O(h^3)\).
- The flat-space premise sits in ch09 and is not repeated in ch08. The ch08 sentence says "around flat space", which carries it.

Literature: none is newly cited. Bueno-Cano is cited already in ch09; this package does not touch or re-verify it.

## Claim classification

- \(\Tent\) is the metric variation of \(S_{\mathrm{ent}}=-\int\mathrm dt\,U_{\mathrm{ent}}\): **established definition** (`eq:Tent-var`).
- Varying \(U_{\mathrm{ent}}\) by the `eq:T-def` rule flips the sign: **established identity**.
- The ECG cubic term contributes nothing at quadratic order around flat space: **established identity**. The background premise is recorded in ch09.
- ECG enters as a model (`ass:ECG`): **input/model assumption**, as recorded.
- The regular-core profile is phenomenological and not derived from ECG: **established, as recorded** in ch09, ch13 and Problem J.
- Singularity resolution: **unresolved**, as in Problem J. The new text does not assert it.

## Proposed changes

All three are byte-level replace-once edits. Each old block occurs exactly once in PRE. All other text is kept. The source of truth is `payload_src_r1.tex` (blocks are joined with CRLF in the file).

### chapters/ch11-conservation.tex (PRE L9-10, learning outcome item 2)
Old:
```latex
  \item obtain \(\Tent_{\mu\nu}\) by metric variation of
        \(U_{\mathrm{ent}}\);
```
New:
```latex
  \item obtain \(\Tent_{\mu\nu}\) by metric variation of
        \(S_{\mathrm{ent}}=-\int\mathrm{d}t\,U_{\mathrm{ent}}\);
```
No pointer is added here because `eq:Tent-var` follows in the same chapter at L66.

### chapters/ch10-lorentz-locking.tex (PRE L409-410)
Old:
```latex
entropic stress \(\Tent_{\mu\nu}\) obtained by varying
\(U_{\mathrm{ent}}\). It then proves that the sum is divergenceless
```
New:
```latex
entropic stress \(\Tent_{\mu\nu}\) obtained by varying
\(S_{\mathrm{ent}}=-\int\mathrm{d}t\,U_{\mathrm{ent}}\) with respect to the
metric,~\eqref{eq:Tent-var}. It then proves that the sum is divergenceless
```

### chapters/ch08-heat-kernel.tex (PRE L409-411, section `sec:ch8-bridge`, last sentence of the paragraph after display `eq:W-through-2`)
Old:
```latex
non-propagating corrections, and introduces the Einsteinian cubic
completion used later to regularize curvature singularities without
reopening the ghost problem.
```
New:
```latex
non-propagating corrections, and introduces the Einsteinian cubic
model (Assumption~\ref{ass:ECG}), whose cubic term contributes
nothing at quadratic order around flat space. Later chapters use it
alongside a phenomenological regular-core profile that is not derived
from it.
```
In the new text, "it" in "Later chapters use it" refers to the cubic model, and "from it" refers to the same model. The preceding sentences, from "Chapter~9 classifies the dangerous operators" onward, are kept.

Verified labels: `ass:ECG` (ch09:278) and `eq:Tent-var` (ch11:66). The spliced label set equals the PRE label set, so no label is new or duplicated.

**Stale passages elsewhere (not edited; out of file scope).**
- ch13 L183-185: "determined by the variation of \(U_{\mathrm{ent}}\) for the condensate configuration".
- ch13 L357-358: "requires varying \(U_{\mathrm{ent}}\) for a specified source configuration".

Both are informal and carry no formula. They have the same ambiguity, and a later sweep could apply the same qualifier.

## Verification scripts

Folder: `proposals/184-varying-Uent-and-ecg-overstatement/`.

| File | sha1 | Contents |
|---|---|---|
| `payload_src_r1.tex` | `8a62bd06fc51879346e9884b29f44954ca96e07d` | OLD/NEW blocks, written with the Write tool; no heredoc |
| `edit184_r1.py` | `b9480044d130f272f65e79249adf113f789c0d70` | Pins PRE sha1; `pk.replace_once` |
| `make184.py` | `50a7714cd8f19674a127bf09726ef12eef86644c` | Generator and checker |
| `make184-r1.out` | | Output of make184.py |
| `cert184-r1.out` | | Compile certificate |

`edit184_r1.py` runs these stale-text controls:
- old occurs once in PRE and 0 times in POST; new occurs 0 times in PRE and once in POST;
- the change is confined to the replaced span;
- CRLF accounting;
- teeth: a mutated old string must make `replace_once` fail, and re-applying to POST must fail.

`make184.py` runs:
- **Kit guards.** `pk.check_payload` on each NEW block, with every positive control.
- **Backslash survival.**
  - src-vs-payload command multiset, via `pk.escape_survival`;
  - pinned per-block command counts;
  - whole-file command accounting \(\mathrm{POST}=\mathrm{PRE}-\mathrm{old}+\mathrm{new}\), plus a raw backslash count;
  - a control-byte scan of POST, which returns 0;
  - injected controls: `\int` becomes TAB+`nt`, or `\ref` becomes CR+`ef`. They must break survival, the token pins and the control-byte scan.
- **\ref/\eqref resolution.** Every reference in each spliced file resolves against the spliced-tree label set. An injected unresolved-ref control must fire.
- **Status vocabulary.** Counts of OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL, DERIVED, OPTIONAL, CLOSED, SOLVED, COMPLETE, Status:, Priority:, Completion:, closed and solved are equal in PRE and POST. An injected control must fire.
- **Sign check.** Uses sympy.

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
python proposals/184-varying-Uent-and-ecg-overstatement/make184.py
python scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/ch11-conservation.tex=proposals/184-varying-Uent-and-ecg-overstatement/ch11-conservation-spliced-r1.tex \
  chapters/ch10-lorentz-locking.tex=proposals/184-varying-Uent-and-ecg-overstatement/ch10-lorentz-locking-spliced-r1.tex \
  chapters/ch08-heat-kernel.tex=proposals/184-varying-Uent-and-ecg-overstatement/ch08-heat-kernel-spliced-r1.tex \
  --probe "Later chapters use it" --probe "with respect to the"
```

Expected invariant output of `make184.py`:

```
chapters/ch11-conservation.tex PRE  sha1 ccb796f5ddebb7abc561b27c4172ded77806b827 18379 B
chapters/ch11-conservation.tex POST sha1 77c8853919be614a3fae33b3d5ea8e4678f5e6dc 18414 B  (old at PRE line 9, 2->2 lines)
chapters/ch10-lorentz-locking.tex PRE  sha1 13aa049fead9528eaab0afeeac36d6d820813061 18498 B
chapters/ch10-lorentz-locking.tex POST sha1 a13d4797891deb9a140f28fc5ef387ae6cd822e8 18582 B  (old at PRE line 409, 2->3 lines)
chapters/ch08-heat-kernel.tex PRE  sha1 fe313f3480ca550f8d82fa8d2f1f38f002bdb2be 17190 B
chapters/ch08-heat-kernel.tex POST sha1 0bfbb4c6cd8b14865e1a71ff91ec45b8787274cc 17305 B  (old at PRE line 409, 3->5 lines)
payload guards: CLEAN            (x3)
CTRL-FIRED ... (69 lines in total, 0 CTRL-DEAD)
label ass:ECG defined: yes
label eq:Tent-var defined: yes
sign check: T[S_ent]=2*dU_dg, T[U_ent literal]=-2*dU_dg, ratio=-1
MAKE184 ALL CHECKS PASS
```

Certificate (`cert184-r1.out`):
- run on a copy of the current working tree, with the three spliced files substituted;
- `rc=[0, 0, 0, 0]`;
- `undefined citations: 0, undefined references: 0, multiply defined: 0`;
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; 515 pages;
- probes: 1 and 10;
- throwaway `git diff --check` rc=0, and its control FIRED;
- `CERT PASS`.

## Decisions Taken

- **ch11 wording.** "metric variation of \(S_{\mathrm{ent}}=-\int\mathrm{d}t\,U_{\mathrm{ent}}\)" is used without an `\eqref`, because the equation follows 56 lines later in the same chapter. Rejected: adding "through \(S_{\mathrm{ent}}\)" while keeping \(U_{\mathrm{ent}}\) as the varied object; it is longer and still names the wrong object.
- **ch10 wording.** It matches the existing ch06/appF phrase and adds `\eqref{eq:Tent-var}`, since ch10 forward-references Chapter 11.
- **ch08.** "without reopening the ghost problem" is also re-tiered, beyond the N4 wording, because it is in the same sentence and is broader than ch09 L258-274 supports. If the gatekeeper prefers N4-only scope, the fallback is to keep "...used alongside a phenomenological regular-core profile" and drop the ghost replacement. I recommend against the fallback, because it would leave an unsupported claim in place.
- **Suggested form.** "used later for a phenomenological regular-core profile" was rejected: it could be read as saying ECG yields the profile. "used ... alongside ... not derived from it" matches the ch13 remark.
- **ch13.** The two ch13 phrases are not edited, because ch13 is outside the dispatched file scope. They are recorded for a follow-up.

## Milestone assessment

Routine.

## Status-label recommendation

The current critical-path set is unchanged: ch17 and the ledger give A, B, C, D1, E, F, G-derived and N. No label is affected. Problem J stays OPEN / OPTIONAL / PROGRAMME CONDITIONAL, and Problem I is untouched.

## Author decision needed

None.

## Remaining open step

- **Follow-up qualifier sweep.** Apply the same qualifier to ch13 L184 and L358 ("variation of / varying \(U_{\mathrm{ent}}\)").
- **Separate hygiene item.** ch08 L407 hard-codes "Chapter~9", which is already recorded in scan-T5 as a hard-coded chapter number. It was not changed here.
- **Unchanged open problems.** Problem J (an exact ECG regular-core solution, and singularity resolution from the matrix theory) and Problem I remain open as recorded.

## Special instructions for the gatekeeper

- Do not read the ch08 edit as asserting ghost freedom beyond quadratic order around flat space, or any singularity resolution.
- Do not read the ch10/ch11 edits as a sign correction to a displayed formula. They remove a phrasing ambiguity only.
- **Re-check PRE pins against the current tree before integration.** Another chain (182) is active in appH only; these three files equal HEAD d61f8db at dispatch.
- The certificate ran over the current working tree, including uncommitted edits in other chapters at dispatch time.
- `__pycache__/` in the proposal folder is a Python import artifact. The guard hook blocked its removal; it is not a deliverable.
