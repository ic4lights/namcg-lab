# build_319r3.py - derive proposal-r3.md from proposal-r2.md by applying the r2
# gatekeeper corrections (snippets C1-C6 plus the m5/m6 wording fixes) verbatim.
# Read-only over proposal-r1.md / proposal-r2.md; writes only proposal-r3.md.
# Run: python -I build_319r3.py
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "proposal-r2.md"
DST = HERE / "proposal-r3.md"
HASHES = HERE / "register_r3_hashes.txt"

# The register must already be edited (register_r3_edit.py) so that the post-edit
# sha256 is known; proposal-r3.md records both register hashes.
_h = HASHES.read_text(encoding="ascii")
_lines = []
for _line in _h.split("\n"):
    _tok = _line.split()
    if len(_tok) >= 2 and len(_tok[0]) == 64 and _tok[1].isdigit():
        _lines.append((_tok[0], _tok[1]))
assert len(_lines) == 2, "hash file must hold exactly two (sha256, bytes) entries"
PRE_SHA_R, PRE_BYTES_R = _lines[0]
POST_SHA, POST_BYTES = _lines[1]

text = SRC.read_bytes().decode("utf-8")
assert "\r\n" not in text, "source is not LF"
src_sha = hashlib.sha256(SRC.read_bytes()).hexdigest()

fails = 0


def apply(old, new, tag):
    """Replace exactly one occurrence; accumulate into the module-global text."""
    global fails, text
    n = text.count(old)
    if n != 1:
        print("FAIL %s: anchor count %d (expected 1)" % (tag, n))
        fails += 1
        return
    print("PASS %s: 1 occurrence replaced" % tag)
    text = text.replace(old, new)


# ---------------------------------------------------------------- R1 header block
R1_OLD = """# Proposal 319-route-a-assumption-dictionary, round 2  [STRUCTURAL - author only]

Fundamentality (core-structure) package, round 2. Mode F against the named target Problem A
route (a), with a mode-N bounded negation as its second deliverable. Round 2 applies the
gatekeeper's `review-r1.md` (VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: AUTHOR-DECISION) in full: findings F1, F2, F3, F4 and m1, m2, m3, m4, m5.

**No new physics, no new assumption and no new mathematics is introduced.** Every correction
narrows what the package asserts; each added element is a corpus-recorded fact, cited inline.
`proposal-r1.md` is left untouched for the audit trail; this file is the revised text.
`core-register-319.md` is updated in place (rows 3, 4, 9 and the Flags block) so that the
register and the proposal no longer diverge (m5). Nothing is integrated, no manuscript file
is edited, no status, priority or completion label is added, removed or changed, and the
package stops for the author. Spacetime and the metric remain emergent; no option below
makes them fundamental.

**Round-2 change map (review-r1 findings -> r2 locations).**
"""

