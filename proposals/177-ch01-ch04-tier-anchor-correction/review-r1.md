VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
I recommend accepting both corrections. Each one fixes a real tier overstatement in merged text: ch01 L58–66 and ch04 L330–333. Each replacement matches the theorem texts and Chapter 17's own vocabulary. The edit mechanics, POST bytes and full-book certificate all reproduce exactly.

## Source reading
**Mode:** digest + targeted reads. I did not do a full scan myself.

**Read in full:**
- `chapters/ch01-geometrogenesis.tex` (388 lines)
- `chapters/ch04-vierbein-emergence.tex` (441 lines)

**Theorem and assumption statements read:**
- `ass:EE`: ch06 L70–82
- `thm:mT`: ch07 L273–300
- `thm:Geff` and Remark `eq:Geff-structure`: ch08 L180–230
- ch11 L20–40 (`eq:EFE-total`), L105–160 (`thm:conservation`, its proof, and the remark "The real hypothesis"), L300–320 (`eq:exchange`)
- `ass:lorentzian`: ch04 L321–328

**Status passages read:**
- ch17 L15–62 (`sec:ch17-closed`, `sec:ch17-labels`) and L690–740 (`sec:ch17-done`)
- appH L3280–3295 (Problem F ledger label)
- appF L1–30

**Searches:**
- A grep of all chapters for "closed conditionally", "derive … dynamics" and the stale phrases.
- A grep of the item-174 payload (`payload_src_r3.tex`) for every label the new text cites: 0 hits.

