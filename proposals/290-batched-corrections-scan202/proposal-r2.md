# Proposal 290-batched-corrections-scan202, round 2

Proposed ordinal 204. Frontier edge: `CORR.288-r1.pre-existing-batched-corrections`. Package type: batched corrections, following the author feedback of 2026-12-24 to batch corrections. No new mathematics, no status label change, nothing is closed.

This round applies exactly the "Recommended disposition" of `review-r1.md` (sha1 `4f1432e53c70faf8cdeec27a54c912820a41844d`, verdict ACCEPT WITH REQUIRED REVISIONS, FLAGS PRIOR-CLAIM-ERROR, OPEN 0/2). Nothing else is changed. The disposition has six parts:
- H03 and H04 are dropped (Finding 1).
- H07 takes the review's NEW text verbatim (Finding 3).
- K02, K03 and K04 are added verbatim (Finding 2), and K02 supersedes and absorbs J01.
- appH L2510 is added to the chapter-number sweep routing list (Finding 6).
- H06's reason is restated (Finding 4).
- All pins and the certificate are regenerated.

## Result

There are 14 in-line corrections in 7 chapter files, plus 2 new BibTeX entries. They cover the review-288-r1 list "Pre-existing, for the author / batched corrections", which restates the gk288 five-pass scan, together with the three summary sites that review-r1 Finding 2 adds.

- **The Major item and its summary sites (K01-K04).**
  - **K01.** Theorem `thm:Leff` in ch12 stated without qualification that `Λ_eff` does not scale as `\LUV^2`. The theorem's own following remark makes this conditional on a boundary-to-bulk conversion of mass dimension one. The theorem sentence now carries that condition, with the smallest change.
  - **K02-K04.** The summary prose in appJ (item 5 at L51-55, and L120-121) and in ch18 (L23) stated the same mechanism as "consistent" and "can cancel … against a boundary term", with no condition. These sites now carry the same condition and the chapter's own description: the mechanism *replaces* the bulk quartic by an infrared boundary datum. The text is the gatekeeper's, verbatim.
- **The 10 minor items**, by kind:
  - a generator-convention error in ch02 (the equations fix the convention as Hermitian);
  - a wrong count and a stale pointer in ch09;
  - an undefined symbol (`K_D` → `H_D`) in appE;
  - an undefined `L_IR` in appH Problem G (H08). The appJ half is now inside K02;
  - two citation gaps in appH (Kontsevich formality; Morinelli–Neeb–Ólafsson), each with a record checked by `citecheck`;
  - a missing lead-in that names the data and `n=1` of an appH display;
  - two wording items in the appH Problem D openers (H06, H07).

**Withdrawn from r1.** H03 and H04 (index placement in two appH ad-operator formulas) are dropped. **gk288 P6 is withdrawn**: `\mathrm{ad}_\mu=L_{X^\mu}-R_{X^\mu}`, that is `[X^\mu,\cdot]`, is defined at appH L3201. L2191 extends it to `\mathrm{ad}^Y_\mu` for any tuple `Y`, and L2257 uses `\mathrm{ad}^X_\mu`. So `h_{\mu\nu}\mathrm{ad}^x_\mu\mathrm{ad}^x_\nu` has symbol `-K^{\alpha\beta}\partial_\alpha\partial_\beta`, which is `-\Delta_K`, and the OLD text at L2239 and L2295 was correct as defined. The r1 claim "Problem A now uses one notation" is struck. The generator asserts that all 4 `\mathrm{ad}^x` sites in appH are left unchanged.

Every other item on the source list is either routed to the author, routed to the existing chapter-number sweep, or declined with a mathematical reason (see "Items not included").

Out-of-repo certificate of the full book: **CERT PASS**, with 0 undefined citations or references, 0 multiply-defined labels, 0 Overfull boxes (max 0.000pt), 660 pages, and 7 probes that each hit.

## Target and status

This is a correction package. It targets no single problem.

