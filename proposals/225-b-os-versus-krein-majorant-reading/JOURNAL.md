# JOURNAL — item 225, B.os-versus-krein-majorant-reading, round 1

## M1 — source pins and frontier record (read)

- Verified pins against live bytes:
  - chapters/appH-microscopic-proofs.tex: sha1 d39752ea2e28b887f800e1f73129dc4c80562bcf, 1,350,461 B, 6,769 CRLF, 0 bare LF, status-sentence count 21. MATCHES the dispatch pin.
  - reports/ledger.md: sha1 9969b893237f4539217c93c6ab3c563d02ba08ac, 1,082,291 B. MATCHES.
  - reports/graph/frontier.yaml: sha1 ada9eb5fb93d4e4bad4249c0a26185f6eb5d44b6, 2,857,590 B. MATCHES.
  - reports/sme-scout-20261215-1733.md: sha1 02bdbbb76ef8e716632a6b01c329641c88d7ab8a.
- Read the frontier edge record B.nonblock-h2-os-versus-krein-majorant-reading (frontier.yaml L3827-3847): named_as, requires_symbols, available_from, missing_inputs, prior_attempts [], state untried, rank 8, closable_now "conditional - a scoped package only if the originator states one reading with its src; otherwise an honest fork statement (closes nothing)", and the post143/144/145/146/147/148 notes.
- Read the coupled edge B.nonblock-h2-pstar-positivity-first-order-t (L3848-3869): rank 10, "input (I) requires this positivity for the reconstruction it posits, so the edge and B.nonblock-h2-os-versus-krein-majorant-reading are coupled".

## M2 — ledger blocks 220-224 (read)

- Read ledger ## 220 (L6353-6408): input (I) introduced; the P_*-recompute; the corrected LINEAR framing; avenue 3 "OS reading vs gauge-fixed Krein/BRST-majorant reading (a real fork)".
- Read ledger ## 221 (L6409-6471): the linear solution space; avenue 4 the fork.
- Read ledger ## 222 (L6472-6539): the clause-(1) extraction; avenue 4 the fork; scout Task 3 pointer.
- Read ledger ## 223 (L6540-6647): the smooth-class Claim 8; avenue 3 "resolving input (I) / the OS-vs-gauge-fixed Krein/BRST-majorant fork".
- Read ledger ## 224 (L6648-6763): the null-space decomposition; the chain-3 tail "fork rank 8, wald-side rank 8, locality rank 9, positivity rank 10".

## M3 — manuscript passages (read, line probes verified)

- appH L2690-2773: the chain-3 record (items 220-224 paragraphs), including the input-(I) hypothesis clauses at L2730, L2738, L2748, L2759, L2769.
- appH L2773-2812: the Gauss-law edge sector and the Pairing sentence at L2796 (re-tiered by item 219): "with the reflection of the chart alone the doubled coefficients of the connection operator on that class jump across the slice, and the flat-cone statement is not established for them here."
- appH L2954-2990: item 216 (the RDM along reflection-breaking directions) and item 217 (Dirac fields and the reflection of the slice; L2979 "Which of P and P_* gives the conjugate ... is not derived here").
- appH L2991-3006: item 218 (The conjugate of the half-space state and the matrix gauge transformations): the three pairings (L2992), Lemma O (L2994), the gauge transformations select the pairing (L2996-3000), the reflected two-point forms (L3002), the Consequence for rho_D under input (I) (L3004), the closer (L3006: "The reconstruction is an input here ... it is not inherited from a reflection of the matrix integral").
- appH L4158-4186: the recorded Krein/majorant structure in the Problem D/E paragraphs (L4169 "the Hilbert--Schmidt form as its majorant in the sense of Krein spaces"; L4179 "the positive form ... is a majorant of the covariant form").
- ch17 L115-144 (Problem B criterion), L663-687 (the completion sequence; L671-676 the ass:dictionary gating).
- appH L2225-2235: the Problem-B Missing step.
- Line probes verified against live bytes: L2769, L2796, L2991, L2994, L2996, L3002, L3004, L3006, L4169, L4179 all FOUND.

## M4 — proposal/review records (read)

- proposals/218-b-halfspace-conjugation/proposal-r1.md §3-4: the reflected two-point forms (G5: "P_* gives a^1 negative (the Krein structure ...). The chart alone gives a positive form, its majorant."); the OS input (I) and its three conditions (a) measure invariance, (b) reflection-stable test algebra, (c) positivity.
- proposals/218-b-halfspace-conjugation/review-r1.md avenue 3 (L151): "Relax (I) toward the gauge-fixed Krein/majorant reading. That reading selects the chart-alone pairing ... so deciding between the OS and BRST-majorant readings of the half-space state is a real fork."
- proposals/218-b-halfspace-conjugation/review-r2.md avenue 3 (L117): same, "The majorant reading selects the chart-alone pairing, treated at L2721."
- proposals/218-b-halfspace-conjugation/proposal-r2.md avenue 3 (L261-262): same.
- reports/sme-scout-20261215-1733.md Task 3: the Gupta-Bleuler/Krein triplet analyses (Bajalan et al.) as the closest logical-shape template; the RP-failure results (Lu-Shao; Grosse-Wulkenhaar) as constraints showing RP must be proved, not assumed; "no published work frames the OS-reconstruction-vs-gauge-fixed-Krein/BRST-majorant choice as NAMCG does". Pointers only, not independently verified by this package.

## M5 — analysis and branch decision (derived)

Determined the fork is LIVE (Branch B), not forced:
- The OS reading (input (I)) is a stated hypothesis, not derived (appH L3006 says so explicitly).
- The gauge-structure selection (L2996-3000) selects P_* conditional on the OS condition (b); it does not derive that the state space IS the OS reconstruction.
- Lemma O (L2994) cuts against BOTH readings equally (neither is inherited from a reflection of the matrix integral).
- The Krein/BRST-majorant reading is raised as "a real fork" by the reviews but not developed in the manuscript (no BRST complex, no Krein-space state-space construction for the half-space state).
- The framework is compatible with both at the level of the recorded statements.
- The missing ingredient: a derivation of the half-space state space from the matrix integral.
- Ranked avenues: (1) the positivity edge (rank 10, positive-aimed, supplies a derivation-grade input the OS reading consumes); (2) the Krein/BRST route (no named machinery; plausible outcome is the same no-go in a further class; recorded at the bottom, not proposed).

Wrote proposal-r1.md (Branch B, honest fork statement, no integrable text) and verify_pins.py.
## M6 — verification run and finalization

- Ran verify_pins.py (python -I): 29 MATCH lines (4 sha1 + 3 size + 3 structure + 17 line probes + 2 positive controls), final line ALL CHECKS PASS, exit 0. The two positive controls (L2770 and L3005 must NOT carry the cited probes) confirm the line probes are not vacuous.
- Wrote proposal-r1.md (Branch B, honest fork statement, no integrable text, no status sentence, no label).
- Pins worked against: appH sha1 d39752ea2e28b887f800e1f73129dc4c80562bcf (1,350,461 B, 6,769 CRLF, 21 status sentences); ledger sha1 9969b893237f4539217c93c6ab3c563d02ba08ac (1,082,291 B); frontier sha1 ada9eb5fb93d4e4bad4249c0a26185f6eb5d44b6 (2,857,590 B); scout sha1 02bdbbb76ef8e716632a6b01c329641c88d7ab8a.
- No files outside proposals/225-b-os-versus-krein-majorant-reading/ were changed. No git write commands run.
