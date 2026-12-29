# apply_319r4.py - round-4 record construction for proposal 319 (route (a)).
# Writes ONLY inside proposals/319-route-a-assumption-dictionary/:
#   proposal-r4.md          (new file, copied from proposal-r3.md + R1/R2/R3 + bookkeeping)
#   core-register-319.pre-r4.md (byte copy of the pre-round-4 register)
#   core-register-319.md    (edited in place: R3 register half + round-4 edit note)
#   register_r4_hashes.txt  (new)
# proposal-r1.md, proposal-r2.md, proposal-r3.md are opened read-only and never written.
# Read-only over chapters/. No LaTeX, no git, no manuscript edit. Run: python -I apply_319r4.py
import hashlib
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
R3 = HERE / "proposal-r3.md"
R4 = HERE / "proposal-r4.md"
REG = HERE / "core-register-319.md"
REG_PRE_R4 = HERE / "core-register-319.pre-r4.md"
HASHES = HERE / "register_r4_hashes.txt"

REG_PRE_SHA = "06e68d5a23ec020641ae74411dd9711a73459b39cf67dc0a72de8d9db3433b52"
REG_PRE_BYTES = 9786
REG_PRE_R3_SHA = "f8c4d7fabbb0f0863880f50b5818edbbc16da81af18044194b2fb7d3befe3e69"
REG_PRE_R3_BYTES = 8826

WIDTH = 92
fails = 0


def die(msg):
    print("ABORT " + msg)
    sys.exit(2)


def sub_once(text, old, new, tag):
    global fails
    n = text.count(old)
    if n != 1:
        die("%s: anchor occurs %d times (expected 1)" % (tag, n))
    return text.replace(old, new)


def rewrap(text, start_marker, end_marker, indent_cont, tag):
    """Greedy re-wrap of the text span [start_marker, end_marker]. Whitespace only:
    the token sequence is preserved exactly."""
    global fails
    i = text.find(start_marker)
    if i < 0:
        die("%s: start marker not found" % tag)
    if text.find(start_marker, i + 1) >= 0:
        die("%s: start marker not unique" % tag)
    j = text.find(end_marker, i)
    if j < 0:
        die("%s: end marker not found" % tag)
    j += len(end_marker)
    seg = text[i:j]
    toks = seg.split()
    if " ".join(toks) != " ".join(seg.split()):
        die("%s: token normalisation mismatch" % tag)
    # the first output line continues whatever already sits on the marker's line
    line_start = text.rfind("\n", 0, i) + 1
    avail = WIDTH - (i - line_start)
    out = []
    cur = ""
    budget = avail
    for t in toks:
        if not cur:
            cur = t
        elif len(cur) + 1 + len(t) > budget:
            out.append(cur)
            cur = indent_cont + t
            budget = WIDTH
        else:
            cur = cur + " " + t
    out.append(cur)
    return text[:i] + "\n".join(out) + text[j:]


def ascii_ok(b, tag):
    bad = [(i, c) for i, c in enumerate(b) if c > 127]
    if bad:
        die("%s: non-ASCII bytes at %r" % (tag, bad[:5]))
    if b.startswith(b"\xef\xbb\xbf"):
        die("%s: BOM" % tag)
    if b.count(b"\r") != 0:
        die("%s: CR bytes present (this folder is LF)" % tag)


# ---------------------------------------------------------------- register backup
reg_pre = REG.read_bytes()
if hashlib.sha256(reg_pre).hexdigest() != REG_PRE_SHA or len(reg_pre) != REG_PRE_BYTES:
    # re-run recovery: an earlier partial run may have written the edited register.
    # The authoritative pre-round-4 bytes are the backup, which must itself match the pin.
    if (REG_PRE_R4.exists() and len(REG_PRE_R4.read_bytes()) == REG_PRE_BYTES
            and hashlib.sha256(REG_PRE_R4.read_bytes()).hexdigest() == REG_PRE_SHA):
        reg_pre = REG_PRE_R4.read_bytes()
    else:
        die("register pre-edit hash/size mismatch: %s / %d"
            % (hashlib.sha256(reg_pre).hexdigest(), len(reg_pre)))
