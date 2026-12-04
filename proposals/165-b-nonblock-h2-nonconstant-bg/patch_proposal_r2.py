# patch_proposal_r2.py -- byte-surgery patch of proposal-r2.md folding in the FINAL
# review-r1.md deltas and the actual stored run values. Each replacement must match
# exactly once; any count failure aborts without writing.
import io

p = "proposal-r2.md"
raw = io.open(p, "r", encoding="utf-8", newline="").read()
crlf = "\r\n" in raw
s = raw.replace("\r\n", "\n") if crlf else raw
pairs = []

pairs.append((
r"""directly. Read in full this round: `review-r1.md` (all findings and the Corrected snippet),""",
r"""directly. Read in full this round: `review-r1.md` (FINAL re-issue: all findings and the
Corrected snippet; the interim text is kept as `review-r1-provisional.md`),"""))

pairs.append((
r"""   vacuously on a sympy simplify failure. Consequently the validity domain of the recorded""",
r"""   vacuously on a sympy simplify failure. The r1 classification of that failed-identity
   observation changes from "established (measured residual)" to "not established by this
   pack"; the holding of the identity WITH its sign \(\operatorname{tr}(\mathcal
   B_\sigma\mathcal B^\sigma)=-X\) on these backgrounds is established in THIS r2 pack by
   its own exact symbolic check (W1, general undefined profiles) and numeric point checks
   (W1n/W3/W4), not imported from the review, and the payload never relied on the identity
   (final review, finding 1), which is why the rest of the payload text survives.
   Consequently the validity domain of the recorded"""))

pairs.append((
r"""   **verbatim** and adds one derived sentence recording the scalar-sector value. I""",
r"""   **verbatim** (final review text: "The coefficient \(-16F'(0)F(0)^{-3}\) of the
   area-density variation \(-2Qb^2\) depends on neither \(Q\) nor the background \(b\) for
   this connection-sector quantity, whereas the comparison weight \(2\kappa_X\)", the
   sentence then continuing unchanged) and adds one derived sentence recording the
   scalar-sector value; per the final review's RESEARCHER-DECISION that mismatch is
   recorded as its own measured statement in appH inside this payload paragraph, i.e.
   next to the anchor paragraph (manuscript record chosen; either choice preserves
   Problem B's OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL label). I"""))

pairs.append((
r"""   the complete transcript ending VERIFY165 PASS (PENDING-VERIFY-LINE). Runtime is bounded""",
r"""   the complete transcript ending `VERIFY165 PASS  (PASS=49)` with `CONTROLS fired=26
   dead=0` (zero FAIL/DEAD lines, 465 s wall). Runtime is bounded"""))

pairs.append((
r"""4. **Findings 4 and 5 (Minor).** Record wording now reads: \(\rho_t=Fb(1-t^2Q^2)\) is even
   in \(t\), the first variation vanishes, and \(\partial_t^2\rho|_0=-2\rho_0Q^2\neq0\)
   (checked exactly in V6: `rho2nd + 2*F*B*Q**2` zero-identity). The payload keeps "δρ=0 to
   all orders in \(t\)" per the review ("No change required"); payload bytes untouched by
   finding 4. The N134 closed form is kept with an explicit Schouten-convention caveat
   (V9 comment and check name); the r1 review left its sign unadjudicated and r2 does not
   adjudicate it.""",
r"""4. **Finding 4 (Minor, final review) — anchor offset.** `pins165_r2.py` now prints the
   LIVE anchor byte offset from the current tree on every run (20 pins; observed: "live
   offset 274573 in live tree sha1 c43583c5 (line 1215)") and states that integration
   re-anchors on the unique text. Discrepancy record: the r1 proposal cited 274573 and
   the final review cited 273370 for the tree it read; on the live sha-pinned tree the
   offset is 274573 — the two values locate the same unique line-1215 text in tree
   states 1203 B apart (other chains integrate ahead of this package); the authoritative
   locator is the text, whose uniqueness and blank-line join the generator and pins
   both assert.
5. **Finding 5 (Minor, final review) — disclosure acknowledged.** The gatekeeper's
   non-completing confirmatory re-checks (direct-component \(\operatorname{tr}E\), probe
   re-runs, \(D_{v3}\) adjudication, quadratic robustness) are recorded as not completed;
   the r1 findings rest on completed exact checks, and r2 adds completed bounded checks
   for the same objects (R5).
6. **Wording notes from the provisional review (applied; not findings of the final
   review).** Record wording now reads: \(\rho_t=Fb(1-t^2Q^2)\) is even in \(t\), the
   first variation vanishes, and \(\partial_t^2\rho|_0=-2\rho_0Q^2\neq0\) (checked
   exactly in V6: `rho2nd + 2*F*B*Q**2` zero-identity; the final review lists
   \(\delta\rho=0\) to all orders with nonzero \(d^2\rho/dt^2|_0\) as established).
   The payload keeps "δρ=0 to all orders in \(t\)"; payload bytes untouched by this
   note. The N134 closed form is kept with an explicit Schouten-convention caveat (V9
   comment and check name); the sign remains unadjudicated by either review round."""))