- **Major item.** It sits in ch12, the Problem G chapter, and in the summaries of that chapter's result in appJ and ch18.
  - ch17 L484: "Problem G: infrared boundary entropy". The ch17 L485 tag reads "CRITICAL PATH; mechanism CLOSED CONDITIONALLY, derivation OPEN" (unchanged).
  - appH `sec:status-G`: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." (unchanged).
  - The ch12 remark at L263-264 ends "the boundary mechanism remains conditional; Problem~G remains OPEN."
- **Other touched passages.** Each is inside or next to the problem it concerns. No status line, priority, completion classification or ch17 sentence is touched:
  - appH Problem A Lie-theoretic paragraph (L1793);
  - appH Problem A order-2 paragraph (L138);
  - appH Problem B per-ray paragraph (L4831);
  - appH Problem D paragraph openers (L7080, L7082);
  - appH Problem G (L8736);
  - ch02, ch09, appE, appJ, and ch18 §`sec:concl-obtained` (L23).
- **ch18.** review-r1 rules that ch18 §`sec:concl-obtained` is correctable prose, not scope text: it carries no status, priority or completion label, and it is not the Chapter 17 criterion. K04 is included on that ruling. **The author may overrule it; in that case drop K04** (delete its `@@@` block and set `N_ITEMS = 13` in the generator). The other items are independent of K04.
- **Critical-path set at the full-GR / matrix-derived scope.** I re-read the ch17 criterion (`sec:ch17-done`) and the problem-ledger appendix headers. The set is A, B, C, D1, E, F, G-derived and N; there is no discrepancy with CLAUDE.md. All stay OPEN.
- **Classification of the package.** DERIVED in the sense that each correction follows from equations or text already in the manuscript. No item is PROGRAMME-CONDITIONAL mathematics.

## Source reading

**Digest + targeted reads.** This is not a full scan. review-r1 records the gatekeeper's full scan (manifest 30/30) and states that it stays valid while the manifest hashes match.

- **r1 reads are carried over.** See proposal-r1.md.
- **New in r2:**
  - review-r1.md in full;
  - appJ L45-60 and L115-124 (the K02/K03 anchors, byte-checked);
  - ch18 L15-30 (the K04 anchor);
  - appH L7082 (the full H07 opener) and L2508-2511 (the L2510 routing site);
  - the label sites of `ch:hbev` (ch12:2) and `thm:Leff` (ch12:203).
- **Pins.** I re-hashed every PRE at the start of r2, and all of them match r1:
  - appH `d3ac8458dd9bfa8831491e608778c5d07e89b030` / 1631873;
  - ch12, ch02, ch09, appE, appJ and bib as in r1.
- **ch18** is pinned fresh: `6f32f4a39a3b130e6522d702e934e6427beedb15` / 4399, CRLF (93/93).
- **Git state.** `git status` shows only this untracked proposal folder.

## Research and reasoning (per item)

### Items table

The pins are recomputed by `make_payload_r2.py`.

| File | Items | PRE sha1 / bytes | POST sha1 / bytes |
|---|---|---|---|
| chapters/appH-microscopic-proofs.tex | 6 (H01, H02, H05, H06, H07, H08) | d3ac8458dd9bfa8831491e608778c5d07e89b030 / 1631873 | 087d64171191576c2d64d48c9d5598f74f38a753 / 1632156 |
| chapters/ch12-hbev.tex | 1 (K01) | 96572a2dcde0bdb5ffa70509feef5231c0c609b0 / 16688 | 584f76e90ce57e6a514460d003d7ca33e0983dd3 / 16830 |
| chapters/ch02-preliminaries.tex | 1 (W01) | 5656eaea0e323dbba378b1122c1d11d0772a66ad / 23781 | 57a64d7e105cf50ea91aa762fb194bd0847c0b22 / 23776 |
| chapters/ch09-ultraviolet.tex | 2 (T01, T02) | 8a7de91b75c789be23fa38c35dbb29185ccf6216 / 16637 | f0cfc2f145399c4f3875a4d8f5a0e4469c66816e / 16609 |
| chapters/appE-rar-bridge.tex | 1 (E01) | 27fc388e6a124af2c46dcb9dff20585b19e73397 / 14068 | ceee49ea54a5cc038d3536a2a2865b48d99062c3 / 14068 |
| chapters/appJ-summary.tex | 2 (K02, K03) | 505a34f09c658e52121a2ec4636f471db4cef34f / 5814 | aca0b8ea434ca642a96973eba42d13e0d9c8baf2 / 6094 |
| chapters/ch18-epilogue.tex | 1 (K04) | 6f32f4a39a3b130e6522d702e934e6427beedb15 / 4399 | 989de164f20b5fba5d19cb40c75893e443a29a2a / 4472 |
| bib/namcg.bib | 2 entries appended | 9990907df1522911e2f183348a5952bd762ed188 / 45613 | 44e884dbf55a1a2322a301abf0f654522bcb2c05 / 46313 |

