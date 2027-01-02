"""Proposal 354 r1 POST-state check on the spliced candidate.

Confirms, on the CANDIDATE bytes (not on the repository):
  P1 the false two-valued claim is gone from the whole compiled-book file set;
  P2 no line anywhere in the book assigns a numeric value to c_star;
  P3 the scoped universal is present exactly once and the norm sentence is
     untouched and still generic;
  P4 every string the edit was supposed to remove is absent, every string it
     was supposed to add is present exactly once, every string it was supposed
     to keep is still present;
  P5 the only file in the compiled book that differs from the working tree is
     chapters/ch17-agenda.tex -- i.e. the correction reaches no file outside
     chapters/.

Run from the repo root:
    python -I proposals/354-ch17-self-description-accuracy/postcheck_354_r1.py
"""
import os
import re
import hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CRLF = b"\r\n"
CAND_SHA = "6437b15a88b238c3d1fd60528e7f54d7524be3c5"
CAND_LEN = 40957
out = []


def emit(s=""):
    out.append(s)
    print(s)


def rd(rel):
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), "rb") as f:
        return f.read()


book = rd("namcg-book7.tex").decode("utf-8")
inc = [x if x.endswith(".tex") else x + ".tex"
       for x in re.findall(r"\\(?:input|include)\{([^}]+)\}", book)]
emit("compiled-book file set: %d files" % len(inc))
assert len(inc) == 32, "book include list changed"

with open(os.path.join(HERE, "ch17-spliced-r1.tex"), "rb") as f:
    cand = f.read()
emit("candidate chapters/ch17-agenda.tex: %d B sha1=%s"
     % (len(cand), hashlib.sha1(cand).hexdigest()))
assert len(cand) == CAND_LEN, "candidate length pin mismatch"
assert hashlib.sha1(cand).hexdigest() == CAND_SHA, "candidate sha1 pin mismatch"

# ---------------------------------------------------------------- P1
emit()
emit("P1 - the false two-valued claim, searched across the whole book")
for s in [b"both appear in this manuscript", b"The values \\(c_\\star=1\\)"]:
    tot = 0
    for rel in inc:
        data = cand if rel == "chapters/ch17-agenda.tex" else rd(rel)
        n = data.count(s)
        tot += n
        if n:
            emit("   FOUND %r in %s x%d" % (s.decode(), rel, n))
    emit("   %r -> %d occurrence(s) book-wide" % (s.decode(), tot))
    assert tot == 0, "false claim survives at %r" % s

# ---------------------------------------------------------------- P2
emit()
emit("P2 - numeric assignment to c_star, candidate + every other book file")
rx = re.compile(rb"c_\\star\s*=\s*[0-9]")
tot = 0
for rel in inc:
    data = cand if rel == "chapters/ch17-agenda.tex" else rd(rel)
    for i, l in enumerate(data.split(b"\n"), 1):
        if rx.search(l):
            tot += 1
            emit("   %s L%d: %s" % (rel, i, l.strip().decode("utf-8", "replace")[:110]))
emit("   numeric c_star assignments book-wide in the POST state: %d" % tot)
assert tot == 0, "a numeric c_star assignment survives"

emit()
emit("P2b - the same search on the PRE state, for the contrast")
pre = rd("chapters/ch17-agenda.tex")
tot = 0
for i, l in enumerate(pre.split(b"\n"), 1):
    if rx.search(l):
        tot += 1
        emit("   PRE ch17 L%d: %s" % (i, l.strip().decode("utf-8", "replace")[:110]))
emit("   numeric c_star assignments in PRE ch17: %d (both are the claim itself)" % tot)
assert tot == 2, "expected exactly the two PRE lines"

# ---------------------------------------------------------------- P3
emit()
emit("P3 - the scoped universal and the untouched norm sentence")
cl = cand.split(CRLF)
for i, l in enumerate(cl, 1):
    if b"None of the appendices" in l or b"introduces a new physical hypothesis" in l \
       or b"belongs in the main text" in l:
        emit("   POST L%d: %s" % (i, l.decode("utf-8")))
