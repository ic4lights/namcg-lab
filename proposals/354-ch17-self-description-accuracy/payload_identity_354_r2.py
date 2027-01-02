"""354 r2 - payload identity check. READ-ONLY outside this proposal folder.

Part A  Recover OLD1/OLD2/NEW1/NEW2 from gen_354_r1.py by AST extraction (not by
        retyping), re-derive POST by independent slicing from the live PRE bytes,
        and compare against the recorded candidate ch17-spliced-r1.tex and its pin.
Part B  Enumerate every fenced ```latex block in a named .md file WITH BYTE
        OFFSETS, so a payload span is identified by offset and never by a
        first-occurrence substring search (the proposal quotes its own headings
        and its own anchor phrases many times; a first-hit search returns a false
        span). Also prints EVERY offset of each anchor phrase, so the multiplicity
        that makes first-occurrence search unsafe is on the record.
Part C  Compare the payload blocks of proposal-r1.md against those of
        proposal-r2.md byte for byte, pairing them by heading context.

Usage:  python -I payload_identity_354_r2.py [r2.md]
"""
import ast
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = []
CRLF = b"\r\n"
FAIL = []


def p(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s)


def rd(rel, binary=False):
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    with open(path, "rb" if binary else "rb") as fh:
        return fh.read()


def sha(b):
    return hashlib.sha1(b).hexdigest()


def check(cond, msg):
    if cond:
        p("  [OK ] " + msg)
    else:
        p("  [FAIL] " + msg)
        FAIL.append(msg)


# ================================================================= Part A
p("=" * 78)
p("PART A - canonical payload recovered from gen_354_r1.py by AST extraction")

gen_src = rd("proposals/354-ch17-self-description-accuracy/gen_354_r1.py").decode("utf-8")
tree = ast.parse(gen_src)
ns = {"CRLF": CRLF}
got = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1:
        t = node.targets[0]
        if isinstance(t, ast.Name) and t.id in ("OLD1", "OLD2", "NEW1", "NEW2"):
            mod = ast.Module(body=[node], type_ignores=[])
            exec(compile(mod, "<gen_354_r1.py>", "exec"), ns)
            got[t.id] = ns[t.id]
check(set(got) == {"OLD1", "OLD2", "NEW1", "NEW2"},
      "all four payload names recovered from the AST (got %s)" % sorted(got))
for k in ("OLD1", "NEW1", "OLD2", "NEW2"):
    p("  %-5s %4d B  sha1 %s" % (k, len(got[k]), sha(got[k])))
p("  OLD1 bytes: %r" % got["OLD1"])
p("  NEW1 bytes: %r" % got["NEW1"])
p("  OLD2 bytes: %r" % got["OLD2"])
p("  NEW2 bytes: %r" % got["NEW2"])

pre = rd("chapters/ch17-agenda.tex", binary=True)
p("-" * 78)
p("  PRE chapters/ch17-agenda.tex  %d B  sha1 %s  CRLF=%d  bareLF=%d"
  % (len(pre), sha(pre), pre.count(CRLF), len(re.findall(rb"(?<!\r)\n", pre))))
check(len(pre) == 40850, "PRE length is the pinned 40850")
check(sha(pre) == "6da033e1db39ac3b0a5363af4c6d7b52ae972359",
      "PRE sha1 is the pinned 6da033e1...  (ch17 UNCHANGED since r1)")
nlines = pre.count(CRLF) + (0 if pre.endswith(CRLF) else 1)
p("  PRE source lines (CRLF-terminated count + unterminated tail): %d" % nlines)
p("  PRE trailing bytes: %r" % pre[-24:])

i1 = pre.find(got["OLD1"])
i2 = pre.find(got["OLD2"])
check(pre.count(got["OLD1"]) == 1, "OLD1 occurs exactly once in PRE")
check(pre.count(got["OLD2"]) == 1, "OLD2 occurs exactly once in PRE")
p("  OFFSETS in PRE: OLD1 at byte %d, OLD2 at byte %d" % (i1, i2))


def line_of(buf, off):
    return buf.count(b"\n", 0, off) + 1


p("  OLD1 starts on line %d, OLD2 starts on line %d" % (line_of(pre, i1), line_of(pre, i2)))
check(i1 < i2 and i1 + len(got["OLD1"]) <= i2, "edits are ordered and disjoint")

post = (pre[:i1] + got["NEW1"] + pre[i1 + len(got["OLD1"]):i2]
        + got["NEW2"] + pre[i2 + len(got["OLD2"]):])
