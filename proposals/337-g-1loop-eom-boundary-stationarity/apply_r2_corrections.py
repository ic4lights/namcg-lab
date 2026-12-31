"""apply_r2_corrections.py - generate proposal-r2.md from proposal-r1.md.

Applies exactly the two wording corrections specified in review-r1.md (verdict
ACCEPT WITH REQUIRED REVISIONS, FLAGS: RESEARCHER-DECISION) to the proposed
insertion of proposal 337, adds a revision note at the top, and updates the
title's round number. Every other byte is preserved.

Guards (each with a positive control):
  G1  r1 has no BOM and no CR (LF-only input).
  G2  each old string (title, sentence 1, sentence 2) occurs exactly once in r1.
  G3  after replacement each new string occurs exactly once and each old string
      occurs zero times.
  G4  invertibility: reverse-applying the three operations to r2 reproduces r1
      byte-for-byte (this proves the diff is confined to the three edits).
  G5  output hygiene: r2 is UTF-8, LF-only, no BOM; its longest line is no
      longer than r1's longest line (wrapping style preserved).
  G6  positive controls: a deliberately wrong replacement string must fail the
      occurrence checks (proves the checks have teeth).

Run:  python -I proposals/337-g-1loop-eom-boundary-stationarity/apply_r2_corrections.py
Expected final line: ALL R2 CORRECTIONS APPLIED AND VERIFIED
"""
import difflib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R1_PATH = os.path.join(HERE, "proposal-r1.md")
R2_PATH = os.path.join(HERE, "proposal-r2.md")
DIFF_PATH = os.path.join(HERE, "diff_r1_r2.txt")

TITLE_OLD = "# Proposal 337-g-1loop-eom-boundary-stationarity, round 1"
TITLE_NEW = "# Proposal 337-g-1loop-eom-boundary-stationarity, round 2"

NOTE_BLOCK = """## Revision note (round 2)

Round 2 applies exactly the two wording corrections specified in the round-1
gatekeeper review (`review-r1.md`; verdict ACCEPT WITH REQUIRED REVISIONS, FLAGS:
RESEARCHER-DECISION). Both corrected sentences are inside the proposed insertion in
the "Proposed changes" section. Apart from this note and the title's round number,
the rest of the file is byte-identical to round 1: no mathematics, assumption,
claim, status, priority or completion label is changed, and the verification
script and its captured output are unchanged.

- **Correction 1 — the "supplies no boundary" sentence of the insertion.** The old
  wording "... available only through Assumption~\\ref{ass:dictionary}, which is
  missing step~(i), and ..." left "which" dangling and conflated the retained
  assumption `ass:dictionary` with missing step (i). The corrected sentence states
  that the boundary `dM` is available only through the infrared dictionary of
  `ass:dictionary`; that deriving the identification of a Presentation-A boundary
  cut with `dM` that would replace this dictionary is missing step (i), which is
  gated by Problem A; and that the reduction of the cut entropy to `eq:Sent-exp`
  is a dictionary identification that is not derived.
- **Correction 2 — the closing sentence of the insertion.** The old wording
  "... remains the microscopic-dynamics input of missing step (i), and ..." reads
  as "an input to (i)" and reverses the central dependency. The corrected sentence
  states that missing step (iii) remains the microscopic-dynamics input, gated
  upstream by missing step (i), and that Problem G remains open and PROGRAMME
  CONDITIONAL, matching the corpus gating direction (appH L10040–10042), the 336
  record, and the frontier gate `gate_1_problem_A`.

The review's third finding (minor, optional: hard-coded controls C2, D2, E2 and the
commuting-symbol check E1 in `verify_337_r1.py`) required no action and is left
unchanged; the round-1 verification output remains valid as captured."""

# Correction 1: the "supplies no boundary" sentence inside the proposed LaTeX
# insertion (wrapped to the file's ~89-column style; content verbatim from the
# review's "Corrected snippet", sentence 1).
OLD1 = (
    "product-background computation supplies no boundary: \\(\\partial M\\) is available only\n"
    "through Assumption~\\ref{ass:dictionary}, which is missing step~(i), and the reduction of\n"
    "the cut entropy to~\\eqref{eq:Sent-exp} is a dictionary identification that is not\n"
    "derived."
)
NEW1 = (
    "product-background computation supplies no boundary: \\(\\partial M\\) is available only\n"
    "through the infrared dictionary of Assumption~\\ref{ass:dictionary}, and deriving the\n"
    "identification of a Presentation-A boundary cut with \\(\\partial M\\) that would replace\n"
    "this dictionary is missing step~(i), which is gated by Problem~A; the reduction of\n"
    "the cut entropy to~\\eqref{eq:Sent-exp} is a dictionary identification that is not\n"
    "derived."
)

