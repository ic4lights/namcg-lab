# JOURNAL — item 240, edge B.nonblock-h2-per-ray-nonuniform-data (round r1)

Append-only. Every version of a deliverable is pinned (sha1 + size) BEFORE it is superseded.
Repo pins at dispatch (verified by direct hash, all MATCH, zero discrepancy):
- chapters/appH-microscopic-proofs.tex sha1 681437c7bbeba54084fc1aef3b8ba6770a17d022 / 1,367,249 B
- chapters/ch17-agenda.tex sha1 76e2d8bfbb938631eae3295fa3caef30097e6e34 / 39,763 B
- reports/graph/frontier.yaml sha1 458a66da763d89ce13394fb6a7094184be165b51 / 3,627,363 B / 8,324 lines
- reports/ledger.md sha1 92fce83a7bc0c728b7986a407f6e1c079a4db078 / 1,181,351 B / 7,910 lines
- scratch/digest.md sha1 e32f4245551a8f1a200f879fc6b255a7129864b2 / 27,844 B; make_digest --check: DIGEST CURRENT (caveat: vacuous on dirty tree; direct hashes used instead)
- HEAD 2424c83e9a6d5c77ddd434a6e124f0c1d39e5f51, branch local/gpu, dirty tree (expected)

## r1 — 2026-12-18 (session 1, resumed after compaction)

- Source reading: digest + targeted reads. Read in full: Problem B ledger label (appH L2202-2205),
  missing step (L2225-2234), item-235 classification (L2236-2286), item-236/237 (L2288-2328),
  item-238 (L2330-2371), item-239 payload + closer (L2373-2400), anchor L2402 (grep count 1),
  symmetry paragraphs L3129-3149 (R_pi, inversion I, parity count), Dirac paragraph L3151-3162;
  ch17 L640-679 (order + gating); frontier edge record L4195-4264, dispatch_order_post239;
  ledger ## 239 entry; review-236-r1 avenues + finding 4 (closer repetition); proposal-236-r1
  remaining-open-step item 3; review-235-r2 L81 + proposal-235-r3 L504-509 (edge namings);
  review-239-r1 avenues; sme-scout-20261218-0859 (R1/R2/R4 routes); verify235_r1_spectrum.py
  conventions (P, J, T(mu), Bloch reduction, branch-by-branch root scanning).
