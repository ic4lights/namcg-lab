"""Proposal 354 round 3: record-accuracy verification.

Round 3 applies TWO RECORD-ONLY corrections demanded by review-r2.md
(MINOR-R2-1, MINOR-R2-2). It changes NO manuscript text and NO physics.
This script verifies, by measurement and not by assertion:

  Part A  the input pins are unchanged, and the payload
          (OLD1/NEW1/OLD2/NEW2) is byte-identical to rounds 1 and 2:
          recovered from gen_354_r1.py by AST walk, PRE re-pinned,
          POST re-derived from the LIVE PRE by slicing at the recovered
          offsets, compared byte-for-byte with the saved candidate.
  Part B  MINOR-R2-1: exact-substring test of the appE clause that
          round 2 mis-assigned to L179.
  Part C  MINOR-R2-2: the 2pi / g_s / kappa_IR in-domain count in the
          PRE state (expect 3) and in the POST state (expect 4), plus
          the identity of the fourth POST line and the relation count.
  Part D  the six fenced latex payload blocks of proposal-r3.md are
          byte-identical to those of proposal-r1.md and proposal-r2.md,
          paired by (nearest preceding heading, block sha1).

Run from the repo root:
    python -I proposals/354-ch17-self-description-accuracy/payload_identity_354_r3.py

Every check is an assert. A skipped check fails: Part D aborts if
proposal-r3.md is absent, and the script prints its own failure count
and exits non-zero on any failure.
"""
import ast
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# The record file must be UTF-8 regardless of the Windows console code page:
# without this, redirected stdout writes cp1252 and the em dash in a heading
# becomes a single 0x97 byte, which is not valid UTF-8.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="strict")
except Exception:
    pass
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CRLF = b"\r\n"
FAIL = []


def say(s=""):
    print(s)
    sys.stdout.flush()


def chk(cond, msg):
    if cond:
        say("  [ok]   %s" % msg)
    else:
        say("  [FAIL] %s" % msg)
        FAIL.append(msg)
    return bool(cond)


def sha(b):
    return hashlib.sha1(b).hexdigest()


def rd(p):
    with open(p, "rb") as f:
        return f.read()


say("=" * 72)
say("PROPOSAL 354 ROUND 3 - PAYLOAD IDENTITY AND RECORD CORRECTIONS")
say("=" * 72)

# ---------------------------------------------------------------- Part A
say()
say("--- Part A: input pins and payload recovery ---")

PINS = [
    ("chapters/ch17-agenda.tex", 40850, "6da033e1db39ac3b0a5363af4c6d7b52ae972359"),
    ("proposal-r1.md", 48384, "0582f4e04b0c95ed4a384b667791b3b9a3476139"),
    ("proposal-r2.md", 77364, "974d4c79a3c135eba74169c00acf574d34f5c006"),
    ("review-r1.md", 32222, "6d9c3cc97f50955ad833a3635e9452008c01c2aa"),
    ("review-r2.md", 40252, "964d3d4e6de9e297d47f6a6d0d4bc94e202f64dc"),
    ("ch17-spliced-r1.tex", 40957, "6437b15a88b238c3d1fd60528e7f54d7524be3c5"),
]
for name, n, h in PINS:
    p = os.path.join(ROOT, name)
    if not os.path.exists(p):
        p = os.path.join(HERE, name)
    b = rd(p)
    say("  %-24s %7d B  sha1 %s" % (name, len(b), sha(b)))
    chk(len(b) == n, "%s length is the pinned %d (found %d)" % (name, n, len(b)))
    chk(sha(b) == h, "%s sha1 is the pinned %s" % (name, h[:16]))

pre = rd(os.path.join(ROOT, "chapters", "ch17-agenda.tex"))
chk(len(pre) == 40850 and sha(pre) == "6da033e1db39ac3b0a5363af4c6d7b52ae972359",
    "live PRE chapters/ch17-agenda.tex at its pin")
chk(pre.count(CRLF) == 810, "PRE has 810 CRLF separators (found %d)" % pre.count(CRLF))
chk(not re.search(rb"(?<!\r)\n", pre), "PRE has 0 bare LF")

# recover the payload from its SOURCE by AST, not by retyping
gen = rd(os.path.join(HERE, "gen_354_r1.py"))
gensrc = gen.decode("utf-8")
tree = ast.parse(gensrc)
ns = {"CRLF": CRLF}
found = {}
for node in ast.walk(tree):
    if isinstance(node, ast.Assign) and len(node.targets) == 1:
        t = node.targets[0]
        if isinstance(t, ast.Name) and t.id in ("OLD1", "NEW1", "OLD2", "NEW2"):
            found[t.id] = ast.get_source_segment(gensrc, node)
