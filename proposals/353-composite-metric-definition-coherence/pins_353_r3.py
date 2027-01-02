#!/usr/bin/env python3
"""pins_353_r3.py - round-3 pins for proposal 353.

Round 3 applies exactly two prose corrections (N1 at proposal-r2.md L1498 and N2 at
L551) supplied verbatim by review-r2.md. Nothing else may change, and above all the
accepted payload span must not change.

Measured on a named proposal file:

  (A) the payload span, ORCHESTRATOR convention: the character slice from the heading
      LINE `## Proposed changes` to the heading LINE `## Verification scripts`.
      Heading-line matching only - the four substring mentions in r2/r3 are ignored.
      Expected 9019 chars, sha1 e46310460db3694cad03888d8a2ce327b934b21a.
  (B) the payload span, RESEARCHER convention (pins_353_r2.py L102-L109 verbatim):
      the LINE slice from the `## Proposed changes` heading line up to the next line
      starting with `## `, joined with "\n". Expected 221 lines,
      sha1 286a9cdfac4058b6d6c46d685c2129924aa4b7db.
  (C) the two corrected prose locations: new text present once, old text absent.
  (D) file-level sha1 / size / line count.

Controls, each of which must FIRE (a pin that cannot fail is not a pin):
  CTRL-0  the false-hit trap is real (>1 substring hit for the heading).
  CTRL-1  a 1-char corruption inside the span changes the span sha1.
  CTRL-2  a first-occurrence substring search yields a DIFFERENT (wrong) span.
  CTRL-3  the corrected N1 line pointers resolve in review-r1.md.
CTRL-0 and CTRL-2 are N/A on a file with a single substring occurrence (r1); they are
reported as N/A rather than as failures. CTRL-3 runs on every file.

Usage: python -I pins_353_r3.py <proposal.md> [--expect-span-sha1 <hex>]
Exit 0 = all pins pass; 1 = any pin or control fails; 2 = usage.
"""
import hashlib
import os
import re
import sys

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


