"""patch8 for proposal 354 r1.

Removes a brittle figure from the script table.  The table said `verify_354.out`
is "1281 lines"; on the final re-run the file is 2682 lines, because the
repository-wide scan now also hits this proposal, which quotes the strings it
searches for.  That is the same self-reference artifact already disclosed for the
repository-wide needle totals, so quoting a line count there was wrong twice over.
Replaced with a statement of the artifact and a pointer to the manuscript-restricted
figures, which do not move.  The replacement keeps both historical counts on the
record rather than deleting them.
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

OLD = "sha1/CRLF pins | `verify_354.out` (1281 lines) |"
NEW = ("sha1/CRLF pins | `verify_354.out`. **Its length is not an invariant**: 1281 "
       "lines on the first run, 2682 on the final run, because the repository-wide "
       "scan also hits this proposal, which quotes the strings it searches for. Use "
       "the manuscript-restricted figures in the reproduction pack, not the line "
       "count. |")

STALE_CELL = "`verify_354.out` (1281 lines)"


def main() -> None:
    raw = TARGET.read_bytes()
    sha_before = hashlib.sha1(raw).hexdigest()
    ob, nb = OLD.encode("utf-8"), NEW.encode("utf-8")
    n = raw.count(ob)
    assert n == 1, f"anchor count {n} != 1"
    out = raw.replace(ob, nb)
    assert out != raw
    text = out.decode("utf-8")
    assert STALE_CELL not in text, "stale table cell survived"
    assert text.count("2682") == 1, "replacement not applied exactly once"
    assert out.count(b"\r") == 0, "CR introduced into an LF file"
    assert out.count(b"\n") == raw.count(b"\n"), "line count must not change"
    TARGET.write_bytes(out)
    print(f"patch8 OK  {sha_before[:12]} -> {hashlib.sha1(out).hexdigest()[:12]}")
    print(f"  bytes {len(raw)} -> {len(out)}  (+{len(out) - len(raw)})")


if __name__ == "__main__":
    main()