- Anchor re-verified live: "Which first law is established" occurs exactly once (appH L2402).
- Derivation notes (model-internal, all to be verified by verify240_r1.py):
  1. Per-ray class: (tau_j, sigma_j), tau_j>0, sigma_j real, j=0..2n-1, rays chi_j=j*pi, ell=pi.
     J_j=[[tau_j,0],[sigma_j/tau_j,1/tau_j]], P=[[cos(mu*ell),sin(mu*ell)/mu],[-mu*sin(mu*ell),cos(mu*ell)]],
     det P = det J_j = 1. Monodromy M(mu) = (P J_{2n-1})...(P J_0) in SL(2,R).
     Single-valuedness on the cone (chi mod 2*pi*n) <=> 1 in eig(M) <=> tr M(mu) = 2 (SL(2)).
     THIS IS THE MONODROMY PRODUCT TRACE CONDITION the edge requires.
  2. Uniform sub-case: M=(JP)^{2n}, tr M = 2*T_{2n}(tr(JP)/2) (Frobenius) => T_{2n}(T/2)=1,
     recovering the integrated item-235 classification exactly; free case tr M = 2cos(2 n pi mu),
     roots mu in (1/n) Z.
  3. Convention analysis (sheeted cover): the manuscript's "slice lifts to 2n rays chi_j=j*pi"
     (L2241) plus free lattice mu in (1/n) Z (single-valuedness mod 2*pi*n) force the sheeted
     convention: projection to the base normal-plane angle is phi = chi mod 2*pi, sheets
     [2 pi k, 2 pi k + 2 pi). Under it, the lift of the base rotation by pi (R_pi = rotation by pi
     of the (x^1,x^2) plane, the normal plane to Sigma) is chi -> chi + pi (mod deck chi -> chi+2pi),
     i.e. the cyclic ray shift j -> j+1 mod 2n — the SAME shift as the item-235 Bloch symmetry
     "chi -> chi + ell" (L2259-2260), whose invariant data are exactly the uniform data.
     Consequence: at the level of ray-attached scalar data, R_pi/I equivariance forces UNIFORMITY;
     the general per-ray class is the class of NON-equivariant (off-rotation-invariant) directions,
     where the manuscript's discrete symmetries constrain the insertions built from the data
     (parity count, appH L3145), not the data themselves. The proposal-language assertion in
     235-r3/236-r1 ("the per-ray case the symmetries actually impose") is read accordingly and is
     not a claim about the integrated text; no integrated-text discrepancy.
  4. Period-n (half-turn chi -> chi + n pi, ray j -> j+n) sub-class: tau_{j+n}=tau_j,
     sigma_{j+n}=sigma_j. Then M = Q^2 with Q = (P J_{n-1})...(P J_0) (n-ray half-circle), and
     tr M = (tr Q)^2 - 2 (Cayley-Hamilton, det Q = 1), so the branch equation becomes
     (tr Q)^2 = 4, i.e. tr Q = +/-2: an equation in n factors instead of 2n.
     Descent note: for n odd this half-turn covers the base rotation by pi (a lift of R_pi);
     for n even it is a deck transformation (covers the base identity). Either way it is a model
     symmetry with the period-n invariant class.
  5. n=1: Q = P J_0, tr Q = T(mu) single-ray = item-235 T formula with ell=pi; (tr Q)^2=4 <=>
     T=+/-2 = the two branches T=2cos(pi k), k=0,1. Exact recovery of item 235.
  6. n=2 explicit (hand-derived, to be sympy-verified): with c=cos(pi mu), s=sin(pi mu),
     tr Q = c^2 (tau_0 tau_1 + 1/(tau_0 tau_1))
           + (cs/mu)(tau_1 sigma_0/tau_0 + tau_0 sigma_1/tau_1)
           + (s^2/(mu^2 tau_0 tau_1)) sigma_0 sigma_1
           - s^2 (tau_0/tau_1 + tau_1/tau_0)
           + (cs/(mu tau_0 tau_1))(sigma_0+sigma_1).
     Uniform check: reduces to T(mu)^2 - 2 (Cayley-Hamilton for Q=(PJ)^2).
     NOTE: entry b_j of P J_j is s/(mu*tau_j), NOT s/tau_j — first hand expansion had this wrong;
     the script checks the corrected form numerically against the direct product.
- Entry-formula error caught by hand before scripting: first pass wrote (PJ)_{12} = s/tau (missing
  1/mu); numeric spot at mu=0.7, tau=1.3, sigma=-0.8 exposed it (det(PJ) computed 0.90 instead of
  1). Corrected; det(PJ)=1 re-verified. This is exactly the kind of error the script's teeth must
  catch; recorded here per the append-only rule.
- Closer discipline: item-239 closer ends "Problem~B remains open and PROGRAMME CONDITIONAL."
  (L2399-2400); the same sentence also closes the symmetry paragraphs L3127/L3149/L3162 and
  item-235 L2285-2286. Payload closer will use a distinct formulation (no repetition of that exact
  sentence), per review-236 finding 4 and the dispatch.
- Next: write verify240_r1.py, run it (cap <= 10 min), save output, read back, then write
  proposal-r1.md, then pin everything.
## r1 session-2: verification finalisation, S6.G2 cyclicity, class-scope refinement

1. Script iteration history (verify240_r1.py, four runs):
   - Run 1: np.trace batch bug (np.trace defaults to axes (0,1); on batched (K,2,2)
     monodromy it traced the batch axis) -> fixed with tr2(M)=M[...,0,0]+M[...,1,1]
     everywhere. Det conditioning: |det-1| scales with ||M||^2 (sigma/(mu tau) entries
     grow as mu->0; wide sweep reaches ||M|| ~ 2.9e10) -> conditioning-relative
     tolerances (S1.1b, S7) with ||M|| reported; exact identities carried by the
     symbolic checks. abs() placement bugs in S6.G1/S7 fixed.
   - Run 2: worst_off init -1e9 -> np.inf. eig ill-conditioned at parabolic roots
     (tr M - 2 = (lam-1)^2/lam touches zero quadratically; M generically defective at
     roots) -> SVD kernel vector of M-I instead of eig (residual 7.95e-14). Endpoint
     roots missed (tau=1 integer root exactly at mu=6.0) -> scan margins 6.002/4.002.
     numpy 2.x float() on 1-element arrays -> [0] indexing.
   - Run 3: 38 checks PASS; S6.G2 CONTROL-MISSED (|dtr| = 8.88e-16).
   - Run 4 (final): S6.G2 restructured; 39 checks, 11 positive controls, ALL FIRED,
     ALL GREEN, EXIT=0.

