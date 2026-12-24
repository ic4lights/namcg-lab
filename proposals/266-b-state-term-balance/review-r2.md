VERDICT: ACCEPT | MILESTONE: M2 | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 2 applies my four r1 snippets word for word, plus the optional F7 clause, and makes no other change. The payload no longer relies on eq:first-law-zero. Every guard, control and pin checks out, the certificate passes, and the mathematics I re-derived in r1 is unchanged.

## Source reading
- **Method.** Digest plus targeted reads. I did not do a literal full scan.
- **Digest.** `make_digest.py --check` prints DIGEST CURRENT.
  - HEAD is e0843d8.
  - `git status` shows only `?? proposals/266-b-state-term-balance/`.
  - `git diff HEAD -- chapters bib` is empty.
  - appH has sha1 6f43d09160d8c32a2de68688978f2a1cd94162cc and is 1,520,568 B, the same as PRE and the r1 live hash.
- **3(b) carries over.** HEAD, appH and bib are byte-identical to the state on which r1 discharged 3(b). That discharge used the certified 4-pass scan of fc20cb3a, plus the delta `9bc24c2..e0843d8`, which is 265-r1's attested hunks plus my own read of item 265 at L3561-3662. Nothing has changed since, so the discharge applies to this M2 verdict unchanged.
- **3(c) not triggered.** This is still a pure insertion. No definition, assumption, scope or status passage is edited.
- **Re-read for this round:**
  - Problem B ledger label (appH L2203-2205);
  - ch17 L695-730;
  - the anchor context, appH L3655-3664;
  - proposal-r2, review-r1 and the r2 scripts.
- No file was unreadable.

## Claim under review
- **Claim.** Same as r1:
  - the CHM moment lemma;
  - the first-law form of the item-265 ΛUV² defect;
  - under ass:EE, the requirement for a further first-order contribution of the state to δS_D;
  - three candidates that do not supply that contribution: (i) the vacuum family, (ii) classical mean shifts, (iii) the tree-density metric stress taken as a function of G alone.
- **Original target.** Problem B Missing step: derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics.
- **Current label (appH L2203-2205, verbatim):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Critical-path set (ch17).** A, B, C, D1, E, F, G-derived and N. The ledger matches.

## Checks performed
- **Generator.** `make_payload_r2.py` ran with rc 0, and its output is byte-identical (modulo EOL) to `make_payload_r2_out.txt`:
  - snippet provenance OK;
  - snippet-check CLEAN, with 4 snippet controls FIRED;
  - 7 forbidden-phrase controls FIRED;
  - 22 kit controls FIRED;
  - html-entity control FIRED;
  - backslash survival OK on 125 commands, both controls FIRED (including `\rho` turned into a CR);
  - quote check CLEAN, control FIRED;
  - every line except the header is at most 120 B.
- **Snippets checked independently.** I extracted the Replace/With pairs from review-r1.md myself and compared them with whitespace normalised:
  - each new string appears exactly once in the r2 source;
  - each old string appears 0 times in r2 and once in r1;
  - the F7 clause "its metric stress as a function of \(G\) alone, defined as for" appears once;
  - `first-law-zero` appears 0 times;
  - there is no "Dirac", no value of c, and no T^op = c𝔖/2π identity.
- **r1 to r2 word diff (my own difflib run).** The only differences are the F2, F1a (including the "therefore" from my snippet), F1b, F7 and F3 replacements. There are no other changes.
- **Proposal latex block.** It equals `payload_src_r2.tex`. INS equals the source plus one trailing CRLF blank line, which gives the blank-line join.
- **Independent INS and POST.**
  - INS: sha1 8f0855bd1a2ca672bbb9d6e94569fb4435da3586, 4,428 B, 52 CRLF, 0 bare LF, 0 bare CR.
  - Anchor: count 1, at L3663. It is preceded by `CONDITIONAL.\r\n\r\n`.
  - POST = `pre[:i]+INS+pre[i:]`: 85ed18dc29cb0a38d499d0f9831d4d2f8344acca, 1,524,996 B. This is byte-identical to `appH-spliced-r2.tex`.
- **Kit.** `payload_kit.py selftest` prints SELFTEST PASS (23 controls).
- **Certificate, re-run out of repo.**
  - rc = [0, 0, 0, 0]; 0 undefined, 0 multiply defined, 0 bibtex warnings.
  - Overfull: 0 in total, max 0.000pt.
  - 625 pages; probe count 1.
  - diff-check control FIRED.
  - CERT PASS. The working tree was untouched afterwards.
- **Labels.** eq:first-law, ass:EE, prop:ward and eq:Smatrix are each defined once. There are no new labels or citations.
- **F6: `displacement_product_r2.py`.**
  - **Default run.** Byte-identical to the shipped output: |ΔS_D| ≤ 6.7e-16, and the beam-splitter tooth gives 2.1e-2 to 7.6e-2.
  - **Off-default run.** I used seed 91, n = 20, rank-5 mixed states, sa = 1.3+0.9i, sb = 0.25−0.6i and angle 0.23. The pure and mixed cases give |ΔS_D| = 4.4e-16; the tooth gives 2.6e-2 and 1.3e-2.
