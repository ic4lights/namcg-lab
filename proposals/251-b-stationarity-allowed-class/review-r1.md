VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict

The central algebra (the stationarity functional has a codimension-one kernel on the traceless symmetric sector for non-scalar \(H_D^{(0)}\)) is correct and I re-derived it independently by a different method; the whole reproduction pack (pins, anchor uniqueness, byte accounting, CRLF, backslash-survival control, verify 60/0, generator, compile certificate) reproduces exactly; the scope is honestly bounded and no status/priority/completion label is touched.

## Source reading

Digest + targeted reads (no full scan; not due until ordinal 168, and no definition/assumption/scope/status passage is changed — the edit refines one conditional sentence in place). Digest status: compact, tree-hash `5eb8ea5a9ce9a6ca`, `dirty-chapters: yes` (expected; the author keeps `chapters/` dirty, and `make_digest --check` is vacuous as freshness evidence on this tree, so I re-hashed the PRE pin live rather than trusting digest hashes). No unreadable files.

Read in full this session:
- `proposals/251-b-stationarity-allowed-class/proposal-r1.md` (18,129 B, sha1 `5e12e6425a1a048a...` — matches the task pin), `JOURNAL.md`, `verify_251.py`, `gen_payload_251.py`, `verify_251_output.txt`, `cert_251_output.txt`.
- `chapters/appH-microscopic-proofs.tex` L2199–2383 (the whole Problem-B section `sec:status-B`: ledger label, first law, Missing step, stationarity criterion, P-family, counted deformation space, bounded no-go, fixed-volume correction, interface-deformed cone).
- `chapters/ch17-agenda.tex` L640–739 (critical-path order, completion criterion, Problem-B item L707–710).
- Grepped `appH` for `codimension`, `proper subspace`, `N(N+1)/2` to check consistency/redundancy; confirmed `ass:EE` is defined at `ch06-entanglement-equilibrium.tex:71`.

PRE pin re-verified live: `chapters/appH-microscopic-proofs.tex` sha1 `ed05c448cbe81952e2105e6a27f358747f6a4420`, 1,403,707 B, 7,357 CRLF, 0 bare LF — matches the task pin and the proposal.

## Claim under review

Sub-lemma: for a non-scalar modular Hamiltonian \(H_D^{(0)}\) (not a multiple of the identity), the stationarity allowed class \(A=\{\delta\rho:\ \delta\rho\) traceless symmetric,\ \(\operatorname{Tr}(\delta\rho\,H_D^{(0)})=0\}\) is a codimension-one subspace of the traceless real-symmetric sector, so \(\dim A=N(N+1)/2-2\); for scalar \(H_D^{(0)}\) the functional vanishes identically and \(A\) is the full sector, \(\dim=N(N+1)/2-1\). Manuscript change: one inline refinement of appH L2250 ("proper subspace" → "codimension-one subspace of dimension \(N(N+1)/2-2\)"), +37 B.

Original target — Problem B (replica Ward identity). Current ledger label, appH L2202–2205, quoted verbatim: **"Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."** Status: OPEN. Priority: CRITICAL PATH.

Completion criterion (ch17 L707–710): Problem B is a lemma only when `ass:EE` is no longer an assumption, fixed-volume variations include the non-conformal tensor block, and the derivation does not invoke `ass:dictionary`. This package advances none of the three clauses.

## Checks performed

Directly verified (re-ran or re-derived myself):