if not REG_PRE_R4.exists():
    shutil.copyfile(REG, REG_PRE_R4)
if REG_PRE_R4.read_bytes() != reg_pre:
    die("backup core-register-319.pre-r4.md is not byte-identical to the pre-edit register")
pre_r3 = HERE / "core-register-319.pre-r3.md"
if hashlib.sha256(pre_r3.read_bytes()).hexdigest() != REG_PRE_R3_SHA:
    die("core-register-319.pre-r3.md is not at its pinned r3 pre-edit hash")

# ---------------------------------------------------------------- register edits
reg = reg_pre.decode("utf-8")
reg = sub_once(reg,
               "# Core-aspect register delta, proposal 319 (route (a), rounds 1-3)",
               "# Core-aspect register delta, proposal 319 (route (a), rounds 1-4)",
               "reg header")
reg = sub_once(reg,
               "re-run at rounds 2 and 3: 45 PASS / 0 FAIL / EXIT=0",
               "re-run at rounds 2, 3 and 4: 45 PASS / 0 FAIL / EXIT=0",
               "reg check-round list")
reg = sub_once(reg,
               "per-class note in the r2 proposal, section 3",
               "per-class note in the r3 proposal, section 2",
               "reg row 3 pointer (R3)")
# the register wraps this phrase across a line break; only the round digit changes
reg = sub_once(reg,
               "by any option\n  in the r2 proposal.",
               "by any option\n  in the r3 proposal.",
               "reg Flags round reference (R3)")

REG_NOTE = (
    "\nRound-4 edit (R3 register half, this pass): row 3's pointer \"per-class note in the\n"
    "r2 proposal, section 3\" becomes \"per-class note in the r3 proposal, section 2\" and the\n"
    "Flags block's \"any option in the r2 proposal\" becomes \"any option in the r3 proposal\";\n"
    "the header line and the check-round list are updated accordingly. No register row's\n"
    "substance and no emergence classification changes, and no register row is added or\n"
    "retired. Pre-edit sha256\n"
    "06e68d5a23ec020641ae74411dd9711a73459b39cf67dc0a72de8d9db3433b52 (9786 bytes),\n"
    "preserved byte-for-byte as core-register-319.pre-r4.md. The post-edit sha256 cannot be\n"
    "recorded inside the file it hashes; it is recorded in proposal-r4.md (\"Decisions Taken\")\n"
    "and in register_r4_hashes.txt. core-register-319.pre-r3.md remains pinned as the r3\n"
    "pre-edit artefact.\n"
)
anchor_note = (
    "the file it hashes; it is recorded in proposal-r3.md (\"Decisions Taken\") and in\n"
    "register_r3_hashes.txt.\n"
)
reg = sub_once(reg, anchor_note, anchor_note + REG_NOTE, "reg round-4 edit note")
REG_OUT = reg.encode("utf-8")
ascii_ok(REG_OUT, "core-register-319.md")
REG.write_bytes(REG_OUT)
REG_SHA = hashlib.sha256(REG_OUT).hexdigest()
REG_BYTES = len(REG_OUT)

# ---------------------------------------------------------------- proposal r4
src = R3.read_bytes()
ascii_ok(src, "proposal-r3.md")
text = src.decode("utf-8")
lines = text.split("\n")


def block(a, b):
    """Exact text of r3 lines a..b inclusive (1-based), as a string occurring once."""
    s = "\n".join(lines[a - 1:b])
    return s


# --- header
text = sub_once(text,
                "# Proposal 319-route-a-assumption-dictionary, round 3  "
                "[STRUCTURAL - author only]",
                "# Proposal 319-route-a-assumption-dictionary, round 4  "
                "[STRUCTURAL - author only]",
                "header")

