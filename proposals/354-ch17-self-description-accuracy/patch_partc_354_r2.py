"""One-shot patch, two files. Fixes two defects in my own round-2 CHECK, found by
running it: neither is a defect in the payload.

(1) proposal-r2.md: the heading "### The correction (payload unchanged from round 1)"
    does not equal round 1's heading "### The correction", so Part C's pairing key
    (nearest preceding heading, block sha1) failed to match two blocks whose sha1s are
    identical. The heading is reverted to round 1's exact text and the "unchanged"
    note stays in the body, where it already is. Smaller diff, exact pairing.

(2) payload_identity_354_r2.py: the fragment test compared CRLF-joined payload bytes
    against LF-joined markdown block bytes, so every fragment test found 0 blocks and
    then the multiset equality "passed" vacuously on two empty lists. That is a
    vacuous guard - the class the generator-join-guard note warns about. Fixed by
    normalising to LF, and by making an empty match a FAIL rather than a PASS.

Both patches assert their anchor occurs exactly once; a second run raises.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- (1) the heading
tgt1 = os.path.join(HERE, "proposal-r2.md")
s = io.open(tgt1, encoding="utf-8", newline="").read()
before = s
OLD = "### The correction (payload unchanged from round 1)"
NEW = "### The correction"
assert s.count(OLD) == 1, "heading anchor count %d" % s.count(OLD)
s = s.replace(OLD, NEW)
assert s != before
io.open(tgt1, "w", encoding="utf-8", newline="").write(s)
print("PATCH 1 APPLIED to proposal-r2.md: heading reverted to round 1's exact text")

# ---------------------------------------------------------------- (2) the check
tgt2 = os.path.join(HERE, "payload_identity_354_r2.py")
s = io.open(tgt2, encoding="utf-8", newline="").read()
before = s

OLD2 = '''    for name, frag in frags.items():
        # strip the trailing CRLF for the display blocks
        f = frag.rstrip(CRLF)
        b1 = [x for x in h1 if f in x[3]]
        b2 = [x for x in h2 if f in x[3]]
        check(len(b1) >= 1, "%s fragment found in %d r1 block(s)" % (name, len(b1)))
        check(len(b2) >= 1, "%s fragment found in %d r2 block(s)" % (name, len(b2)))
        s1 = sorted(sha(x[3]) for x in b1)
        s2 = sorted(sha(x[3]) for x in b2)
        check(s1 == s2, "%s: r1 block sha1 multiset == r2 block sha1 multiset" % name)
        p("    %s: r1 %s | r2 %s" % (name, [x[:12] for x in s1], [x[:12] for x in s2]))'''
NEW2 = '''    for name, frag in frags.items():
        # The manuscript payload is CRLF-joined; the markdown blocks are LF-joined.
        # Normalise BOTH to LF before the substring test, and strip the trailing
        # newline that every fenced block carries. Without this the test finds 0
        # blocks and the multiset equality below passes vacuously on two empty lists.
        f = frag.replace(CRLF, b"\\n").rstrip(b"\\n")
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
        p("    %s: r1 %s | r2 %s" % (name, [x[:12] for x in s1], [x[:12] for x in s2]))'''
assert s.count(OLD2) == 1, "check anchor count %d" % s.count(OLD2)
s = s.replace(OLD2, NEW2)
assert s != before
io.open(tgt2, "w", encoding="utf-8", newline="").write(s)
print("PATCH 2 APPLIED to payload_identity_354_r2.py: LF normalisation + vacuous-guard fix")