Five files are byte-identical to r1: ch12, ch02, ch09, appE and bib. appH, appJ and ch18 change.

**Delta accounting.**
- appH, item deltas: H01 +31, H02 +44, H05 +137, H06 −11, H07 +20, H08 +62, for a total of +283.
- appH, cross-check against the review:
  - the review gives +259 − 8 = +251 once H03/H04 (+4 each) are dropped;
  - removing the r1 H07 (−12) gives +263;
  - adding the r2 H07 (+20) gives +283 ✓.
- appJ: K02 +200, K03 +80, for +280.
- ch18: K04 +73.

The authoritative OLD/NEW bytes are in `items_src_r2.tex` (LF; the generator converts to CRLF). `⏎` marks a source line break.

| ID | File, PRE line | OLD → NEW (verbatim) | Source finding | 3(c)? |
|---|---|---|---|---|
| K01 | ch12 L223-224 | `  density after the \(\LUV^3\) subtraction. In particular`⏎`  \(\Lambda_{\mathrm{eff}}\) does not scale as \(\LUV^2\).` → `  density after the \(\LUV^3\) subtraction. In particular, conditional`⏎`  on the boundary-to-bulk conversion of mass dimension one that the`⏎`  remark following the proof requires for~\eqref{eq:Leff},`⏎`  \(\Lambda_{\mathrm{eff}}\) does not scale as \(\LUV^2\).` | P5 item 10 (Major) | **YES**: theorem statement |
| W01 | ch02 L247 | `compact gauge group, generators \(T^a\) anti-Hermitian in the` → `compact gauge group, generators \(T^a\) Hermitian in the` | P5-1 | borderline |
| T01 | ch09 L197 | `not solved here. It is recorded in Chapter~17.` → `not solved here.` | P5-3 | no |
| T02 | ch09 L231 | `Two distinct properties matter.` → `Three distinct properties matter.` | P5-2 | no |
| E01 | appE L239 | `An interpolator requires the modular spectrum of \(K_D\) for a` → `An interpolator requires the modular spectrum of \(H_D\) for a` | P5-6 | no |
| K02 | appJ L51-55 | see the block below (supersedes J01) | gk290 Finding 2 + P5-8 (L_IR half) | no |
| K03 | appJ L120-121 | see the block below | gk290 Finding 2 | no |
| K04 | ch18 L23 | see the block below | gk290 Finding 2 | no (gatekeeper ruling; author may overrule) |
| H01 | appH L138 | `Kontsevich's formality theorem supplies` → `Kontsevich's formality theorem~\cite{Kontsevich2003formality} supplies` | P1-P7 | no |
| H02 | appH L1793 | `orthogonal-Euler-pair classification therefore does not apply to it.` → `orthogonal-Euler-pair classification~\cite{MorinelliNeebOlafsson2025Orthogonal}`⏎`therefore does not apply to it.` | P1-P5 (cite half) | no |
| H05 | appH L4831-4833 | `so the representation already uses the selected branch.`⏎`\begin{equation}`⏎`  \operatorname{tr}M(\mu)=\cos^2` → `so the representation already uses the selected branch.`⏎`At \(n=1\), on the sub-family \(\sigma=0\), \(\tau=1\pm d\) of the paragraph on the per-ray heat-trace constant, the monodromy trace is`⏎`\begin{equation}`⏎`  \operatorname{tr}M(\mu)=\cos^2` | P2-P3 | no |
| H06 | appH L7080 | `supplying the single consumable estimate left open` → `supplying the single estimate left open` | P3-F9 (L6955) | no |
| H07 | appH L7082 | `This paragraph records derivations that discharge the two-point-kernel non-degeneracy step under explicit hypotheses and scope what the bilocal reading` → `This paragraph records an exact reduction and conditional bounds for the two-point-kernel non-degeneracy step under explicit hypotheses and scopes what the bilocal reading` | P3-F9 (L6957); gk290 Finding 3 | no |
| H08 | appH L8736-8737 | `\(\Lambda_{\mathrm{eff}}=3/L_{\mathrm{IR}}^2\) is a choice consistent with`⏎`that functional` → `\(\Lambda_{\mathrm{eff}}=3/L_{\mathrm{IR}}^2\), with \(L_{\mathrm{IR}}\) the corresponding`⏎`de~Sitter radius, is a choice consistent with that functional` | P5-8 (L_IR half) | no |