# --- intro paragraphs (r3 lines 3-20)
OLD_INTRO = block(3, 20)
NEW_INTRO = (
    "Fundamentality (core-structure) package, round 4. Mode F against the named target Problem A\n"
    "route (a), with a mode-N bounded negation as its second deliverable. Round 4 applies the\n"
    "gatekeeper's `review-r3.md` in full: VERDICT: ACCEPT WITH REQUIRED REVISIONS |\n"
    "MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/0, whose three\n"
    "minor recording-accuracy findings 1, 2 and 3 are closed by the gatekeeper-supplied\n"
    "snippets R1, R2 and R3. The r3 review records that round 3 applied every round-2 correction\n"
    "correctly, introduced no new mathematics and left the central negation verified, and states\n"
    "that \"The mathematics needs no further work\".\n"
    "\n"
    "**No new physics, no new assumption and no new mathematics is introduced.** Every r4 change\n"
    "is a verbatim pointer/citation substitution plus bookkeeping: R1, R2 and R3 are applied\n"
    "exactly as supplied, and the only edit beyond them is the re-wrap (whitespace only) of the\n"
    "three paragraph tails that the substitutions lengthen. `proposal-r1.md`, `proposal-r2.md`\n"
    "and `proposal-r3.md` are left byte-identical for the audit trail; this file is the revised\n"
    "text. `core-register-319.md` carries the R3 register half in place, with the pre-round-4\n"
    "bytes preserved as `core-register-319.pre-r4.md` and both hashes recorded in\n"
    "`register_r4_hashes.txt`, the register's own edit note and \"Decisions Taken\". Nothing is\n"
    "integrated, no manuscript file is edited, no payload is created, no LaTeX build is run, no\n"
    "status, priority or completion label is added, removed or changed, and the package stops\n"
    "for the author. Spacetime and the metric remain emergent; no option below makes them\n"
    "fundamental."
)
text = sub_once(text, OLD_INTRO, NEW_INTRO, "intro block")

# --- round-4 change map, inserted before the retained round-3 change map
R4_MAP = (
    "**Round-4 change map (review-r3 findings -> r4 locations).**\n"
    "\n"
    "| finding | r3 location | r4 change |\n"
    "|---|---|---|\n"
    "| 1 | L496-501 (the \"What 302 already contained\" bullet, section 4) | snippet R1 applied verbatim: "
    "\"the shift symmetry recorded at appH L7700\" is replaced by \"the shift symmetry recorded in the "
    "eta-contracted-candidate paragraph (appH L7775-7799 at the current tree, the tangent-index shift "
    "sentence itself at L7778-7782, with the follow-on routes at L7816-7840; 302 cites this as appH "
    "L7700, which was accurate against the pre-integration tree)\". The bullet tail from \"bounded "
    "no-go for (K).\" is re-wrapped (whitespace only; no clause and no wording changes). The line "
    "numbers inside R1 were re-verified this round by a targeted read of appH L7698-7701, "
    "L7775-7782, L7799 and L7816-7840. The matching \"flagged rather than fixed\" note under "
    "\"Special instructions\" is updated to record the fix |\n"
    "| 2 | L299-305 (the constant-Theta bullet of the per-class applicability note, section 2) | "
    "snippet R2 applied verbatim: \"legs (iii) and (v) are recorded at\" becomes \"this package's "
    "legs (iii) and (v) -- the numbering used here is this package's own and differs from appH's, "
    "as disambiguated in section 3 -- are recorded at\". The bullet tail from \"central u(1) part "
    "invisible to commutators.\" is re-wrapped. Applied to the note only: the quoted phrase inside "
    "\"Special instructions for the gatekeeper\" is left verbatim as the historical record of the "
    "r3 flag. This closes the residual half of r2 finding M1's second required action |\n"
    "| 3 | L63-64 and L88-90; `core-register-319.md` row 3 and Flags block | both internal pointers "
    "corrected: \"(see \"Per-class applicability\" in section 3)\" -> \"section 2\" (L63-64, same "
    "length, no re-wrap), and \"obstruction legs, per-class applicability and ranked relaxations in "
    "section 3.\" -> \"obstruction legs and ranked relaxations in section 3, and per-class "
    "applicability in section 2.\" (item 2 tail re-wrapped, whitespace only). Register row 3 "
    "\"per-class note in the r2 proposal, section 3\" -> \"per-class note in the r3 proposal, "
    "section 2\" and the Flags block \"any option in the r2 proposal\" -> \"any option in the r3 "
    "proposal\", edited in place with the pre-edit bytes preserved as "
    "`core-register-319.pre-r4.md` |\n"
    "| bookkeeping | header, round self-references, register-delta section, Source reading, "
    "verification note, Decisions Taken, milestone note, Special instructions | round "
    "self-references updated to round 4; the r3 verdict first line is transcribed into the "
    "milestone note; the register hashes for the r4 edit are recorded; one further stale pointer "
    "of the R3 class is flagged rather than fixed (no text invented) |\n"
    "\n"
)