R1_NEW = """# Proposal 319-route-a-assumption-dictionary, round 3  [STRUCTURAL - author only]

Fundamentality (core-structure) package, round 3. Mode F against the named target Problem A
route (a), with a mode-N bounded negation as its second deliverable. Round 3 applies the
gatekeeper's `review-r2.md` (VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: RESEARCHER-DECISION | PROGRESS: improving) in full: the one major finding M1 and the
minor findings m2, m3, m4, m5, m6. Finding m7 is the gatekeeper's own note about its
round-1 snippet and requires no action from this package beyond applying M1, which amends
that snippet. The r2 gatekeeper also adjudicated the flagged 302 deviation in this
package's favour and withdrew its r1 phrasing "302 contained neither" as imprecise.

**No new physics, no new assumption and no new mathematics is introduced.** Every r3 change
is wording and scoping: the gatekeeper's snippets C1-C6 are applied verbatim, together with
the m5 and m6 wording fixes. `proposal-r1.md` and `proposal-r2.md` are left byte-identical
for the audit trail; this file is the revised text. `core-register-319.md` carries the m6
header-note correction in place, with the pre-edit bytes preserved as
`core-register-319.pre-r3.md` and both hashes recorded (register edit note and "Decisions
Taken"). Nothing is integrated, no manuscript file is edited, no payload is created, no
status, priority or completion label is added, removed or changed, and the package stops for
the author. Spacetime and the metric remain emergent; no option below makes them fundamental.

**Round-3 change map (review-r2 findings -> r3 locations).**

| finding | r2 location | r3 change |
|---|---|---|
| M1 | L53-58 (Result 2 headline); L342-345 (leg (v)); L296-299 ((H4)) | snippets C1, C2, C3 applied verbatim: the no-suppression clause is scoped to the rank-4 background only; the background isotropy identity `Theta(v)^T Theta(v) = l^2 r^2 I` is stated as an extra hypothesis for leg (v) only and explicitly does NOT follow from (H4) `Pf Theta != 0`; the two leg enumerations are separated (this package's legs (i)-(v) are not appH L674's legs). C3 amends the gatekeeper's own round-1 snippet, so the "used as supplied" notes at the hypothesis-class lead-in and in "Decisions Taken" are superseded for the (H4) bullet |
| m2 | L28, L36, L41 | three stale cross-references "section 4" -> "section 5" (the kinetic-sign interaction section was pushed from 4 to 5 when the section on proposal 302 was inserted as section 4). L50 ("section 4 of Research and reasoning", the 302 relation section), L224 and L486 are correct and untouched |
| m3 | L417 | "Choosing gamma in section 8" -> "Choosing gamma in the option list below" (the package has no section 8; gamma is under "Author decision needed") |
| m4 | L429-437 and L633 | snippet C6 applied verbatim to the "What 302 already contained" bullet: location cites corrected (302 Result 1 L41-45 for the lettered obligation list including (Phi); 302 section 1 L203-206 for the per-obligation summary and "(Phi): none"; 302 Negative results L123 for the absence statement) and the verdict attribution corrected ((Err) is NOT exact in the flat Abelian class - first correction Theta^3 with coefficient -i/24, exactly zero only on the rank-4 Weyl algebra; "exact at the constant block" is 302's (M) verdict). The same attribution is corrected at L633 in "Decisions Taken". C6's optional extra sentence about 302 `proposal-r3.md` (accepted at M5) and the (Phi) origin half is included |
| m5 | L695-699 (gamma bullet); L168-173 (Source reading) | the phrase "consistent with the current frontier dispatch" is dropped and gamma rests on A-302-1 R0 alone (ledger L9751); the "route-(b)-lineage" characterisation of ledger items 227-229 is corrected (they are the omega-epsilon first-order chain). The Source-reading record now names the live dispatch block `recommended_dispatch_post329` at frontier L20-34, read this round, and marks `recommended_dispatch_post302` superseded. No claim in the package rested on this |
| m6 | `core-register-319.md` L9-12 | header note corrected: it claimed rows 1, 2, 5-8 and 11 were unchanged from round 1, but row 1 carries the F2 wording added at round 2. The note now lists rows 1, 3, 4, 9 and the Flags block as the round-2 edits and records the pre-edit sha256 of the register; the post-edit sha256 is recorded in "Decisions Taken" (a file cannot contain its own hash) |
| bookkeeping | header, round self-references, FLAGS line | round self-references updated to round 3; the milestone section records the r2 verdict flag RESEARCHER-DECISION alongside the r1 AUTHOR-DECISION. No finding and no claim is affected |

**Round-2 change map (review-r1 findings -> r2 locations), retained for the audit trail;
its three stale "section 4" cross-references are corrected per m2 above.**
"""

# ------------------------------------------------------------- m2, three "section 4"
R2_OLD = '| m4 | Result 1 (L11) and section 1 | "exactly five obligations" restated as "five named supplies, plus the assumption\'s own kinetic-sign clause treated in section 4" |'
R2_NEW = '| m4 | Result 1 (L11) and section 1 | "exactly five obligations" restated as "five named supplies, plus the assumption\'s own kinetic-sign clause treated in section 5" |'

R3_OLD = "   supplies, plus the assumption's own kinetic-sign clause treated in section 4**:"
R3_NEW = "   supplies, plus the assumption's own kinetic-sign clause treated in section 5**:"