cand = rd("proposals/354-ch17-self-description-accuracy/ch17-spliced-r1.tex", binary=True)
p("-" * 78)
p("  POST re-derived by slicing: %d B  sha1 %s" % (len(post), sha(post)))
p("  ch17-spliced-r1.tex       : %d B  sha1 %s" % (len(cand), sha(cand)))
check(post == cand, "re-derived POST is byte-identical to the saved candidate")
check(sha(post) == "6437b15a88b238c3d1fd60528e7f54d7524be3c5",
      "POST sha1 is the pinned 6437b15a...")
check(len(post) == 40957, "POST length is the pinned 40957")
check(len(post) - len(pre) == 107, "delta is +107 B")
check(not re.search(rb"(?<!\r)\n", post), "POST has no bare LF")
check(not post.startswith(b"\xef\xbb\xbf"), "POST has no BOM")

# eq:gap-H byte-identity, re-measured from the live PRE and the re-derived POST
def gap_block(buf):
    a = buf.find(b"\\begin{equation}")
    # locate the eq:gap-H label explicitly
    lab = buf.find(b"eq:gap-H")
    check(lab != -1, "eq:gap-H label found in the file")
    st = buf.rfind(b"\\begin{equation}", 0, lab)
    en = buf.find(b"\\end{equation}", lab)
    return buf[st:en + len(b"\\end{equation}")]


gb_pre, gb_post = gap_block(pre), gap_block(post)
p("  eq:gap-H block PRE %d B sha1 %s" % (len(gb_pre), sha(gb_pre)))
p("  eq:gap-H block POST %d B sha1 %s" % (len(gb_post), sha(gb_post)))
check(gb_pre == gb_post and len(gb_pre) == 155
      and sha(gb_pre) == "9f13fe9fe8109240e7bc98da548175d2c3c7fe42",
      "eq:gap-H byte-identical at 155 B / 9f13fe9f...")

# ================================================================= Part B
p("=" * 78)
p("PART B - fenced latex blocks with byte offsets, and anchor-phrase multiplicity")

ANCHORS = [b"and not from galaxy data", b"The values \\(c_\\star=1\\) and",
           b"None of the appendices", b"introduces a new physical hypothesis",
           b"no value of", b"## Result", b"## Proposed changes",
           b"### Change 1", b"### The correction", b"### Change 2"]


def latex_blocks(md):
    """Return [(start_off, end_off, text_bytes, lineno_start, lineno_end)]."""
    res = []
    for m in re.finditer(rb"```latex\r?\n(.*?)```", md, re.S):
        s = m.start(1)
        e = m.end(1)
        body = md[s:e]
        res.append((s, e, body, md.count(b"\n", 0, s) + 1, md.count(b"\n", 0, e) + 1))
    return res


def report_md(rel):
    md = rd("proposals/354-ch17-self-description-accuracy/" + rel, binary=True)
    p("-" * 78)
    p("%s: %d B  sha1 %s" % (rel, len(md), sha(md)))
    blocks = latex_blocks(md)
    p("  fenced ```latex blocks: %d" % len(blocks))
    for k, (s, e, body, l1, l2) in enumerate(blocks):
        first = body.split(b"\n")[0][:60]
        p("  block %d: md-lines %d-%d  md-byte-offsets %d-%d  %d B  sha1 %s"
          % (k, l1, l2, s, e, len(body), sha(body)))
        p("           first line: %r" % first[:70])
    p("  anchor-phrase offsets (every occurrence; a first-hit search is UNSAFE):")
    for a in ANCHORS:
        offs = [m.start() for m in re.finditer(re.escape(a), md)]
        p("    %-42r x%d at %s" % (a.decode("utf-8", "replace"), len(offs), offs[:12]))
    return md, blocks


r1_md, r1_blocks = report_md("proposal-r1.md")

# Accept either a bare filename or the repo-relative path used in the reproduction
# pack. Normalise to the basename, because report_md() prefixes the folder.
r2_rel = os.path.basename(sys.argv[1]) if len(sys.argv) > 1 else None
r2_md = r2_blocks = None
if r2_rel:
    if os.path.exists(os.path.join(HERE, r2_rel)):
        r2_md, r2_blocks = report_md(r2_rel)
    else:
        p("  PART C NOT RUN: %s not found next to this script" % r2_rel)
        p("  A skipped Part C must never be read as a PASS.")
        FAIL.append("Part C skipped: %s absent" % r2_rel)
