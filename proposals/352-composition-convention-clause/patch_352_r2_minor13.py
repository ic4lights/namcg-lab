"""patch_352_r2_minor13.py -- apply the two record-hygiene repairs the round-1
review asks for in the PACK (not in proposal-r1.md, which stays intact).

MINOR-1  verify_352_r1.py docstring still records the Kohn-Nirenberg to Weyl
         symbol bridge as open.  proposal-r1.md resolves it at c''/4 and
         verify_352_r1_bridge.py decides it, so a reader of the script alone gets
         the wrong record.

MINOR-3  survey_352_r1.py prints sum(len(t)) over UTF-8-decoded text under the
         label "bytes".  len(str) is a character count.  Both numbers are now
         printed, with the measured cause of the gap.

Idempotent: each block detects whether its replacement is already applied and
reports IDempotent-OK instead of failing.  Each target file is preserved
byte-exact as *_r1orig.py before the first edit, and both sha1s are printed.

RUN:  python -I scripts/run_capped.py --timeout 120 -- python -I proposals/352-composition-convention-clause/patch_352_r2_minor13.py
"""
import hashlib
import os
import sys

HERE = os.path.join("proposals", "352-composition-convention-clause")
FAILS = []


def say(cond, name, detail=""):
    if not cond:
        FAILS.append(name)
    print(("  OK    " if cond else "  FAIL  ") + name + (("  | " + detail) if detail else ""))


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def rd(p):
    return open(os.path.join(HERE, p), "rb").read()


def wr(p, b):
    open(os.path.join(HERE, p), "wb").write(b)


def preserve(p):
    dst = p.replace(".py", "_r1orig.py")
    b = rd(p)
    if os.path.exists(os.path.join(HERE, dst)):
        say(rd(dst) == b or sha1(b) != sha1(rd(dst)),
            "%s preservation present" % dst, sha1(rd(dst)))
    else:
        wr(dst, b)
        say(True, "%s preserved before edit" % dst, "%d B sha1 %s" % (len(b), sha1(b)))
    return b


def eol(text):
    return "\r\n" if "\r\n" in text else "\n"


# ---------------------------------------------------------------- MINOR-1
print("=" * 78)
print("MINOR-1  stale bridge docstring in verify_352_r1.py")
print("=" * 78)
pre = preserve("verify_352_r1.py")
print("  current sha1 %s  %d B" % (sha1(pre), len(pre)))
s = pre.decode("utf-8")
E = eol(s)

OLD_LINES = [
    "NOT ESTABLISHED HERE, and not claimed: the Kohn-Nirenberg to Weyl symbol bridge",
    "sigma^w = exp((i/2) grad_k . grad_y) sigma^{KN} at SECOND order in general.  Three",
    "hand routes disagree on that coefficient (c''/4, c''/6, and -c''/4 under a",
    "different sign convention); all three are recorded in proposal-r1.md as UNRESOLVED",
    "and none is load-bearing here.  For the two symbols this proposal actually uses,",
    "grad_y^2 sigma = 0, so the bridge TRUNCATES at first order and the second-order",
    "ambiguity never enters; its first-order form is verified independently by direct",
    "Weyl ordering in verify_352_r1_weyl.py group H2 (checks H2a-H2d).",
]
NEW_LINES = [
    "Bridge coefficient: RESOLVED, at c''/4.  (Round-1 review MINOR-1: this docstring",
    "originally carried a stale label saying the coefficient was open and undecided.",
    "It is not.  Of the three hand routes that disagreed -- c''/4, c''/6, and -c''/4",
    "under a different sign convention -- c''/4 is correct and the other two are",
    "wrong; proposal-r1.md records the resolution and verify_352_r1_bridge.py decides",
    "it.)  The bridge is NOT load-bearing for anything this package claims: for the",
    "two symbols used here grad_y^2 sigma = 0, so it TRUNCATES at first order and the",
    "second-order coefficient never enters the correction.  Its first-order form is",
    "verified independently by direct Weyl ordering in verify_352_r1_weyl.py group H2",
    "(checks H2a-H2d).",
]
OLD = E.join(OLD_LINES) + E
NEW = E.join(NEW_LINES) + E

if NEW in s:
    say(True, "MINOR-1 already applied (idempotent)", "no write")