R4_OLD = "   supplies the Missing step names; section 4 treats it and this package leaves it"
R4_NEW = "   supplies the Missing step names; section 5 treats it and this package leaves it"

# ------------------------------------------------------------------------- C1
C1_OLD = """(H3a) or (H3b) exact or derivative-type remainder, and (H4)
   `Pf Theta != 0`, the printed left action `D_mu Phi = partial_mu Phi - i A_mu Phi` of
   `eq:Dmu-Phi` is realizable in every class where O1-O4 are supplied only where `A = 0`;
   the failure carries no semiclassical suppression and survives `r >> l`. Under (H3c) - a"""

C1_NEW = """(H3a) or (H3b) exact or derivative-type remainder, and (H4)
   `Pf Theta != 0`, the printed left action `D_mu Phi = partial_mu Phi - i A_mu Phi` of
   `eq:Dmu-Phi` is realizable in every class where O1-O4 are supplied only where `A = 0`.
   On the rank-4 background only - where the recorded isotropy identity
   `Theta(v)^T Theta(v) = l^2 r^2` (unit matrix, appH L674(iii); "the bivector has size
   l r", appH L186) holds - the failure additionally carries no semiclassical suppression
   and survives `r >> l`. The constant-Theta Abelian class has no such radius and no such
   identity, so no suppression statement is made for it. Under (H3c) - a"""

# ------------------------------------------------- Source reading (m5 + r3 reads)
SR_OLD = """**Read IN FULL this round (r2 additions marked):**"""
SR_NEW = """**Read IN FULL (r2 and r3 additions marked):**"""

SR2_OLD = """- `reports/ledger.md` L9745-9780 (the AUTHOR DECISION on 302 block, A-302-1/2/3, item 216,
  the A-303-1 decision block and its revisit clause, items 217-219).
"""
SR2_NEW = """- `reports/ledger.md` L9745-9780 (the AUTHOR DECISION on 302 block, A-302-1/2/3, item 216,
  the A-303-1 decision block and its revisit clause, items 217-219).
- **Round-3 additions (read this round):** `review-r2.md` (full); `proposal-r2.md` (full);
  `core-register-319.md` (full); `check_319.py` (full);
  `proposals/302-a-route-a-dictionary-scoping/proposal-r2.md` L41-53, L123 and L201-206
  (re-verified line by line for the C6 location and verdict cites: the lettered list with
  "(Phi) ... It is not listed in the audits" is Result 1; "(Err): in the flat Abelian class
  the first correction is Theta^3 with coefficient -i/24, and on the rank-4 Weyl algebra it
  is exactly zero at every order" is Result 2; "(M): exact at the constant block" and
  "(Phi): none" are section 1; "No integrated or newly derived statement in the classes read
  supplies (Phi)" is Negative results);
  `proposals/302-a-route-a-dictionary-scoping/proposal-r3.md` L383 and its `review-r3.md`
  L118 (the (Phi) origin-half candidate and its shift-symmetry cite);
  `chapters/appH-microscopic-proofs.tex` L7694-7706 and L7810-7840 (the covariant-completion
  scope statement and the tangent-index shift-symmetry passage); `reports/ledger.md`
  L9745-9755 (A-302-1/2/3 verbatim, re-checked for the gamma justification);
  `reports/graph/frontier.yaml` L18-36 (the live `recommended_dispatch_post329` block) and
  L83-92 (the superseded `recommended_dispatch_post302` block).
"""

FR_OLD = """  edges"), and the `recommended_dispatch_post302` block at L85-91."""
FR_NEW = """  edges"), and the `recommended_dispatch_post302` block at L85-91 (read at r2; marked
  superseded at r3, which additionally read the live `recommended_dispatch_post329` block
  at L20-34)."""

