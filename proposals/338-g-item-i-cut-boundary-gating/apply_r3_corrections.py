# apply_r3_corrections.py -- documentation-only round-3 correction for proposal 338.
#
# Applies gatekeeper finding F1-r2 (review-r2.md, "Corrected snippet") to
# proposal-r2.md and writes proposal-r3.md. This is a PROPOSAL-DOCUMENT change
# only: the payload (LaTeX block), the verification script, the splice hashes and
# the compile certificate are NOT touched and are NOT re-run (per the finding:
# "Proposal document only: no payload change, so the shipped certificate, splice
# hashes and 45-check audit remain valid and need no re-run").
#
# Three edits, all documentation-only:
#   (E1) title line: "round 2" -> "round 3";
#   (E2) insert a "## Revision note (round 3)" block after the title, keeping the
#        round-2 revision note below it unchanged as history;
#   (E3) replace the stale-passage claim (proposal-r2.md L268-269) verbatim by the
#        gatekeeper's corrected snippet extracted from review-r2.md;
#   (E4) extend the author/orchestrator bookkeeping handoff ("Open bookkeeping
#        item" bullet) to name both deferred stale records, per the finding's third
#        required-action clause ("add it to the author bookkeeping handoff").
#
# Every replacement target is asserted to occur exactly once before replacing
# (positive control); every post-condition is asserted after. Output is LF, no
# BOM, no trailing newline (matching proposal-r2.md's own convention).
import hashlib
import sys

HERE = __file__.rsplit("\\", 1)[0] if "\\" in __file__ else __file__.rsplit("/", 1)[0]
R2 = HERE + "/proposal-r2.md"
RV2 = HERE + "/review-r2.md"
R3 = HERE + "/proposal-r3.md"

R2_TITLE_OLD = "# Proposal 338-g-item-i-cut-boundary-gating, round 2"
R2_TITLE_NEW = "# Proposal 338-g-item-i-cut-boundary-gating, round 3"
R2_NOTE_HEADER = "## Revision note (round 2)"
R3_NOTE_HEADER = "## Revision note (round 3)"

STALE_FIRST_LINE = ('Stale passages elsewhere: none. The 337 insertion already '
                    'records "gated by Problem A";')
STALE_SECOND_LINE = "this paragraph does not contradict it, it consolidates the dependency chain."
HB_FIRST_PREFIX = "- **Open bookkeeping item, not a finding against this proposal.**"

NEW_HANDOFF = """\
- **Open bookkeeping item, not a finding against this proposal.** Two deferred stale
  records remain, both flagged by the 326 review (M3): ch06 L162-170, now
  unqualifiedly inaccurate in light of the integrated 325/326 lift (your F1 note), and
  appH L10021-10028 -- inside this same Problem~G section, ~108 lines above the
  anchor, with the same superseded characterisation. This proposal edits neither and
  does not claim to; the audit records the ch06 strings as `record`-tier, explicitly
  not support. Scheduling that edit is an author/orchestrator decision because an edit
  to either triggers a protocol 3(c) full scan."""


def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def extract_snippet(review_text):
    """Extract the fenced block under '## Corrected snippet' verbatim."""
    lines = review_text.split("\n")
    idx = next(i for i, l in enumerate(lines) if l.strip() == "## Corrected snippet")
    open_f = next(j for j in range(idx + 1, len(lines)) if lines[j].strip() == "```")
    close_f = next(j for j in range(open_f + 1, len(lines)) if lines[j].strip() == "```")
    body = lines[open_f + 1:close_f]
    assert len(body) == 10, f"expected 10 snippet lines, got {len(body)}"
    return "\n".join(body)