chk(set(found) == {"OLD1", "NEW1", "OLD2", "NEW2"},
    "AST found all four payload Assign nodes: %s" % sorted(found))
for k in ("OLD1", "NEW1", "OLD2", "NEW2"):
    exec(compile(found[k], "<payload>", "exec"), ns)  # noqa: S102

PAY = {k: ns[k] for k in ("OLD1", "NEW1", "OLD2", "NEW2")}
EXPECT = {
    "OLD1": (117, "9ac57adea8170e15e38871116871bdee8ed443c1"),
    "NEW1": (212, "e3f4a554b9ca9ebb29e2d9722cfa72bdd429aa03"),
    "OLD2": (61, "9bff8a9ec765bffc32c51571291c6f4d8707c58d"),
    "NEW2": (73, "b07bbf607f8eee9467bed21da5ee333743f499d8"),
}
say("  recovered payload from gen_354_r1.py by AST:")
for k in ("OLD1", "NEW1", "OLD2", "NEW2"):
    v = PAY[k]
    say("    %-5s %4d B  sha1 %s" % (k, len(v), sha(v)))
    chk(len(v) == EXPECT[k][0], "%s is %d B (the r1/r2 figure)" % (k, EXPECT[k][0]))
    chk(sha(v) == EXPECT[k][1], "%s sha1 matches the r1/r2 recorded value" % k)

say("  anchor uniqueness and offsets in the live PRE:")
offs = {}
for k in ("OLD1", "OLD2"):
    n = pre.count(PAY[k])
    i = pre.find(PAY[k])
    offs[k] = i
    say("    %s occurs %d time(s), first at byte %d" % (k, n, i))
    chk(n == 1, "%s occurs exactly once in PRE" % k)

line_start = [0]
for m in re.finditer(rb"(?<=\r\n)", pre):
    line_start.append(m.end())


def line_of(off):
    lo, hi = 0, len(line_start) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if line_start[mid] <= off:
            lo = mid
        else:
            hi = mid - 1
    return lo + 1


chk(offs["OLD1"] == 28921, "OLD1 begins at byte 28921 (found %d)" % offs["OLD1"])
chk(offs["OLD2"] == 40679, "OLD2 begins at byte 40679 (found %d)" % offs["OLD2"])
chk(line_of(offs["OLD1"]) == 580, "OLD1 starts on source line 580 (found %d)"
    % line_of(offs["OLD1"]))
chk(line_of(offs["OLD2"]) == 808, "OLD2 starts on source line 808 (found %d)"
    % line_of(offs["OLD2"]))
l580 = line_start[579]
l808 = line_start[807]
say("    line 580 begins at byte %d, OLD1 is %d bytes into it"
    % (l580, offs["OLD1"] - l580))
say("    line 808 begins at byte %d, OLD2 is %d bytes into it"
    % (l808, offs["OLD2"] - l808))
chk(offs["OLD1"] - l580 == 26, "OLD1 is 26 bytes into line 580")
chk(offs["OLD2"] - l808 == 40, "OLD2 is 40 bytes into line 808")
chk(offs["OLD1"] + len(PAY["OLD1"]) == 29038, "OLD1 ends at byte 29038 (found %d)"
    % (offs["OLD1"] + len(PAY["OLD1"])))
chk(offs["OLD2"] + len(PAY["OLD2"]) == 40740, "OLD2 ends at byte 40740 (found %d)"
    % (offs["OLD2"] + len(PAY["OLD2"])))
chk(offs["OLD1"] + len(PAY["OLD1"]) <= offs["OLD2"], "the two edits are disjoint")

# re-derive POST from the LIVE PRE by slicing; do not trust the saved file
i1, i2 = offs["OLD1"], offs["OLD2"]
post = (pre[:i1] + PAY["NEW1"] + pre[i1 + len(PAY["OLD1"]):i2] + PAY["NEW2"]
        + pre[i2 + len(PAY["OLD2"]):])
cand = rd(os.path.join(HERE, "ch17-spliced-r1.tex"))
say("  POST re-derived from the live PRE by slicing: %d B sha1 %s"
    % (len(post), sha(post)))