pairs.append((
r"""tooth \(9.51\mathrm{e}{-01}\)). Classification of the corrected claim: established""",
r"""tooth \(9.51\mathrm{e}{-01}\)). The r1 observation (items 7(a)/8) is reclassified "not
established by this pack" (final review, finding 1); the corrected claim carries the sign:
\(\operatorname{tr}(\mathcal B_\sigma\mathcal B^\sigma)=-X\). Classification of the
corrected claim: established"""))

pairs.append((
r"""metric (PENDING-VALIDATOR-LINE), plus the two 2D controls (generic non-diagonal 2D block:""",
r"""metric at the two asymmetric points (buggy \(4.886\mathrm{e}{-01}\)/\(1.347\mathrm{e}{+00}\)
vs corrected \(5.976\mathrm{e}{-17}\)/\(1.114\mathrm{e}{-16}\); buggy max
\(1.347\mathrm{e}{+00}>10^{-2}\), corrected max \(1.114\mathrm{e}{-16}<10^{-12}\),
40-digit evaluation), plus the two 2D controls (generic non-diagonal 2D block:"""))

pairs.append((
r"""\(O(h^2)\) with tolerance \(10^{-4}\), teeth \(10^{-2}\)) — V5/profile, V5/quad integrand
(FD replaces r1's never-completing `sp.integrate`), V7 profile cross-check, S1p, S3.""",
r"""\(O(h^2)\) with tolerance \(10^{-4}\), teeth \(10^{-2}\)) — V5/profile, V5/quad integrand
(FD replaces r1's never-completing `sp.integrate`; the \(\Sigma\)-integral is a fixed
\(48\times48\) Gauss--Legendre rule on \([0,2\pi]^2\) with target
\(8(2\pi)^2\cdot242/225\), relative tolerance \(10^{-6}\), tooth \(31/32\)), V7 profile
cross-check, S1p, S3. In every FD path the parameter value \(t=\pm h\) is substituted
NUMERICALLY before the functional is built and \(\Sigma\) after the coordinate
derivatives (a symbolic-\(t\) free-\((x^1,x^2)\) second-derivative tree stalls at
construction and in the lambdify printer; three independent confirmations), and the
trees are evaluated in float64 (mpmath-30 on the same RAW trees stalls; float64
central-FD roundoff \(\sim10^{-11}\) absolute). The Ricci validator (R3) likewise runs
RAW plus numeric point evaluation at 40 digits."""))

pairs.append((
r"""- Anchor (insert BEFORE, unique, line 1215; preceded by CRLFCRLF):""",
r"""- Anchor (insert BEFORE, unique, line 1215; preceded by CRLFCRLF; live byte offset
  274573 on the sha-pinned tree, informational — finding 4: integration re-anchors on
  the unique text):"""))