# --- R3 (a): pointer section 3 -> section 2 at r3 L63-64
text = sub_once(text,
                '(see "Per-class\n   applicability" in section 3)',
                '(see "Per-class\n   applicability" in section 2)',
                "R3a pointer")

# --- R3 (b): collective pointer at r3 L89 + re-wrap of the item tail
OLD_R3B = ("obstruction legs, per-class applicability and ranked relaxations in "
           "section 3. Nothing")
NEW_R3B = ("obstruction legs and ranked relaxations in section 3, and per-class "
           "applicability in section 2. Nothing")
text = sub_once(text, OLD_R3B, NEW_R3B, "R3b pointer")
text = rewrap(text,
              "Exact hypothesis class,",
              "outside the hypothesis class is excluded.",
              "   ",
              "R3b rewrap")

# --- R2: leg-numbering qualifier + re-wrap
OLD_R2 = "legs (iii) and (v) are recorded at\n  the rank-4 background"
NEW_R2 = ("this package's legs (iii) and (v) -- the numbering used here is this package's own and "
          "differs from appH's, as disambiguated in section 3 -- are recorded at\n"
          "  the rank-4 background")
if text.count(OLD_R2) != 1:
    die("R2: anchored occurrence count %d (expected 1)" % text.count(OLD_R2))
text = text.replace(OLD_R2, NEW_R2)
if text.count("as disambiguated in section 3 -- are recorded at") < 1:
    die("R2: replacement not present")
text = rewrap(text,
              "central u(1) part invisible to commutators.",
              "class, not an instance of the rank-4 derivation.",
              "  ",
              "R2 rewrap")

# --- R1: shift-symmetry cite + re-wrap
OLD_R1 = "the shift symmetry recorded at appH L7700;"
NEW_R1 = ("the shift symmetry recorded in the eta-contracted-candidate paragraph (appH "
          "L7775-7799 at the current tree, the tangent-index shift sentence itself at "
          "L7778-7782, with the follow-on routes at L7816-7840; 302 cites this as appH L7700, "
          "which was accurate against the pre-integration tree);")
text = sub_once(text, OLD_R1, NEW_R1, "R1 cite")
text = rewrap(text,
              "bounded no-go for (K).",
              "true only of the specific artefacts below and is not used here as a blanket claim.",
              "  ",
              "R1 rewrap")

# --- Source reading: digest note + round-4 reads
text = sub_once(
    text,
    "Per the standing note that `make_digest.py --check` is vacuous on a permanently dirty tree,\n"
    "the anchor-critical state was re-verified by `check_319.py` rather than by the digest flag.",
    "Per the standing note that `make_digest.py --check` is vacuous on a permanently dirty tree,\n"
    "the anchor-critical state was re-verified by `check_319.py` rather than by the digest flag.\n"
    "Round 4: `scratch/digest.md` was not read either; the manuscript is not edited by this\n"
    "package and `check_319.py` re-verifies the appH byte pin at r4.",
    "digest note r4")

text = sub_once(text,
                "**Read IN FULL (r2 and r3 additions marked):**",
                "**Read IN FULL (r2, r3 and r4 additions marked):**",
                "read-in-full heading")