chk(post == cand, "re-derived POST is byte-identical to the saved candidate")
chk(len(post) == 40957, "POST is 40957 B")
chk(sha(post) == "6437b15a88b238c3d1fd60528e7f54d7524be3c5", "POST sha1 6437b15a...")
chk(len(post) - len(pre) == 107, "delta is +107 B (found %+d)" % (len(post) - len(pre)))
chk(not re.search(rb"(?<!\r)\n", post), "POST has 0 bare LF")
chk(not post.startswith(b"\xef\xbb\xbf"), "POST has no BOM")
for k_old, k_new in (("OLD1", "NEW1"), ("OLD2", "NEW2")):
    chk(post.count(PAY[k_old]) == 0, "%s is absent from POST" % k_old)
    chk(post.count(PAY[k_new]) == 1, "%s occurs once in POST" % k_new)
chk(len(PAY["NEW2"]) - len(PAY["OLD2"]) == 12,
    "NEW2 - OLD2 = 12 B (the F-13 restrictor)")

m = re.search(rb"\\begin\{equation\}\s*\\label\{eq:gap-H\}.*?\\end\{equation\}",
              pre, re.S)
chk(m is not None, "eq:gap-H located in PRE")
if m:
    gpre = m.group(0)
    m2 = re.search(rb"\\begin\{equation\}\s*\\label\{eq:gap-H\}.*?\\end\{equation\}",
                   post, re.S)
    chk(m2 is not None and m2.group(0) == gpre,
        "eq:gap-H byte-identical PRE vs POST (%d B, sha1 %s)"
        % (len(gpre), sha(gpre)[:8]))
    chk(len(gpre) == 155 and sha(gpre).startswith("9f13fe9f"),
        "eq:gap-H is 155 B / sha1 9f13fe9f...")

say("  whole-chapter token census PRE vs POST (no label may move):")
for lab in [b"OPEN", b"CRITICAL PATH", b"PROGRAMME CONDITIONAL", b"Status:",
            b"Priority:", b"Completion:", b"assumption", b"hypothesis",
            b"criterion", b"scope", b"\\label", b"\\ref{"]:
    a, b = pre.count(lab), post.count(lab)
    tag = "OK" if a == b else "MOVED"
    say("    %-22s PRE=%d POST=%d %s" % (lab.decode(), a, b, tag))
    if lab != b"\\ref{":
        chk(a == b, "token %s count unchanged" % lab.decode())
chk(pre.count(b"\\ref{") == 95 and post.count(b"\\ref{") == 96,
    "only \\ref{ moves, 95 -> 96 (found %d -> %d)"
    % (pre.count(b"\\ref{"), post.count(b"\\ref{")))

# ---------------------------------------------------------------- Part B
say()
say("--- Part B: MINOR-R2-1, the appE L177-L178 citation ---")
appE = rd(os.path.join(ROOT, "chapters", "appE-rar-bridge.tex"))
chk(len(appE) == 14068 and sha(appE) == "ceee49ea54a5cc038d3536a2a2865b48d99062c3",
    "appE at its pin 14068 B / ceee49ea...")
el = appE.split(CRLF)


def eline(n):
    return el[n - 1]


CLAUSE = b"not supply a specific boundary geometry from which it is defined,"
say("    exact-substring tests on the live appE bytes:")
chk(CLAUSE in eline(178), "the clause IS on L178 (exact substring)")
chk(CLAUSE not in eline(179), "the clause is NOT on L179")
chk(CLAUSE not in eline(177), "the clause is NOT on L177")
chk(b"The manuscript does" in eline(177), "'The manuscript does' is on L177")
chk(b"The manuscript does" not in eline(178),
    "'The manuscript does' is NOT on L178")
say("    L177 verbatim: '%s'" % eline(177).decode())
say("    L178 verbatim: '%s'" % eline(178).decode())
say("    L179 verbatim: '%s'" % eline(179).decode())
say("    L180 verbatim: '%s'" % eline(180).decode())
chk(eline(177).strip() == b"infrared boundary, not a new galactic parameter. "
                          b"The manuscript does",
    "L177 is 'infrared boundary, not a new galactic parameter. The manuscript does'")
chk(eline(179).strip() == b"and the order-one factor in "
                          b"\\(g_s\\sim\\kappa_{\\mathrm{IR}}/(2\\pi)\\)",
    "L179 is 'and the order-one factor in \\(g_s\\sim\\kappa_{\\mathrm{IR}}/(2\\pi)\\)'")
