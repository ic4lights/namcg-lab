#!/usr/bin/env python3
"""patch11_353_r1.py - final bookkeeping resync of proposal-r1.md.

Three drifts left by patch9/patch10:

  X1  the shipped-file table pins `out-r1-audit.txt` at the pre-patch9 capture. The audit output
      changed (85 -> 86 shorthand tokens) so its sha1 moved. This is a fixed point: the audit
      output does not depend on the proposal's own hash, so re-running it after this patch
      reproduces the same bytes.
  X2  the spent-script count is now eleven (patch ... patch10 plus diag_353_f1.py), not nine.
  X3  the table's spent row and the V6 note must name patch9/patch10.

Anchored on exact unique substrings; match count asserted to be 1 for each. LF preserved.
"""
import hashlib
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

raw = TARGET.read_bytes()
assert b"\r\n" not in raw, "proposal-r1.md is expected to be LF"
text = raw.decode("utf-8")
orig_len = len(raw)
edits = []


def sub(old, new, tag):
    global text
    n = text.count(old)
    assert n == 1, "%s: anchor matched %d times, expected 1" % (tag, n)
    text = text.replace(old, new)
    edits.append(tag)


# ------------------------------------------------------------- X1: audit capture hash
sub(
    "| `out-r1-audit.txt` | 1017 | `a25d7a39273da54bbbeac320c7745662e1c17a1e` |",
    "| `out-r1-audit.txt` | 1017 | `e52e9bb0c86ebcd5b0f995ffc217b4e1444737fe` |",
    "X1",
)

# ------------------------------------------------------------- X2/X3: spent-script count
sub(
    "| `patch_353_r1.py` ... `patch8_353_r1.py`, `diag_353_f1.py` | spent | spent |",
    "| `patch_353_r1.py` ... `patch11_353_r1.py`, `diag_353_f1.py` | spent | spent |",
    "X2a",
)
sub(
    "Nine one-shot scripts in this folder are SPENT: `patch_353_r1.py`, `patch2_353_r1.py`,\n"
    "`patch3_353_r1.py`, `patch4_353_r1.py`, `patch5_353_r1.py`, `patch6_353_r1.py`,\n"
    "`patch7_353_r1.py`, `patch8_353_r1.py` and `diag_353_f1.py`. Each asserts that its anchor\n"
    "matches exactly once, so re-running any of them now fails by design. They are kept as the\n"
    "audit trail of what changed in this round and why:",
    "Eleven one-shot scripts in this folder are SPENT: `patch_353_r1.py` through\n"
    "`patch11_353_r1.py`, and `diag_353_f1.py`. Each asserts that its anchor matches exactly once,\n"
    "so re-running any of them now fails by design. They are kept as the audit trail of what\n"
    "changed in this round and why:",
    "X2b",
)
sub(
    "- `patch8_353_r1.py` \u2014 reworded the audit summary line, which had read \"154 controls fired\";\n"
    "  the correct outcome is 154 controls run with 0 spurious passes.\n",
    "- `patch8_353_r1.py` \u2014 reworded the audit summary line, which had read \"154 controls fired\";\n"
    "  the correct outcome is 154 controls run with 0 spurious passes.\n"
    "- `patch9_353_r1.py` \u2014 the bookkeeping resync this section needed after F2 and after the audit\n"
    "  was added: five stale citation counts, the shipped-file table, the spent-script note, a new\n"
    "  reproduction-pack step for the audit, a \"Citation convention\" subsection, and the\n"
    "  revised-in-place note.\n"
    "- `patch10_353_r1.py` \u2014 resynced the shorthand-token count quoted in three places from 85 to\n"
    "  86, because patch9's new step-3 text quotes the audit's pass-(D) line and so contributes one\n"
    "  more shorthand token. That token is covered by `CITES`, so coverage is unaffected.\n"
    "- `patch11_353_r1.py` \u2014 this patch: the audit capture hash, the spent-script count, and the\n"
    "  table's spent row.\n",
    "X3",
)
sub(
    "Two lessons are recorded because they are why this folder carries nine spent scripts. First, a\n",
    "Two lessons are recorded because they are why this folder carries eleven spent scripts. First, a\n",
    "X2c",
)

out = text.encode("utf-8")
assert b"\r\n" not in out, "CRLF crept in"
TARGET.write_bytes(out)

print("PATCH11-353 OK")
print("  edits applied: %s" % ", ".join(edits))
print("  bytes %d -> %d (%+d)" % (orig_len, len(out), len(out) - orig_len))
print("  sha1 %s" % hashlib.sha1(out).hexdigest())

t = TARGET.read_bytes().decode("utf-8")
assert "a25d7a39273da54bbbeac320c7745662e1c17a1e" not in t, "stale audit hash remains"
assert "Nine one-shot scripts" not in t, "stale spent count remains"
assert "nine spent scripts" not in t, "stale spent count remains"
assert t.count("eleven spent scripts") == 1
assert t.count("`patch11_353_r1.py`") == 2
print("  PATCH11-353 post-checks OK")
