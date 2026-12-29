# Core-aspect register delta, proposal 319 (route (a), rounds 1-4)

Working artifact under proposals/319-route-a-assumption-dictionary/. Not manuscript text.
Tree state at reading: appH-microscopic-proofs.tex sha256 prefix 5be30a0035bd9fbe,
1,797,401 bytes, CRLF 10792, bare LF 0 (item-229 POST pin, verified by check_319.py,
re-run at rounds 2, 3 and 4: 45 PASS / 0 FAIL / EXIT=0). Line numbers are current-tree line
numbers; label sites verified by check_319.py.

Round-2 edits (m5, with F1/F3/F4): rows 1, 3, 4 and 9 and the Flags block are updated so that
the register no longer inherits the round-1 hypothesis-class wording, the absolute "has no
candidate" claim, or the "inconsistency" characterisation. Rows 2, 5-8 and 11 are
unchanged from round 1. (Correction, m6: the round-2 header note claimed rows 1, 2, 5-8 and
11 were unchanged; row 1 in fact carries the F2 wording added at round 2 - "The assumption is
existential over fields; product-level consumption (appH:670(ii)) is what places it on a
class" - so row 1 is listed as a round-2 edit above. The round-1 register bytes were not
preserved when the register was first edited in place; the round-1 wording of row 1 is
recoverable only from the quotations in review-r1.md and the summary table in
proposal-r1.md.)

Round-3 edit (m6, this pass): header note corrected as above and this edit note added; no
register row is otherwise changed. Pre-edit sha256
f8c4d7fabbb0f0863880f50b5818edbbc16da81af18044194b2fb7d3befe3e69 (8826 bytes), preserved
byte-for-byte as core-register-319.pre-r3.md. The post-edit sha256 cannot be recorded inside
the file it hashes; it is recorded in proposal-r3.md ("Decisions Taken") and in
register_r3_hashes.txt.

Round-4 edit (R3 register half, this pass): row 3's pointer "per-class note in the
r2 proposal, section 3" becomes "per-class note in the r3 proposal, section 2" and the
Flags block's "any option in the r2 proposal" becomes "any option in the r3 proposal";
the header line and the check-round list are updated accordingly. No register row's
substance and no emergence classification changes, and no register row is added or
retired. Pre-edit sha256
06e68d5a23ec020641ae74411dd9711a73459b39cf67dc0a72de8d9db3433b52 (9786 bytes),
preserved byte-for-byte as core-register-319.pre-r4.md. The post-edit sha256 cannot be
recorded inside the file it hashes; it is recorded in proposal-r4.md ("Decisions Taken")
and in register_r4_hashes.txt. core-register-319.pre-r3.md remains pinned as the r3
pre-edit artefact.

Emergence classification key:
- emergence-preserving: the aspect keeps spacetime/metric emergent as stated.
- emergence-critical: the aspect carries the bridge from matrix data to the emergent
  description; deriving, relaxing or retiring it changes what is claimed derived.
- candidate-for-redaction: a passage or assumption that no longer earns its place
  (none flagged by this package; the carrier clause is author-approved and its
  retirement, if any, is an author decision, not an agent proposal).