chk(b"infrared boundary, not a new galactic parameter. The manuscript does"
    in eline(177) + CRLF + eline(178),
    "the gatekeeper's r1 span L177-L178 carries the whole clause")
say("  CONCLUSION: round 2's correction of the gatekeeper was itself FALSE.")
say("  The clause is on L178; L179 carries the order-one factor. Withdrawn in r3.")

# ---------------------------------------------------------------- Part C
say()
say("--- Part C: MINOR-R2-2, the in-domain 2pi count, PRE vs POST ---")
FILES = []
for d in ("chapters", "frontmatter", "figs"):
    dd = os.path.join(ROOT, d)
    if os.path.isdir(dd):
        for f in sorted(os.listdir(dd)):
            if f.endswith(".tex"):
                FILES.append(os.path.join(dd, f))
FILES.append(os.path.join(ROOT, "namcg-book7.tex"))
FILES = [f for f in FILES if os.path.exists(f)]
say("    compiled .tex files: %d" % len(FILES))
chk(len(FILES) == 35, "35 compiled .tex files (found %d)" % len(FILES))

TWOPI = rb"2\s*\\pi"


def domain_scan(replace_ch17=None):
    """Lines containing a 2pi that also contain g_s or \\kappa_{\\mathrm{IR}}."""
    hits = []
    tot = 0
    for f in FILES:
        b = post if (replace_ch17 is not None
                     and os.path.abspath(f) == os.path.abspath(
                         os.path.join(ROOT, "chapters", "ch17-agenda.tex"))) else rd(f)
        for i, ln in enumerate(b.split(CRLF), 1):
            if re.search(TWOPI, ln):
                tot += 1
                if b"g_s" in ln or b"\\kappa_{\\mathrm{IR}}" in ln:
                    hits.append((os.path.relpath(f, ROOT).replace("\\", "/"), i, ln))
    return tot, hits


tot_pre, hits_pre = domain_scan()
say("    PRE-state scan over the live tree:")
say("      lines matching 2\\pi : %d" % tot_pre)
say("      of those, in the g_s / \\kappa_IR domain : %d" % len(hits_pre))
for f, i, ln in hits_pre:
    say("        %s L%d : '%s'" % (f, i, ln.decode("utf-8", "replace").strip()))
chk(tot_pre == 244, "PRE total 2pi lines is 244 (found %d)" % tot_pre)
chk(len(hits_pre) == 3, "PRE in-domain count is exactly 3 (found %d)"
    % len(hits_pre))

tot_post, hits_post = domain_scan(replace_ch17=True)
say("    POST-state scan (payload spliced into ch17):")
say("      lines matching 2\\pi : %d" % tot_post)
say("      of those, in the g_s / \\kappa_IR domain : %d" % len(hits_post))
for f, i, ln in hits_post:
    say("        %s L%d : '%s'" % (f, i, ln.decode("utf-8", "replace").strip()))
chk(tot_post == 244, "POST total 2pi lines is still 244 (found %d)" % tot_post)
chk(len(hits_post) == 4, "POST in-domain count is 4 (found %d)" % len(hits_post))

pre_set = {(f, i) for f, i, _ in hits_pre}
post_set = {(f, i) for f, i, _ in hits_post}
new = sorted(post_set - pre_set)
gone = sorted(pre_set - post_set)
say("      lines entering the domain in POST: %s" % new)
say("      lines leaving the domain in POST: %s" % gone)
chk(new == [("chapters/ch17-agenda.tex", 581)],
    "the only line entering the domain is ch17 POST L581 (found %s)" % new)
chk(gone == [], "no PRE in-domain line leaves the domain")

post_l581 = post.split(CRLF)[580]
say("      ch17 POST L581 verbatim: '%s'"
    % post_l581.decode("utf-8", "replace").strip())
chk(b"g_s" in post_l581 and b"\\kappa_{\\mathrm{IR}}" in post_l581
    and re.search(TWOPI, post_l581),
    "ch17 POST L581 contains g_s, \\kappa_{IR} and 2\\pi")
chk(b"calls its order-one factor" in post_l581,
    "ch17 POST L581 calls the factor an order-one factor")
chk(b"working convention that it does not fix" in post,
    "the corrected sentence calls it a working convention that is not fixed")
chk(b"Appendix~\\ref{app:rar-bridge} states" in post,
    "the corrected sentence attributes the relation to appE")

