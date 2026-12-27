VERDICT: ACCEPT | MILESTONE: none | FLAGS: AUTHOR-DECISION | PROGRESS: improving | OPEN: 0/0

## Verdict
r2 makes exactly the eight edits that review-r1 called for: R1-R4 as given, and O1, O2 (with the G clause) and O3 as stated. All earlier findings are closed. My independent POST hashes and the cert reproduce the pack exactly, and no status, label or criterion text changes. `AUTHOR-DECISION` is kept only because the author asked to approve the exact D6 text.

## Source reading
**Full scan: it stands for this round.**
- I re-hashed all 30 entries of `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk294\manifest-sha1.txt` (SHA-1 and bytes). All 30 match.
- The manifest covers the live `chapters/**/*.tex` set exactly: nothing extra and nothing missing.
- The attestations `scan-attestation-1..5-of-5.md` were made at these same hashes.
- HEAD is `14b2e15`. The only untracked item is `?? proposals/294-fund-a-target-reconcile/`, before and after my runs.

**Targeted reads, in the spliced r2 files:**
- appH: L12-24 (H1/H2), L222 (H5, which was L218 before the splice), L2640-2683 (H3 and the paragraph before it), L4920-4941 (H4 in the B stationarity assembly), L8930-8940 and L9036-9047 (G header and Missing step).
- ch17: L385-412 (C1).
- ch18: L40-72 (E1/E2).

**Also read:** review-r1.md, proposal-r2.md, and the cert-r2.log usage in full.

**Stale-phrase check.** I grepped all chapters for "missing step of Problem~A", "matrix-to-modular map", "identification demanded", and Problem~A next to "modular".
- appB L114 and appH L5402 turned up. Both are already routed to the batched corrections.
- `chapters/appH-detailed.aux`, dated Oct 21, is a stale auxiliary file with no matching .tex. It is not relevant.
- No file was unreadable.

## Claim under review
**The claim.** Problem A's target, on all four surfaces, is brought into line with the ch17 criterion item, which has two routes:
- route (a): derive `ass:dictionary`;
- route (b): re-derive the other chains without it.

The nonconstant-background algebra and the matrix-to-modular identification are recorded as route-(b) sub-problems for the chains that use `def:rhoD`. They are not sufficient for the item: F is the first example and G the second. The edits are H1-H5, C1, E1 and E2.

**Problem A in the live ledger (appH L16-17), unchanged:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

**Criterion (ch17 L714-716), byte-identical in r2:** "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."

## Checks performed

**1. Edits r1 → r2.**
- I extracted the fenced blocks from proposal-r1.md and proposal-r2.md myself and lined them up by edit name.
- The differences are exactly:
  - H2: O1.
  - H3: O2 ("; for example, the chain / of Problem~F"), the G clause, and R1 replacing "Until one route is complete … still".
  - H4 and H5: new.
  - C1: R4.
  - E1: O3 ("other").
  - H1 and E2: unchanged.
- Verbatim checks against the fenced text of review-r1.md:
  - R2 OLD/NEW = H4 and R3 OLD/NEW = H5: byte-equal.
  - R4 = C1 NEW: byte-equal.
  - O1 and O2 are substrings of H2 and H3.
  - R1 NEW, apart from its first line, is a substring of H3. That first line is altered only because the G clause attaches at "to Presentation~A", exactly as O2 specifies.
  - The G clause and O3 appear verbatim (whitespace-normalised) in the review.
- `make_payload_r2.py` (sha1 33ec124a…, pins edits_src_r1 9cab634a… and review-r1 f0a80340…, both of which I confirmed) prints `REVERSE-DIFF OK`. Dropping any one of the eight edits breaks equality: all 8 controls FIRED.

**2. Reading in context.**
- **H4 (spliced L4932).** "part of the missing step" is correct once H3 is in place. The rest of the paragraph still holds: "localised to the modular identification of Problem~A and the map of Problem~F" says where the B assembly sits, not what A's whole missing step is. The "DERIVED only after Problem~A" gate is unchanged.
- **H5 (spliced L222).** "named" reads correctly and no longer asserts that the identification is necessary.
- **H3 (spliced L2656-2682).** It is a well-formed noun-phrase Missing step, like the old one.
  - R1's sentence states the present relation and what each route would do. It has no "until … still" construction.
  - **G clause.** G's Missing step (i) (spliced L9037-9040) reads: "a derivation, not a retained dictionary, of the identification between a Presentation-A boundary cut and \(\partial M\) under which the cut entropy becomes the local density".
  - The clause reads: "requires an identification of a Presentation-A cut with \(\partial M\) without Assumption~\ref{ass:dictionary}". This is a faithful but compressed restatement. "requires" is G's own word ("Closing the matrix-derived criterion for Problem~G requires"). It drops "boundary" and the "under which …" qualifier, but nothing it asserts goes beyond (i).
  - The insufficiency inference holds. Neither sub-problem supplies a cut-to-∂M identification: the algebra is a construction, and the modular identification concerns \(H_D\) of a causal diamond.
  - `sec:status-G` is defined once (spliced L8932).