**K02** (appJ L51-55). OLD:
```latex
        The holographic boundary-entropy vacuum of Chapter~12
        supplies a consistent mechanism that can cancel the
        leading \(\Lambda_{\mathrm{UV}}^4\) contribution against
        a boundary term. The specific working value
        \(\Lambda_{\mathrm{eff}}=3/L_{\mathrm{IR}}^2\) is a choice
```
NEW:
```latex
        The holographic boundary-entropy vacuum of
        Chapter~\ref{ch:hbev} supplies a mechanism that replaces the
        leading \(\Lambda_{\mathrm{UV}}^4\) contribution by an
        infrared boundary datum, conditional on the boundary-to-bulk
        conversion of mass dimension one that Theorem~\ref{thm:Leff}
        requires. The specific working value
        \(\Lambda_{\mathrm{eff}}=3/L_{\mathrm{IR}}^2\), with \(L_{\mathrm{IR}}\) the
        corresponding de~Sitter radius, is a choice
```
The following line, "compatible with that mechanism, not a derived necessity.", is kept.

**K03** (appJ L120-121). OLD:
```latex
and a consistent
regulation of the leading vacuum-energy term. Every stronger
```
NEW:
```latex
and a regulation of the leading vacuum-energy term that is
conditional on the boundary-to-bulk conversion required by
Theorem~\ref{thm:Leff}. Every stronger
```

**K04** (ch18 L23). OLD:
```latex
  \item a consistent regulation of the leading vacuum-energy term
```
NEW:
```latex
  \item a regulation of the leading vacuum-energy term, conditional
        on the boundary-to-bulk conversion of Theorem~\ref{thm:Leff},
```
The following ch18 line, "via the holographic boundary functional.", is kept.

New BibTeX entries: unchanged from r1 (`bib-insert-r1.bib`, appended by the kit `append_bib`). Both records were VERIFIED by citecheck; see proposal-r1.md and review-r1 "Literature".

### Reasons, item by item

The r1 reasons for K01, W01, T01, T02, E01, H01, H02, H05 and H08 are unchanged and carry over from proposal-r1.md "Reasons, item by item". The H08 part of the r1 "J01 / H08" reason applies to H08 alone.

- **K02 (supersedes J01).** review-r1 Finding 2 establishes the following.
  - "supplies a consistent mechanism that can cancel the leading Λ_UV⁴ contribution against a boundary term" states the ch12 mechanism without the condition that K01 adds.
  - ch12 L39-41 says the chapter *replaces* the bulk term rather than cancelling it.
  - ch12 L251 calls the equality "dimensionally incomplete".

  The NEW text uses the chapter's own verb ("replaces … by an infrared boundary datum"), states K01's condition, and keeps the J01 definition of `L_IR` (the de Sitter radius fixed by `\Lambda_{\mathrm{eff}}=3/L^2`). It also replaces the hard-coded "Chapter~12" by `Chapter~\ref{ch:hbev}`. The label is defined once, at ch12:2.