| # | Aspect | file:line | What it states | Dependents (open problems / derivations) | Classification |
|---|--------|-----------|----------------|------------------------------------------|----------------|
| 1 | ass:dictionary | ch03-matrix-action.tex:361-380 | Infrared bridge: [X_mu, Phi] <-> i Theta_{mu nu} D^nu Phi plus higher-derivative corrections; quadratic commutator term must generate the kinetic term of eq:Smicro including its sign ("a matching condition, not an established result"); sharpened quadratic-transfer no-go (kinetic tensor K congruent to g^(0), nowhere proportional to it; sign an independent datum). The assumption is existential over fields; product-level consumption (appH:670(ii)) is what places it on a class. | A (target), F (heat-kernel attribution), G (cut identification), D/D1 (selection datum), ch08 consumption | emergence-critical |
| 2 | eq:dictionary / eq:dict-again | ch03:367-373; ch17-agenda.tex:394-399 | The commutator-to-covariant-derivative correspondence itself. | every chain consuming the dictionary; A routes (a)/(b) | emergence-critical |
| 3 | eq:Dmu-Phi (printed left action) | ch03:230-233 | D_mu Phi = partial_mu Phi - i A_mu Phi acting on the I index. | eq:Smicro, eq:Phi-eom, eq:gauge-eom, heat-kernel chain; the obstructed half of the route-(a) carrier clause | emergence-critical; its left-action half is unattainable in every supplied class on a nondegenerate bivector under (H1) exact unital product preservation + (H3a)/(H3b) exact or derivative-type remainder + (H4) Pf Theta != 0, and is unsupplied under (H3c) (corpus-absence, not a theorem); the rank-2 zero-defect subclass (appH:674(v)) is outside the negation. Basis differs by class (proposal 319 negation; per-class note in the r3 proposal, section 2) |
| 4 | S_matter (unspecified matter term) | ch03:142-157 (eq:Smatrix), 182-186; **appH:8158 (direct source)** | eq:Smatrix carries + S_matter(Psi, X^mu). ch03:182-186 states only that matter fields are "functions of the matrices X^mu in the sense of the Weyl map ... The existence of such a map is enough for now." The direct source for the absence is appH:8158: "the matter term S_matter of Equation eq:Smatrix is a symbolic placeholder that has never been specified". | A route (a) carrier origin; D/D1 selection underdetermination (appH:8165-8166: closing the selection "would require an explicit S_matter or lift") | undocumented core aspect (used, never stated); no candidate for the carrier is specified in the integrated corpus - a specified matter sector is not excluded (ass:frame-lock, ch03:280-287, is a live unexcluded mechanism) |
| 5 | eq:Phi-transform + field-content record | ch03:295-305 | Bifundamental transformation law; "It is a choice of field content. It is not derived from Presentation A alone; it is the additional structure that Presentation B puts in by hand so that a vierbein can exist." | ch04 vierbein existence, ch05 split (eq:split-preview), D1; context for the carrier clause (the author rejected naming eq:Phi-transform in the clause, ledger L9772 F1) | emergence-critical |
| 6 | def:matrix-coords (c-number default) | ch03:99-115 | Theta may be an operator in the fully dynamical theory; c-number treated for leading IR analysis. | scalarity dichotomy (appH:176), rank-4 paragraph (appH:182 "Definition~\ref{def:matrix-coords} allows Theta to be an operator") | emergence-preserving (Theta remains the expectation of the matrix commutator, appH:124-126) |
| 7 | def:matrix-coords-ext (K tensor) | ch03:188-221 | K^{mu nu} = theta^{alpha mu} g_{alpha beta} theta^{beta nu}; "This definition adds no fundamental metric"; K^{-1} nowhere proportional to g. | kinetic-sign no-go (appH:10673-10674), sec:status-D, E | emergence-critical (protects the no-fundamental-metric commitment) |
| 8 | ass:frame-lock | ch03:280-287 | Frame-locking vacuum; Goldstone modes "available to be eaten by a connection, as in Chapter 10." | candidate matrix origin of A (option R1/alpha); D1 | emergence-preserving as stated; undocumented (no matrix realization exhibited); itself Presentation-B by-hand structure |
| 9 | Missing step route (a) carrier clause | appH:3516-3523; author decision A-302-2 (ledger L9752, L9772) | Route (a) must supply "the Presentation-A carrier, that is the origin in the matrix model, of the field Phi^I{}_A whose existence that assumption asserts, with its left action in Equation eq:Dmu-Phi". | Problem A closure; the target of this package | emergence-critical; bounded by this package (left-action half obstructed or unsupplied per class, per row 3; origin half has no candidate specified in the integrated corpus) |
| 10 | Kinetic-sign no-go clause + exits | ch03:374-378; appH:10673-10674; overall-sign paragraph appH:3167-3193 | Real non-degenerate Theta + Lorentzian g^(0): every quadratic contracted transfer yields K-type kinetic tensor; sign is a datum; four named exits with costs (one overturns eq:g-from-e). | A, E, D1, N | emergence-critical |
| 11 | sec:ch17-done item 1 (scope statement) | ch17-agenda.tex:710-739 | DERIVED = "no remaining assumed premise"; item 1: dictionary derived OR chains re-derived; "Renaming the same map does not meet this item". | sufficiency of routes (a)/(b); the whole matrix-derived label | scope statement controlling completion |

## Flags

- **Recorded structural gap / underdetermination (not staleness, and not a demonstrated
  inconsistency).** #9 (carrier clause, author-approved) demands that Presentation A supply
  the origin of Phi^I{}_A with its printed left action, while #4 records that Presentation
  A's matter term is a placeholder never specified (appH:8158; ch03:182-186 records only
  that a Weyl map is "enough for now"), #5 records the bifundamental field content as
  Presentation-B by-hand structure, ch03:353-357 records the full Presentation-A-to-B
  derivation as "not supplied in full in the source notes", and appH:8165-8166 records the
  selection as "constrained but underdetermined as datum", closing which "would require an
  explicit S_matter or lift". No integrated derivation bridges these records. The passages
  are each current; the gap is in the route structure, not in any single paragraph, and it
  is an underdetermination rather than a contradiction. Whether to characterise it as a
  structural **inconsistency** is the author's optional label, not this register's finding.
- Stale aspects: none found among the aspects examined. The incompatibility-locus
  paragraph (appH:670-674) and the commutator-lift paragraphs (appH:8168-8169) are
  mutually consistent (appH:674 explicitly recovers the status-D defect "without the
  embedding ansatz"); all cited labels exist and are uniquely defined (check_319.py).
  Note for scope: the two obstruction records do not carry the same weight - the rank-4
  record (appH:670-674) is independent of the embedding ansatz, while the constant-Theta
  record (appH:8168-8169) takes the ansatz as input, and appH:164-166 separately records
  that the flat Abelian constant-Theta class does not identify the induced connection with
  the connection of the ch03 kinetic term.
- Load-bearing for multiple OPEN problems: #1/#2 (A, F, G, D/D1), #4 (A, D, D1),
  #5 (C, D1, E chain via vierbein), #10 (A, E, D1, N).
- Undocumented: #4 (S_matter used in the fundamental action, never stated beyond
  "enough for now"; direct absence source appH:8158); #8 (Goldstone-eaten mechanism
  asserted, no matrix realization).
- No redaction candidate flagged; no emergence commitment is placed at risk by any option
  in the r3 proposal.