**Scan records checked:**
- Headers of `scratch/gk174/scan-S1..S5.md`, and items 12–13 of S5.
- 174 review-r2 L9–16, which records the ordinal-98 full scan as complete over all 30 chapter files (r1's own reads of appH L1–469 and L844–1105, plus S1–S5).
- The ledger lines for ordinals 98 and 99.

**Digest and tree state:**
- `dirty-chapters: yes` is expected. It comes from the uncommitted appH, ch13 and bib integrations.
- Raw-byte SHA-1 of the working tree: appH 5ad72b56…, bib 1acf6e41…, ch13 f305038a…. These match the dispatch.
- No file was unreadable.

**Protocol 3(c):**
- I judge that 3(c) applies in principle. Both passages are scope statements: ch04 says what the book derives, and ch01 says what the later chapters establish. Neither is a definition, an assumption or a ledger status passage.
- 3(c) requires every current chapter file to have been read, so that a scope change cannot leave a cross-chapter contradiction or stale statement. The ordinal-98 full scan did that against appH c5f79e80. Since then the chapters have changed only twice, and both changes were reviewed:
  - item 174's appH paragraph (c5f79e80 → 5ad72b56, review-r3). It cites none of `thm:mT`, `thm:Geff`, `thm:conservation`, `ass:EE`, `ass:lorentzian`, `sec:ch17-closed` or `sec:ch17-done`.
  - item 175's one-byte sign fix in ch13 L51 (`git diff` confirms one line).
- The S5 slice found exactly these two defects (items 12 and 13). My grep finds no other instance of the stale phrasings.
- I therefore judge the scan records plus the two reviewed deltas sufficient, and I do not require a new scan. I did not perform a full scan and do not claim one.

## Claim under review
The proposal is a correction of merged text (M3), not a ledger problem. It makes two corrections:
1. **ch01 L58–66** calls three results "theorems *inside the framework*": m_T → 0, "an explicit formula for \(\Geff\)", and "the entanglement backreaction stress tensor remains covariantly conserved". The replacement:
   - attaches `ass:EE` to `thm:mT`;
   - describes `thm:Geff` as a conditional identity for the curvature coefficient, with the physical \(\Geff\) open in Problem F;
   - says `thm:conservation` covers the total stress;
   - calls all three "closed conditionally … proved from named hypotheses and do not remove them" (`sec:ch17-closed`).
2. **ch04 L330–333** says "What the book does derive, contingent on `ass:lorentzian`, is the dynamics…". The replacement says the book develops "an argument for the dynamics", closed only conditionally from further named hypotheses such as `ass:EE`. It adds that \(\Geff\) is not computed (Problem F), and that derivation from the matrix theory is decided by `sec:ch17-done` and the ledger.

Status of the problem the new text names, quoted verbatim:
- **F** (appH `sec:status-F`): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: treating \(G_{\mathrm{eff}}\) as an input leaves F OPEN and does not satisfy the matrix-derived criterion."

B is reached only through `ass:EE`, and `sec:ch17-done` item 2 requires "Assumption~\ref{ass:EE} is no longer an assumption". No label is changed.

## Checks performed
**1. The original text overstates.** I checked each claim directly against the source.
- **m_T → 0.** `thm:mT` has six hypotheses; item 4 is `ass:EE` "in the form of Proposition~\ref{prop:ward}". The result is conditional, and ch01's own L257–262 already says so.
- **"Explicit formula for \(\Geff\)".** `thm:Geff` ends: "this identity supplies no physical value or sign until the sector data, thresholds, counterterms, and continuation are specified and evaluated". ch01's own L176–182 says the coefficient "is not yet evaluated". The original claim is false.
- **Conservation.** `thm:conservation` concludes \(\nabla^\mu(T^{\rm matter}+T^{\rm tensor}+\Tent)=0\) and says: "Separate conservation of any one summand is not implied". `eq:exchange` makes the exchange between summands explicit. Saying the backreaction stress "remains covariantly conserved" therefore misstates the theorem. The researcher found this third defect independently, and I confirm it.
- **ch04 "does derive".** ch17 L57–59 says: "Derived means that the problem's target has no remaining assumed premise in the claimed chain." The dynamics argument also uses `ass:EE`, `ass:dictionary`, `ass:nondeg` and `ass:locked-block` (all in `thm:mT`) and takes `eq:EFE-total` as a hypothesis (`thm:conservation`). `sec:ch17-done` is unmet. The original sentence is an overstatement of tier.

**2. The replacements are accurate.**
- **"a truncated heat-kernel expansion gives a conditional identity for the curvature coefficient (`thm:Geff`)".** This matches the theorem: "For specified … the truncated, unresummed expansion gives the Euclidean curvature coefficient \(C_R^E\)". It also matches ch17 L36–38, "conditional, truncated heat-kernel identity". The added clause that the physical value of \(\Geff\) remains open in Problem F matches ch17 and the ledger. It is neither over- nor under-stated.
- **"the total stress, including the entanglement backreaction stress, is covariantly conserved (`thm:conservation`)".** This matches eq:cons-thm and the theorem's last sentence, and ch17 "Conservation of the total stress". The sentence is governed by "The later chapters argue that", and the next sentence gives the conditional tier, so the theorem's hypotheses (diffeomorphism invariance of \(S_{\rm ent}\), `eq:EFE-total`) are not presented as dropped.
- **"closed conditionally \emph{inside the framework}: they are proved from named hypotheses and do not remove them (`sec:ch17-closed`)".** This is almost word for word ch17 L57–58. It is lowercase, as in the `sec:ch17-closed` heading. It is not a ledger status label, and the generator's uppercase-vocabulary count is unchanged.
- **ch04 "That argument is closed only conditionally, from further named hypotheses such as `ass:EE`".** `ass:EE` is `thm:mT` item 4, so this is correct. "Such as" marks the list as non-exhaustive. I checked whether calling the whole dynamics argument "closed conditionally" overstates it, given that ch11 only "contemplates" `eq:EFE-total`. It is consistent with appF ("After the composite metric, \(m_T=0\), the heat-kernel map, Lorentz locking, and conservation are granted, …") and with the ch17 list. The clause "the physical value of \(\Geff\) is not computed" blocks any reading that the coupling is derived. The wording is acceptable and does not overclaim.
- **"Whether those dynamics are derived … is decided by the completion criterion of `sec:ch17-done` and the problem ledger of `app:status`".** This defers to the criterion and repeats no fixed critical-problem list.
- **Problem F is named singly in both blocks, which is appropriate.** Its form, "Problem~F (Section~\ref{sec:status-F})", prints the letter, consistent with ch04 L105/L133.

**3. Prose flow.** In ch01 the three "that …" clauses are parallel, and "This first chapter does not prove them" now refers to "Those results". The join reads correctly. In ch04 the first sentence is unchanged and the passage flows into `\section{Worked example…}`. There is no process language.

**4. References.** I grepped all nine labels; each is defined exactly once at the stated location (ass:EE ch06:71, thm:mT ch07:276, thm:Geff ch08:187, thm:conservation ch11:116, sec:status-F appH:3286, sec:ch17-closed ch17:21, sec:ch17-done ch17:694, ass:lorentzian ch04:322, app:status appH:2). No new `\label` is added.

**5. Edit mechanics.**
- PRE raw-byte SHA-1 matches the pins: ch01 d7c1ca4e… (16,547 B), ch04 d9714303… (19,141 B). `git diff --stat` on both files is empty.
- I copied chapters/, scripts/ and the proposal's .py and snippet files to an out-of-repo scratchpad mirror and ran make177.py there: rc=0. Its output is identical to `make177-r1.out` apart from the "wrote" path lines.
- The regenerated POST files are byte-identical to the shipped `ch01-spliced-r1.tex` (d823e999…, 16,920 B) and `ch04-spliced-r1.tex` (8c812aee…, 19,570 B).
- My own `diff` of PRE against POST shows changes only in ch01 L59–66 (old 59–62, 64–66) and ch04 L331–340. The prefix and suffix bytes are unchanged.
- In both POST files: no BOM, 0 bare LF, 0 lone CR, 0 non-ASCII bytes, 0 trailing whitespace.
- The exactly-once and stale-text controls fired in my mirror run.

**6. Tooling.**
- `payload_kit selftest`: SELFTEST PASS (23 positive controls fired).
- Out-of-repo certificate of the full book, with both POST files over the current tree (appH 5ad72b56, bib 1acf6e41, ch13 f305038a):
  - rc=[0,0,0,0], 507 pages;
  - 0 undefined citations or references, 0 multiply defined;
  - 0 bibtex warnings;
  - Overfull hbox: total 0, 0 above 2pt;
  - both probes = 1;
  - `git diff --check` rc=0, and its control fired;
  - CERT PASS. This matches `cert177-r1.out`.

**7. Literature.** None is cited. No bib change.

## Findings
- **Minor, not required (follow-up only).** Location: ch04 L270–274, "Chapters~8 and~11 compute pieces of it: the Einstein--Hilbert term from the heat kernel". ch08 gives a conditional identity, not a computed term. The next sentence partly hedges it, but it is the same family of overstatement. Recommend a later housekeeping package.
- **Minor, not required.** Location: ch01 L302, "The same conserved extra tensor". `thm:conservation` gives only joint conservation. This shares the appF title's shorthand, so fix both together in a later package. The proposal's reason for deferring it is sound.
- **Minor, not required.** Location: ch01 L324–326 (scan-S5 item 19). The roles of Chapters 16 and 17 are swapped. This is a cross-reference error outside this package's tier class.
- **Minor, not required.** Location: ch01 L262, "Problem~\ref{sec:status-B}". This prints a section number where a problem letter belongs. The new text uses the better form; the old line can be harmonized later.

There are no blocking or major findings.

## Scope of what is established
- **Established (textual comparison against the theorem statements and Chapter 17):**
  - The merged ch01 L58–66 overstated two tiers (an unqualified "theorems", and an "explicit formula for \(\Geff\)") and misstated `thm:conservation` as separate conservation.
  - The merged ch04 L330–333 used the derivation tier for an argument that Chapter 17 classifies as closed conditionally.
  - The replacements record the correct tiers. This is an M3 prior-claim correction.
- **Unchanged:**
  - `thm:mT`, `thm:Geff` and `thm:conservation` remain closed conditionally.
  - The physical \(\Geff\) remains OPEN (Problem F: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.").
  - `ass:EE` remains an assumption (B OPEN).
  - The matrix-derived completion criterion is unmet.
- **Not affected:** no derivation is claimed and no critical-path step is advanced. No label changes and none is proposed. This is not a breakthrough.

## Recommended disposition
Integrate as-is. Milestone consequence: M3 (a merged claim was wrong) stops the loop for the author after integration, in line with `MILESTONE.md`.

| File | PRE | POST |
|---|---|---|
| `chapters/ch01-geometrogenesis.tex` | d7c1ca4e4652856dada16d7fa89738763f14ab77, 16,547 B | d823e999acd49774a63a10a13f3e9eec7de5baac, 16,920 B |
| `chapters/ch04-vierbein-emergence.tex` | d97143034e45f34740cbec47217ac2615bf4f35a, 19,141 B | 8c812aee6f8e70e9cdb58ece21240af65a2171e4, 19,570 B |

The integrator should re-hash both PRE files before splicing, because other chains are active. Splice by copying `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\177-ch01-ch04-tier-anchor-correction\ch01-spliced-r1.tex` and `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\177-ch01-ch04-tier-anchor-correction\ch04-spliced-r1.tex` only if both PRE hashes still match. Otherwise re-run make177.py against the new tree and re-certify. Then run `scripts/build_check.py`.

## Corrected snippet
None required. The proposal's new blocks are accepted as written.
