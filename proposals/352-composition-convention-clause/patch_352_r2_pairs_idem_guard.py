"""Add sys.dont_write_bytecode before the `import verify_pairs` in
patch_352_r2_pairs.py, so that the shared tool's __pycache__ is never written
into scripts/ (a write outside this proposal folder).  Exactly-once, fail-safe:
nothing is written unless every assertion holds.
"""
import hashlib
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "patch_352_r2_pairs.py")

raw = open(TARGET, "rb").read()
print("PRE  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
text = raw.decode("utf-8")
assert "\r\n" not in text, "expected LF"

OLD = '''# ---- self-check with the checker's own regexes -------------------------------
# Imported from the shared tool so the predicate cannot drift from it.
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "scripts")))
import verify_pairs as vp  # noqa: E402
'''
NEW = '''# ---- self-check with the checker's own regexes -------------------------------
# Imported from the shared tool so the predicate cannot drift from it.  The
# bytecode guard is mandatory: without it Python writes a .pyc into the
# repository's scripts/ directory, which is a write outside this proposal
# folder.  It is git-ignored, so git status stays clean either way, but the
# tree must not be touched.
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "scripts")))
import verify_pairs as vp  # noqa: E402
'''

n_old, n_new = text.count(OLD), text.count(NEW)
if n_old == 1 and n_new == 0:
    text = text.replace(OLD, NEW, 1)
    print("  OK    bytecode guard inserted before the shared-tool import")
elif n_old == 0 and n_new == 1:
    print("  APPLIED-SKIPPED  guard already present")
else:
    print("  FAIL  old=%d new=%d" % (n_old, n_new))
    sys.exit(1)

# teeth: the guard must be a real statement, not a comment
body = text
assert "\nsys.dont_write_bytecode = True\n" in body, "guard line not present verbatim"
assert body.index("sys.dont_write_bytecode = True") < body.index("import verify_pairs as vp"), \
    "guard must precede the import"
print("  OK    guard precedes the import and is executable (not a comment)")

out = text.encode("utf-8")
open(TARGET, "wb").write(out)
print("POST %d B  sha1 %s  (delta %+d B)"
      % (len(out), hashlib.sha1(out).hexdigest(), len(out) - len(raw)))
print("VERDICT: ALL OK")