- **K03 and K04.** Both state "a consistent regulation of the leading vacuum-energy term", listed among the results obtained. They now carry the same condition, citing `thm:Leff` (defined once, at ch12:203). The r1 statement that "no other passage repeats" the unconditional claim held only for the literal grep of "scale as" / "not scale". It is superseded by Finding 2: these are the three remaining sites.
- **H06.** "consumable" is dependency jargon, removable without loss. Deleting it leaves "the single estimate left open by the paragraph above", with the same meaning. The r1 reason ("process language") is withdrawn. The manuscript text of H06 is unchanged from r1, and review-r1 accepted it.
- **H07.** With "that discharge" deleted, the r1 NEW text left "and scope what…" without a subject. The r2 NEW text is the review's, verbatim: "records an exact reduction and conditional bounds for the two-point-kernel non-degeneracy step under explicit hypotheses and scopes what the bilocal reading …". It matches the paragraph's own title ("exact reduction of the two-point-kernel gap and conditional non-degeneracy bounds") and the paragraph's closer, which keeps the assumptions assumed. It contains no closure verb.
- **H03 / H04: dropped.** See "Withdrawn from r1" under Result. gk288 P6 was a false positive, so no appH ad-operator formula is edited.

### Items not included

**Author-only** (CLAUDE rule 2). None is edited. Items 1-6 of proposal-r1.md stand unchanged:
1. G "CLOSED CONDITIONALLY";
2. closer consolidation;
3. status-wording drift;
4. the appI citation gap;
5. the ledger header order;
6. the Problem A title harmonisation.

The review's "For the author" section is copied below, under "Author decision needed".

**Routed to the chapter-number sweep** (`CORR.283-deferred.chapter-N-sweep` / `CORR.hardcoded-chapter-numbers`, which cover hard-coded Chapter and Appendix references generically):
- appH L2476 "Chapter~8 … Chapter~3" (P1-P1). This also sits in the Problem A Missing-step paragraph, a status passage.
- appH L2510 "the fluctuation split of Chapter~5" (gk290 pass 2 N1). It sits in the Problem B Missing-step paragraph, a status passage.
- appH L2583 "the Chapter~5 split" (P2-P1).
- ch17 L795-800 hard-coded appendix letters (P5-5). These are in the control document and need the author to confirm that no status text is involved.

Two hard-coded "Chapter" literals are removed in this package, but only incidentally, not as part of the sweep:
- T01 removes "Chapter~17", because the pointer was false;
- K02 replaces "Chapter~12" by `\ref{ch:hbev}`, as part of the gatekeeper's verbatim text.

**Declined, with reason:** unchanged from proposal-r1.md (ghost sign, L4727, notation reuse, typographic items, Steinhaus–Weil, L5618, ch16 `ass:dictionary`).

**Queued by review-r1 for a later batch** (not in 290):
- appH L1333 `\mathsf a_k=\mathrm i[X_k,\mathsf u]`;
- the stale "preceding paragraph" pointers at L7275, L7287 and L7292;
- optional rewording of L4839 at n=1;
- the em dash at L8906;
- a frontier note on the Lorentzian boundedness of `eq:Smatrix`;
- the Steinhaus–Weil SME consultation.

**Optional ECG precision (review-r1 Finding 8):** not applied, as directed.

## Claim classification

- **Established derivations or identities:**
  - W01: the generator convention follows from `eq:covdev` and `eq:fieldstrength`;
  - T02: the count;
  - E01: the symbol, from the same appendix;
  - H05: the trace identity, its root, and that it is the `n=1` case;
  - H08 and the `L_IR` clause of K02: the de Sitter relation.
- **Established textual facts:**
  - K01-K04: the theorem and its three summaries now match the condition stated in the ch12 remark. The condition itself remains an open input;
  - T01: ch17 has no record;
  - H07: the new opener matches the paragraph's title and closer;
  - the withdrawal of gk288 P6: `\mathrm{ad}_\mu` is defined at appH L3201 and extended at L2191.
- **Literature (record verified; support read from the abstract):** H02.
- **Literature (record verified; support confirmed by the gatekeeper):** H01.
- **Unresolved, unchanged:** the boundary-to-bulk conversion for `eq:Leff`. Problem G stays OPEN.

## Proposed changes

All changes are the in-line replacements of the items table, applied by `make_payload_r2.py` with `pk.replace_once` (exactly-once OLD in PRE and in the running buffer), plus `append_bib` for the two entries. Each item replaces only its OLD bytes, and every surrounding sentence is kept.

