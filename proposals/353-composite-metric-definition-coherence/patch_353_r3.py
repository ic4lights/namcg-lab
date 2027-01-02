#!/usr/bin/env python3
"""patch_353_r3.py - apply the two round-3 prose corrections to proposal 353.

Reads  proposal-r2.md   (sha1 56edd2194a44018efb31bb52e87e6805fc3d389b, 113071 B)
Writes proposal-r3.md

Exactly two substitutions, both supplied verbatim by review-r2.md:

  N1 (review-r2.md L113-L119) at proposal-r2.md L1496-L1498:
      the last sentence's review-line pointer. The supplied block's first two lines
      are byte-identical to the file's L1496-L1497, so the substitution reduces to
      the final clause:
        "what `review-r1.md` L58, L67, L69 and L71 say."
     -> "what `review-r1.md` L60-L63 (prose) and L122-L125 (the corrected snippet) say."

  N2 (review-r2.md L121-L127) at proposal-r2.md L551:
        "the only mention of a raised index in the chapter"
     -> "the only mention of an index being raised in the chapter"
      (the operation of raising, not a mention of a raised index; ch04 carries
       raised indices at L42, L63, L71, L85, L94, L122 and mentions the operation
       only at L252).

Guards, all of which must hold or nothing is written:
  G1  r2 sha1 and size are the pinned values.
  G2  r2 contains no CR (LF file).
  G3  each old string occurs EXACTLY ONCE in r2.
  G4  after substitution each new string occurs EXACTLY ONCE and each old string ZERO times.
  G5  the payload span is unchanged: orchestrator convention (char slice between the
      heading lines) AND researcher convention (line slice to the next '## ' heading).
  G6  the unified diff r2 -> r3 touches exactly 2 lines, both of them the two targets.
  G7  r1 and r2 are untouched on disk after the run (byte-identical to their pins).

Usage: python -I patch_353_r3.py
Exit 0 = written and all guards pass; 1 = a guard failed, nothing written.
"""
import difflib
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R2 = os.path.join(HERE, "proposal-r2.md")
R1 = os.path.join(HERE, "proposal-r1.md")
R3 = os.path.join(HERE, "proposal-r3.md")

R2_SHA1 = "56edd2194a44018efb31bb52e87e6805fc3d389b"
R2_BYTES = 113071
R1_SHA1 = "8af502ba596c8b0fa9bf9908da77b8e85c49d8b1"
R1_BYTES = 82714

H_START = "## Proposed changes"
H_END = "## Verification scripts"
SPAN_CHARS = 9019
SPAN_SHA1 = "e46310460db3694cad03888d8a2ce327b934b21a"
SPAN_LINES = 221
SPAN_JOIN_SHA1 = "286a9cdfac4058b6d6c46d685c2129924aa4b7db"

OLD_N1 = "what `review-r1.md` L58, L67, L69 and L71 say."
NEW_N1 = ("what `review-r1.md` L60-L63 (prose) and "
          "L122-L125 (the corrected snippet) say.")
OLD_N2 = "the only mention of a raised index in the chapter"
NEW_N2 = "the only mention of an index being raised in the chapter"

fails = []


def note(ok, msg):
    print("  [%s] %s" % ("OK " if ok else "FAIL", msg))
    if not ok:
        fails.append(msg)


def sha1_bytes(b):
    return hashlib.sha1(b).hexdigest()


def span_orchestrator(text):
    """Char slice from the heading LINE '## Proposed changes' to the heading LINE
    '## Verification scripts'. Heading-line match only: substring mentions are ignored."""
    s = e = None
    start = 0
    for raw in text.split("\n"):
        st = raw.rstrip("\r")
        if st == H_START and s is None:
            s = start
        elif st == H_END and s is not None and e is None:
            e = start
            break
        start += len(raw) + 1
    if s is None or e is None or e <= s:
        return None
    seg = text[s:e]
    return len(seg), sha1_bytes(seg.encode("utf-8"))


def span_researcher(text):
    """Line slice from the '## Proposed changes' heading line to the next '## '
    heading line, exclusive - pins_353_r2.py L102-L109 verbatim."""
    lines = text.split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith("## ")]
    for j, i in enumerate(idx):
        if lines[i].strip() == H_START:
            seg = lines[i:idx[j + 1]]
            return len(seg), sha1_bytes("\n".join(seg).encode("utf-8")), idx[j + 1]
    return None


