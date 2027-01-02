"""patch20_353_r1.py - SPENT one-shot correction to proposal-r1.md (proposal 353, round 1).

BB1  patch19's AA1 quoted a footer SPLIT ("wall=0.3s on four of the eight runs and wall=0.2s on
     the other four") taken from the tworun batch that ran before AA1 was written. Re-running
     tworun_353_r1.py after patch19 produced the same two sha1 values but a 7/1 split, so the
     quoted split was stale within one round. This is the same defect AA1 existed to fix, one
     level up: a clock reading quoted as though it were a property of the test.

     The fix is not to re-quote a new split. Any split is a reading from one batch. The sentence
     now states only what is batch-independent - the footer width differed, so identical checked
     content yielded two hashes - and says explicitly that the split itself can change, including
     to a single width, which is the case reproduction-pack step 0 already warns about.

BB2  records patch19 and patch20 in the spent-script list.

No citation, fenced expected-output block, section marker or manuscript file is touched.
Re-run pins_353_r1.py afterwards; it is regenerated last.
"""
import ast
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"
EMDASH = "\u2014"

BB1_OLD = (
    "wrapped captures take **two** distinct sha1 values, `9e79498d...` and `d55f95e9...`, because\n"
    "the footer read `wall=0.3s` on four of the eight runs and `wall=0.2s` on the other four. Same\n"
    "checked content, two hashes. A pin on a wrapped capture is therefore not a re-runnable\n"
    "invariant, and a gatekeeper who re-ran the pack would see a mismatch that means nothing. Those\n"
    "four hashes, the two footer widths and the four/four split are readings from that one capture\n"
    "and not invariants: they will differ on a re-run, and so may even the number of distinct\n"
    "footer widths. What a re-run must reproduce is the three `(a)`, `(b)`, `(c)` lines and the\n"
    "`TWORUN-353 PASS` line, and those are the only values step 0 of the reproduction pack quotes.\n"
)
BB1_NEW = (
    "wrapped captures take **two** distinct sha1 values, `9e79498d...` and `d55f95e9...`, because\n"
    "the footer width differed between runs of that batch. Same checked content, two hashes. A pin\n"
    "on a wrapped capture is therefore not a re-runnable invariant, and a gatekeeper who re-ran the\n"
    "pack would see a mismatch that means nothing. Those hashes, the footer widths and the split\n"
    "between them are readings from one batch, not invariants: a re-run can split them differently,\n"
    "and may print a single footer width, in which case the wrapped captures would collapse to one\n"
    "hash while the pin stayed no safer. What a re-run must reproduce is the three `(a)`, `(b)`,\n"
    "`(c)` lines and the `TWORUN-353 PASS` line, and those are the only values step 0 of the\n"
    "reproduction pack quotes.\n"
)

BB2_OLD = (
    "  same-width substitutions, so the capture stayed at 1017 bytes while its sha1 moved.\n"
)
BB2_NEW = (
    "  same-width substitutions, so the capture stayed at 1017 bytes while its sha1 moved.\n"
    + "- `patch20_353_r1.py` " + EMDASH + " removed a footer split that patch19 had just quoted. The\n"
    "  split is a reading from one batch: re-running `tworun_353_r1.py` after patch19 gave the same\n"
    "  two sha1 values under a different split, so the number patch19 wrote was stale within the\n"
    "  same round. The note now claims only what is batch-independent, and names the single-width\n"
    "  case that reproduction-pack step 0 already warns about. Quoting a clock reading is the same\n"
    "  error at one level up, which is why the fix deletes the number instead of updating it.\n"
)

EDITS = [("BB1", BB1_OLD, BB1_NEW), ("BB2", BB2_OLD, BB2_NEW)]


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

    out = t
    for name, old, new in EDITS:
        out = out.replace(old, new, 1)

    for name, old, new in EDITS:
        assert out.count(new) == 1, "%s: replacement count" % name
        if name != "BB2":
            assert old not in out, "%s: old text survived" % name
    assert b"\r\n" not in out.encode("utf-8"), "CRLF introduced"
    assert out.count("\n## ") == 13, "section count moved: %d" % out.count("\n## ")
    for stale in ("four of the eight", "four/four", "wall=0.3s` on four"):
        assert stale not in out, "stale split survived: %s" % stale
    for live in ("3970e626", "9e79498d", "d55f95e9", "patch20_353_r1.py",
                 "single footer width", "batch-independent"):
        assert live in out, "expected token missing: %s" % live
    for inv in ("175/175 citations OK", "86 shorthand tokens covered",
                "175/175 exact substring matches", "175 (path, line) pairs"):
        assert inv in out, "positive invariant lost: %s" % inv

    b = out.encode("utf-8")
    TARGET.write_bytes(b)
    print("PATCH20-353 OK")
    print("  pre  %d bytes  sha1 %s" % (len(pre), pre_sha))
    print("  post %d bytes  sha1 %s  (delta %+d)"
          % (len(b), hashlib.sha1(b).hexdigest(), len(b) - len(pre)))
    print("  edits applied: " + ", ".join(n for n, _, _ in EDITS))
    print("  next: verify_353_r1.py, audit_353_r1.py, tworun_353_r1.py, then pins_353_r1.py LAST")
    return 0


if __name__ == "__main__":
    ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    sys.exit(main())