# ------------------------------------------------------- register delta section
RD_OLD = """Full register in `core-register-319.md` (same folder), **updated this round** at rows 3, 4
and 9 and in the Flags block so that it matches the corrected F1/F3/F4 wording (m5). The
examined aspects and their emergence classification:"""
RD_NEW = """Full register in `core-register-319.md` (same folder), **updated this round** at the header
note only (m6): the round-2 note claimed rows 1, 2, 5-8 and 11 were unchanged from round 1,
but row 1 carries the F2 wording added at round 2, so the note is corrected to list rows 1,
3, 4, 9 and the Flags block as the round-2 edits. The pre-edit register bytes are preserved
as `core-register-319.pre-r3.md` and both hashes are recorded. No register row is otherwise
changed in round 3: no row makes the no-suppression claim that M1 scopes, and the (H4)
scoping is carried by the proposal's hypothesis class. The examined aspects and their
emergence classification:"""

# --------------------------------------------------------------------------- C3
C3_OLD = """(H4) Theta is nondegenerate on the class: Pf Theta != 0 (appH L674(iii)). Without
     (H4) legs (iii) and (v) do not apply; appH L674(v) records a zero-defect
     subclass (rank-2 bivectors with kernel-valued connections), so the negation is
     a nondegeneracy statement."""
C3_NEW = """(H4) Theta is nondegenerate on the class: Pf Theta != 0 (appH L674(iii)). Without
     (H4) the nondegenerate-locus leg does not apply, and appH L674(v) records a
     zero-defect subclass (rank-2 bivectors with kernel-valued connections), so the
     negation is a nondegeneracy statement. Leg (v)'s quantitative identity needs
     in addition the background isotropy Theta(v)^T Theta(v) = l^2 r^2 I
     (appH L674(iii), L186), which (H4) does not imply; that leg is therefore
     stated for the rank-4 background only."""

HC_OLD = "Hypothesis class (restated per F1; the gatekeeper's r1 snippet, used as supplied):"
HC_NEW = """Hypothesis class (restated per F1; the gatekeeper's r1 snippet, with the r2 gatekeeper
amendment C3 to the (H4) bullet, which separates the background isotropy identity that leg
(v) needs from (H4); the "used as supplied" note does not hold for that bullet):"""

# --------------------------------------------------------------------------- C2
C2_OLD = """- (v) No semiclassical suppression. The failure survives `r >> l`: the identity
  `sum_k C_k^dagger C_k = l^2 r^2 sum_l A^{l dagger} A^l` makes the Hilbert-Schmidt defect
  of the frame mode an integral of `(2 pi)^{-2}|phi|^2 A` at every `l`, independent of `r`
  (appH L674(iii))."""
C2_NEW = """- (v) No semiclassical suppression (rank-4 background only). The failure survives
  `r >> l`. The hypothesis is stronger than (H4): appH L674(iii) derives the identity
  `sum_k C_k^dagger C_k = l^2 r^2 sum_l A^{l dagger} A^l` from the recorded isotropy
  `Theta(v)^T Theta(v) = l^2 (v_2^2+v_3^2)` times the unit matrix at `v = x`
  (appH L182, L186: "the bivector has size l r"), which `Pf Theta != 0` does not imply;
  it then makes the Hilbert-Schmidt defect of the frame mode an integral of
  `(2 pi)^{-2}|phi|^2 A` at every `l`, independent of `r`. Legs (i)-(iv) and the
  Conclusion below need only (H1), (H2) and (H4). Note that this package's legs
  (i)-(v) are not the manuscript's list: appH L674 groups the nondegenerate locus and
  the suppression identity under its (iii) and records the rank-2 zero-defect subclass
  as its (v), cited below as appH L674(v)."""

# --------------------------------------------------------------------------- m3
M3_OLD = """  L9751) reads "R0 adopted now (keep the core; pursue A by route (b))". Choosing gamma in
  section 8 therefore authorises nothing new; it is the standing decision."""
M3_NEW = """  L9751) reads "R0 adopted now (keep the core; pursue A by route (b))". Choosing gamma in
  the option list below therefore authorises nothing new; it is the standing decision."""

# --------------------------------------------------------------------------- C6
C6_OLD = """- **What 302 already contained.** 302 named the route-(a) obligations in letters - the map
  clause (M), the kinetic-matching clause (K), (H), (W), (C), (Err) and the
  Presentation-A carrier (Phi) - with per-clause supply verdicts (302 `proposal-r2.md`
  Result 2: (H) and (W) partial; (Err) exact at the constant block and zero on the rank-4
  Weyl algebra; (C) partially in the flat 't Hooft class; "(Phi): none", i.e. "No
  integrated or newly derived statement in the classes read supplies (Phi)"), and a bounded
  no-go for (K). **This package does not claim that 302 had no obligation list and no
  absence statement**; the r1 phrasing "302 contained neither" is true only of the specific
  artefacts below and is not used here as a blanket claim."""