- No new `\label`.
- New references, each defined exactly once (checked by the generator):
  - `\eqref{eq:Leff}` (ch12:215);
  - `\ref{ch:hbev}` (ch12:2);
  - `\ref{thm:Leff}` (ch12:203).
- Two new `\cite` keys, both in the spliced bib.

The spliced files in this folder are the integrator's targets:
- `appH-microscopic-proofs-spliced-r2.tex`;
- `ch12-hbev-spliced-r2.tex`;
- `ch02-preliminaries-spliced-r2.tex`;
- `ch09-ultraviolet-spliced-r2.tex`;
- `appE-rar-bridge-spliced-r2.tex`;
- `appJ-summary-spliced-r2.tex`;
- `ch18-epilogue-spliced-r2.tex`;
- `namcg-spliced-r2.bib`.

Stale passages elsewhere:
- The unconditional summary statements of the ch12 mechanism at appJ and ch18 are covered by K02-K04.
- ch17 L43-44 and ch16 L59-64 carry the same condition gap. They are Chapter 17 and chain/scope text, so they are author-only (see "For the author" items 2-3) and are not edited.
- `L_{\mathrm{IR}}` and `K_D` have no other site.

## Verification scripts

- `items_src_r2.tex`: the authoritative OLD/NEW, 14 items (K01 W01 T01 T02 E01 K02 K03 K04 H01 H02 H05 H06 H07 H08).
- `bib-insert-r1.bib`: the two entries, unchanged.
- `make_payload_r2.py` → `make_payload_r2.out`. It runs:
  - the PRE pins (8 files, ch18 new);
  - the **review pin**: the sha1 of `review-r1.md`;
  - the **review-verbatim** guard: the H07, K02, K03 and K04 OLD/NEW must equal the 8 fenced blocks of the review's "Corrected snippet" section modulo whitespace. Its positive control tampers K03 and must fire;
  - an assertion that H03, H04 and J01 are absent, and that the appH `\mathrm{ad}^x` count is unchanged (4);
  - exactly-once checks;
  - the kit `check_payload` with all 20 positive controls FIRED;
  - the kit bib guards, with 6 BCTRL FIRED per entry;
  - backslash survival, with its control FIRED;
  - per-file `\command` accounting;
  - the status-vocabulary guard, with 3 controls FIRED;
  - ref-defined-once, which asserts the ref set is exactly {eq:Leff, ch:hbev, thm:Leff}, with its control FIRED;
  - the POST hashes.
- `verify_290_r2.py` → `verify_290_r2.out`: the H05 and W01 mathematics, each with a tooth. The H03/H04 block and its lowered-index tooth are removed.
- `cert-r2.log`: the out-of-repo compile certificate.

### Reproduction pack

Run from the repository root.

