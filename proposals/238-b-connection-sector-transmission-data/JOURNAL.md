# JOURNAL — item 238 (B.nonblock-h2-connection-sector-transmission-data), round 1

**Goal.** Determine whether the recorded NAMCG structure (doubling gluing, matrix action,
rotation symmetry, bounded jumping potential) DETERMINES the connection-sector transmission
data on the replica cover, extending the item-236/237 identification beyond the uniform
scalar family. A positive determination is derivation-grade input for Problem B's missing
input (2). Derivation-first qualification: stop if the only plausible outcome is a wider
no-go.

**Steps taken.**

1. Verified pins at session start: frontier.yaml `df852c9037e0891071839f321b1b84e05e38d720`
   (3,502,752 B); ch17-agenda.tex `76e2d8bfbb938631eae3295fa3caef30097e6e34` (39,763 B);
   ledger.md `d77115495c3f3b986ba11295154a78b7a5080feb` (1,167,119 B);
   appH-microscopic-proofs.tex `87c3c02c7abf7f31ee4487815af11f49de324f1a` (1,361,047 B).
   All MATCH. Digest is compact; `make_digest --check` treated as vacuous (dirty tree).
2. Read the frontier edge entry `B.nonblock-h2-connection-sector-transmission-data`
   (frontier.yaml L4083-4101): chain-3 head, rank 9, state untried; named_as from
   review-236-r1 avenue 2 and proposal-r1 item 2; missing_inputs include the scout R2
   Fursaev-Miele caveat (lead only); closable_now assessment recorded.
3. Read the Problem B ledger entry (appH L2195-2235) and the item-235/236/237 payloads
   (L2236-2328) in full; the anchor `\paragraph{Which first law is established
   (conditional; not closure).}` at L2330 verified unique by direct string count (=1) and
   the item-237 end + blank + anchor contiguity verified (=1).
4. Read the connection-sector passages relied on, in full: appH L2394-2425 (flat-cone term,
   fibre-internal index L2402, bounded endomorphism and ghost operator L2408, sector table
   L2417), L2806-2835 (DtN data; heat kernel = scalar x fibre identity L2811; caveat list
   L2815; P_* conditions L2819-2824; ghosts L2831), L3057-3092 (doubling structure
   L3058-3064; Dirac/P_* L3079-3092), L3094-3114 (pairing selection L3099-3103; positivity
   and c=-1 exclusion L3105; rho_D consequence L3107; reconstruction-is-an-input L3109).
5. Read ch17-agenda.tex: Problem B criterion, the order list (L647-669) and the gating
   sentence (L671-676) verbatim.
6. Read the lineage (no re-derivation): proposals/236 proposal-r1 + review-r1; proposals/237
   proposal-r2, review-r2, verify237_r1.py structure, JOURNAL pattern; ledger ## 235/236/237
   verdicts; sme-scout-20261218-0859.md R2 section (FursaevMiele1997, lead only).
7. Derived the determination: gauge transformations + OS positivity select P_* with index map
   L_*=diag(-1,1,1,1) (a basis) = pullback Jacobian diag(1,-1,1,1) (A basis, normal one-form
   component flips) — the same map, exact symbolic conjugation; rho_D doubling gluing
   identifies the field at every ray by the constant index map; the item-237 Friedrichs
   argument applies per eigencomponent (fibre-inert principal symbol, bounded endomorphism,
   no fibre holonomy) giving (tau,sigma)=(lambda,0), full jump L(x)1 (det=1); 2n even gives
   lambda^{2n}=1, so every component closes on the free cone lattice mu^2=(k/n)^2; radial
   form bounded below; sigma<0 obstruction bites no component; odd-ray counterexample
   (antiperiodic component would get (Z+1/2)) marks the hypothesis-class boundary; ghosts
   carry the scalar data.
8. Wrote verify238_r1.py (44 checks, sections A-G, sympy+numpy). First run: 3 failures —
   B2 (sympy Float-vs-Integer structural inequality from np.eye seed), E1 (a `nonzero`
   assumption on sigma blocked the solution sigma=0), F4 (point-tolerance control could not
   see the steep attractive-root crossing). Fixed all three with exactly-once patches; also
   upgraded D2 to sign-change detection.
9. Re-ran: 44/44 PASS, exit 0; output saved to verify238_r1_output.txt (62 lines).
10. Teeth demonstration outside the repo (temp dirs created via tempfile, removed after):
    corruption L_*->+Id4 gave exit 1 with A1a/A1b/A6a/A6b failing; corruption closure
    exponent 2n->n gave exit 1 with C1d/G1/G3 failing. All nine built-in F-section controls
    fired in the real run.
11. Re-verified the four pins at session end (all MATCH); computed deliverable sha1s and
    byte counts.