def sha1(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()


def sub_offsets(text, needle):
    return [m.start() for m in re.finditer(re.escape(needle), text)]


def heading_line_offset(text, marker):
    """Char offset of the line that IS `marker`, or None."""
    off = 0
    for raw in text.split("\n"):
        if raw.rstrip("\r") == marker:
            return off
        off += len(raw) + 1
    return None


def span_orchestrator(text):
    s = heading_line_offset(text, H_START)
    e = heading_line_offset(text, H_END)
    if s is None or e is None or e <= s:
        return None
    seg = text[s:e]
    return {"chars": len(seg), "sha1": sha1(seg), "start": s, "end": e}


def span_researcher(text):
    """pins_353_r2.py payload_span() verbatim."""
    lines = text.split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith("## ")]
    for j, i in enumerate(idx):
        if lines[i].strip() == H_START:
            seg = lines[i:idx[j + 1]]
            return {"lines": len(seg),
                    "sha1": sha1("\n".join(seg)),
                    "next_heading": lines[idx[j + 1]]}
    return None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    expect = None
    if "--expect-span-sha1" in sys.argv:
        expect = sys.argv[sys.argv.index("--expect-span-sha1") + 1]

    with open(path, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8")
    fails = []
    na = []

    def note(ok, msg):
        print("  [%s] %s" % ("OK " if ok else "FAIL", msg))
        if not ok:
            fails.append(msg)

    print("PINS-353-R3  file: %s" % os.path.basename(path))
    print("  file bytes      : %d" % len(data))
    print("  file chars      : %d" % len(text))
    print("  file newlines   : %d" % text.count("\n"))
    print("  file sha1       : %s" % hashlib.sha1(data).hexdigest())
    print("  CR present      : %s" % ("\r" in text))

    # ---- (A) orchestrator convention ------------------------------------
    sub_s = sub_offsets(text, H_START)
    sub_e = sub_offsets(text, H_END)
    line_s = heading_line_offset(text, H_START)
    line_e = heading_line_offset(text, H_END)
    print("  heading census  : '%s' substring x%d / heading-line x%d ;"
          " '%s' substring x%d / heading-line x%d"
          % (H_START, len(sub_s), 1 if line_s is not None else 0,
             H_END, len(sub_e), 1 if line_e is not None else 0))

    so = span_orchestrator(text)
    note(so is not None, "orchestrator span located")
    if so is None:
        print("PINS-353-R3 FAIL - span not located")
        return 1
    print("  SPAN chars      : %d (expected %d)" % (so["chars"], SPAN_CHARS))
    print("  SPAN sha1       : %s" % so["sha1"])
    print("  SPAN sha1 match : %s" % (so["sha1"] == SPAN_SHA1))
    note(so["chars"] == SPAN_CHARS,
         "span chars %d == %d" % (so["chars"], SPAN_CHARS))
    note(so["sha1"] == SPAN_SHA1, "span sha1 == %s" % SPAN_SHA1)
    if expect is not None:
        note(so["sha1"] == expect,
             "span sha1 == --expect %s" % expect)

    # ---- (B) researcher convention --------------------------------------
    sr = span_researcher(text)
    note(sr is not None, "researcher span located")
    if sr is not None:
        print("  SPAN lines      : %d (expected %d)" % (sr["lines"], SPAN_LINES))
        print("  SPAN join sha1  : %s" % sr["sha1"])
        print("  next '## ' head : %r" % sr["next_heading"])
        note(sr["lines"] == SPAN_LINES,
             "span lines %d == %d" % (sr["lines"], SPAN_LINES))
        note(sr["sha1"] == SPAN_JOIN_SHA1,
             "span join sha1 == %s" % SPAN_JOIN_SHA1)

    # ---- controls --------------------------------------------------------
    print("  --- controls ---")
    if len(sub_s) > 1:
        c0 = True
        print("  [OK ] CTRL-0 false-hit trap present: %d substring hits vs "
              "1 heading line" % len(sub_s))
    else:
        c0 = None
        na.append("CTRL-0 (single substring occurrence, no trap in this file)")
        print("  [N/A] CTRL-0 false-hit trap: %d substring occurrence" % len(sub_s))

    p = so["start"] + 10
    repl = "X" if text[p] != "X" else "Y"
    bad = text[:p] + repl + text[p + 1:]
    c1 = sha1(bad[so["start"]:so["end"]]) != so["sha1"]
    note(c1, "CTRL-1 1-char corruption inside the span changes its sha1: %s" % c1)

    later = [e for e in sub_e if e > sub_s[0]]
    naive_len = (later[0] - sub_s[0]) if later else -1
    if len(sub_s) > 1:
        c2 = naive_len != so["chars"]
        note(c2, "CTRL-2 first-occurrence naive span %d chars != correct %d: %s"
             % (naive_len, so["chars"], c2))
    else:
        na.append("CTRL-2 (single substring occurrence, no trap in this file)")
        print("  [N/A] CTRL-2 naive-span divergence: single substring occurrence")

    # ---- (C) corrections -------------------------------------------------
    print("  --- corrections ---")
    n_old1, n_new1 = text.count(OLD_N1), text.count(NEW_N1)
    n_old2, n_new2 = text.count(OLD_N2), text.count(NEW_N2)
    print("  N1 old x%d  new x%d" % (n_old1, n_new1))
    print("  N2 old x%d  new x%d" % (n_old2, n_new2))
    if n_old1 == 0 and n_new1 == 0 and n_old2 == 0 and n_new2 == 0:
        na.append("N1/N2 correction checks (this file predates both corrections)")
        print("  [N/A] this file predates both corrections")
    else:
        note(n_old1 == 0, "N1 old text absent")
        note(n_new1 == 1, "N1 new text present exactly once")
        note(n_old2 == 0, "N2 old text absent")
        note(n_new2 == 1, "N2 new text present exactly once")

    # ---- CTRL-3: the corrected pointers resolve in review-r1.md ----------
    rev_path = os.path.join(os.path.dirname(os.path.abspath(path)), "review-r1.md")
    if os.path.exists(rev_path):
        rev = open(rev_path, "rb").read().decode("utf-8").split("\n")
        prose = [rev[i - 1] for i in range(60, 64)]
        snip = [rev[i - 1] for i in range(122, 126)]
        prose_ok = all(re.search(r"`(eq:|ass:|def:)", ln) for ln in prose)
        snip_ok = all(ln.startswith("| `") for ln in snip)
        hdr_ok = all(re.match(r"^\*\*F[1-4] ", rev[i - 1]) for i in (58, 67, 69, 71))
        note(prose_ok, "CTRL-3 review-r1 L60-L63 are the census prose lines")
        note(snip_ok, "CTRL-3 review-r1 L122-L125 are the corrected-snippet rows")
        note(hdr_ok, "CTRL-3 review-r1 L58/L67/L69/L71 are the F1-F4 finding headers")
    else:
        fails.append("review-r1.md not found beside the proposal; CTRL-3 not run")

    print("")
    if fails:
        print("PINS-353-R3 FAIL (%d)" % len(fails))
        for f in fails:
            print("  - %s" % f)
        return 1
    print("PINS-353-R3 PASS  span %d chars / sha1 %s ; %d lines / sha1 %s"
          % (so["chars"], so["sha1"], sr["lines"], sr["sha1"]))
    if na:
        print("  N/A: %s" % "; ".join(na))
    return 0


if __name__ == "__main__":
    sys.exit(main())