2. S6.G2 cyclicity finding (structural, recorded in the script comments): the
   factor-order control as originally designed is mathematically impossible. With
   M_PJ = (PJ_{2n-1})...(PJ_0) and M_JP = (J_{2n-1}P)...(J_0P), the atomic word of
   M_JP is a cyclic rotation of the word of M_PJ (move the leading P to the end), so
   M_JP = P^{-1} M_PJ P exactly: the traces are identically equal for ALL data and the
   spectrum cannot distinguish per-factor order. A one-position roll of the jump data is
   likewise a cyclic relabeling and is trace-invariant, so it cannot serve as a control
   either. The trace condition IS direction-sensitive (G4 reversal fires, |dtr| = 2.14).
   Final encoding: S6.G2a CHECK of the conjugacy identity (PASS, residual 1.11e-16) +
   S6.G2b CONTROL that M_JP != M_PJ entrywise (FIRED, max diff 1.28e+00).

3. Class-scope refinement (payload drafting): the session-1 note "R_pi forces uniformity"
   is refined to a lift-dependent statement. Cover convention: the flat cone is the
   n-sheeted cover of the chart transverse to the slice, angular projection chi mod 2pi,
   rays fall in pairs over the two sides of the slice, deck group = sheet shifts
   chi -> chi + 2 pi k. Lifts of R_pi (rotation by pi about Sigma): chi -> chi+(2k+1)pi.
   - k=0 lift = the Bloch shift chi -> chi + ell of the classification; its data
     invariants are EXACTLY the uniform data (ray shift j -> j+1).
   - n odd: the half-turn chi -> chi + n pi (= sigma_ell^n) is the UNIQUE order-two lift;
     its invariants are the period-n data (the M = Q^2 class).
   - n even: no lift of R_pi has order two (every lift squares to a nontrivial deck
     transformation delta^{2k+1}); the half-turn is then the deck transformation
     delta^{n/2}, and period-n data are its invariants.
   - Chart inversion I: same action on ray labels as R_pi (extra factor is a rotation
     along Sigma, trivial on ray labels).
   Hence: the symmetries do not impose non-uniform data at the data level; the per-ray
   class is the non-equivariant class. This corrects the frontier-edge wording "the case
   the R_pi and inversion-I symmetries actually impose" (proposal-language of 235-r3 /
   236-r1 read accordingly); the integrated text at L3132/L3138 is NOT contradicted (it
   concerns coefficient fields, which are deck-invariant, so their R_pi parity is
   lift-independent; the lift analysis concerns ray data only).

4. Right-margin scan (r1 best-effort; full compile certificate deferred to r2 per
   dispatch): payload compiled in a minimal document outside the repo reproducing the
   book geometry (7in x 10in, inner 0.9in, outer 0.45in), lmodern, T1, microtype,
   amsmath/amssymb/amsthm/mathtools, setstretch 1.12, emergencystretch 2em; two pdflatex
   passes, EXIT=0 both, ZERO Overfull \hbox lines, no errors, no undefined control
   sequences. Temp build directory was outside the repo (deletion denied; left in %TEMP%).

5. Payload file: payload_240_r1.tex, CRLF, UTF-8 no BOM, 4793 bytes after CRLF
   conversion. Two \paragraph blocks, each with its own scoped status sentence; the
   final sentence is distinct from every existing closer in the region (no repetition of
   "Problem~B remains open and PROGRAMME CONDITIONAL.", per review-236 finding 4).
   Anchor re-verified live: "\paragraph{Which first law is established (conditional; not
   closure).}" occurs exactly once (count==1), preceded by the item-239 closer + blank
   line. Insert-only before the anchor.