R4_READS = (
    "\n- **Round-4 additions (read this round):** `review-r3.md` (full, including its \"Corrected\n"
    "  snippet\" section); `proposal-r3.md` (full); `core-register-319.md` (full);\n"
    "  `register_r3_hashes.txt` (full); `check_319.py` (full, to confirm that no check anchors to a\n"
    "  proposal line number that R1/R2/R3 could move: the script reads only `chapters/*.tex` and its\n"
    "  only line-based check is the appH line-16 Problem A status line); the existence and pinned\n"
    "  hash of `core-register-319.pre-r3.md` (verified, not re-read);\n"
    "  `chapters/appH-microscopic-proofs.tex` L7698-7701, L7775-7782, L7799 and L7816-7840\n"
    "  (targeted read-only, to confirm the line numbers inside snippet R1 against the current tree:\n"
    "  L7700 sits inside the covariant-completion scope statement; the eta-contracted-candidate\n"
    "  paragraph opens at L7775 and the tangent-index shift sentence spans L7778-7782; L7816 opens\n"
    "  \"Integrable frames and indefinite gauge kinetic terms\" and the paragraph ends at L7840).\n"
    "  `MILESTONE.md` was NOT read at round 4; the milestone assessment below adopts the\n"
    "  gatekeeper's r3 verdict and its stated reasoning rather than an independent reading, and no\n"
    "  claim in this package rests on it."
)
text = sub_once(
    text,
    "  `reports/graph/frontier.yaml` L18-36 (the live `recommended_dispatch_post329` block) and\n"
    "  L83-92 (the superseded `recommended_dispatch_post302` block).",
    "  `reports/graph/frontier.yaml` L18-36 (the live `recommended_dispatch_post329` block) and\n"
    "  L83-92 (the superseded `recommended_dispatch_post302` block)." + R4_READS,
    "round-4 reads")

# --- register-delta section
OLD_REGDELTA = block(225, 232)
NEW_REGDELTA = (
    "Full register in `core-register-319.md` (same folder), **updated this round** by the R3\n"
    "register half: row 3's pointer \"per-class note in the r2 proposal, section 3\" becomes\n"
    "\"per-class note in the r3 proposal, section 2\" and the Flags block's \"any option in the\n"
    "r2 proposal\" becomes \"any option in the r3 proposal\"; the header line and the check-round\n"
    "list are updated accordingly. The pre-round-4 register bytes are preserved as\n"
    "`core-register-319.pre-r4.md` and both hashes are recorded in `register_r4_hashes.txt` and\n"
    "in \"Decisions Taken\". No register row's substance and no emergence classification changes\n"
    "in round 4. (Round-3 register edit, retained for the audit trail: the header note was\n"
    "corrected under m6 - the round-2 note claimed rows 1, 2, 5-8 and 11 were unchanged from\n"
    "round 1, but row 1 carries the F2 wording added at round 2, so the note was corrected to\n"
    "list rows 1, 3, 4, 9 and the Flags block as the round-2 edits; the pre-edit register bytes\n"
    "are preserved as `core-register-319.pre-r3.md`.) No register row makes the no-suppression\n"
    "claim that M1 scopes, and the (H4) scoping is carried by the proposal's hypothesis class.\n"
    "The examined aspects and their emergence classification:"
)
text = sub_once(text, OLD_REGDELTA, NEW_REGDELTA, "register-delta section")

# --- Proposed changes: round self-reference
text = sub_once(
    text,
    "this revision; the round-3 deliverable is the corrected proposal text and the corrected\n"
    "register only.",
    "this revision; the round-4 deliverable is the corrected proposal text and the corrected\n"
    "register only.",
    "proposed-changes round ref")

# --- Verification scripts: round-4 re-run
text = sub_once(
    text,
    "- The script is read-only over `chapters/` and contains no mathematics; symbolic output\n"
    "  would be a check, not a proof - here it checks corpus state only.",
    "- **Round-4 re-run (this round, manuscript unchanged; no check weakened and no anchor\n"
    "  adjusted):** `python -I check_319.py` -> **45 PASS, TOTAL FAILURES: 0, EXIT=0**, the same\n"
    "  invariant output as rounds 1-3. The script reads only `chapters/*.tex` and holds no\n"
    "  proposal line anchors, so the R1/R2/R3 edits cannot move a check; the only line-based\n"
    "  check is the appH line-16 Problem A status line, which this package does not touch.\n"
    "  Output saved to\n"
    "  `proposals/319-route-a-assumption-dictionary/check_319_r4_output.txt`.\n"
    "- The script is read-only over `chapters/` and contains no mathematics; symbolic output\n"
    "  would be a check, not a proof - here it checks corpus state only.",
    "round-4 verification note")

