"""patch9 for proposal 354 r1.

Lists patch8 in the one-shot-editor table row so that every script present in the
proposal folder is accounted for in the reproduction pack.  An unlisted script in
the folder is an auditability defect even when the script itself is benign.
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

OLD = "`patch6_354_proposal.py`, `patch7_354_proposal.py` | One-shot editors"
NEW = ("`patch6_354_proposal.py`, `patch7_354_proposal.py`, "
       "`patch8_354_proposal.py`, `patch9_354_proposal.py` | One-shot editors")


def main() -> None:
    raw = TARGET.read_bytes()
    sha_before = hashlib.sha1(raw).hexdigest()
    ob, nb = OLD.encode("utf-8"), NEW.encode("utf-8")
    n = raw.count(ob)
    assert n == 1, f"anchor count {n} != 1"
    out = raw.replace(ob, nb)
    assert out != raw
    assert out.count(b"\r") == 0
    assert out.count(b"\n") == raw.count(b"\n")
    TARGET.write_bytes(out)
    print(f"patch9 OK  {sha_before[:12]} -> {hashlib.sha1(out).hexdigest()[:12]}")
    print(f"  bytes {len(raw)} -> {len(out)}  (+{len(out) - len(raw)})")


if __name__ == "__main__":
    main()