6. Final pins (run 4; BEFORE any supersession):
   - verify240_r1.py: sha1 df2234906a0eb6cc89328099836bb0c81d2be4a7, 33327 bytes.
   - verify240_r1_output.txt: sha1 2935508d4acfd699372b8bd3571b3ea5c07910fa, 7731 bytes.
     SUMMARY line: "39 checks, 11 positive controls; FAILS=0, CONTROLS-MISSED=0",
     "RESULT: ALL GREEN", EXIT=0.
7. Payload amendment (same session): explicit jump matrix added inline in block 1 -
   J_j = (smallmatrix) tau_j & 0 ; sigma_j/tau_j & tau_j^-1 - so the n=2 closed form is
   self-contained. Re-scanned: fresh temp dir outside repo, two pdflatex passes, EXIT=0,
   ZERO Overfull \hbox, no errors, no undefined control sequences.
   FINAL payload pin: payload_240_r1.tex sha1 4bfba1c23868f921ff22e32225038e416b181e95,
   4882 bytes, CRLF, UTF-8 no BOM (supersedes the 4793-byte version pinned in item 5).
   Insertion accounting for the integrator: insert payload bytes (4882, ends with CRLF)
   plus one blank line (CRLF, 2 bytes) immediately before the anchor line; total insertion
   4884 bytes; POST appH size = 1367249 + 4884 = 1372133 bytes.
8. Final payload pin correction: the 4882-byte version lacked a trailing CRLF (the original
   Write content ended without a final newline; neither the EOL conversion nor the J_j edit
   added one). Trailing CRLF appended; file re-scanned (fresh temp dir, two pdflatex passes,
   EXIT=0, ZERO Overfull \hbox, no errors). FINAL FINAL payload pin:
   payload_240_r1.tex sha1 f84555e1bf43cd2703436e0236a05d19b8b8c828, 4884 bytes, ends with
   CRLF, bare LF 0, no BOM. Insertion accounting for the integrator: payload (4884, ends
   CRLF) + one blank line (CRLF, 2 bytes) immediately before the anchor line; total
   insertion 4886 bytes; POST appH size = 1367249 + 4886 = 1372135 bytes. The proposal
   payload fence was verified byte-identical to the file (normalized EOL).

## r2 - 2026-12-18 (gatekeeper review-r1: ACCEPT WITH REQUIRED REVISIONS; obligations R0-R6)

0. Review pin discrepancy (recorded per append-only rule): the dispatch quoted the review as
   "sha1 e1cb17742377ce6d46ca4c7eebe82661" - 32 hex chars (sha1 is 40) and not a prefix of the
   actual hash. File identified by size + content; actual review-r1.md pin:
   sha1 e1cb17742377ce6d251f30d846ca4c7eebe82661 / 29,468 B. Verdict as dispatched:
   ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | FLAGS RESEARCHER-DECISION | OPEN 0/3.

1. R5 script fixes (directed; comments only, byte-length-neutral):
   - verify240_r1.py L16 header comment: "(J P)^{2n}" -> "(P J)^{2n}" (Major 1 / Minor 1).
   - verify240_r1.py L99 monodromy() docstring: "(injected error G3)" -> "(injected error G4)"
     (Minor 2; the reversal control is S6.G4). L98 "order='JP' ... (injected error G2)" NOT
     flagged by the review and G2 remains the correct family label (G2a check + G2b control);
     left untouched (minimal change).
   - OLD pins (before supersession): script sha1 df2234906a0eb6cc89328099836bb0c81d2be4a7 /
     33,327 B; output sha1 2935508d4acfd699372b8bd3571b3ea5c07910fa / 7,731 B.
   - NEW pins: script sha1 b15654b142c3c4292cd3ab650a73037b7baa2788 / 33,327 B; re-run output
     BYTE-IDENTICAL to the r1 output (sha1 2935508d4acfd699372b8bd3571b3ea5c07910fa / 7,731 B;
     deterministic rng(240)): "39 checks, 11 positive controls; FAILS=0, CONTROLS-MISSED=0",
     "RESULT: ALL GREEN", EXIT=0. JOURNAL backup taken before this append:
     scratch/JOURNAL_240_r1_backup.md sha1 576ae7fcfc0fd1145c1c4310a29b9613fe65cf7a / 12,566 B
     (verified byte-identical).