C6_NEW = """- **What 302 already contained.** 302 named the route-(a) obligations in letters - the map
  clause (M), the kinetic-matching clause (K), (H), (W), (C), (Err) and the
  Presentation-A carrier (Phi) (302 `proposal-r2.md` Result 1, L41-45, which also records
  that (Phi) "is not listed in the audits") - with per-clause supply verdicts (Result 2,
  L46-53: (H) and (W) supplied; (Err) first correction Theta^3 with coefficient -i/24 in
  the flat Abelian class and exactly zero at every order on the rank-4 Weyl algebra; (C)
  partially, in the flat 't Hooft class only), summarised in its section 1 (L203-206) as
  "(M) exact at the constant block ...; (K) negated in class; (H), (W), (C), (Err):
  partial; (Phi): none", and with the absence statement "No integrated or newly derived
  statement in the classes read supplies (Phi)" (Negative results, L123). It also carried a
  bounded no-go for (K). Its later round (`proposal-r3.md`, accepted at M5) names (Phi) as
  the candidate mechanism for a core coupling of the vacuum frame to Theta-bar, subject to
  the shift symmetry recorded at appH L7700; that is the **origin** half of O5, which this
  package's left-action negation does not touch. **This package does not claim that 302 had
  no obligation list and no absence statement**; the r1 phrasing "302 contained neither" is
  true only of the specific artefacts below and is not used here as a blanket claim."""

# --------------------------------------------------------------------------- m5
G_OLD = """- **(gamma) - continue route (b) as primary**: this **is** the already-adopted A-302-1 R0
  ("keep the core; pursue A by route (b)", ledger L9751), so it requires no new
  authorisation and is consistent with the current frontier dispatch (items 226-229 are
  route-(b)-lineage; growth control is the recorded upstream gating step). The dictionary
  remains assumed for consuming chains."""
G_NEW = """- **(gamma) - continue route (b) as primary**: this **is** the already-adopted A-302-1 R0
  ("keep the core; pursue A by route (b)", ledger L9751), so it requires no new
  authorisation. Gamma rests on A-302-1 R0 alone; no frontier-dispatch consistency claim is
  made for it, since ledger items 227-229 are the omega-epsilon first-order chain rather than
  route-(b) lineage. The dictionary remains assumed for consuming chains."""

# ------------------------------------------------------------- compatibility ledger
CL_OLD = """Emergence commitments enumerated from the current manuscript (not from memory); unchanged
in round 2, which proposes no core change:"""
CL_NEW = """Emergence commitments enumerated from the current manuscript (not from memory); unchanged
in rounds 2 and 3, which propose no core change:"""

CL2_OLD = """  strengthens the record of an obstruction, it does not weaken a commitment. Round 2 narrows
  the claim further and therefore preserves all commitments at least as strongly as r1."""
CL2_NEW = """  strengthens the record of an obstruction, it does not weaken a commitment. Rounds 2 and 3
  narrow the claim further and therefore preserve all commitments at least as strongly as
  r1."""

# ------------------------------------------------------------- proposed changes
PC_OLD = """this revision; the round-2 deliverable is the corrected proposal text and the corrected
register only. This is a decision-grade scoping and negation package."""
PC_NEW = """this revision; the round-3 deliverable is the corrected proposal text and the corrected
register only. This is a decision-grade scoping and negation package."""

# --------------------------------------------------------- verification scripts
VS_OLD = """- **Round-2 re-run (this round, manuscript unchanged):**
  `python -I check_319.py` -> **45 PASS, TOTAL FAILURES: 0, EXIT=0**, reproducing the r1
  pack exactly. Output saved to
  `proposals/319-route-a-assumption-dictionary/check_319_r2_output.txt`."""
