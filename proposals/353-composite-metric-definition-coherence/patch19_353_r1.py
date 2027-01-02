"""patch19_353_r1.py - SPENT one-shot correction to proposal-r1.md (proposal 353, round 1).

Four stalenesses found by re-running the reproduction pack after patch17/patch18 changed the
audit's citation and control counts:

  AA1  the unpinned-captures note quoted the audit's direct-output sha1 and the two wrapped
       capture hashes measured BEFORE that resync. The byte length is unchanged (989 B direct,
       1017 B wrapped) because 77->79 and 154->158 are same-width substitutions, so a byte-count
       check could not have caught this; only a re-run shows it. The footer split quoted as
       "five runs / three runs" is also from the earlier batch; the shipped capture records
       four / four. Replaced with the shipped values and explicitly labelled as clock readings
       rather than invariants, which is what tworun_353_r1.py exists to establish.
  AA2  patch15's bullet said "this patch". patch15 is spent; the self-reference went stale the
       moment patch16 was written. Removed.
  AA3  the spent-script list stopped at patch15. patch16, patch17, patch18 and patch19 are added.
  AA4  "a dozen spent scripts" is wrong and is a number that moves with every patch. Made
       count-free, following the same decision patch12's Y2 took for the spent-script wording.

No edit touches a citation, a fenced expected-output block, a section marker, or any manuscript
file. Re-run of pins_353_r1.py is required afterwards (it is regenerated last).
"""
import ast
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

EMDASH = "\u2014"

# ---------------------------------------------------------------- AA1
AA1_OLD = (
    "clock reading. Over N=8 back-to-back runs of `audit_353_r1.py` through the wrapper: the\n"
    "audit's own output, run directly, is byte-identical every time (989 B, sha1 `2b3daf38...`);\n"
    "the footer-stripped wrapped output equals those bytes exactly on all eight runs; one\n"
    "`AUDIT-353 PASS` line is common to all eight and to the direct runs; and every differing line\n"
    "across all pairs is a footer line. Yet the wrapped captures take **two** distinct sha1 values,\n"
    "`e52e9bb0...` and `add8a2cce...`, because the footer read `wall=0.2s` on five runs and\n"
    "`wall=0.3s` on three. Same checked content, two hashes. A pin on a wrapped capture is therefore\n"
    "not a re-runnable invariant, and a gatekeeper who re-ran the pack would see a mismatch that\n"
    "means nothing.\n"
)
AA1_NEW = (
    "clock reading. Over N=8 back-to-back runs of `audit_353_r1.py` through the wrapper, the values\n"
    "recorded in the shipped `out-r1-tworun.txt`: the audit's own output, run directly, is\n"
    "byte-identical every time (989 B, sha1 `3970e626...`); the footer-stripped wrapped output\n"
    "equals those bytes exactly on all eight runs; one `AUDIT-353 PASS` line is common to all eight\n"
    "and to the direct runs; and every differing line across all pairs is a footer line. Yet the\n"
    "wrapped captures take **two** distinct sha1 values, `9e79498d...` and `d55f95e9...`, because\n"
    "the footer read `wall=0.3s` on four of the eight runs and `wall=0.2s` on the other four. Same\n"
    "checked content, two hashes. A pin on a wrapped capture is therefore not a re-runnable\n"
    "invariant, and a gatekeeper who re-ran the pack would see a mismatch that means nothing. Those\n"
    "four hashes, the two footer widths and the four/four split are readings from that one capture\n"
    "and not invariants: they will differ on a re-run, and so may even the number of distinct\n"
    "footer widths. What a re-run must reproduce is the three `(a)`, `(b)`, `(c)` lines and the\n"
    "`TWORUN-353 PASS` line, and those are the only values step 0 of the reproduction pack quotes.\n"
)

# ---------------------------------------------------------------- AA2
AA2_OLD = "- `patch15_353_r1.py` " + EMDASH + " this patch: records the pins-capture self-reference and why the pins\n"
AA2_NEW = "- `patch15_353_r1.py` " + EMDASH + " records the pins-capture self-reference and why the pins\n"