2. Disposition of every review-r1 finding:
   - Major 1 (Finding 1, "(JP)^{2n}" false matrix identity): ADOPTED as the CLARIFYING VARIANT
     (review-sanctioned option): "For uniform data \(M=(PJ)^{2n}\), conjugate to the
     classification's \((JP)^{2n}\), and \(\operatorname{tr}M=2T_{2n}(T(\mu)/2)\), recovering the
     branch equation above,". Chosen over the minimal fix because it also records the conjugacy
     M_JP = P^{-1} M_PJ P (appH L2254-2260 classification convention) and cannot be re-misread;
     the variant contains the minimal fix's correction verbatim. Payload edit A.
   - Major 2 (Finding 2, traversal-reversal sentence false physically): ADOPTED - the review's
     corrected sentence verbatim (only line wrapping differs). Payload edit A.
   - Major 3 (Finding 3, "rays fall in pairs over the two sides of the slice"): ADOPTED - the
     review's corrected sentence verbatim (only line wrapping differs): rays fall over the two
     halves of the slice in the transverse chart, n rays over each, even j over x^1>0, odd j over
     x^1<0. Payload edit B.
   - Minor 1: fixed (item 1 above).
   - Minor 2: fixed (item 1 above).
   - Minor 3 (roots-vs-spectrum shorthand): ADOPTED - "The roots \(\mu\) of the trace condition
     give the angular spectrum and hence the spectral input..." (roots are mu; the angular
     spectrum is the set of mu^2, appH L2262). Payload edit D.
   - Minor 4 ("rotation along \(\Sigma\)" loose): ADOPTED - mirrors appH L3145: "its additional
     factor being the rotation by \(\pi\) of the \((x^3,x^4)\) plane". Payload edit C.
   - Minor 5 (r1 proposal remaining-open-step item 5 dropped sigma<0): ADOPTED in proposal-r2.md
     (registered no-go class is uniform tau=1 AND sigma<0, appH L2274-2278); proposal-r1.md is
     byte-frozen, so the correction lives in the r2 revision record.
   - Observation 1 (author-directed pre-existing): no package action, per dispatch.
   - Observation 2 (pointer imprecision "L2297/L3130"): fixed in the proposal-r2.md revision
     record text only (record-level; no payload/manuscript change).

3. R1 canonical bytes (DIRECTED convention, item-239 lineage): trailing blank line EMBEDDED
   INSIDE the file (ends \r\n\r\n); splice = pure byte-string insertion before the anchor;
   POST = PRE + len(payload file bytes). r1 file-external convention NOT used. Byte count and
   POST recomputed independently; r1's 1,372,135 NOT carried forward. PRE re-verified live:
   appH sha1 681437c7bbeba54084fc1aef3b8ba6770a17d022 / 1,367,249 B / 6,944 CRLF pairs; anchor
   "\paragraph{Which first law is established (conditional; not closure).}" count==1 at L2402,
   preceded by \r\n\r\n.
   Generator: gen240_r2.py (sha1 670cde475e0e09477968c31130cb04e55d87d1a0 / 9,202 B; raw byte
   strings ONLY; four edits each asserted count==1; output gen240_r2_output.txt sha1
   7c9550cbed71cb65631ad5503b0cd5267d1a53f2 / 1,203 B).
   CANONICAL payload: scratch/payload240_r2_canonical.tex sha1
   9e60554611f343c91b3d51ba8162cab6d98d0eb6 / 5,052 B / 73 CRLF pairs / 72 content lines +
   final blank; tail bytes: "...they add no closure to the\r\nstationarity or to the missing
   step of Problem~B.\r\n\r\n".
   Pre-flight (all in gen240_r2_output.txt): heading line 1 = 102 B pre-existing (byte-identical
   to r1; TeX reflows headings); body max width 94 = r1 body max; per-line inline balance OK;
   no trailing whitespace; ESCAPE_TAIL scan clean with the kit's own regex (line-start
   "angular..." is regex-safe: fragment "angle" followed by letter "a" - the ledger ## 235
   false-positive class checked, no payload-side workaround needed); longest inline body =
   smallmatrix 90 B vs max_inline 90 (guard is strict >): PASS; all six false r1 texts gone,
   all five corrected texts present exactly once; escape_survival(r1, canonical) =
   {'\Sigma': (2,1), '\mu': (11,12), '\pi': (10,11)} - exactly Edit C (removes one \Sigma, the
   L50 one is kept; adds one \pi) + Edit D (adds one \mu); Edits A/B command-neutral.