pairs.append((
r"""- Payload: `insert-r2.tex` (3668 B, sha1 db8c03c83e52d2e84c3e4cdb93b1c8bc7a1fcd49;
  inserted block 3653 B sha1 a858f98f; payload string 3657 B sha1 ee0dd1e5; source
  `payload_src_r2.tex` 3661 B sha1 cd04dc3d, i.e. +261 B over the r1 source 3400 B
  b3fc049b). **Delta versus r1: exactly the finding-2 sentence** — the false
  universality sentence is deleted and replaced by the review's Corrected snippet verbatim
  plus the derived scalar-sector clause:""",
r"""- Payload: `insert-r2.tex` (3679 B, sha1 e92fd93f91fc0c01596c9b1c5dfa524960026ca5;
  inserted block 3664 B sha1 b3635cab; payload string 3668 B sha1 2f1e3f1e; source
  `payload_src_r2.tex` 3672 B sha1 8098780a, i.e. +272 B over the r1 source 3400 B
  b3fc049b). **Delta versus r1: exactly the finding-2 sentence** (generator byte-freeze
  guard: the source diff versus r1 is a single line-7 replacement) — the false
  universality sentence is deleted and replaced by the FINAL review's Corrected snippet
  verbatim plus the derived scalar-sector clause:"""))

pairs.append((
r"""  the paragraph is byte-identical to the r1 payload (regeneration is byte-deterministic:
  `make_payload_r2.py` run twice reproduced sha1 db8c03c8/b398f8a7; controls log in
  `make_payload_r2_build.out`: `GEN PASS (kit controls fired; MCTRL 9, SCTRL 3, JCTRL 1,
  ECTRL 3, KCTRL 2, BCTRL 1, DCTRL 2, CECTRL 1, IVCTRL 4)`, `IDEMPOTENT PASS`,
  `PRE sha1 c43583c5... 1033328 B`, `POST sha1 b398f8a7 1036985 B`).""",
r"""  the paragraph is byte-identical to the r1 payload (regeneration is byte-deterministic:
  `make_payload_r2.py` reproduced sha1 e92fd93f/3a3f1773; controls log in
  `make_payload_r2_build.out`: `GEN PASS (kit controls fired; MCTRL 9, SCTRL 3, JCTRL 1,
  ECTRL 3, KCTRL 2, BCTRL 1, DCTRL 2, CECTRL 1, IVCTRL 4)`, `IDEMPOTENT PASS`,
  `PRE sha1 c43583c5... 1033328 B`, `POST sha1 3a3f1773 1036996 B`). Superseded interim
  bytes preserved: `payload_src_r2.tex.pre-snippetfinal` (3661 B, sha1 cd04dc3d — the
  pre-final wording "nor the \((3,4)\)-jet of the background", superseded by the final
  review's snippet), `make_payload_r2_build_pre-final.out` (67478981),
  `pins165_r2_pre-final.out` (b8ac0fee), `cert_r2_pre-final.out` (a062ac6f)."""))

pairs.append((
r"""- Compile certificate of the spliced file: `cert_r2.out` **CERT PASS** — 491 pages, 0
  undefined/multiply references, Overfull \hbox total 0 (max 0.000 pt, threshold 2 pt),
  trailing-space control FIRED; spliced sha1 b398f8a7151a76d0b8768423ab37f4d3654c2e25.""",
r"""- Compile certificate of the spliced file: `cert_r2.out` **CERT PASS** — 491 pages
  (3565823 B), rc=[0,0,0,0], 0 undefined/multiply references, Overfull \hbox total 0
  (max 0.000 pt, threshold 2 pt), trailing-space control FIRED; spliced sha1
  3a3f17734688035883fa2125921c15015cde1bbb (1036996 B)."""))

pairs.append((
r"""| `pins165_r2.py` | live-source anchor/status pins | `pins165_r2.out` | `PINS165 PASS` (19 pins) |""",
r"""| `pins165_r2.py` | live-source anchor/status pins (prints LIVE anchor byte offset, finding 4) | `pins165_r2.out` | `PINS165 PASS` (20 pins) |"""))