VS_NEW = """- **Round-3 re-run (this round, manuscript unchanged; no check weakened):**
  `python -I check_319.py` -> **45 PASS, TOTAL FAILURES: 0, EXIT=0**, reproducing the r1 and
  r2 packs exactly. The script reaches manuscript line numbers only through the appH line 16
  status-line check, which the C1-C6 edits to this proposal do not touch, so no script anchor
  needed adjusting. Output saved to
  `proposals/319-route-a-assumption-dictionary/check_319_r3_output.txt`."""

# ------------------------------------------------------------- decisions taken
DT_OLD = """- The revised text is written to a new file `proposal-r2.md`; `proposal-r1.md` is left
  intact for the audit trail (dispatch instruction).
- The gatekeeper's three corrected snippets (hypothesis class, Conclusion first clause,
  Result 3 characterisation) are used as supplied, without re-wording."""
DT_NEW = """- The revised text is written to a new file each round: `proposal-r3.md` (this round),
  `proposal-r2.md`; `proposal-r1.md` is left intact for the audit trail (dispatch
  instruction). Both earlier files are byte-identical to their reviewed state.
- The gatekeeper's three r1 corrected snippets (hypothesis class, Conclusion first clause,
  Result 3 characterisation) were used as supplied, without re-wording. That is superseded
  for the (H4) bullet only: r2 snippet C3 amends the gatekeeper's own round-1 wording, which
  had not separated the background isotropy identity that leg (v) needs from (H4) (finding
  m7, gatekeeper-owned).
- r3 decisions (all routine; no core decision is taken here): snippets C1-C6 and the m5/m6
  fixes are applied verbatim as supplied and no gatekeeper-supplied text is re-worded. For
  m5 the gatekeeper offered two options; the second (drop the frontier-dispatch phrase, rest
  gamma on A-302-1 R0 alone, ledger L9751) is taken, because the live dispatch block
  `recommended_dispatch_post329` (frontier L20-34) lists the omega-epsilon / first-order
  edges and would not support a route-(b) dispatch claim either. C6's optional extra sentence
  about 302 `proposal-r3.md` is included. The register is edited in place for m6, with the
  pre-edit bytes preserved and both hashes recorded below.
- Register hashes for the m6 edit (audit trail for an in-place edit):
  pre-edit sha256 `f8c4d7fabbb0f0863880f50b5818edbbc16da81af18044194b2fb7d3befe3e69`,
  8826 bytes, preserved as `core-register-319.pre-r3.md`; post-edit sha256
  `__REGISTER_POST_SHA__`, __REGISTER_POST_BYTES__ bytes.
- One cite discrepancy found while applying C6, and NOT corrected (no text invented): C6 says
  the (Phi) core coupling is "subject to the shift symmetry recorded at appH L7700". That is
  302's own cite, carried forward verbatim (302 `review-r3.md` L118; 302 `proposal-r3.md`
  L383). At the current tree state the tangent-index shift-symmetry passage sits at appH
  L7816-7840, while appH L7695-7706 is the covariant-completion scope statement. C6 is
  applied exactly as supplied and the discrepancy is flagged for the gatekeeper."""

DT2_OLD = """  verdicts and a "(Phi): none" absence statement (302 `proposal-r2.md` Result 2), which the
  r1 grep did not surface. Section 4 states the accurate comparison instead and claims
  novelty only for the three artefacts listed there. This is a factual correction to a
  review statement, not a scoping choice, and it does not weaken any finding."""
DT2_NEW = """  verdicts and a "(Phi): none" absence statement (302 `proposal-r2.md` Result 1 and
  section 1), which the r1 grep did not surface. Section 4 states the accurate comparison
  instead and claims novelty only for the three artefacts listed there. This is a factual
  correction to a review statement, not a scoping choice, and it does not weaken any
  finding."""

# ------------------------------------------------------------------- milestone
MS_OLD = """- Round 2 adds no trigger: it introduces no new result, no payload and no label change; it
  only narrows r1's claims.
- FLAGS: AUTHOR-DECISION (unchanged from r1), for the reason the gatekeeper gave: Result 3
  and the option set are addressed to the author, with option alpha gated against the open
  A-303-1 revisit trigger (ledger L9762) and against 302's N1 negative. Per the
  2026-10-15 structural pre-approval noted by the gatekeeper, alpha does not require author
  sign-off merely for being structural; the genuinely author-gated residue is the A-303-1
  revisit trigger."""