```
python proposals/290-batched-corrections-scan202/make_payload_r2.py
```
Expected invariant lines:
```
items parsed: 14
items: K01 W01 T01 T02 E01 K02 K03 K04 H01 H02 H05 H06 H07 H08
review pin: review-r1.md 4f1432e53c70faf8cdeec27a54c912820a41844d OK
review snippets verbatim (mod whitespace) ['H07', 'K02', 'K03', 'K04']: CLEAN
CTRL-FIRED review-verbatim
payload guards: CLEAN            (then 20 x CTRL-FIRED, 0 DEAD)
backslash-survival: CLEAN / CTRL-FIRED backslash-survival
per-file command accounting: CLEAN
status-vocabulary: CLEAN         (3 x CTRL-FIRED)
ref targets defined once: ['ch:hbev', 'eq:Leff', 'thm:Leff'] CLEAN / CTRL-FIRED ref-defined-once
appH ad^x sites unchanged: 4
new bib keys: ['Kontsevich2003formality', 'MorinelliNeebOlafsson2025Orthogonal']
chapters/appH-microscopic-proofs.tex PRE d3ac8458dd9bfa8831491e608778c5d07e89b030 1631873  POST 087d64171191576c2d64d48c9d5598f74f38a753 1632156  (delta +283)
chapters/ch12-hbev.tex PRE 96572a2dcde0bdb5ffa70509feef5231c0c609b0 16688  POST 584f76e90ce57e6a514460d003d7ca33e0983dd3 16830  (delta +142)
chapters/ch02-preliminaries.tex PRE 5656eaea0e323dbba378b1122c1d11d0772a66ad 23781  POST 57a64d7e105cf50ea91aa762fb194bd0847c0b22 23776  (delta -5)
chapters/ch09-ultraviolet.tex PRE 8a7de91b75c789be23fa38c35dbb29185ccf6216 16637  POST f0cfc2f145399c4f3875a4d8f5a0e4469c66816e 16609  (delta -28)
chapters/appE-rar-bridge.tex PRE 27fc388e6a124af2c46dcb9dff20585b19e73397 14068  POST ceee49ea54a5cc038d3536a2a2865b48d99062c3 14068  (delta +0)
chapters/appJ-summary.tex PRE 505a34f09c658e52121a2ec4636f471db4cef34f 5814  POST aca0b8ea434ca642a96973eba42d13e0d9c8baf2 6094  (delta +280)
chapters/ch18-epilogue.tex PRE 6f32f4a39a3b130e6522d702e934e6427beedb15 4399  POST 989de164f20b5fba5d19cb40c75893e443a29a2a 4472  (delta +73)
bib/namcg.bib PRE 9990907df1522911e2f183348a5952bd762ed188 45613  POST 44e884dbf55a1a2322a301abf0f654522bcb2c05 46313  (delta +700)
```

```
python proposals/290-batched-corrections-scan202/verify_290_r2.py
```
Expected output:
- H05: the display minus the recorded n=1 trace is 0; the root is `d**4/(d**4 + 4)`; the n=2 tooth is True.
- W01: Hermitian True; the anti-Hermitian tooth is False.
- `ALL CHECKS PASS`.

Compile certificate (scratch outside the repository; `P=proposals/290-batched-corrections-scan202`):
```
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=$P/appH-microscopic-proofs-spliced-r2.tex chapters/ch12-hbev.tex=$P/ch12-hbev-spliced-r2.tex chapters/ch02-preliminaries.tex=$P/ch02-preliminaries-spliced-r2.tex chapters/ch09-ultraviolet.tex=$P/ch09-ultraviolet-spliced-r2.tex chapters/appE-rar-bridge.tex=$P/appE-rar-bridge-spliced-r2.tex chapters/appJ-summary.tex=$P/appJ-summary-spliced-r2.tex chapters/ch18-epilogue.tex=$P/ch18-epilogue-spliced-r2.tex bib/namcg.bib=$P/namcg-spliced-r2.bib --probe "remark following the proof requires" --probe "Three distinct properties matter" --probe "corresponding de" --probe "the monodromy trace is" --probe "infrared boundary datum" --probe "exact reduction and conditional bounds" --probe "regulation of the leading vacuum-energy term"
```
Recorded output (`cert-r2.log`):
```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 660 pages, 4627134 bytes
probe 'remark following the proof requires': 1
probe 'Three distinct properties matter': 1
probe 'corresponding de': 3
probe 'the monodromy trace is': 1
probe 'infrared boundary datum': 3
probe 'exact reduction and conditional bounds': 1
probe 'regulation of the leading vacuum-energy term': 2
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```
Probe counts:
- "corresponding de": 3 hits, from K02, H08, and the pre-existing ch03:605 "corresponding deformation-quantization".
- "infrared boundary datum": 3 hits, from K02 plus the pre-existing appE L240 and ch17 L43-44 (checked by a whitespace-normalised count over `chapters/*.tex`: 1 + 1).
- "regulation of the leading vacuum-energy term": 2 hits, from K03 and K04.

## Decisions Taken