- **F1a/F1b in context.** The requirement now follows from eq:EE as a statement about contributions to δS_D. F1b now correctly separates "contributes nothing to δS_D" from "local energy changes", and the latter is what the lattice check supports.
- **F5.** Open avenue 1 is rescoped as I asked: the item-264 cut is placed in class (i), and the avenue is scoped against ch06 L80-82 and L261-264.
- **F7.** The clause I asked for is adopted, and it matches the function that `tree_stress.py` differentiates.

## Findings
- **F1a, F1b, F2, F3: resolved.** The r2 source contains the verbatim snippets, and the generator controls confirm it.
- **F5: resolved** at proposal level.
- **F6: resolved.** The evidence for (ii) is now the analytic product-of-unitaries argument, and the non-Gaussian check reproduces.
- **F7: resolved** (adopted).
- **F4: outside item, not attached to this payload.** This is the PRIOR-CLAIM-ERROR in the ch06/ch07/appB remainder orders: eq:HD-boost, eq:first-law, eq:first-law-zero, prop:ward "to first order", eq:deltaA-G, eq:mass-identity, the ch07 L269 proof and appB L142.
  - The r2 payload cites eq:first-law only for the exact form of its ξ-term, and cites eq:first-law-zero nowhere. So this package's text is clean and does not carry the flag.
  - F4 and the M3 trigger it raised in r1 remain open as a separate researcher/author item and must stay on the author queue. They are not discharged by this acceptance.
- **N1 (minor, informational; no action).**
  - **Location.** `displacement_product_r2.py` and the pack's tooth invariant.
  - **Finding.** At my off-default angle 0.23 the tooth was 1.3e-2, below the pack's "≥ 2e-02". That threshold holds only at the default parameters. The invariance check is structurally guaranteed by the kron construction and is a sanity check; the evidence is analytic.
  - **Effect on the payload.** None.

## Scope of what is established
- **Derived (established).**
  - The CHM moment lemma (remainder O(ℓ⁶)).
  - Displacement invariance of S_D, for any state on the lattice or truncated algebra. The payload states only the Gaussian case.
  - The tree-density metric stress as a function of G alone: −(2/ρ)(η − ¼G tr_G η). It is traceless and free of derivatives, and its first-order change is nonzero on constant δρ = 0 directions.
- **Programme-conditional** (item 265's class H1-H8 and the two-jet qualifier; the local expansion for every background and ball; constant proper-time limits; ass:dictionary, ass:emergent-op and ass:lorentzian; c ≠ 0):
  - the first-law form of the defect;
  - the requirement on a further contribution to δS_D (the Euclidean/Lorentzian sign is left open);
  - candidate (i).
- **Bounded no-go (M2), within exactly that class.** Neither the one-loop vacuum family (including the item-264 full-measure cut), nor fixed-covariance mean shifts, nor the tree-density stress supplies the compensator. So within that class, ass:EE fails at order ΛUV²ℓ⁴ on directions with δ𝔖_nn(p) ≠ 0.
- **Not a breakthrough.** Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.
- **Open relaxations, ranked:**
  1. An ass:EE entropy given by a matrix-algebra subsystem functional, rather than the doubled-chart replica entropy (the Jordan-cut MI area term at fixed G-separation, or the item-253 cover in the Poisson limit). It is positive-aimed and touches A.
  2. Replica selection at (6,2), where c^sm = 0. This is F-coupled and needs the Dirac extension of item 257.
  3. H4: the background equation modified at order ΛUV². This is F-gated.
  4. Configuration-dependent proper-time limits (F/N-gated).
  5. The Lorentzian sign (E-gated; it fixes the sign only).
  6. The two-jet extension, which only firms up the obstruction.

## Recommended disposition
Integrate as-is.

**Integrator instructions:**
- **File.** `chapters/appH-microscopic-proofs.tex`.
- **PRE.** sha1 6f43d09160d8c32a2de68688978f2a1cd94162cc, 1,520,568 B. Re-hash it first and abort on mismatch.
- **Payload.** `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\266-b-state-term-balance\payload_r2_crlf.tex`: sha1 8f0855bd1a2ca672bbb9d6e94569fb4435da3586, 4,428 B, 52 CRLF, ASCII, no BOM.
- **Anchor.** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It must occur exactly once, at PRE L3663.
- **Operation.** `pre.replace(anchor, payload + anchor, 1)`, which inserts the payload immediately before the anchor, after item 265's `Problem~B remains open and PROGRAMME CONDITIONAL.` and its blank line.
- **POST.** sha1 85ed18dc29cb0a38d499d0f9831d4d2f8344acca, 1,524,996 B. The payload occupies L3663-3714 and the anchor moves to L3715. The result must equal `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\266-b-state-term-balance\appH-spliced-r2.tex`.
- **Other files.** No change to the bib or any other file.
- **Afterwards.** Run `python scripts/build_check.py` (0 undefined, 0 Overfull above 2pt) and refresh the digest.
- **Separately.** Route F4 (M3) as its own item.

## Corrected snippet
None required.