MS_NEW = """- Round 2 adds no trigger: it introduces no new result, no payload and no label change; it
  only narrows r1's claims. Round 3 likewise adds no trigger: the gatekeeper's r2 verdict is
  MILESTONE: none, and the r3 delta is wording and scoping only.
- FLAGS: the r1 verdict issued AUTHOR-DECISION; the r2 verdict issued RESEARCHER-DECISION, on
  the gatekeeper's stated ground that AUTHOR-DECISION is reserved for status, priority or
  completion-label changes paired with LABEL-CHANGE-PROPOSED, and this package proposes none
  ("Status-label recommendation: None"). Substantively unchanged: Result 3 and the option set
  are addressed to the author, with option alpha gated against the open A-303-1 revisit
  trigger (ledger L9762) and against 302's N1 negative; the author still owns the
  alpha/beta/gamma/delta direction choice and still merges. Per the 2026-10-15 structural
  pre-approval noted by the gatekeeper, alpha does not require author sign-off merely for
  being structural; the genuinely author-gated residue is the A-303-1 revisit trigger."""

# ------------------------------------------------------- special instructions
SI_OLD = """- **Revision-round protocol.** The r2 delta is wording and scoping only."""
SI_NEW = """- **Round-3 delta (this revision).** Wording and scoping only; no new physics, assumption or
  derivation step. Re-derive the closure of the r2 findings rather than the whole r2 review:
  (1) confirm C1, C2 and C3 are present verbatim, that the Result 2 no-suppression clause is
  now scoped to the rank-4 background, and that the isotropy identity is stated as an extra
  hypothesis for leg (v) only rather than as a consequence of (H4); (2) confirm the two leg
  enumerations are separated and that the "(H4) legs (iii) and (v)" phrasing is gone;
  (3) confirm the three m2 cross-references now read "section 5" and that L50's "section 4 of
  Research and reasoning" (the 302 relation section) is untouched; (4) confirm the m3 phrase
  "the option list below"; (5) confirm C6's location and (Err)/(M) cites against
  `proposals/302-a-route-a-dictionary-scoping/proposal-r2.md` L41-53, L123 and L203-206, and
  the matching fix at "Decisions Taken"; (6) confirm the gamma bullet no longer makes a
  frontier-dispatch claim and rests on A-302-1 R0 (ledger L9751); (7) confirm the register
  header note and the two recorded hashes; (8) re-run `check_319.py` (45/45, EXIT=0) and
  confirm `proposal-r1.md` and `proposal-r2.md` are byte-identical.
- **Two items flagged rather than fixed (no text invented).** (a) The C6 cite "shift symmetry
  recorded at appH L7700" is 302's own cite; at the current tree state the tangent-index
  shift-symmetry passage is at appH L7816-7840, and appH L7695-7706 is the covariant-completion
  scope statement. C6 is applied verbatim and the discrepancy is recorded in "Decisions Taken".
  (b) One residual leg-numbering ambiguity remains in the per-class applicability note
  ("legs (iii) and (v) are recorded at the rank-4 background"). Finding M1 located the
  ambiguity at the (H4) bullet and in the per-class note; C3 removes the (H4)-bullet instance
  and C2 adds the disambiguation sentence, but the per-class sentence was not in a supplied
  snippet and is left unchanged. If the gatekeeper wants it disambiguated, it should supply
  the wording.
- **Revision-round protocol.** The r2 delta is wording and scoping only."""

SI2_OLD = """  constant-Theta verdicts rest on different bases."""
SI2_NEW = """  constant-Theta verdicts rest on different bases; (i) that the no-suppression clause holds
  in every supplied class - it is scoped to the rank-4 background where the recorded isotropy
  `Theta(v)^T Theta(v) = l^2 r^2 I` holds, and no suppression statement is made for the
  constant-Theta Abelian class (M1)."""