n = cand.count(b"None of the appendices named above")
emit("   'None of the appendices named above' occurs %d time(s)" % n)
assert n == 1
assert cand.count(b"None of the appendices\r\nintroduces") == 0, "unscoped universal survives"
assert cand.count(b"If an appendix appears to") == 1, "norm sentence changed"
assert cand.count(b"belong in the book.") == 1, "norm sentence tail changed"
emit("   norm sentence 'If an appendix appears to' still present exactly once: OK")
emit("   norm sentence tail 'belong in the book.' still present exactly once: OK")

# ---------------------------------------------------------------- P4
emit()
emit("P4 - added strings present exactly once")
ADDED = [b"Appendix~\\ref{app:rar-bridge} states",
         b"\\(g_s\\sim\\kappa_{\\mathrm{IR}}/(2\\pi)\\) and calls its order-one factor",
         b"a working convention that it does not fix; no value of",
         b"\\(c_\\star\\) is fixed in the book, and a scaling"]
for s in ADDED:
    n = cand.count(s)
    emit("   %d x %s" % (n, s.decode()))
    assert n == 1, "added string not present exactly once: %r" % s

emit()
emit("P4b - kept strings still present (the criterion sentence is intact)")
KEPT = [b"with the order-one constant \\(c_\\star\\) obtained from the calculation",
        b"and not from galaxy data.",
        b"\\(\\Delta k\\propto\\sqrt{g_{\\mathrm{N}}/\\kappa_{\\mathrm{IR}}}\\) alone does",
        b"not fix \\(c_\\star\\). A computed spectrum that does not reproduce",
        b"\\eqref{eq:nu-target} does not solve Problem~H.",
        b"Assumption~\\ref{ass:sqrt-mod}.",
        b"  g_s=c_\\star\\,\\kappa_{\\mathrm{IR}},",
        b"\\label{eq:gap-H}"]
for s in KEPT:
    n = cand.count(s)
    emit("   %d x %s" % (n, s.decode()[:80]))
    assert n >= 1, "kept string lost: %r" % s

emit()
emit("P4c - the equation eq:gap-H is byte-identical PRE vs POST")
i_pre = pre.index(b"\\begin{equation}" + CRLF + b"  \\label{eq:gap-H}")
i_cand = cand.index(b"\\begin{equation}" + CRLF + b"  \\label{eq:gap-H}")
blk_pre = pre[i_pre:pre.index(b"\\end{equation}", i_pre) + len(b"\\end{equation}")]
blk_cand = cand[i_cand:cand.index(b"\\end{equation}", i_cand) + len(b"\\end{equation}")]
emit("   PRE  eq:gap-H block %d B sha1=%s" % (len(blk_pre), hashlib.sha1(blk_pre).hexdigest()))
emit("   POST eq:gap-H block %d B sha1=%s" % (len(blk_cand), hashlib.sha1(blk_cand).hexdigest()))
assert blk_pre == blk_cand, "the displayed criterion equation changed"

emit()
emit("P5 - does the correction reach any file outside chapters/?")
diff = []
for rel in inc:
    live = rd(rel)
    new = cand if rel == "chapters/ch17-agenda.tex" else live
    if hashlib.sha1(live).hexdigest() != hashlib.sha1(new).hexdigest():
        diff.append(rel)
emit("   files in the compiled book that differ: %s" % diff)
assert diff == ["chapters/ch17-agenda.tex"], "unexpected diff set: %s" % diff
outside = [d for d in diff if not d.startswith("chapters/")]
emit("   files outside chapters/ that differ: %s" % (outside if outside else "NONE"))
assert outside == [], "correction reaches outside chapters/"

emit()
emit("ALL POST CHECKS PASS")
with open(os.path.join(HERE, "output_postcheck_354_r1.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")