- **C1 (ch17 L401-410).** Route (b) is now stated as meeting the item before its sub-problems are named. "neither step derives" stays within what is established. The criterion block is untouched.
- **E1/E2 (ch18 L47-48, L66-68).** Both read correctly in their lists.

**3. Reproduction.**
- `make_payload_r2.py`: rc 0. Its stdout equals `make_payload_r2.out` after EOL normalisation, and it ends `GENERATOR OK`. The spliced r2 files are unchanged by the re-run.
- `payload_kit.py selftest`: **SELFTEST PASS** (23 controls fired).
- My own POST script parses the 16 blocks out of proposal-r2.md, converts LF to CRLF, asserts each OLD occurs once, and does a count-1 replace:

| File | My POST | Byte-equal to spliced copy | Bare LF |
|---|---|---|---|
| appH | `c851444e9f6998acf16374447aeef9613ace8b32` / 1656708 | yes | 0 |
| ch17 | `6da033e1db39ac3b0a5363af4c6d7b52ae972359` / 40850 | yes | 0 |
| ch18 | `c50795eceeb5de216237a9ab6422ca5a935f4556` / 4617 | yes | 0 |

  These are the expected POSTs.
- **Cert**, re-run by me in `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\cert294gk-r2` (outside the repo):
  - rc [0,0,0,0], 668 pages;
  - 0 undefined citations or references, 0 multiply defined;
  - Overfull hbox total 0 (none above 2pt);
  - probes: "Problem A: infrared dictionary" 54; each other probe 1;
  - diff-check control FIRED; scratch trees removed.
  - **CERT PASS.**

**4. Invariants (my own counts, PRE equals POST in every case).**

| Token | appH | ch17 | ch18 |
|---|---|---|---|
| `Status:` | 11 | 0 | 0 |
| `Priority:` | 11 | 0 | 0 |
| `Completion:` | 11 | 0 | 0 |
| `CRITICAL PATH` | 12 | 11 | 0 |
| `PROGRAMME CONDITIONAL` | 102 | 2 | 0 |
| `OPEN` | 26 | 16 | 0 |
| `DERIVED` | 1 | 7 | 0 |
| `OPTIONAL` | 3 | 5 | 0 |

- The `\label` multisets are identical in all three files.
- ch17 is byte-identical from `\label{sec:ch17-done}` to the end of the file.
- Nothing changes in any status, priority or completion label, any `\label`, or the ch17 criterion text.

**5. Proposal record.**
- **Finding 5 is applied.** The old sentence is now "loosely worded; misleading implicature" in Result item 3, Step 4, the Claim table and the Milestone section. The only remaining uses of "false" are the negations at L15, L58 and L423.
- **D6 restatement.** D6-a is now the full set H1-H5, C1, E1, E2. The rename (formerly D6-b) is a detachable part of it, and D6-c is deferred. This is consistent with the edit set.

**Literature.** There are no citations, so nothing needs verifying.

## Findings
**Earlier findings, re-verified:**
- R1 (major): closed.
- R2 (major): closed by H4.
- R3 (minor): closed by H5.
- R4 (minor): closed.
- Item 5 (record): closed.
- O1, O2 and O3: applied as stated.
- O4: no change was required.
- Item 10: still routed, unchanged.

**New findings (none blocking or major):**
1. **Optional, not required.** Location: the H3 G clause. The clause says "a Presentation-A cut"; G's text says "a Presentation-A boundary cut". Inserting "boundary" would make the quotation closer, but the current wording is faithful in substance.
2. **Minor, record only, not manuscript.** Location: proposal "Author decision needed". The text lists C1 as "core (not detachable)" and also offers a "drop C1" fallback. In the author summary below, treat dropping C1 as a fallback the author can choose, with the cost the proposal states.

## Scope of what is established
- **Established** (text comparison and content):
  - The dictionary and the modular identification are distinct objects. Neither is sufficient for or equivalent to the other.
  - The criterion item has two routes.
  - The nonconstant algebra must exist before \(H_D\) can be defined on nonconstant backgrounds.
  - The two sub-problems do not meet the item by themselves (F: ch08 L57-59; G: Missing step (i)).