def main():
    print("PATCH-353-R3")

    # ---- G1/G2: read and pin the input ----------------------------------
    r2b = open(R2, "rb").read()
    note(sha1_bytes(r2b) == R2_SHA1,
         "r2 sha1 %s == %s" % (sha1_bytes(r2b), R2_SHA1))
    note(len(r2b) == R2_BYTES, "r2 size %d == %d" % (len(r2b), R2_BYTES))
    r2 = r2b.decode("utf-8")
    note("\r" not in r2, "r2 contains no CR (LF file)")

    if fails:
        print("PATCH-353-R3 ABORT - input pins failed; nothing written.")
        return 1

    # ---- G3: each old string exactly once -------------------------------
    n_old1 = r2.count(OLD_N1)
    n_old2 = r2.count(OLD_N2)
    note(n_old1 == 1, "N1 old string occurs %d time(s) (expected 1)" % n_old1)
    note(n_old2 == 1, "N2 old string occurs %d time(s) (expected 1)" % n_old2)
    if fails:
        print("PATCH-353-R3 ABORT - anchor count guard failed; nothing written.")
        return 1

    # ---- the two substitutions ------------------------------------------
    out = r2.replace(OLD_N1, NEW_N1, 1)
    out = out.replace(OLD_N2, NEW_N2, 1)
    outb = out.encode("utf-8")

    # ---- G4: new strings present once, old strings gone ------------------
    note(out.count(NEW_N1) == 1, "N1 new string occurs %d time(s)" % out.count(NEW_N1))
    note(out.count(NEW_N2) == 1, "N2 new string occurs %d time(s)" % out.count(NEW_N2))
    note(out.count(OLD_N1) == 0, "N1 old string gone (%d)" % out.count(OLD_N1))
    note(out.count(OLD_N2) == 0, "N2 old string gone (%d)" % out.count(OLD_N2))
    note(len(outb) - len(r2b) == len(NEW_N1) - len(OLD_N1) + len(NEW_N2) - len(OLD_N2),
         "byte delta %d == sum of clause deltas %d"
         % (len(outb) - len(r2b),
            (len(NEW_N1) - len(OLD_N1)) + (len(NEW_N2) - len(OLD_N2))))

    # ---- G5: payload span unchanged, BOTH conventions -------------------
    so, sr = span_orchestrator(r2), span_researcher(r2)
    so3, sr3 = span_orchestrator(out), span_researcher(out)
    note(so == (SPAN_CHARS, SPAN_SHA1),
         "r2 span (orchestrator) %s == pinned %d/%s" % (so, SPAN_CHARS, SPAN_SHA1))
    note(sr[:2] == (SPAN_LINES, SPAN_JOIN_SHA1),
         "r2 span (researcher) %s == pinned %d/%s"
         % (list(sr[:2]), SPAN_LINES, SPAN_JOIN_SHA1))
    note(so == so3, "r3 span (orchestrator) unchanged: %s" % (so3,))
    note(sr[:2] == sr3[:2], "r3 span (researcher) unchanged: %s" % (list(sr3[:2]),))
    if so3 != (SPAN_CHARS, SPAN_SHA1) or sr3[:2] != (SPAN_LINES, SPAN_JOIN_SHA1):
        print("PATCH-353-R3 ABORT - payload span moved; nothing written.")
        return 1

    # ---- G6: diff touches exactly the two target lines -------------------
    a = r2.split("\n")
    b = out.split("\n")
    note(len(a) == len(b), "line count unchanged %d == %d" % (len(a), len(b)))
    changed = [i for i in range(min(len(a), len(b))) if a[i] != b[i]]
    note(len(changed) == 2, "exactly 2 lines changed: %s (0-based) -> L%s"
         % (changed, [i + 1 for i in changed]))
    n1_line = next(i for i in range(len(a)) if OLD_N1 in a[i])
    n2_line = next(i for i in range(len(a)) if OLD_N2 in a[i])
    note(sorted(changed) == sorted([n1_line, n2_line]),
         "changed lines are exactly the N1 (L%d) and N2 (L%d) targets"
         % (n1_line + 1, n2_line + 1))
    # explicit containment check: the span covers lines [span_start_line, span_end_line)
    span_lo = next(i for i, l in enumerate(a) if l.rstrip("\r") == H_START)
    span_hi = sr[2]
    note(not (span_lo <= n1_line < span_hi),
         "N1 target line %d is OUTSIDE the payload span [%d,%d)"
         % (n1_line + 1, span_lo + 1, span_hi))
    note(not (span_lo <= n2_line < span_hi),
         "N2 target line %d is OUTSIDE the payload span [%d,%d)"
         % (n2_line + 1, span_lo + 1, span_hi))

    # ---- positive controls: the guards above must have teeth --------------
    # CTRL-P1: a THIRD, unrelated substitution must make G6 fire (3 lines changed).
    v1 = out.replace("## Result", "## Result ", 1)
    v1lines = v1.split("\n")
    v1_changed = [i for i in range(min(len(a), len(v1lines))) if a[i] != v1lines[i]]
    ctrl_p1 = len(v1_changed) == 3
    note(ctrl_p1, "CTRL-P1 a third substitution is caught by the 2-line guard: %s"
         % ctrl_p1)

    # CTRL-P2: reverting either clause to the old text must make G4 fire.
    v2 = out.replace(NEW_N1, OLD_N1, 1)
    v3 = out.replace(NEW_N2, OLD_N2, 1)
    ctrl_p2 = (v2.count(OLD_N1) == 1) and (v3.count(OLD_N2) == 1)
    note(ctrl_p2, "CTRL-P2 a reverted clause is caught by the gone-guard: %s" % ctrl_p2)

    # CTRL-P3: a one-character corruption INSIDE the payload span must move the
    # span sha1, so G5 is not measuring a region that cannot change.
    ps = span_orchestrator(out)
    # heading-LINE offset, not the first substring hit: `out.index(H_START)` lands
    # on a prose mention ~46k characters earlier and would corrupt nothing.
    _off = 0
    k = None
    for _raw in out.split("\n"):
        if _raw.rstrip("\r") == H_START:
            k = _off + 10
            break
        _off += len(_raw) + 1
    assert k is not None and ps is not None
    v4 = out[:k] + ("X" if out[k] != "X" else "Y") + out[k + 1:]
    ctrl_p3 = span_orchestrator(v4) != ps
    note(ctrl_p3, "CTRL-P3 1-char corruption inside the span moves its sha1: %s"
         % ctrl_p3)

    # ---- write ----------------------------------------------------------
    if fails:
        print("PATCH-353-R3 ABORT - a guard failed; nothing written.")
        for f in fails:
            print("  - %s" % f)
        return 1

    with open(R3, "wb") as fh:
        fh.write(outb)

    # ---- G7: r1 and r2 untouched ----------------------------------------
    r2b2 = open(R2, "rb").read()
    r1b = open(R1, "rb").read()
    note(sha1_bytes(r2b2) == R2_SHA1 and len(r2b2) == R2_BYTES,
         "proposal-r2.md untouched after write")
    note(sha1_bytes(r1b) == R1_SHA1 and len(r1b) == R1_BYTES,
         "proposal-r1.md untouched after write")
    note(not os.path.exists(R3 + ".bak") and not os.path.exists(R3 + ".tmp"),
         "no .bak/.tmp artefact left beside proposal-r3.md")

    print("")
    print("  r3 bytes : %d" % len(outb))
    print("  r3 sha1  : %s" % sha1_bytes(outb))
    print("  r3 lines : %d" % out.count("\n"))
    print("")
    print("--- unified diff (r2 -> r3) ---")
    for line in difflib.unified_diff(a, b, "proposal-r2.md", "proposal-r3.md",
                                     lineterm="", n=1):
        print(line)
    print("--- end diff ---")

    if fails:
        print("PATCH-353-R3 FAIL (%d)" % len(fails))
        for f in fails:
            print("  - %s" % f)
        return 1
    print("PATCH-353-R3 PASS  wrote proposal-r3.md; payload span sha1 %s unchanged"
          % SPAN_SHA1)
    return 0


if __name__ == "__main__":
    sys.exit(main())