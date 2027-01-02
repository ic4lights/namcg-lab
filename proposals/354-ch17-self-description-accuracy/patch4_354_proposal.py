"""patch4 for proposal 354 r1.

Adds one measured paragraph to the right-margin discussion.  Two facts that the
gatekeeper would otherwise have to re-derive, both measured here:

  (1) the source-line-length profile moves PRE 16 -> POST 17 lines above 72 B;
  (2) comparing long lines BY CONTENT, exactly one line is new - POST L809 at
      74 B, against PRE L808 at 62 B, i.e. exactly Edit 2's +12 B.  The other
      three entries in the POST long-line list are PRE L695/L697/L769 shifted by
      the +1 line Edit 1 inserts, which a line-number comparison misreads as
      three new long lines.

The proposal file is LF (0 CRLF), matching patches 1-3.  Anchor asserted exactly
once.
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

ANCHOR = (
    "The single Overfull \\hbox is pre-existing and identical in both runs; the correction\n"
    "adds nothing above the 2pt fail threshold, satisfying the right-margin directive.\n"
)
ADD = (
    "\n"
    "The source-line-length profile also moves, and the movement is measured rather\n"
    "than inferred. `gen_354_r1.py` reports PRE `lines>72 = 16` and POST\n"
    "`lines>72 = 17`. Comparing long lines **by content** rather than by line number,\n"
    "exactly one line is new: POST L809, 74 B,\n"
    "`the RAR, simple MOND, and baryons-only. None of the appendices named above`,\n"
    "against PRE L808, 62 B,\n"
    "`the RAR, simple MOND, and baryons-only. None of the appendices` - a difference of\n"
    "exactly the +12 B of Edit 2. The other three entries a naive line-number\n"
    "comparison would flag (POST L696, L698, L770) are PRE L695, L697 and L769 shifted\n"
    "by the one line Edit 1 inserts; byte-comparing those pairs confirms they are\n"
    "identical. A 74 B source line is not a margin breach: the table above measures the\n"
    "rendered boxes, and the maximum is 0.245 pt in both runs.\n"
)


def main() -> None:
    raw = TARGET.read_bytes()
    sha_before = hashlib.sha1(raw).hexdigest()
    n = raw.count(ANCHOR.encode("utf-8"))
    assert n == 1, f"anchor count {n} != 1"
    out = raw.replace(ANCHOR.encode("utf-8"), ANCHOR.encode("utf-8") + ADD.encode("utf-8"))
    assert out != raw, "no change produced"
    assert out.count(b"\r\n") == 0, "CRLF introduced into an LF file"
    assert out.count(b"\n") - raw.count(b"\n") == ADD.count("\n"), "LF accounting"
    TARGET.write_bytes(out)
    print(f"patch4 OK  {sha_before} -> {hashlib.sha1(out).hexdigest()}")
    print(f"  bytes {len(raw)} -> {len(out)}  (+{len(out) - len(raw)})")


if __name__ == "__main__":
    main()