- **Central algebra, independent re-derivation.** I re-derived the kernel dimension from scratch and confirmed it with an explicit hyperplane-kernel construction (kernel built as \(\{e_i-(w_i/w_j)e_j\}\), checked for membership, linear independence, tracelessness/symmetry and zero pairing — deliberately *not* the researcher's SVD-rank method). Non-scalar \(H_D^{(0)}\) gives \(\dim=N(N+1)/2-2\); scalar gives the full sector \(N(N+1)/2-1\). Checked at \(N=2,3,4,5,6,7,8\) (off-default \(N=6,8\) beyond the researcher's set) giving kernel dims \(1,4,8,13,19,26,34\). Counterexample teeth: (i) an almost-scalar \(H\) (\(I+10^{-9}\times\)traceless) still gives codimension 1, so the result needs only *non-scalar*, not *generically* non-scalar; (ii) a diagonal traceless \(H\) still gives codimension 1; (iii) the scalar control gives a zero Riesz vector (whole sector). The non-degeneracy of the trace pairing on the traceless symmetric sector (functional identically zero iff \(H_{\mathrm{tr}}=0\)) is the load-bearing step and holds. The real-symmetric convention matches the manuscript (appH L2245–2248 uses "traceless symmetric" and the symmetric-matrix trace pairing).
- **P-family supporting claim, independent re-derivation.** Verified \(\operatorname{Tr}(G_1BG_1P)-\tfrac12\operatorname{Tr}(G_1B)=\tfrac12\operatorname{Tr}(BY)\), \(Y=2G_1PG_1-G_1\); forward (family member \(\Rightarrow Y=\lambda I\)); converse (solving \(Y=\mu I\) returns the family member with \(\lambda=\mu\), not \(\mu-1\)); and a perturbed-\(P\) teeth check (non-scalar \(Y\), nonzero response). Checked at \(N=2,3,4,6,8\).
- **`verify_251.py` re-run** under a 300 s cap: EXIT 0, `TOTAL: 60 checks, 0 failures`, `ALL CHECKS PASS`. Kernel dims \(1,4,8,13,26\) for \(N=2,3,4,5,7\); scalar controls give the full sector \(3,5,9,14,27\). Matches the captured `verify_251_output.txt`.
- **`gen_payload_251.py` re-run** under a 300 s cap: PRE sha1 `ed05c448...`/1,403,707 B; `CTRL backslash-survival FIRED`; `INS old 74 B -> new 111 B (delta +37 B)`; POST sha1 `fc20cb3a...`/1,403,744 B; `POST recomputed by slicing: MATCH`; `GEN OK`. Deterministic (re-run reproduces the identical spliced file).
- **Payload pipeline.** Anchor "the allowed class is then a proper subspace on which the linear functional" occurs exactly once in PRE (count 1), 0 times in POST; the NEW phrase occurs exactly once in POST and 0 times in PRE (the refinement is new, not redundant). Byte accounting: OLD 74 B, NEW 111 B, delta +37 B; POST 1,403,744 = PRE 1,403,707 + 37; slice recompute matches. CRLF preserved: POST has 7,357 CRLF, 0 bare LF (line count unchanged). Backslash survival: NEW contains exactly one `\(` and one `\)`, and the generator's injected delimiter-stripped control fires (item-144 lesson).
- **Compile certificate re-run** (out-of-repo scratch dir, full book): `CERT PASS`, `rc=[0,0,0,0]`, 0 undefined citations/references, 0 multiply-defined, 0 bibtex warnings, **Overfull hbox total 0 / >2.0pt 0 / max 0.000pt**, 591 pages, probe `codimension-one` found once, throwaway `git diff --check rc=0` with the injected-trailing-space control FIRED. Matches `cert_251_output.txt` exactly. Right-margin discipline satisfied (no Overfull box at all, let alone above 2pt).
- **Classification honesty and labels.** The refinement is conditional on `ass:EE` and on non-scalar-ness, both flagged as not derived. No status/priority/completion label is changed; Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No new `\label`/`\ref`/`\cite`; no bib change.
- **Consistency.** The new "codimension-one" statement is consistent with the existing codimension-one hyperplane statement at appH L3087 (Gaussian conical-contact class) — both are instances of "nonzero linear functional \(\Rightarrow\) codimension-one kernel"; no contradiction and no redundancy (L2250 is the general fixed-algebra criterion, L3087 the specific Gaussian-class response).

Not verified / not applicable: no citations added, so `citecheck.py` was not run (none needed). No prior-round review exists for item 251 (this is round 1).

## Findings