# --- Decisions Taken: r4 decisions
R4_DECISIONS = (
    "- r4 decisions (all routine; no core decision is taken here): snippets R1, R2 and R3 are\n"
    "  applied verbatim as supplied and no gatekeeper-supplied text is re-worded. The only edit\n"
    "  beyond the snippets is the re-wrap (whitespace only, token sequence preserved) of the\n"
    "  three paragraph tails that the substitutions lengthen. R2 is applied to the per-class\n"
    "  applicability note only; the quoted phrase inside \"Special instructions for the\n"
    "  gatekeeper\" is left verbatim as the historical record of the r3 flag. The r3\n"
    "  \"flagged rather than fixed\" note is updated accordingly. One further stale pointer of\n"
    "  the same class as finding 3 was found and is NOT corrected (no text invented): the\n"
    "  register-delta table row 3 above still reads \"(proposal 319 negation; per-class basis in\n"
    "  section 3)\" and should read \"section 2\"; it is flagged for the gatekeeper rather than\n"
    "  edited, because it was not in a supplied snippet. The line numbers inside R1 were\n"
    "  re-verified by a targeted read of appH L7698-7701, L7775-7782, L7799 and L7816-7840.\n"
    "- Register hashes for the r4 edit (audit trail for an in-place edit): pre-edit sha256\n"
    "  " + REG_PRE_SHA + ", " + str(REG_PRE_BYTES) + " bytes, preserved as\n"
    "  `core-register-319.pre-r4.md`; post-edit\n"
    "  sha256 @@" + "REGHASH@@" + ", @@REGBYTES@@ bytes.\n"
    "  Both recorded in `register_r4_hashes.txt`; `core-register-319.pre-r3.md` stays\n"
    "  pinned as the r3 pre-edit artefact.\n"
)
text = sub_once(
    text,
    "- The r1 headline \"Established bounded negation\" is withdrawn in favour of the two-type\n"
    "  statement (established under (H3a)/(H3b); corpus-absence under (H3c)), as F1(b) requires.",
    R4_DECISIONS +
    "- The r1 headline \"Established bounded negation\" is withdrawn in favour of the two-type\n"
    "  statement (established under (H3a)/(H3b); corpus-absence under (H3c)), as F1(b) requires.",
    "r4 decisions")

# --- Decisions Taken: retire the "flagged, not corrected" note about the C6 cite
text = sub_once(
    text,
    "- One cite discrepancy found while applying C6, and NOT corrected (no text invented): C6 says\n"
    "  the (Phi) core coupling is \"subject to the shift symmetry recorded at appH L7700\". That is\n"
    "  302's own cite, carried forward verbatim (302 `review-r3.md` L118; 302 `proposal-r3.md`\n"
    "  L383). At the current tree state the tangent-index shift-symmetry passage sits at appH\n"
    "  L7816-7840, while appH L7695-7706 is the covariant-completion scope statement. C6 is\n"
    "  applied exactly as supplied and the discrepancy is flagged for the gatekeeper.",
    "- Cite discrepancy found while applying C6 at round 3 and flagged, not corrected, at that\n"
    "  round (no text invented): C6 said the (Phi) core coupling is \"subject to the shift\n"
    "  symmetry recorded at appH L7700\", which is 302's own cite carried forward verbatim\n"
    "  (302 `review-r3.md` L118; 302 `proposal-r3.md` L383); at the current tree state appH\n"
    "  L7695-7706 is the covariant-completion scope statement and the tangent-index\n"
    "  shift-symmetry passage sits at appH L7775-7799 / L7816-7840. The r3 gatekeeper adjudicated\n"
    "  the flag and supplied snippet R1; R1 is applied verbatim at round 4 and the item is closed.",
    "r4 decision: C6 cite closed")