pairs.append((
r"""| `verify_165_r2.py` | V0–V10 bounded suite | `verify_165_r2.out` | (PENDING-VERIFY-LINE) |""",
r"""| `verify_165_r2.py` | V0–V10 bounded suite | `verify_165_r2.out` | `VERIFY165 PASS  (PASS=49)`, `CONTROLS fired=26 dead=0` (465 s wall, zero FAIL/DEAD lines) |"""))

pairs.append((
r"""| `sector_165_r2.py` | S1–S3 scalar-sector suite | `sector_165_r2.out` | (PENDING-SECTOR-LINE) |""",
r"""| `sector_165_r2.py` | S1–S3 scalar-sector suite | `sector_165_r2.out` | `SECTOR165 PASS (PASS=6)`, `CONTROLS fired=8 dead=0` (~221 s wall, S1p FD build dominates) |"""))

pairs.append((
r"""| `ricci_valid_165.py` | Ricci-helper validator (bug disclosure) | `ricci_valid_165.out` | (PENDING-VALIDATOR-LINE), `RICCIPROBE DONE` |""",
r"""| `ricci_valid_165.py` | Ricci-helper validator (bug disclosure) | `ricci_valid_165.out` | `RICCIPROBE OK (discriminating checks: (a)=True (b)=True)`, `RICCIPROBE DONE` |"""))

pairs.append((
r"""Reproduction pack (exact commands from repo root `C:\Users\redgi\Projects\namcg-lab@gpu`):""",
r"""Transcript record (sector suite, runs 6/6b): the first r2 sector run failed exactly one
check, `S1p profile coefficient pin`; the failure was a transcription error in MY check
(it compared the finite-difference estimate against the bare area variation \(-2B_p^2\)
instead of coefficient \(\times\) area \=(-1)(-2B_p^2)\)); the datum was correct in that
same run (the value pin passed at 7.7e-10; both teeth fired); the check was fixed in
place with an explanatory comment and rerun — the stored `sector_165_r2.out` is the
fixed run (`SECTOR165 PASS (PASS=6)`; the superseded failed run-6 transcript is
preserved in this folder as `sector_165_r2_run6_FAILED.out`).

Reproduction pack (exact commands from repo root `C:\Users\redgi\Projects\namcg-lab@gpu`):"""))

pairs.append((
r"""    # expect: GEN PASS ... ; IDEMPOTENT PASS ; PRE sha1 c43583c5... 1033328 B ;
    # SRC2 sha1 cd04dc3d 3661 B (source delta +261 B) ; payload 3657 B sha ee0dd1e5 ;
    # block 3653 B sha a858f98f ; POST sha1 b398f8a7... 1036985 B
python -I proposals/165-b-nonblock-h2-nonconstant-bg/pins165_r2.py   # expect: PINS165 PASS
python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r2.py
    # bounded; V5/quad dominates (~ few min); expect last lines: CONTROLS fired=N dead=0 ; VERIFY165 PASS (PASS=49)
python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/fiber_165_r2.py     # FIBER165 PASS (PASS=7) ; CONTROLS fired=5 dead=0
python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/sector_165_r2.py    # SECTOR165 PASS (PASS=8) ; CONTROLS fired=6 dead=0
python -I proposals/165-b-nonblock-h2-nonconstant-bg/ricci_valid_165.py     # O(1e0) buggy vs ~1e-17 corrected, RICCIPROBE DONE""",
r"""    # expect: GEN PASS ... ; IDEMPOTENT PASS ; PRE sha1 c43583c5... 1033328 B ;
    # SRC2 sha1 8098780a 3672 B (source delta +272 B) ; payload 3668 B sha 2f1e3f1e ;
    # block 3664 B sha b3635cab ; POST sha1 3a3f1773... 1036996 B
python -I proposals/165-b-nonblock-h2-nonconstant-bg/pins165_r2.py
    # expect: PINS165 PASS (20 pins; one line prints the LIVE anchor byte offset, finding 4)
python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r2.py
    # bounded (465 s observed; V5/quad dominates); expect last lines: CONTROLS fired=26 dead=0 ; VERIFY165 PASS  (PASS=49)
python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/fiber_165_r2.py     # FIBER165 PASS (PASS=7) ; CONTROLS fired=5 dead=0
python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/sector_165_r2.py    # SECTOR165 PASS (PASS=6) ; CONTROLS fired=8 dead=0
python -I proposals/165-b-nonblock-h2-nonconstant-bg/ricci_valid_165.py     # buggy max 1.347e+00 vs corrected max 1.114e-16 ; RICCIPROBE OK ; RICCIPROBE DONE"""))