# Correction 2: the closing sentence inside the proposed LaTeX insertion (wrapped
# to the same style; content verbatim from the review's "Corrected snippet",
# sentence 2).
OLD2 = (
    "step~(iii) remains the microscopic-dynamics input of missing step~(i), and Problem~G\n"
    "remains open and PROGRAMME CONDITIONAL."
)
NEW2 = (
    "step~(iii) remains the microscopic-dynamics input, gated upstream by missing step~(i),\n"
    "and Problem~G remains open and PROGRAMME CONDITIONAL."
)

failures = []


def check(name, cond):
    status = "PASS" if cond else "FAIL"
    print(f"{status}  {name}")
    if not cond:
        failures.append(name)


def main():
    r1_bytes = open(R1_PATH, "rb").read()
    r1 = r1_bytes.decode("utf-8")

    # G1: input hygiene.
    check("G1 r1 has no BOM", not r1_bytes.startswith(b"\xef\xbb\xbf"))
    check("G1 r1 is LF-only (no CR)", b"\r" not in r1_bytes)

    # G2: each old string occurs exactly once.
    check("G2 title occurs once", r1.count(TITLE_OLD) == 1)
    check("G2 OLD1 occurs once", r1.count(OLD1) == 1)
    check("G2 OLD2 occurs once", r1.count(OLD2) == 1)

    # G6: positive controls - a wrong replacement string must NOT match.
    wrong1 = OLD1.replace("supplies no boundary", "supplies NO boundary")
    check("G6 control: wrong OLD1 has zero occurrences", r1.count(wrong1) == 0)
    check("G6 control: wrong NEW1 absent before edit", r1.count(NEW1) == 0)

    # Apply the three edits.
    r2 = r1.replace(TITLE_OLD, TITLE_NEW + "\n\n" + NOTE_BLOCK, 1)
    r2 = r2.replace(OLD1, NEW1, 1)
    r2 = r2.replace(OLD2, NEW2, 1)

    # G3: post-replacement occurrence checks.
    check("G3 NEW1 occurs once in r2", r2.count(NEW1) == 1)
    check("G3 NEW2 occurs once in r2", r2.count(NEW2) == 1)
    check("G3 OLD1 gone from r2", r2.count(OLD1) == 0)
    check("G3 OLD2 gone from r2", r2.count(OLD2) == 0)
    check("G3 NEW title occurs once in r2", r2.count(TITLE_NEW) == 1)
    check("G3 old title gone from r2", r2.count(TITLE_OLD) == 0)
    check("G3 note block present once in r2", r2.count(NOTE_BLOCK) == 1)

    # G4: invertibility - reversing the three edits reproduces r1 byte-for-byte.
    inv = r2.replace(NEW1, OLD1, 1).replace(NEW2, OLD2, 1)
    inv = inv.replace(TITLE_NEW + "\n\n" + NOTE_BLOCK, TITLE_OLD, 1)
    check("G4 reverse transform reproduces r1 byte-for-byte", inv == r1)

    # G5: output hygiene and wrapping style.
    r2_bytes = r2.encode("utf-8")
    check("G5 r2 has no BOM", not r2_bytes.startswith(b"\xef\xbb\xbf"))
    check("G5 r2 is LF-only (no CR)", b"\r" not in r2_bytes)
    r2_bytes_roundtrip = open(R2_PATH, "wb")
    r2_bytes_roundtrip.write(r2_bytes)
    r2_bytes_roundtrip.close()
    check("G5 written file decodes identical",
          open(R2_PATH, "rb").read().decode("utf-8") == r2)
    max1 = max(len(ln) for ln in r1.split("\n"))
    max2 = max(len(ln) for ln in r2.split("\n"))
    check(f"G5 max line length r2 ({max2}) <= r1 ({max1})", max2 <= max1)

    # Byte accounting and diff for the record.
    print(f"r1 bytes: {len(r1_bytes)}")
    print(f"r2 bytes: {len(r2_bytes)}  (delta {len(r2_bytes) - len(r1_bytes)})")
    diff = difflib.unified_diff(
        r1.split("\n"), r2.split("\n"),
        fromfile="proposal-r1.md", tofile="proposal-r2.md", lineterm="",
    )
    diff_text = "\n".join(diff) + "\n"
    with open(DIFF_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(diff_text)
    n_changed = sum(
        1 for ln in diff_text.split("\n")
        if (ln.startswith("+") or ln.startswith("-")) and not ln.startswith(("+++", "---"))
    )
    print(f"diff lines written to diff_r1_r2.txt ({n_changed} changed +/- lines)")

    if failures:
        print("FAILURES: " + ", ".join(failures))
        return 1
    print("ALL R2 CORRECTIONS APPLIED AND VERIFIED")
    return 0


if __name__ == "__main__":
    sys.exit(main())