# --- Milestone: round-4 note + r3 verdict line
text = sub_once(
    text,
    "- Round 2 adds no trigger: it introduces no new result, no payload and no label change; it\n"
    "  only narrows r1's claims. Round 3 likewise adds no trigger: the gatekeeper's r2 verdict is\n"
    "  MILESTONE: none, and the r3 delta is wording and scoping only.",
    "- Round 2 adds no trigger: it introduces no new result, no payload and no label change; it\n"
    "  only narrows r1's claims. Round 3 likewise adds no trigger: the gatekeeper's r2 verdict is\n"
    "  MILESTONE: none, and the r3 delta is wording and scoping only.\n"
    "- Round 4 adds no trigger. The r3 verdict first line, transcribed verbatim: \"VERDICT:\n"
    "  ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS:\n"
    "  improving | OPEN: 0/0\", with the stated ground that no M1-M5 trigger fires (no\n"
    "  critical-path step is derived, no label changes, no scope or core-assumption change, and\n"
    "  the open item is a direction choice already bounded by an author decision, which\n"
    "  MILESTONE.md treats as a stop condition rather than a trigger). The r4 delta is three\n"
    "  verbatim substitutions plus bookkeeping, so it cannot fire a trigger.",
    "milestone r4 note")

text = sub_once(
    text,
    "  pre-approval noted by the gatekeeper, alpha does not require author sign-off merely for\n"
    "  being structural; the genuinely author-gated residue is the A-303-1 revisit trigger.",
    "  pre-approval noted by the gatekeeper, alpha does not require author sign-off merely for\n"
    "  being structural; the genuinely author-gated residue is the A-303-1 revisit trigger.\n"
    "  The r3 verdict issued RESEARCHER-DECISION again (OPEN: 0/0 open mathematical findings) and\n"
    "  the r4 delta inherits that flag: none of R1, R2 or R3 changes a status, priority or\n"
    "  completion label, Chapter 17 scope, the critical-path set, a core assumption or merged\n"
    "  text. The package remains STRUCTURAL - author only and stops for the author regardless.",
    "flags r4 note")

# --- Special instructions: replace the r3 flagged-not-fixed bullet
OLD_FLAGGED = block(859, 868)
NEW_FLAGGED = (
    "- **Both items flagged rather than fixed at r3 are now fixed, and one new item is flagged\n"
    "  rather than fixed.** The r3 gatekeeper adjudicated both r3 flags and supplied the\n"
    "  corrections, so r3 item (a) (the 302 shift-symmetry line cite) is closed by snippet R1 and\n"
    "  r3 item (b) (the residual leg-numbering ambiguity in the per-class applicability note) is\n"
    "  closed by snippet R2, both verbatim. **Newly flagged, not fixed (no text invented):** the\n"
    "  register-delta table row 3 above still reads \"(proposal 319 negation; per-class basis in\n"
    "  section 3)\"; that is the same stale-pointer class as r3 finding 3, it was not in a supplied\n"
    "  snippet, and it should read \"section 2\". The gatekeeper should confirm or supply wording."
)
text = sub_once(text, OLD_FLAGGED, NEW_FLAGGED, "special-instructions flagged bullet")