pairs.append((
r"""Invariants to reproduce mechanically: `GEN PASS`, `SELFTEST PASS (23 ...)`,
`PINS165 PASS`, (PENDING-VERIFY-LINE), `FIBER165 PASS (PASS=7)` with
`CONTROLS fired=5 dead=0`, (PENDING-SECTOR-LINE), `RRAW DONE`, (PENDING-VALIDATOR-LINE).
Deterministic byte pins: PRE c43583c5 (1033328 B), SRC2 cd04dc3d (3661 B), block a858f98f
(3653 B), insert db8c03c8 (3668 B), POST b398f8a7 (1036985 B).""",
r"""Invariants to reproduce mechanically: `GEN PASS`, `SELFTEST PASS (23 ...)`,
`PINS165 PASS` (20 pins), `VERIFY165 PASS  (PASS=49)` with `CONTROLS fired=26 dead=0`,
`FIBER165 PASS (PASS=7)` with `CONTROLS fired=5 dead=0`, `SECTOR165 PASS (PASS=6)` with
`CONTROLS fired=8 dead=0`, `RRAW DONE`, `RICCIPROBE OK (discriminating checks: (a)=True
(b)=True)`. Deterministic byte pins: PRE c43583c5 (1033328 B), SRC2 8098780a (3672 B),
block b3635cab (3664 B), insert e92fd93f (3679 B), POST 3a3f1773 (1036996 B); superseded
interim source cd04dc3d (3661 B, `.pre-snippetfinal`)."""))

pairs.append((
r"""1. **Finding 2 = option (a)** (review's recommendation; also the NAMCG-favourable one: it
   keeps a true, narrower payload and additionally records the derived sector-dependence
   fact, which is a positive datum for any future per-sector programme). Payload uses the
   review's Corrected snippet **verbatim** plus one derived clause (quoted in Proposed
   changes). Rejected: option (b) (a full per-sector derivation is a different, larger
   edge; the two sectors computed here already show the coefficient is sector-dependent,
   so universality is dead regardless) and bare deletion without the scalar clause (would
   discard a derived result that prevents a future wrong universality re-claim).""",
r"""1. **Finding 2 = option (a)** (review's recommendation; also the NAMCG-favourable one: it
   keeps a true, narrower payload and additionally records the derived sector-dependence
   fact, which is a positive datum for any future per-sector programme). Payload uses the
   FINAL review's Corrected snippet **verbatim** plus one derived clause (quoted in
   Proposed changes). The final review made the placement of the scalar-mismatch
   statement an explicit RESEARCHER-DECISION (manuscript record vs proposal-file-only;
   either preserves Problem B's label): **manuscript record taken** — the derived
   coefficient \(-4F'(0)F(0)^{-3}\) sentence sits inside this payload paragraph, i.e.
   next to the anchor paragraph exactly as the review prescribes. Rejected:
   proposal-file-only (the corrected sentence's neighbourhood would then carry the
   negative without the derived positive, inviting a future universality re-claim);
   option (b) (a full per-sector derivation is a different, larger edge; the two sectors
   computed already show sector-dependence, so universality is dead regardless); and
   bare deletion without the scalar clause. The interim pre-final payload wording ("nor
   the \((3,4)\)-jet of the background") is superseded by the gatekeeper's exact
   snippet; the (3,4)-jet independence of the coefficient remains established (no
   \(b\)-atoms in it, R1) but the payload now carries only the review's wording.
   Interim bytes preserved (`payload_src_r2.tex.pre-snippetfinal`, sha1 cd04dc3d)."""))