- **All r1 decisions are kept** (generator convention, appE `K_D`, K01 wording, ch09 pointer, chapter-number routing, appI, MNO key).
- **H03/H04: dropped**, per review-r1 Finding 1. The manuscript defines `\mathrm{ad}^Y_\mu=[Y^\mu,\cdot]` (L3201, L2191), so the old formulas are correct. Rejected alternative: keeping the notation change as a "harmonisation" with L2398-2401. That would make the item-196 paragraph inconsistent with L2191-2257.
- **K02 absorbs J01.** One replacement covers the whole appJ item-5 sentence, so the two edits cannot collide on the same line.
- **K04 kept**, per the gatekeeper's ruling that ch18 §`sec:concl-obtained` is correctable prose. It is flagged for an author overrule (drop K04 if so).
- **ECG precision not applied**, as directed. `L_IR` is defined by the relation itself, so the existing wording is correct.

## Milestone assessment

Routine. This is a correction batch. K01-K04 bring a theorem sentence and its three summaries into line with the condition stated in the theorem's own remark, an M3-type correction of integrated claims. No critical-path step is derived.

## Status-label recommendation

From ch17 `sec:ch17-done` and the problem-ledger appendix, the critical-path set at the full-GR / matrix-derived scope is A, B, C, D1, E, F, G-derived and N. No label is affected, and none is recommended to change.

## Author decision needed

This package needs no author decision on its own text, except the optional overrule of K04 (item 4 below). The review's "For the author" section is copied verbatim:

> These items are status wording or author-only. Package 290 edits none of them.
>
> 1. **Problem G "CLOSED CONDITIONALLY".** Sources: gk288 B1, pass 4 B2, pass 5 F2.
>    - The wording appears at ch17 L485 and at appH L8740-8742. appH L8734-8735 also says the boundary functional "regulates Λ_eff once an infrared entropy density is supplied".
>    - After K01, `thm:Leff` carries a second, unnamed condition: the boundary-to-bulk conversion. This should enter the author's decision on that wording.
> 2. **ch17 L43-44.** "Replacement of a bulk quartic by an infrared boundary datum (Theorem~\ref{thm:Leff})" sits in the list of results obtained from named hypotheses. Its condition is not a named Assumption. The options are to name it as an assumption or to qualify the item. This is Chapter 17 text, so it is author-only.
> 3. **ch16 L59-64.** Item 11 is "Λ_eff is set by boundary entanglement after an ultraviolet subtraction", and L63-64 calls it a theorem "inside the list of assumptions". This is the same condition gap as item 2. It is a chain/scope statement.
> 4. **ch18 L23 ruling.** I judged it correctable prose (Finding 2), not scope text. The author may overrule this; if so, drop K04 from r2.
> 5. **Earlier author items.** The proposal's author-only items 1-6 remain open:
>    - closer consolidation;
>    - status-wording drift (L893, the B closers, L5044, L5687, L7070 and L7289, the Problem E closers, and the missing "conditional; not closure" tags);
>    - the appI uncited studies;
>    - the ledger header order (## 209 before ## 200);
>    - the Problem A title harmonisation between ch17 and appH.
> 6. **Chapter-number sweep sites in status passages.** The sweep will touch status passages at appH L2476 (A Missing step) and L2510 (B Missing step), and at ch17 L795-800 (appendix letters). The author should confirm before the sweep runs.

## Remaining open step

- The boundary-to-bulk conversion of mass dimension one for `eq:Leff` (ch12 remark), part of Problem G. Optionally, conditioning the `eq:Leff` display inside the theorem.
- Citations still missing:
  - Steinhaus–Weil (SME consult);
  - appI (author-blocked).
- The hard-coded Chapter and Appendix sweep sites listed above.
- The author-only status-wording items, including ch17 L43-44 and ch16 L59-64.
- The review-r1 queued items.

## Special instructions for the gatekeeper

- **Scope of re-verification.** Per review-r1, the r2 check covers the changed items only:
  - H07;
  - K02, K03 and K04;
  - the H03/H04 removal;
  - the routing list;
  - the H06 reason;
  - the pins and certificate.

  K01, W01, T01, T02, E01, H01, H02, H05, H06 (text), H08 and the bib are byte-identical to r1. ch12, ch02, ch09, appE and bib POST are unchanged from r1, and appH differs only by the H03/H04 removal and H07.
- **Verbatim check.** The generator compares H07 and K02-K04 against the fenced blocks of the sha1-pinned `review-r1.md`.
- **Do not assert:** that the boundary mechanism of Problem G is derived; that any problem advanced; or any label change.