4. R2 guards: guards240_r2.py (sha1 0310810bc9ac13f8d4be71421e2e2fb11f7856d3 / 2,001 B; output
   guards240_r2_output.txt sha1 8e6ec0840a4e3498fe6e22900e84035a1244af4c / 887 B).
   "payload guards: CLEAN" on the FINAL canonical bytes; ALL 24 positive controls FIRED:
   bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label:no-such-label-kit,
   display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer,
   closer-count, closure-claim, process-language, cite:NoSuchKeyKit1999, new-label,
   escape-tail, inline-split, double-backslash-cmd, orphan-name, token-count.
   Two-closer accommodation (lineage near-identical-closer accommodation does NOT apply; the
   payload deliberately does not end with the standard closer): closer pinned to the exact tail
   bytes b"stationarity or to the missing step of Problem~B.\r\n\r\n" (count==1); closer_token
   b"add no closure to the"; token_counts {b"do not solve it for a specified gluing": 1,
   b"add no closure to the": 1} (guard-style counts with (?![A-Za-z]) verified = 1 each on the
   real bytes); extra_forbidden std-closer-absent = regex "Problem~B remains open" (absent).
   cite_keys = pk.bib_keys(bib/namcg.bib) (payload has 0 \cite and 0 \ref; the cite control is
   generated and fires). scripts/payload_kit.py selftest re-run: "SELFTEST PASS (23 positive
   controls fired; splice/replace/bib invariants hold)".

5. Margin scan re-confirmation (replacement is longer than r1's): fresh temp dir OUTSIDE the
   repo, C:/Users/redgi/AppData/Local/Temp/240_margin_scan_r2_1797641387 (reported for author
   cleanup); minimal document identical to r1's (book 7in x 10in, inner 0.9in, outer 0.45in,
   top/bottom 0.80in; lmodern, T1, microtype, amsmath/amssymb/amsthm/mathtools, setstretch
   1.12, emergencystretch 2em); temp payload copy verified byte-identical to the canonical pin;
   two pdflatex -interaction=nonstopmode -halt-on-error passes: EXIT=0 both, ZERO Overfull
   \hbox, ZERO Underfull, no errors, no undefined control sequences, 2 pages.

6. R1/R4 splice + accounting: splice240_r2.py (sha1 d35ec0d66d8cb6fc2d52483e5d2d6023d5d2fd03 /
   3,974 B; output splice240_r2_output.txt sha1 92f77a0afcf601f5c1286eac78b90fc745c08f81 /
   1,109 B). Kit splice_before (asserts anchor==1, blank before, payload endswith CRLF CRLF,
   payload not in PRE, replace/slice agreement, len(POST)=len(PRE)+len(payload), POST anchor
   and payload counts==1) PLUS independent recompute in the script:
   - PRE  sha1 681437c7bbeba54084fc1aef3b8ba6770a17d022 / 1,367,249 B / 6,944 CRLF pairs
   - INS  sha1 9e60554611f343c91b3d51ba8162cab6d98d0eb6 / 5,052 B / CRLF=73
   - POST sha1 b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8 / 1,372,301 B / 7,017 CRLF pairs
     (= 1,367,249 + 5,052 exactly; +73 lines / 0 deletions)
   - anchor PRE line 2402 -> POST line 2475; payload occupies POST lines 2402-2474
   - prefix post[:i] == pre[:i] and suffix post[i+5052:] == pre[i:] byte-identical
   - Problem B label lines L2202-2205 byte-identical (Status: OPEN. Priority: CRITICAL PATH.
     Completion: PROGRAMME CONDITIONAL. ... - unchanged, insertion is after them)
   - item-239 payload block (stationarity assembly, PRE L2373-2401, 2,450 B): count==1 in PRE
     and POST, offset-identical, verbatim
   - spliced file saved for the record: proposals/240-b-per-ray-nonuniform-data/appH-spliced-r2.tex
     sha1 b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8 / 1,372,301 B (== POST prediction).