else:
    p("  PART C NOT RUN: no r2 filename argument given")
    p("  A skipped Part C must never be read as a PASS.")
    FAIL.append("Part C skipped: no argument")

# ================================================================= Part C
p("=" * 78)
p("PART C - payload blocks of r1 vs r2, paired by heading context, byte-for-byte")

if r2_blocks is None:
    p("  SKIPPED (no r2 file argument given or file absent)")
else:
    def by_heading(md, blocks):
        """Map each block to the nearest preceding '### ' or '## ' heading."""
        heads = [(m.start(), m.group(0).decode("utf-8", "replace").strip())
                 for m in re.finditer(rb"^#{2,3} .*$", md, re.M)]
        out = []
        for (s, e, body, l1, l2) in blocks:
            h = None
            for hs, ht in heads:
                if hs < s:
                    h = ht
                else:
                    break
            out.append((h, s, e, body, l1, l2))
        return out

    h1 = by_heading(r1_md, r1_blocks)
    h2 = by_heading(r2_md, r2_blocks)
    p("  r1 blocks by heading: %d   r2 blocks by heading: %d" % (len(h1), len(h2)))
    for h, s, e, body, l1, l2 in h1:
        p("    r1  %-58s md-lines %d-%d  %d B" % ((h or "?")[:58], l1, l2, len(body)))
    for h, s, e, body, l1, l2 in h2:
        p("    r2  %-58s md-lines %d-%d  %d B" % ((h or "?")[:58], l1, l2, len(body)))

    # Pair by heading text; require the same multiset of (heading, body sha1).
    k1 = sorted((h or "?", sha(body)) for h, s, e, body, l1, l2 in h1)
    k2 = sorted((h or "?", sha(body)) for h, s, e, body, l1, l2 in h2)
    p("-" * 78)
    check(len(k1) == len(k2), "same number of fenced latex blocks (%d vs %d)"
          % (len(k1), len(k2)))
    mism = [x for x in k1 if x not in k2]
    check(not mism, "every r1 (heading, block sha1) pair occurs in r2: %s"
          % ("ALL MATCH" if not mism else mism))

    # The manuscript payload specifically: the two NEW blocks and the two OLD
    # blocks. Compare each r2 block whose body contains a payload fragment.
    frags = {
        "NEW1-core": got["NEW1"],
        "OLD1-core": got["OLD1"],
        "NEW2-core": got["NEW2"],
        "OLD2-core": got["OLD2"],
    }
    p("-" * 78)
    for name, frag in frags.items():
        # The manuscript payload is CRLF-joined; the markdown blocks are LF-joined.
        # Normalise BOTH to LF before the substring test, and strip the trailing
        # newline that every fenced block carries. Without this the test finds 0
        # blocks and the multiset equality below passes vacuously on two empty lists.
        f = frag.replace(CRLF, b"\n").rstrip(b"\n")
        b1 = [x for x in h1 if f in x[3]]
        b2 = [x for x in h2 if f in x[3]]
        check(len(b1) >= 1, "%s fragment found in %d r1 block(s)" % (name, len(b1)))
        check(len(b2) >= 1, "%s fragment found in %d r2 block(s)" % (name, len(b2)))
        s1 = sorted(sha(x[3]) for x in b1)
        s2 = sorted(sha(x[3]) for x in b2)
        # An empty-vs-empty equality is NOT a pass.
        check(bool(s1) and bool(s2),
              "%s: both sides non-empty before comparing (r1 %d, r2 %d)"
              % (name, len(s1), len(s2)))
        check(s1 == s2, "%s: r1 block sha1 multiset == r2 block sha1 multiset" % name)
        p("    %s: r1 %s | r2 %s" % (name, [x[:12] for x in s1], [x[:12] for x in s2]))

p("=" * 78)
p("PAYLOAD IDENTITY")
p("PAYLOAD IDENTITY FAILURES: %d" % len(FAIL))
p("  (Part C ran: %s)" % ("yes" if r2_blocks is not None else "NO - not a PASS"))
for f in FAIL:
    p("  FAILED: " + f)
p("PAYLOAD IDENTITY " + ("PASS" if not FAIL else "FAIL"))

with open(os.path.join(HERE, "output_payload_identity_354_r2.txt"), "w",
          encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(OUT) + "\n")
sys.stdout.flush()
sys.exit(1 if FAIL else 0)