pairs.append((
r"""6. **Wording finding 4**: proposal record corrected; payload left byte-frozen per review.""",
r"""6. **Wording finding 4 (provisional review)**: proposal record corrected; the payload
   sentence "δρ=0 to all orders in \(t\)" left per the reviews (the final review lists
   the exactness facts, including \(d^2\rho/dt^2|_0\neq0\), as established).
7. **Finding 4 (final review, anchor offset)**: handled mechanically — pins print the
   live offset every run and assert nothing about historical values; no offset is treated
   as authoritative (the text anchor, its uniqueness and the blank-line join are
   asserted); the 1203 B discrepancy between the r1 number and the review number is
   recorded as tree drift between the two reads, not as a proposal error (each number
   matched the unique text at line 1215 of its own tree state).
8. **Final Corrected snippet adopted verbatim**, superseding the interim r2 wording; the
   byte chain was regenerated and re-certified (POST 3a3f1773; CERT PASS, 491 pp,
   Overfull >2pt 0)."""))

pairs.append((
r"""- r2 scope: retraction/correction record (finding 1), payload one-sentence fix + derived
  scalar clause (finding 2), rebuilt bounded verifier (finding 3), two wording/minor fixes
  (findings 4, 5). Verify the payload diff versus r1 is exactly that sentence (compare
  `payload_src_r1.tex` 3400 B and `payload_src_r2.tex` 3661 B; the Corrected snippet must
  match `review-r1.md` verbatim, and the pins assert no stale universality phrase and the
  connection-sector restriction).""",
r"""- `review-r1.md` in this folder is the FINAL re-issue (interim kept as
  `review-r1-provisional.md`); findings are numbered 1–5 as in that file (4 = anchor
  offset, handled by the pins live-offset line; 5 = disclosure acknowledged). r2 scope:
  retraction/correction record (finding 1, with the r1 observation reclassified "not
  established by this pack" and sign \((-)\) established by r2's own W1/W1n/W3/W4),
  payload one-sentence fix to the FINAL Corrected snippet verbatim + derived scalar
  clause recorded in appH (finding 2 and its RESEARCHER-DECISION), rebuilt bounded
  verifier (finding 3), minor findings 4–5. Verify the payload diff versus r1 is exactly
  that sentence (compare `payload_src_r1.tex` 3400 B and `payload_src_r2.tex` 3672 B;
  the generator enforces a single line-7 replacement; the snippet in `insert-r2.tex`
  must match the final `review-r1.md` Corrected snippet verbatim, and the pins assert no
  stale universality phrase and the connection-sector restriction)."""))

pairs.append((
r"""- The N134 sign remains convention-dependent and unadjudicated (finding 5); the payload
  does not use it.""",
r"""- The N134 sign remains convention-dependent and unadjudicated (provisional-review
  item); the payload does not use it."""))

for i, (o, n) in enumerate(pairs):
    c = s.count(o)
    assert c == 1, "pair %d count=%d: %r" % (i, c, o[:70])
    s = s.replace(o, n)

for bad in ["PENDING-", "db8c03c8", "a858f98f", "ee0dd1e5", "b398f8a7",
            "(19 pins)", "(PASS=8)", "fired=6 dead=0", "+261 B"]:
    assert bad not in s, "stale token remains: " + bad

io.open(p, "w", encoding="utf-8", newline="\r\n" if crlf else "\n").write(s)
print("PROPOSAL-PATCHED pairs=%d crlf=%s" % (len(pairs), crlf))