7. R3 compile certificate (kit, out-of-repo): scratch C:/Users/redgi/AppData/Local/Temp/
   240_cert_r2_1797641532 (kit removed its internal cert-src/cert-git trees; parent dir left
   for author cleanup); replacement chapters/appH-microscopic-proofs.tex = appH-spliced-r2.tex
   (b6bc2d86... / 1,372,301 B). Output cert240_r2_output.txt sha1
   010b32528477809a7e53ea80678088d75fa98868 / 857 B. Result CERT PASS, elapsed 18 s:
   sequence pdflatex;bibtex;pdflatex;pdflatex rc=[0, 0, 0, 0]; undefined citations 0, undefined
   references 0, multiply defined 0; bibtex Warning-- 0; Overfull hbox total 0, >2.0pt 0, max
   0.000pt (equal to the recorded item-237/238/239 baseline); Output written 581 pages (recorded
   baseline 579 pages for the items-235-239 tree; +2 pages = the 73-line r2 payload, expected);
   probes x1 each: "The per-ray transmission data and the monodromy trace condition" (1), "The
   equivariance classes of the ray data" (1), "fall over the two halves of the slice in the
   transverse chart" (1, the corrected Finding-3 text); all three probe phrases verified unique
   in chapters/ before the run (expected count exactly 1). Throwaway repo (core.autocrlf=input):
   git diff --check rc=0, 0 lines; trailing-space control rc=2 FIRED.

8. r2 final pins (all deliverables):
   - scratch/payload240_r2_canonical.tex: 9e60554611f343c91b3d51ba8162cab6d98d0eb6 / 5,052 B
   - gen240_r2.py: 670cde475e0e09477968c31130cb04e55d87d1a0 / 9,202 B; gen240_r2_output.txt:
     7c9550cbed71cb65631ad5503b0cd5267d1a53f2 / 1,203 B
   - guards240_r2.py: 0310810bc9ac13f8d4be71421e2e2fb11f7856d3 / 2,001 B; guards240_r2_output.txt:
     8e6ec0840a4e3498fe6e22900e84035a1244af4c / 887 B
   - splice240_r2.py: d35ec0d66d8cb6fc2d52483e5d2d6023d5d2fd03 / 3,974 B; splice240_r2_output.txt:
     92f77a0afcf601f5c1286eac78b90fc745c08f81 / 1,109 B
   - appH-spliced-r2.tex: b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8 / 1,372,301 B
   - cert240_r2_output.txt: 010b32528477809a7e53ea80678088d75fa98868 / 857 B
   - verify240_r1.py (r2-corrected): b15654b142c3c4292cd3ab650a73037b7baa2788 / 33,327 B;
     verify240_r1_output.txt (re-run, byte-identical): 2935508d4acfd699372b8bd3571b3ea5c07910fa /
     7,731 B
   - payload_240_r1.tex: f84555e1bf43cd2703436e0236a05d19b8b8c828 / 4,884 B (BYTE-IMMUTABLE,
     not edited in r2); proposal-r1.md 201e6b4273da8e9866fdea127396fdf741ce5a8c / 32,920 B
     (BYTE-IMMUTABLE); review-r1.md e1cb17742377ce6d251f30d846ca4c7eebe82661 / 29,468 B
   - JOURNAL.md before this append: 576ae7fcfc0fd1145c1c4310a29b9613fe65cf7a / 12,566 B
     (backup scratch/JOURNAL_240_r1_backup.md, identical pin)
   - Temp dirs for author cleanup (%TEMP%): 240_margin_scan_1797637475, 240_margin_scan_v2_
     1797637576, 240_margin_scan_v3_1797637739 (r1); 240_margin_scan_r2_1797641387 (r2);
     240_cert_r2_1797641532 (r2 cert parent; internal trees removed by the kit).