- **minor** — `proposal-r1.md`, "Decisions Taken" (minimality claim). The proposal states the refinement "is the smallest text that accurately records the result". The integrated NEW text is accurate, but the "smallest" claim is slightly overstated: the load-bearing fact is "codimension-one", and the explicit dimension \(N(N+1)/2-2\) is a derived quantity (computable from "codimension-one" plus the sector dimension \(N(N+1)/2-1\) already recorded at appH L2262). A shorter phrasing such as "a codimension-one subspace" would also accurately record the codimension-1 fact. The researcher's choice to keep the explicit dimension matches the manuscript's existing inline style and is documented, so this is a defensible editorial decision, not an error. **Required action: none** (observation only; the integrated text is accurate and needs no change).

No blocking or major findings.

**Classification per the 2026-11-20 derivation-first priority (reported explicitly, task 6):** this is a **minor structural sub-lemma** — a sharpening of an existing manuscript statement (the allowed class from "proper subspace" to "codimension-one of dimension \(N(N+1)/2-2\)"). It is **not** a derivation-grade input for the B missing-step clause: the missing step requires *deriving* \(\delta S_D=0\) from microscopic dynamics (scout route R1, the Ward-flow/Schwinger–Dyson derivation), which this kinematic characterization of the kernel does not supply, nor does it discharge `ass:EE` or advance the completion criterion. It is also **not** a "no-data statistic" in the pejorative sense — it is a genuine, exactly-checkable refinement, honestly scoped and consistent with the manuscript. Per the directive it is lower priority than attacking the actual missing step and does not change the priority calculus for Problem B. The researcher's own "Comparison with the original target" and "Milestone assessment" sections state this honestly, so there is no overclaim.

## Scope of what is established

- **Established** (linear algebra, verified): the codimension-one kernel dimension for non-scalar \(H_D^{(0)}\) (\(\dim=N(N+1)/2-2\)); the scalar full-sector control (\(\dim=N(N+1)/2-1\)); the P-family solution set and its converse; the traceless-sector condition count \(N(N+1)/2-1\).
- **Conditional:** the refinement at appH L2250 is conditional on `ass:EE` and on \(H_D^{(0)}\) not being a scalar; the non-scalar-ness of \(H_D^{(0)}\) on the locked vacuum is **not** derived and is explicitly not claimed.
- **Open / unresolved** (unchanged by this package): deriving \(\delta S_D=0\) from microscopic dynamics (the Missing step); discharging `ass:EE`; supplying the explicit branch-locus \(P\) and deciding the shape fork; recording the matrix-to-chart map and evaluating the stationarity response for a nontrivial deformation; establishing the area contribution and its relation to the emergent metric.
- **Classification:** PROGRAMME CONDITIONAL. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The package is a structural sub-lemma, not a DERIVED step.

Still OPEN. The most promising next avenue for Problem B (not originated here) is the scout route R1 Ward-flow / Schwinger–Dyson derivation of \(\delta S_D=0\), which would consume this kernel-dimension fact once the actual \(H_D^{(0)}\) of the locked vacuum is identified; that is a full derivation, correctly out of scope for this round.

## Recommended disposition

Integrate as-is. The text is an accurate inline refinement recording the codimension-one result (the explicit dimension is a defensible style choice), the anchor is unique, the pipeline reproduces byte-for-byte, the certificate passes with zero Overfull boxes, and no label is touched. The minimality observation above is informational and requires no change.

## Corrected snippet

Not needed — the proposed NEW text is accurate as written. For the record, the integrated sentence reads:

> "Conditional on Assumption~\ref{ass:EE} and on \(H_D^{(0)}\) not being a scalar, the allowed class is then a codimension-one subspace of dimension \(N(N+1)/2-2\) on which the linear functional \(\delta\rho\mapsto\operatorname{Tr}(\delta\rho\,H_D^{(0)})\) vanishes; the non-scalar-ness of \(H_D^{(0)}\) is not derived here."

No extra assumptions beyond those already stated (`ass:EE`, non-scalar \(H_D^{(0)}\), traceless real-symmetric sector, real-symmetric convention consistent with appH L2245–2248).