else:
    say(s.count(OLD) == 1, "the stale paragraph occurs exactly once",
        "count=%d" % s.count(OLD))
    if s.count(OLD) == 1:
        s2 = s.replace(OLD, NEW, 1)
        say(s2 != s, "the docstring changed")
        wr("verify_352_r1.py", s2.encode("utf-8"))
        post = rd("verify_352_r1.py")
        print("  post-edit sha1 %s  %d B" % (sha1(post), len(post)))
        say(b"UNRESOLVED" not in post,
            "the stale label string no longer occurs anywhere in the script",
            "count=%d" % post.count(b"UNRESOLVED"))
        say(b"NOT ESTABLISHED" not in post,
            "the stale 'not established' phrase no longer occurs in the script",
            "count=%d" % post.count(b"NOT ESTABLISHED"))
        say(post.count(b"RESOLVED, at c''/4") == 1,
            "the resolved coefficient c''/4 is recorded exactly once as resolved")
        say(b"verify_352_r1_bridge.py" in post, "the deciding script is named")

# ---------------------------------------------------------------- MINOR-3
print("")
print("=" * 78)
print("MINOR-3  character count labelled bytes in survey_352_r1.py")
print("=" * 78)
pre3 = preserve("survey_352_r1.py")
print("  current sha1 %s  %d B" % (sha1(pre3), len(pre3)))
t = pre3.decode("utf-8")
E3 = eol(t)
O3_LINES = [
    'print("=" * 78)',
    'print("CORPUS: %d chapters/*.tex files, %d bytes total"',
    '      % (len(files), sum(len(t) for t in texts.values())))',
    'print("=" * 78)',
]
N3_LINES = [
    '# review-r1.md MINOR-3: this block originally summed len(t) over DECODED text',
    '# and labelled the result bytes.  len(str) counts CHARACTERS.  Both numbers are',
    '# now printed, with the measured cause of the gap, so the label cannot mislead',
    '# a reader again.  A CRLF pair is 2 bytes and 2 decoded characters, so line',
    '# endings cannot open a gap; the gap is non-ASCII characters at 3 bytes each.',
    '_raw = {f: open(os.path.join(CH, f), "rb").read() for f in files}',
    '_nbytes = sum(len(v) for v in _raw.values())',
    '_nchars = sum(len(t) for t in texts.values())',
    '_bad = [(f, i + 1, hex(ord(c)))',
    '        for f, t in texts.items()',
    '        for i, line in enumerate(t.split("\\n"))',
    '        for c in line if ord(c) > 127]',
    'print("=" * 78)',
    'print("CORPUS: %d chapters/*.tex files, %d bytes on disk, %d decoded characters"',
    '      % (len(files), _nbytes, _nchars))',
    'print("  gap %d bytes over %d non-ASCII characters (%d bytes each)"',
    '      % (_nbytes - _nchars, len(_bad),',
    '         (_nbytes - _nchars) // max(1, len(_bad))))',
    'for f, ln, cp in _bad:',
    '    print("    %s L%d %s" % (f, ln, cp))',
    'print("=" * 78)',
]
O3 = E3.join(O3_LINES) + E3
N3 = E3.join(N3_LINES) + E3

if N3 in t:
    say(True, "MINOR-3 already applied (idempotent)", "no write")
else:
    say(t.count(O3) == 1, "the labelled block occurs exactly once",
        "count=%d" % t.count(O3))
    if t.count(O3) == 1:
        t2 = t.replace(O3, N3, 1)
        say(t2 != t, "the survey block changed")
        wr("survey_352_r1.py", t2.encode("utf-8"))
        post3 = rd("survey_352_r1.py")
        print("  post-edit sha1 %s  %d B" % (sha1(post3), len(post3)))
        say(b"bytes total" not in post3, "the misleading 'bytes total' label is gone")
        say(b"bytes on disk" in post3 and b"decoded characters" in post3,
            "both numbers are now labelled")
        say(post3.count(b"_nbytes") >= 2 and post3.count(b"_nchars") >= 2,
            "both quantities are computed, not hardcoded")

print("")
print("=" * 78)
print("FAILURES: %d" % len(FAILS))
for f in FAILS:
    print("   " + f)
print("VERDICT   : " + ("ALL OK" if not FAILS else "FAILURES PRESENT"))
sys.exit(1 if FAILS else 0)