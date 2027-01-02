"""One-shot patch for payload_identity_354_r2.py: accept the r2 argument in either
form (bare filename, or the repo-relative path used in the reproduction pack).

Before the patch, passing the repo-relative path made the existence test look for
<proposal folder>/proposals/.../proposal-r2.md, which does not exist, so Part C was
silently SKIPPED. A skipped Part C that still prints "PAYLOAD IDENTITY PASS" is a
vacuous guard - exactly the class the generator-join-guard memory note warns about -
so this is fixed rather than worked around by passing a bare filename.

Asserts its anchor occurs exactly once; a second run raises. Writes nothing outside
this proposal folder.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
tgt = os.path.join(HERE, "payload_identity_354_r2.py")
s = io.open(tgt, encoding="utf-8", newline="").read()
before = s

OLD = '''r2_rel = sys.argv[1] if len(sys.argv) > 1 else None
r2_md = r2_blocks = None
if r2_rel:
    if os.path.exists(os.path.join(HERE, r2_rel)):
        r2_md, r2_blocks = report_md(r2_rel)
    else:
        p("  (%s not present yet - Part C deferred)" % r2_rel)'''
NEW = '''# Accept either a bare filename or the repo-relative path used in the reproduction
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
    FAIL.append("Part C skipped: no argument")'''
assert s.count(OLD) == 1, "anchor count %d" % s.count(OLD)
s = s.replace(OLD, NEW)

OLD2 = '''p("PAYLOAD IDENTITY FAILURES: %d" % len(FAIL))'''
NEW2 = '''p("PAYLOAD IDENTITY FAILURES: %d" % len(FAIL))
p("  (Part C ran: %s)" % ("yes" if r2_blocks is not None else "NO - not a PASS"))'''
assert s.count(OLD2) == 1, "anchor2 count %d" % s.count(OLD2)
s = s.replace(OLD2, NEW2)

assert s != before, "no change applied"
io.open(tgt, "w", encoding="utf-8", newline="").write(s)
print("PATCH APPLIED to payload_identity_354_r2.py (2 edits)")