# ---------------------------------------------------------------- AA3
AA3_OLD = "  completes the spent-script list.\n"
AA3_NEW = (
    "  completes the spent-script list.\n"
    + "- `patch16_353_r1.py` " + EMDASH + " added five rows to \"Capped or dropped runs\" (the tworun\n"
    "  first draft at rc=1, the two pins runs at rc=1, the dropped `out-r1-pins.txt`, and\n"
    "  patch11's rc=1) and made reproduction-pack step 5 quote all five printed lines, including\n"
    "  `scratch removed: False`.\n"
    + "- `patch17_353_r1.py` " + EMDASH + " recorded residual R10, the `compile_cert` scratch-root leak\n"
    "  in `scripts/payload_kit.py`, with two mandated-form citations into the kit; corrected an\n"
    "  overclaim about what that leak does; and resynced the citation and control counts\n"
    "  77 -> 79 and 154 -> 158 after those two citations were added.\n"
    + "- `patch18_353_r1.py` " + EMDASH + " added the gatekeeper-facing bullet recording that two\n"
    "  citations point into shared tooling and that R10 proposes changing it. Its first attempt\n"
    "  matched zero anchors because it assumed four-space indentation where the live file carries\n"
    "  two; both the anchor and the replacement were re-specified and re-applied.\n"
    + "- `patch19_353_r1.py` " + EMDASH + " replaced the audit and wrapped-capture hashes quoted in the\n"
    "  unpinned-captures note with the values in the shipped `out-r1-tworun.txt`, and stated that\n"
    "  those values are clock readings rather than invariants; removed patch15's stale \"this patch\"\n"
    "  self-reference; completed the spent-script list through patch18; and made the spent-script\n"
    "  count count-free. A byte-count check could not have caught AA1: 77 -> 79 and 154 -> 158 are\n"
    "  same-width substitutions, so the capture stayed at 1017 bytes while its sha1 moved.\n"
)

# ---------------------------------------------------------------- AA4
AA4_OLD = (
    "Two lessons are recorded because they are why this folder carries a dozen spent scripts. "
    "First, a\n"
)
AA4_NEW = (
    "Two lessons are recorded because they are why this folder carries so many spent scripts. "
    "First, a\n"
)

EDITS = [("AA1", AA1_OLD, AA1_NEW), ("AA2", AA2_OLD, AA2_NEW),
         ("AA3", AA3_OLD, AA3_NEW), ("AA4", AA4_OLD, AA4_NEW)]


def main():
    pre = TARGET.read_bytes()
    pre_sha = hashlib.sha1(pre).hexdigest()
    assert b"\r\n" not in pre, "proposal-r1.md must stay LF"

    t = pre.decode("utf-8")
    for name, old, new in EDITS:
        n = t.count(old)
        if n != 1:
            print("FAIL %s: anchor matched %d times, expected exactly 1" % (name, n))
            return 1
        if new in t:
            print("FAIL %s: replacement already present (idempotence trap)" % name)
            return 1

    out = t
    for name, old, new in EDITS:
        out = out.replace(old, new, 1)

    # post-checks, scoped so a match elsewhere cannot mask a miss here
    for name, old, new in EDITS:
        assert out.count(new) >= 1, name
        assert old not in out or name == "AA3", "%s: old text survived" % name
    assert b"\r\n" not in out.encode("utf-8"), "CRLF introduced"
    assert out.count("\n## ") == 13, "section count moved: %d" % out.count("\n## ")
    for stale in ("2b3daf38", "e52e9bb0", "add8a2cce", "a dozen spent", "this patch: records"):
        assert stale not in out, "stale token survived: %s" % stale
    for live in ("3970e626", "9e79498d", "d55f95e9", "patch19_353_r1.py"):
        assert live in out, "expected token missing: %s" % live
    for inv in ("175/175 citations OK", "86 shorthand tokens covered"):
        assert inv in out, "positive invariant lost: %s" % inv

    b = out.encode("utf-8")
    TARGET.write_bytes(b)
    print("PATCH19-353 OK")
    print("  pre  %d bytes  sha1 %s" % (len(pre), pre_sha))
    print("  post %d bytes  sha1 %s  (delta %+d)"
          % (len(b), hashlib.sha1(b).hexdigest(), len(b) - len(pre)))
    print("  edits applied: " + ", ".join(n for n, _, _ in EDITS))
    print("  next: re-run verify_353_r1.py, audit_353_r1.py, then pins_353_r1.py LAST")
    return 0


if __name__ == "__main__":
    ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    sys.exit(main())