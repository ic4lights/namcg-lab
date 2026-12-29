# register_r3_edit.py - apply the m6 correction to core-register-319.md in place,
# preserving the pre-edit bytes and recording both sha256 hashes.
# Writes: core-register-319.pre-r3.md (pre-edit bytes), register_r3_hashes.txt
#         (both hashes), and the edited core-register-319.md.
# Run: python -I register_r3_edit.py
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
REG = HERE / "core-register-319.md"
PRE = HERE / "core-register-319.pre-r3.md"
HASHES = HERE / "register_r3_hashes.txt"

pre = REG.read_bytes()
pre_sha = hashlib.sha256(pre).hexdigest()
PRE_SHA_EXPECT = "f8c4d7fabbb0f0863880f50b5818edbbc16da81af18044194b2fb7d3befe3e69"
if pre_sha != PRE_SHA_EXPECT:
    print("FAIL pre-edit register sha256 mismatch: %s != %s" % (pre_sha, PRE_SHA_EXPECT))
    sys.exit(1)
print("PASS pre-edit register sha256 %s (%d bytes)" % (pre_sha, len(pre)))

PRE.write_bytes(pre)
print("PASS pre-edit bytes preserved as", PRE.name)

text = pre.decode("utf-8")
assert "\r\n" not in text, "register is not LF"

fails = 0


def apply(old, new, tag):
    global fails, text
    n = text.count(old)
    if n != 1:
        print("FAIL %s: anchor count %d (expected 1)" % (tag, n))
        fails += 1
        return
    print("PASS %s: 1 occurrence replaced" % tag)
    text = text.replace(old, new)


# tree-state line: record the round-3 re-run alongside the round-2 one
apply("re-run at round 2: 45 PASS / 0 FAIL / EXIT=0). Line numbers are current-tree line",
      "re-run at rounds 2 and 3: 45 PASS / 0 FAIL / EXIT=0). Line numbers are current-tree line",
      "tree-state round labels")

# title round label
apply("# Core-aspect register delta, proposal 319 (route (a), round 2)",
      "# Core-aspect register delta, proposal 319 (route (a), rounds 1-3)",
      "title round label")

# m6 header note
HDR_OLD = """Round-2 edits (m5, with F1/F3/F4): rows 3, 4 and 9 and the Flags block are updated so that
the register no longer inherits the round-1 hypothesis-class wording, the absolute "has no
candidate" claim, or the "inconsistency" characterisation. Rows 1, 2, 5-8 and 11 are
unchanged from round 1.
"""
HDR_NEW = """Round-2 edits (m5, with F1/F3/F4): rows 1, 3, 4 and 9 and the Flags block are updated so that
the register no longer inherits the round-1 hypothesis-class wording, the absolute "has no
candidate" claim, or the "inconsistency" characterisation. Rows 2, 5-8 and 11 are
unchanged from round 1. (Correction, m6: the round-2 header note claimed rows 1, 2, 5-8 and
11 were unchanged; row 1 in fact carries the F2 wording added at round 2 - "The assumption is
existential over fields; product-level consumption (appH:670(ii)) is what places it on a
class" - so row 1 is listed as a round-2 edit above. The round-1 register bytes were not
preserved when the register was first edited in place; the round-1 wording of row 1 is
recoverable only from the quotations in review-r1.md and the summary table in
proposal-r1.md.)

Round-3 edit (m6, this pass): header note corrected as above and this edit note added; no
register row is otherwise changed. Pre-edit sha256
f8c4d7fabbb0f0863880f50b5818edbbc16da81af18044194b2fb7d3befe3e69 (8826 bytes), preserved
byte-for-byte as core-register-319.pre-r3.md. The post-edit sha256 cannot be recorded inside
the file it hashes; it is recorded in proposal-r3.md ("Decisions Taken") and in
register_r3_hashes.txt.
"""
apply(HDR_OLD, HDR_NEW, "m6 header note")

if fails:
    print("REGISTER EDIT FAILURES:", fails)
    sys.exit(1)

out = text.encode("utf-8")
text.encode("ascii", "strict")  # fail if any non-ASCII crept in
assert b"\r" not in out, "CR found"
REG.write_bytes(out)
post_sha = hashlib.sha256(out).hexdigest()
print("PASS post-edit register sha256 %s (%d bytes)" % (post_sha, len(out)))

HASHES.write_text(
    "core-register-319.md pre-edit sha256 (round-2 state, preserved as "
    "core-register-319.pre-r3.md):\n  %s  %d bytes\n"
    "core-register-319.md post-edit sha256 (round-3 state, m6 header-note correction):\n"
    "  %s  %d bytes\n" % (pre_sha, len(pre), post_sha, len(out)),
    encoding="ascii", newline="\n")
print("WROTE", HASHES.name)