def main():
    orig_bytes = open(R2, "rb").read()
    assert orig_bytes[:3] != b"\xef\xbb\xbf", "proposal-r2.md unexpectedly has a BOM"
    assert b"\r" not in orig_bytes, "proposal-r2.md unexpectedly contains CR"
    orig_text = orig_bytes.decode("utf-8")
    orig_lines = orig_text.split("\n")

    # --- locate targets, assert uniqueness -------------------------------------
    assert orig_lines[0] == R2_TITLE_OLD, f"unexpected title: {orig_lines[0]!r}"
    assert orig_lines.count(R2_TITLE_OLD) == 1

    i_stale = orig_lines.index(STALE_FIRST_LINE)
    assert orig_lines[i_stale + 1] == STALE_SECOND_LINE
    old_stale = "\n".join(orig_lines[i_stale:i_stale + 2])
    assert orig_text.count(old_stale) == 1, "stale block not unique"

    i_hb = next(i for i, l in enumerate(orig_lines) if l.startswith(HB_FIRST_PREFIX))
    old_hb = "\n".join(orig_lines[i_hb:i_hb + 5])
    assert orig_text.count(old_hb) == 1, "handoff bullet not unique"

    review_text = open(RV2, "rb").read().decode("utf-8")
    snippet = extract_snippet(review_text)
    assert snippet.startswith("Stale passages elsewhere: none in the immediate neighbourhood")
    assert snippet.endswith("both are recorded for the author.")

    # --- body replacements (E3, E4) --------------------------------------------
    text = orig_text.replace(old_stale, snippet)
    assert orig_text.count(old_stale) == 1 and text.count(old_stale) == 0
    assert text.count(snippet) == 1
    text = text.replace(old_hb, NEW_HANDOFF)
    assert text.count(old_hb) == 0 and text.count(NEW_HANDOFF) == 1

    fixed_lines = text.split("\n")
    # header region untouched by the body replacements
    assert fixed_lines[0] == R2_TITLE_OLD
    assert fixed_lines[2] == R2_NOTE_HEADER

    # --- round-3 revision note (E2) --------------------------------------------
    r2h = sha16(R2)
    rvh = sha16(RV2)
    note_body = f"""\
This is `proposal-r3.md`, the round-3 revision of `proposal-r2.md` (31,106 B,
sha256_16 `{r2h}`), in response to `review-r2.md` (20,003 B, sha256_16 `{rvh}`),
verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none |
PROGRESS: improving | OPEN: 0/0`. The one required finding, **F1-r2 (minor,
documentation-only)**, is applied exactly as the review's "Corrected snippet" gives
it. **No new mathematics, no new assumption, no new claim, and no status, priority
or completion-classification change** enters; spacetime and the metric remain
emergent; no structural change is proposed.

**F1-r2 applied -- two edits, both documentation-only, both within the finding's
"Required action".** (1) The stale-passage claim in "Proposed changes"
(`proposal-r2.md` L268-269, "Stale passages elsewhere: none.") is replaced, verbatim,
by the gatekeeper's corrected snippet. It names the second deferred stale record --
`chapters/appH-microscopic-proofs.tex` L10021-10028, inside this same Problem~G
section, ~108 lines above the anchor -- alongside
`chapters/ch06-entanglement-equilibrium.tex` L162-170, states that both were flagged
by the 326 review (M3), and records that both were left unedited because an edit to
either triggers a protocol 3(c) full scan. (2) The author/orchestrator bookkeeping
handoff -- the "Open bookkeeping item" bullet in "Special instructions for the
gatekeeper" -- is extended to name both deferred stale records, per the finding's
third clause ("add it to the author bookkeeping handoff"); it previously named only
ch06. Every fact in both edits is quoted or verified by the review; neither edit adds
a claim.

**F2-r2 (non-gating, observational) -- no change made.** The review notes that the
Status-label recommendation normalises Problem A's priority and that the ledger's
verbatim qualifier is "CRITICAL PATH for the matrix-derived label" (appH L16-17); its
Required action is "None required. Noted for accuracy." No label is changed or
recommended, so there is no manuscript effect; the verbatim qualifier is recorded
here for the gatekeeper.

**Payload, certificate and audit are unchanged and not re-run.** The LaTeX block
proposed for integration is byte-identical to `payload_src_r2.tex`; the splice hashes,
the out-of-repo compile certificate (`out-cert-r2.txt`) and the 45-check corpus audit
(`verify_corpus_audit.py`) are untouched. Per the finding ("Proposal document only: no
payload change, so the shipped certificate, splice hashes and 45-check audit remain
valid and need no re-run"), they are not re-run. Everything outside the two
documentation edits above and this note is byte-identical to `proposal-r2.md`; the
title line is advanced to round 3 and the round-2 revision note below is kept
unchanged as history."""
    note_lines = note_body.split("\n")
    assert note_lines[0].startswith("This is `proposal-r3.md`")
    assert note_lines[-1].endswith("unchanged as history."), f"unexpected note tail: {note_lines[-1]!r}"
    assert note_body == note_body.strip("\n"), "note body must not have leading/trailing newlines"

    # --- assemble (E1 title via rebuild) ---------------------------------------
    new_lines = ([R2_TITLE_NEW, "", R3_NOTE_HEADER, ""]
                 + note_lines
                 + ["", ""]
                 + fixed_lines[2:])
    new_text = "\n".join(new_lines)

    # --- post-conditions --------------------------------------------------------
    assert new_text.count(R2_TITLE_NEW) == 1
    assert R2_TITLE_OLD not in new_text
    assert new_text.count(R3_NOTE_HEADER) == 1
    assert new_text.count(R2_NOTE_HEADER) == 1  # round-2 note kept
    assert old_stale not in new_text
    assert new_text.count(snippet) == 1
    assert old_hb not in new_text
    assert new_text.count(NEW_HANDOFF) == 1
    # payload LaTeX block unchanged: the two payload code fences still present verbatim
    assert new_text.count("\\paragraph{Missing step (i) is gated by Problem~A") == 1

    out = new_text.encode("utf-8")
    assert out[:3] != b"\xef\xbb\xbf"
    assert b"\r" not in out
    assert not out.endswith(b"\n")  # match r2: no trailing newline
    with open(R3, "wb") as fh:
        fh.write(out)

    print("WROTE", R3, len(out), "B")
    print("proposal-r2 sha256_16", r2h)
    print("review-r2  sha256_16", rvh)
    print("snippet bytes", len(snippet.encode("utf-8")))
    print("R3 CORRECTIONS OK")


if __name__ == "__main__":
    sys.exit(main())