EDITS = [
    (R1_OLD, R1_NEW, "R1 header + round-3 change map"),
    (R2_OLD, R2_NEW, "m2 L28 section 4 -> 5"),
    (R3_OLD, R3_NEW, "m2 L36 section 4 -> 5"),
    (R4_OLD, R4_NEW, "m2 L41 section 4 -> 5"),
    (C1_OLD, C1_NEW, "M1 snippet C1 (Result 2)"),
    (SR_OLD, SR_NEW, "Source reading header r2/r3"),
    (SR2_OLD, SR2_NEW, "Source reading r3 additions bullet"),
    (FR_OLD, FR_NEW, "m5 frontier dispatch cite"),
    (RD_OLD, RD_NEW, "register delta section (m6 record)"),
    (HC_OLD, HC_NEW, "hypothesis-class lead-in (C3 supersedes)"),
    (C3_OLD, C3_NEW, "M1 snippet C3 (H4 bullet)"),
    (C2_OLD, C2_NEW, "M1 snippet C2 (leg (v))"),
    (M3_OLD, M3_NEW, "m3 option-list cross-reference"),
    (C6_OLD, C6_NEW, "m4 snippet C6 (302 comparison)"),
    (G_OLD, G_NEW, "m5 gamma bullet"),
    (CL_OLD, CL_NEW, "compatibility ledger round labels"),
    (CL2_OLD, CL2_NEW, "compatibility ledger per-option round label"),
    (PC_OLD, PC_NEW, "proposed changes round label"),
    (VS_OLD, VS_NEW, "verification scripts round-3 re-run"),
    (DT_OLD, DT_NEW, "decisions taken r3 bullets + hashes"),
    (DT2_OLD, DT2_NEW, "decisions taken 302 attribution fix"),
    (MS_OLD, MS_NEW, "milestone r3 + FLAGS transcription"),
    (SI_OLD, SI_NEW, "special instructions round-3 delta"),
    (SI2_OLD, SI2_NEW, "special instructions must-not-assert (i)"),
]

assert PRE_SHA_R == "f8c4d7fabbb0f0863880f50b5818edbbc16da81af18044194b2fb7d3befe3e69", \
    "hash-file pre-edit sha disagrees with the one quoted in the edit text"
assert PRE_BYTES_R == "8826", "hash-file pre-edit byte count disagrees"

for old, new, tag in EDITS:
    apply(old, new, tag)

if fails:
    print("BUILD FAILURES:", fails)
    sys.exit(1)

out = text

# post-checks
# r2 originals that must be gone (the strings are quoted in the round-3 change map,
# so the checks name the r2 sentences, not the bare words)
STALE = [
    "Choosing gamma in\n  section 8 therefore authorises nothing new",
    "(H4) legs (iii) and (v) do not apply",
    "(Err) exact at the constant block",
    "authorisation and is consistent with the current frontier dispatch (items 226-229 are\n  route-(b)-lineage; growth control is the recorded upstream gating step)",
    "the failure carries no semiclassical suppression and survives `r >> l`. Under (H3c)",
    "302 `proposal-r2.md` Result 2), which the",
]
for bad in STALE:
    assert bad not in out, "stale r2 text remains: %r" % bad
assert out.count("the option list below therefore authorises nothing new") == 1
assert out.count("section 5 treats it and this package leaves it") == 1
assert out.count("section 4 of\n   \"Research and reasoning\"") == 1  # untouched, correct
assert "__REGISTER_POST_SHA__" in out  # substituted below
out = out.replace("__REGISTER_POST_SHA__", POST_SHA)
out = out.replace("__REGISTER_POST_BYTES__", POST_BYTES)
assert "__REGISTER_POST" not in out, "unsubstituted placeholder"
assert out.encode("ascii", "strict") is not None, "non-ASCII content"
assert "\r" not in out, "CR found"

DST.write_bytes(out.encode("utf-8"))
print("WROTE", DST, len(out.encode("utf-8")), "bytes,",
      out.count("\n") + (0 if out.endswith("\n") else 1), "lines")
print("source proposal-r2.md sha256", src_sha, "(must be unchanged)")