# --- Special instructions: round-4 delta block, and retitle the round-3 delta block
R4_DELTA = (
    "- **Round-4 delta (this revision).** Three verbatim substitutions plus bookkeeping; no new\n"
    "  physics, assumption or derivation step, and no change to the status of any claim. Re-derive\n"
    "  the closure of the r3 findings rather than the whole r3 review: (1) confirm R1 is present\n"
    "  verbatim in the \"What 302 already contained\" bullet, that the bullet differs from its r3\n"
    "  form only in whitespace apart from the substituted clause, and that the line numbers it now\n"
    "  cites (appH L7775-7799, L7778-7782, L7816-7840) are the current-tree sites of the\n"
    "  eta-contracted candidate and of the integrable-frames paragraph; (2) confirm R2 is present\n"
    "  verbatim in the per-class applicability note, is NOT applied to the quoted phrase in this\n"
    "  section, and that the sentence is true under this package's own leg numbering; (3) confirm\n"
    "  both internal pointers now read \"section 2\" and that the register carries the two\n"
    "  corrected round references; (4) confirm the register pre-edit bytes are preserved as\n"
    "  `core-register-319.pre-r4.md` at sha256\n"
    "  06e68d5a23ec020641ae74411dd9711a73459b39cf67dc0a72de8d9db3433b52 / 9786 bytes and that\n"
    "  the post-edit sha256 recorded in \"Decisions Taken\" and in\n"
    "  `register_r4_hashes.txt` matches the file; (5) re-run `check_319.py` (45/45, EXIT=0) and\n"
    "  confirm `proposal-r1.md`, `proposal-r2.md` and `proposal-r3.md` are byte-identical to their\n"
    "  reviewed states; (6) rule 3(c) remains triggered and the same \"digest + targeted reads\"\n"
    "  substitute applies, so no full-scan claim is to be made.\n"
)
text = sub_once(
    text,
    "- **Round-3 delta (this revision).**",
    R4_DELTA + "- **Round-3 delta (previous revision; retained for the audit trail).**",
    "round-4 delta block")
text = rewrap(text,
              "- **Round-3 delta (previous revision; retained for the audit trail).**",
              "confirm `proposal-r1.md` and `proposal-r2.md` are byte-identical.",
              "  ",
              "round-3 delta rewrap")

text = sub_once(text,
                "**Round-3 change map (review-r2 findings -> r3 locations).**",
                R4_MAP +
                "**Round-3 change map (review-r2 findings -> r3 locations), retained for the audit "
                "trail.**",
                "round-4 change map insert")

text = text.replace("@@REGHASH@@", REG_SHA).replace("@@REGBYTES@@", str(REG_BYTES))
if "@@" in text or "REGHASH" in text or "REGBYTES" in text:
    die("placeholder not fully substituted")

out = text.encode("utf-8")
ascii_ok(out, "proposal-r4.md")
R4.write_bytes(out)

# ---------------------------------------------------------------- hashes file
HASHES.write_bytes((
    "core-register-319.md pre-edit sha256 (round-3 state, preserved as "
    "core-register-319.pre-r4.md):\n"
    "  " + REG_PRE_SHA + "  " + str(REG_PRE_BYTES) + " bytes\n"
    "core-register-319.md post-edit sha256 (round-4 state, R3 register half: row 3 pointer\n"
    "corrected to the r3 proposal section 2, Flags block round reference corrected, header and\n"
    "check-round list updated, round-4 edit note added):\n"
    "  " + REG_SHA + "  " + str(REG_BYTES) + " bytes\n"
    "\n"
    "core-register-319.pre-r3.md (round-2 state, the r3 pre-edit artefact) is NOT superseded and\n"
    "stays pinned:\n"
    "  " + REG_PRE_R3_SHA + "  " + str(REG_PRE_R3_BYTES) + " bytes\n"
    "\n"
    "Proposal round files, unchanged by this round (byte-identical to their reviewed states):\n"
).encode("ascii"))

# simpler: one line per file
extra = []
for name in ("proposal-r1.md", "proposal-r2.md", "proposal-r3.md", "review-r3.md",
             "check_319.py", "check_319_r4_output.txt"):
    b = (HERE / name).read_bytes()
    extra.append("  " + hashlib.sha256(b).hexdigest() + "  %d bytes  %s\n" % (len(b), name))
HASHES.write_bytes(HASHES.read_bytes() + "".join(extra).encode("ascii"))
ascii_ok(HASHES.read_bytes(), "register_r4_hashes.txt")

print("register pre-r4  ", REG_PRE_SHA, REG_PRE_BYTES)
print("register post-r4 ", REG_SHA, REG_BYTES)
print("proposal-r4.md   ", hashlib.sha256(out).hexdigest(), len(out), "bytes",
      out.count(b"\n"), "lines")
print("OK")