- **Unresolved:** whether the sub-problems are strictly necessary for route (b).
- **Unchanged:** Problem A stays OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. Nothing is DERIVED and nothing is narrowed. No label change is proposed.
- **Avenues (unchanged from r1, ranked):**
  1. Route (b) for B on the constant block with state variations only.
  2. A dictionary-free region/diamond identification that does not rest on `ass:emergent-op`. This is shared by B and G.
  3. Route (a) beyond the flat Abelian class, through the recorded exits of the kinetic-sign no-go (appH L9785-9786).

## Recommended disposition
Integrate as-is, **after author approval of D6-a**.

**Author-ready summary: what D6-a approves.** Line anchors are in the live (PRE) files.
- **H1**, appH L12: the heading becomes `Problem A: infrared dictionary`. The ToC and running heads change: the probe "Problem A: infrared dictionary" appears on 54 pages.
- **H2**, appH L17-18: the ledger paragraph after the unchanged Status/Priority/Completion clauses now states the target. It is the Problem A item of `sec:ch17-done`, route (a) or route (b). Neither route is achieved, and the matrix-to-modular map is a route-(b) sub-problem for the `def:rhoD` chains.
- **H3**, appH L2652-2658: A's Missing step becomes "Either route …".
  - Route (b) includes two sub-problems: the nonconstant algebra and the modular identification.
  - Neither is part of the statement of `ass:dictionary`, and the two do not meet the item by themselves. The F example and the G example illustrate this.
  - It closes with the present-tense relation of Chapter 8 to Chapter 3.
- **H4**, appH L4908: "is the missing step" becomes "is part of the missing step".
- **H5**, appH L218: "demanded" becomes "named".
- **C1**, ch17 L401-402: the A paragraph adds route (b) and its sub-problems. The criterion at L714-716 is not touched.
- **E1**, ch18 L47-48, and **E2**, ch18 L66-67: both list entries name both routes.

Approving D6-a changes no status, priority or completion label, no `\label`, and no criterion text.

**What is detachable.** Each detached item needs a regenerated payload and a new cert.
- H1, the rename.
- O1 in H2.
- O2 in H3, and within it the G clause on its own.
- O3 in E1.
- C1, as a fallback only. The cost: the ch17 A paragraph would then state only route (a).
- H2, H3, H4, H5 and E2 must go together. H4 and H5 exist only because of H3, and H2 without H3 would contradict the Missing step.

**Integrator instructions (only after author approval of D6-a).**
1. Re-hash the PRE pins and stop on any mismatch:

| File | sha1 | Bytes |
|---|---|---|
| appH | 915c9a1ba6dd4171393c8b89073193aaff40638f | 1655209 |
| ch17 | 3773d61aa0e509f03af413799ed68bb1f9f2ba26 | 40396 |
| ch18 | 989de164f20b5fba5d19cb40c75893e443a29a2a | 4472 |
| ch06 | ab03e6b0e16d07b88fc5648bd5d64d63ccaa0611 | 26809 |

2. Apply the eight OLD→NEW blocks from proposal-r2.md §Proposed changes in CRLF, each as a count-1 replace. Alternatively, copy the three `*-spliced-r2.tex` files in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\294-fund-a-target-reconcile\`, but only if the PRE pins match.
3. Assert these POST hashes:
   - appH `c851444e9f6998acf16374447aeef9613ace8b32`/1656708;
   - ch17 `6da033e1db39ac3b0a5363af4c6d7b52ae972359`/40850;
   - ch18 `c50795eceeb5de216237a9ab6422ca5a935f4556`/4617.
4. Leave ch06 untouched.
5. Run `python scripts/build_check.py`. Expect 0 undefined, 0 Overfull above 2pt, and a clean `git diff --check`.
6. Refresh the digest.
7. If any part is detached, do not integrate. Return the package for regeneration and a new cert.

**Ledger wording.**
"294-fund-a-target-reconcile (STRUCTURAL, D6-a): Problem A's target was reconciled across appH (heading, ledger paragraph, Missing step, L218, L4908), the ch17 A paragraph and the ch18 lists to match the ch17 criterion item: route (a), derive ass:dictionary, or route (b), re-derive the other critical-path chains without it. The nonconstant-background algebra and the matrix-to-modular identification are recorded as route-(b) sub-problems for the def:rhoD chains. They are not part of the statement of ass:dictionary and do not meet the item by themselves (F and G examples). No status, priority, completion, label or criterion change; Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. Gatekeeper r2 ACCEPT. POST appH c851444e…/1656708, ch17 6da033e1…/40850, ch18 c50795ec…/4617; cert 668 pp, 0 undefined, 0 Overfull."

## Corrected snippet
None is required.

Optional, for new finding 1 (no new assumptions): in H3, replace `Problem~G requires an identification of a Presentation-A cut with` with `Problem~G requires an identification of a Presentation-A boundary cut with`. This would need a new payload and a new cert, so I recommend it only if the package is regenerated for another reason.
