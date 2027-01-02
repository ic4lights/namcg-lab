"""Register patch_352_r2_recording2.py in the docchain CHAIN list.

The chain grew from three document patches to four when the second recording
patch was applied; verify_352_r2_docchain.py still lists three, so it would
reverse to a state that is not the first draft.  Exactly-once replacement,
replayable.

Post-check: CHAIN must equal the set of document patches on disk.  Two earlier
attempts at that test produced false positives, so the test is now structural
rather than textual.  A document patch is a `patch_352_r2_*.py` file that

  (a) binds TARGET to proposal-r2.md by an actual `ast.Assign` statement, and
  (b) calls `open(TARGET, "wb")`.

The textual tests failed because (i) a docstring may quote the binding line, and
(ii) a script may bind TARGET to the document and only ever read it.  Both cases
are excluded here by construction: `patch_352_r2_docchain_update.py` quotes the
binding in its own docstring but binds TARGET to verify_352_r2_docchain.py, and
`patch_352_r2_pairs_roundtrip.py` binds TARGET to proposal-r2.md and never
writes it.  The two preserved `_v1_` byte copies satisfy (a) and (b) and are
excluded by name as historical records.  Every inclusion and exclusion is
printed with its reason, so the filter cannot silently drop a chain member.
"""
import ast
import hashlib
import io
import os
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "verify_352_r2_docchain.py")

raw = open(TARGET, "rb").read()
print("PRE  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
text = raw.decode("utf-8")
assert "\r\n" not in text, "expected LF"

OLD = '''CHAIN = ["patch_352_r2_chain_note.py",
         "patch_352_r2_recording.py",
         "patch_352_r2_pairs.py"]
'''
NEW = '''# reverse chronological order: the list is reversed for the forward pass
CHAIN = ["patch_352_r2_chain_note.py",
         "patch_352_r2_recording2.py",
         "patch_352_r2_recording.py",
         "patch_352_r2_pairs.py"]
'''

fails = []
n_old, n_new = text.count(OLD), text.count(NEW)
if n_old == 1 and n_new == 0:
    text = text.replace(OLD, NEW, 1)
    print("  OK    CHAIN extended to four patches")
elif n_old == 0 and n_new == 1:
    print("  APPLIED-SKIPPED  CHAIN already extended")
else:
    fails.append("old=%d new=%d" % (n_old, n_new))
    print("  FAIL  old=%d new=%d" % (n_old, n_new))


def binds_target_to_doc(tree):
    """True if some statement assigns TARGET = os.path.join(HERE, "proposal-r2.md")."""
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        t = node.targets[0]
        if not (isinstance(t, ast.Name) and t.id == "TARGET"):
            continue
        v = node.value
        if not (isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute)
                and v.func.attr == "join" and len(v.args) == 2):
            continue
        a0, a1 = v.args
        if (isinstance(a0, ast.Name) and a0.id == "HERE"
                and isinstance(a1, ast.Constant) and a1.value == "proposal-r2.md"):
            return True
    return False


def writes_target(tree):
    """True if some statement calls open(TARGET, "wb")."""
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        if not (isinstance(f, ast.Name) and f.id == "open") or len(node.args) != 2:
            continue
        a0, a1 = node.args
        if (isinstance(a0, ast.Name) and a0.id == "TARGET"
                and isinstance(a1, ast.Constant) and a1.value == "wb"):
            return True
    return False


if not fails:
    m = re.search(r"CHAIN = \[(.*?)\]", text, re.S)
    listed = re.findall(r"\"([^\"]+\.py)\"", m.group(1)) if m else []

    members, excluded = [], []
    for f in sorted(x for x in os.listdir(HERE)
                    if x.startswith("patch_352_r2_") and x.endswith(".py")):
        src = open(os.path.join(HERE, f), "rb").read().decode("utf-8", "replace")
        try:
            tree = ast.parse(src)
        except SyntaxError as exc:
            excluded.append((f, "unparseable: %s" % exc))
            continue
        b, w = binds_target_to_doc(tree), writes_target(tree)
        if not b:
            excluded.append((f, "does not bind TARGET to proposal-r2.md"))
        elif not w:
            excluded.append((f, "binds TARGET to the document but never writes it"))
        elif "_v1_" in f:
            excluded.append((f, "preserved historical byte copy, not a chain member"))
        else:
            members.append(f)

    print("  --   %d document patch member(s): %s" % (len(members), members))
    for f, why in excluded:
        print("  --   excluded %s: %s" % (f, why))

    missing = sorted(f for f in members if f not in listed)
    extra = sorted(f for f in listed if f not in members)
    if missing:
        fails.append("document patches not in CHAIN: %s" % missing)
        print("  FAIL  missing from CHAIN: %s" % missing)
    if extra:
        fails.append("CHAIN lists non-members: %s" % extra)
        print("  FAIL  CHAIN lists non-members: %s" % extra)
    if not missing and not extra:
        print("  OK    CHAIN == the %d document patches on disk" % len(members))

    # teeth: the filter must be able to reject.  A synthetic script that binds
    # TARGET and writes it would be a member; one that only reads would not.
    def _mk(bind, write):
        s = "import os\nHERE = '.'\n"
        if bind:
            s += 'TARGET = os.path.join(HERE, "proposal-r2.md")\n'
        if write:
            s += 'open(TARGET, "wb")\n'
        return ast.parse(s)

    if (binds_target_to_doc(_mk(True, True)) and writes_target(_mk(True, True))
            and not writes_target(_mk(True, False))
            and not binds_target_to_doc(_mk(False, True))):
        print("  CTRL-FIRED  the structural test accepts a writer, rejects a reader "
              "and rejects a non-binding script")
    else:
        fails.append("control: the structural test does not discriminate")
        print("  FAIL  structural test does not discriminate")

if fails:
    print("\nFAILURES: %d" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)

out = text.encode("utf-8")
if out == raw:
    print("\nno change written (already in place)")
    print("VERDICT: ALL OK (replay)")
    sys.exit(0)
open(TARGET, "wb").write(out)
print("\nPOST %d B  sha1 %s  (delta %+d B)"
      % (len(out), hashlib.sha1(out).hexdigest(), len(out) - len(raw)))
print("VERDICT: ALL OK")