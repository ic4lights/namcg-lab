# -*- coding: utf-8 -*-
r"""
guard_r4_text.py

Hygiene guards on proposal-r4.md itself (not on any manuscript payload):

  G1  exactly one ```latex fence, and it is BYTE-IDENTICAL to the single
      ```latex fence of proposal-r3.md  (the DRAFT is unchanged this round);
  G2  every BLOCK (contiguous run of non-blank lines) that states the 2x2
      trace identity also carries a dimension/scope marker somewhere in that
      block ("2x2", "2\u00d72", "n = 2", "n \u2265 3", "specialization",
      "false in/for", "only in", "N8"), so the identity cannot be read as
      dimension-general;
  G3  every block asserting the "nonzero trace" hypothesis carries a marker
      showing it is corrected or scoped;
  G4  claim row 22 carries the "within the model" qualifier;
  G5  no process-language words;
  G6  the corrected statements are present.

Block granularity is deliberate: a bullet or paragraph is the unit a reader
takes in, and a marker on the following line of the same bullet scopes the
claim just as well as one on the first line.

Positive controls, one per guard except G6, each injected in memory:
  CTRL-1  the DRAFT fence is altered by one byte              -> G1 fires
  CTRL-2  every marker is stripped from a trace block         -> G2 fires
  CTRL-3  an unscoped "nonzero trace" block is injected       -> G3 fires
  CTRL-4  the row-22 qualifier is removed                     -> G4 fires
  CTRL-5  a process-language word is injected                 -> G5 fires

  python -I -B proposals/327-.../guard_r4_text.py
"""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R4 = os.path.join(HERE, "proposal-r4.md")
R3 = os.path.join(HERE, "proposal-r3.md")

TRACE_FORMS = ["tr(C_0)(W^T - W)", "tr(C_0)(W^T-W)", "-tr(C_0) (W^T - W)"]
SCOPE_MARKERS = ["2x2", "2×2", "2\\times 2", "n = 2", "n=2",
                 "n ≥ 3", "specialization", "specialisation",
                 "false in", "false for", "only in", "N8", "two-by-two",
                 "2$\\times$2"]
TRACE_MARKERS = ["not sufficient", "NOT sufficient", "insufficient",
                 "only in", "N8", "2x2", "2×2", "n = 2", "withdrawn",
                 "corrected", "positive-definiteness", "trace-hypothesis"]
PROCESS = ["as proposed above", "the researcher", "I propose that we",
           "we should note that the", "in this round of the chat",
           "as discussed with you"]


def read(p):
    return io.open(p, encoding="utf-8", newline="").read()


def latex_fences(md):
    return re.findall(r"```latex\r?\n(.*?)```", md, flags=re.S)


def blocks(md):
    """[(start_line_number, [lines])] for every contiguous non-blank run."""
    out, cur, start = [], [], None
    for i, line in enumerate(md.split("\n"), 1):
        if line.strip() == "":
            if cur:
                out.append((start, cur))
                cur = []
        else:
            if not cur:
                start = i
            cur.append(line)
    if cur:
        out.append((start, cur))
    return out


def has_trace(block):
    return any(any(t in l for t in TRACE_FORMS) for l in block)


def marked(block, markers):
    return any(any(m in l for m in markers) for l in block)


def evaluate(md):
    """[(tag, ok, detail)] for the six guards."""
    res = []

    f4 = latex_fences(md)
    f3 = latex_fences(read(R3))
    res.append(("G1 one latex fence, byte-identical to r3",
                len(f4) == 1 and len(f3) == 1 and f4[0] == f3[0],
                "r4 fences=%d r3 fences=%d identical=%s"
                % (len(f4), len(f3), len(f4) == 1 and f4[0] == f3[0])))

    bl = blocks(md)
    tb = [(s, b) for s, b in bl if has_trace(b)]
    bad2 = [s for s, b in tb if not marked(b, SCOPE_MARKERS)]
    res.append(("G2 every trace-identity block is scope-marked",
                not bad2, "%d block(s); unmarked start lines: %s"
                % (len(tb), bad2)))

    nb = [(s, b) for s, b in bl
          if any("nonzero trace" in l for l in b)]
    bad3 = [s for s, b in nb if not marked(b, TRACE_MARKERS)]
    res.append(("G3 every 'nonzero trace' block is corrected or scoped",
                not bad3, "%d block(s); unmarked start lines: %s"
                % (len(nb), bad3)))

    row22 = [l for l in md.split("\n") if l.strip().startswith("| 22 |")]
    res.append(("G4 claim row 22 carries 'within the model'",
                len(row22) == 1 and "within the model" in row22[0],
                "rows found=%d" % len(row22)))

    hits = sorted(set(w for w in PROCESS if w.lower() in md.lower()))
    res.append(("G5 no process-language words", not hits,
                str(hits) if hits else "none"))

    need = ["-{W^T-W, C_0}", "positive-definite", "lam_i+lam_j",
            "verify_327_r4_n8.py", "34968bf2"]
    missing = [s for s in need if s not in md]
    res.append(("G6 corrected statements present", not missing,
                "missing: %s" % missing if missing else "all present"))
    return res


def main():
    md = read(R4)
    base = evaluate(md)
    nfail = 0
    for tag, ok, detail in base:
        if not ok:
            nfail += 1
        print(("PASS  " if ok else "FAIL  ") + "%-52s | %s" % (tag, detail))

    # ------------------------------------------------------ positive controls
    print("positive controls (each must make its guard FAIL):")
    ctrls = []

    m = md.replace("Within the Darboux class, at Gaussian order",
                   "Within the Darboux classes, at Gaussian order", 1)
    ctrls.append(("CTRL-1 DRAFT altered by one byte", "G1", m))

    # strip every scope marker from the first block that states the identity
    lines = md.split("\n")
    done = False
    for s, b in blocks(md):
        if done or not has_trace(b) or not marked(b, SCOPE_MARKERS):
            continue
        for k in range(s - 1, s - 1 + len(b)):
            for mk in SCOPE_MARKERS:
                lines[k] = lines[k].replace(mk, "")
        done = True
        break
    ctrls.append(("CTRL-2 markers stripped from a trace block", "G2",
                  "\n".join(lines)))

    ctrls.append(("CTRL-3 unscoped 'nonzero trace' block injected", "G3",
                  md + "\nA covariance of nonzero trace makes it symmetric.\n"))

    m4 = re.sub(r"(\| 22 \|[^\n]*?)within the model", r"\1the model", md,
                count=1)
    ctrls.append(("CTRL-4 row-22 qualifier removed", "G4", m4))

    ctrls.append(("CTRL-5 process language injected", "G5",
                  md + "\nAs proposed above, the researcher agrees.\n"))

    dead = 0
    for label, tag, mutated in ctrls:
        res = dict((t, o) for t, o, _d in evaluate(mutated))
        key = [k for k in res if k.startswith(tag)][0]
        fired = res[key] is False
        print(("FIRED  " if fired else "DEAD   ") + "%-46s -> %s" % (label, tag))
        if not fired:
            dead += 1

    print("--- summary: %d guards, %d failures; %d controls, %d dead ---"
          % (len(base), nfail, len(ctrls), dead))
    return 1 if (nfail or dead) else 0


if __name__ == "__main__":
    sys.exit(main())