REL = rb"g_s\sim\kappa_{\mathrm{IR}}/(2\pi)"
say("  RELATION COUNT: the PRE 3 lines and the POST 4 lines all state the SAME")
say("  relation g_s ~ kappa_IR/(2pi). The fourth is a fourth STATEMENT of it,")
say("  attributed to appE and explicitly not fixed. Relation count = 1 in both.")
npre, npost = pre.count(REL), post.count(REL)
say("    occurrences of the literal relation string: PRE %d, POST %d" % (npre, npost))
# DERIVED, not fitted: OLD1 does not contain the relation string and NEW1
# contains it exactly once, so the POST count must be exactly PRE + 1.
chk(PAY["OLD1"].count(REL) == 0, "OLD1 contains no occurrence of the relation string")
chk(PAY["NEW1"].count(REL) == 1, "NEW1 contains exactly one occurrence of it")
chk(npost == npre + 1,
    "POST relation-string count is exactly PRE + 1 (derived from NEW1); found %d vs %d"
    % (npost, npre + 1))
say("  The relation-string multiplicity moves only because the corrected ch17")
say("  sentence states the relation once more. It is not a second relation.")
# ---------------------------------------------------------------- Part D
say()
say("--- Part D: fenced payload blocks, r1 vs r2 vs r3 ---")


def blocks(fn):
    b = rd(fn)
    out = []
    for m in re.finditer(rb"^```latex\r?\n", b, re.M):
        start = m.end()
        e = b.find(b"\n```", start)
        if e < 0:
            chk(False, "unterminated latex fence at offset %d in %s"
                % (m.start(), os.path.basename(fn)))
            continue
        body = b[start:e + 1]
        hs = list(re.finditer(rb"^(#{1,6})[ \t]+(.*)$", b[:m.start()], re.M))
        head = hs[-1].group(2).strip() if hs else b"(none)"
        out.append((head, sha(body), len(body), body))
    return out


r3path = os.path.join(HERE, "proposal-r3.md")
b1 = blocks(os.path.join(HERE, "proposal-r1.md"))
b2 = blocks(os.path.join(HERE, "proposal-r2.md"))
say("    proposal-r1.md fenced latex blocks: %d" % len(b1))
say("    proposal-r2.md fenced latex blocks: %d" % len(b2))
chk(len(b1) == 6 and len(b2) == 6, "r1 and r2 each carry 6 fenced latex blocks")
ms1 = sorted((h, s) for h, s, _, _ in b1)
ms2 = sorted((h, s) for h, s, _, _ in b2)
chk(ms1 == ms2, "r1 and r2 block multisets (heading, sha1) are equal")

if not os.path.exists(r3path):
    say("    [FAIL] proposal-r3.md does not exist; Part D cannot run")
    FAIL.append("Part D did not run: proposal-r3.md missing")
else:
    r3b = rd(r3path)
    b3 = blocks(r3path)
    say("    proposal-r3.md fenced latex blocks: %d" % len(b3))
    ms3 = sorted((h, s) for h, s, _, _ in b3)
    say("    every r1 (heading, block sha1) pair must occur in r3:")
    for h, s in ms1:
        need = ms1.count((h, s))
        got = ms3.count((h, s))
        say("      %s x%d in r1, x%d in r3 %s"
            % (s[:12], need, got, "OK" if got >= need else "MISSING"))
        chk(got >= need,
            "block %s under heading %r present in r3 (%d>= %d)"
            % (s[:12], h[:40].decode("utf-8", "replace"), got, need))
    byhead = {}
    for h, s, n, body in b3:
        byhead.setdefault((h, s), []).append(body)
    same = 0
    for h, s, n, body in b1:
        if (h, s) in byhead and body in byhead[(h, s)]:
            same += 1
    chk(same == len(b1),
        "all %d r1 blocks appear byte-identical in r3 (found %d)" % (len(b1), same))
    for k in ("OLD1", "NEW1", "OLD2", "NEW2"):
        core = PAY[k].replace(CRLF, b"\n").strip()
        present = core in r3b
        say("    payload %s core present in proposal-r3.md: %s" % (k, present))
        chk(present, "payload %s text appears in proposal-r3.md" % k)

# ---------------------------------------------------------------- verdict
say()
say("=" * 72)
say("PAYLOAD IDENTITY FAILURES: %d" % len(FAIL))
for f in FAIL:
    say("  - %s" % f)
say("PAYLOAD IDENTITY %s" % ("PASS" if not FAIL else "FAIL"))
say("=" * 72)
sys.exit(1 if FAIL else 0)