12. Wrote proposal-r1.md with the DRAFT payload fence; canonical bytes, payload_kit guards
    and the out-of-repo compile certificate are deferred to the revision round (item-237
    precedent); every number and identity in the fence is pack-verified.

**Result.** Positive determination (conditional): the recorded structure determines the
connection-sector transmission data as (tau,sigma)=(lambda,0) per eigencomponent of the
pairing index map, equivalently the normal one-form component antiperiodically glued and the
tangential components periodically, with the free cone lattice for every component. Problem B
stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (ch17 gating on Problem A). No files
outside the assigned proposals/ folder were changed.

---

# Round 2 (r2) — revision round, 2026-12-18

Gatekeeper review-r1 verdict (verbatim, line 1): "VERDICT: ACCEPT WITH REQUIRED REVISIONS
| MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 1/0". Single blocking finding:
a documentation miscount (the pack has nine F-section positive controls, not eight); the
round must also ship the deferred full payload certification.

**Steps taken (r2).**

1. Read review-r1.md in full. Confirmed Finding 1 locations by grep: proposal-r1.md L380,
   L404, L412, L539 and this journal's step 10 ("All 8 built-in"). Confirmed the true
   count: verify238_r1_output.txt lines 45-53 carry nine F-CTRL PASS lines (F1, F2, F2b,
   F3, F3b, F4, F5, F6, F7); arithmetic 11+3+11+4+3+9+3=44.
2. Re-ran the r1 pack (python -I verify238_r1.py; stdout captured in memory, the immutable
   output file untouched): exit 0, "TOTAL: 44 checks, 0 failures", stdout byte-identical
   to the pinned verify238_r1_output.txt (sha1 f6b843be1ca5364efdc29b4a3a40878eb79307c1,
   5,628 B). The four r1 artifacts were not modified.
3. Fixed this journal's step-10 miscount in place ("All 8 built-in F-section controls" ->
   "All nine built-in F-section controls", exactly-once byte replacement). proposal-r1.md
   keeps the miscount as pinned history (byte-immutable; correction recorded in
   proposal-r2.md, item-237 precedent). Journal hashes: old (pre-fix)
   2506913d9be1b08d7d40e03343ff431bb2062420 / 5,035 B; after the in-place fix
   68bacfb6a9b153f37c6d10aa915983da8214518a / 5038 B; the final hash (fix + this entry) is recorded in proposal-r2.md.
4. Findings 2-3 (optional) NOT applied and NOT bundled: the payload fence of record is
   byte-verbatim the proposal-r1.md fence. Finding 4 is author-directed and not against
   item 238; routed to the orchestrator, no action here.
5. Built the canonical payload from the r1 fence verbatim (CRLF + wrapped-closer
   trailing, item-237 convention): scratch/payload238_r2_canonical.tex — 3,752 B, 67
   backslashes, 43 CRLF, sha1 3f1449dd1a174c4ccdd5f838e9f1225f8af0f7bc
   (scratch/build238_payload.py; scratch/emit238_payload.py cross-check: fence rebuild ==
   canonical, EMIT CROSS-CHECK PASS).
6. payload_kit guards (scratch/guard238_r2.py): guards CLEAN; all 24 positive controls
   FIRED; escape_survival(fence -> payload) = {}; token_counts pin all 17 backslash
   command tokens of the fence (27 occurrences), derived from the fence and cross-checked
   against the build pins; cite_keys=set() (no citation).
7. Out-of-repo compile certificate (scratch/cert238_r2.py, item-108): PRE pin verified
   (87c3c02c7abf7f31ee4487815af11f49de324f1a / 1,361,047 B); splice before the unique
   anchor (PRE L2330 -> POST L2373; payload POST lines 2330-2372); POST sha1
   8285d3b6f8f38c724e173f53a05025b8dd726bee / 1,364,799 B = PRE + 3,752 B (independent
   slice recomputation; PRE preserved byte-for-byte outside the insertion point, item-237
   payload verbatim exactly once). pdflatex;bibtex;pdflatex;pdflatex rc=[0,0,0,0];
   undefined citations 0, references 0, multiply defined 0; Overfull hbox total 0, >2pt 0,
   max 0.000pt (recorded baseline item-237: 0/0/0.000); 579 pages; PDF probes
   'Transmission data of the connection sector' and 'the pairing selected for its reduced
   density matrix' x1 each; throwaway-repo git diff --check rc=0 with trailing-space
   control FIRED; scratch trees removed. CERT PASS.
8. Wrote proposal-r2.md (Finding-1 correction record, optional-findings decision record,
   full certificate block, explicit no-citation / no-label-change / no-closure statements,
   reproduction pack). No files outside this folder and scratch/ (git-ignored) were
   changed; build_check.py and make_digest.py were NOT run (orchestrator-exclusive); no
   git write command was run. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
