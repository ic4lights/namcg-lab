"""patch7 for proposal 354 r1.

Fixes a garbled table cell written by patch6: the one-shot-editor row listed the
file names in a way that read as four malformed entries.  Replaced with an
explicit list of the four files.
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

OLD = "| `patch4_`, `patch5_`, `patch6_354_proposal.py`, `patch5_354_cite_scripts.py` | One-shot editors"
NEW = ("| `patch4_354_proposal.py`, `patch5_354_cite_scripts.py`, "
       "`patch6_354_proposal.py`, `patch7_354_proposal.py` | One-shot editors")


def main() -> None:
    raw = TARGET.read_bytes()
    sha_before = hashlib.sha1(raw).hexdigest()
    ob, nb = OLD.encode("utf-8"), NEW.encode("utf-8")
    n = raw.count(ob)
    assert n == 1, f"anchor count {n} != 1"
    out = raw.replace(ob, nb)
    assert out != raw
    assert out.count(b"\r") == 0
    assert out.count(b"\n") == raw.count(b"\n"), "line count must not change"
    TARGET.write_bytes(out)
    print(f"patch7 OK  {sha_before[:12]} -> {hashlib.sha1(out).hexdigest()[:12]}")
    print(f"  bytes {len(raw)} -> {len(out)}  (+{len(out) - len(raw)})")


if __name__ == "__main__":
    main()
