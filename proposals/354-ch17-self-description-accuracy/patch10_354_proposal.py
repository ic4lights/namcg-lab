"""patch10 for proposal 354 r1.

Completes the script accounting.  A check that every `.py` file in the proposal
folder is named somewhere in `proposal-r1.md` found three one-shot editors from
earlier drafting rounds that the table row did not list: `patch_354_proposal.py`,
`patch2_354_proposal.py`, `patch3_354_proposal.py`.  All of them, plus the new
`accounting_354_r1.py` and its record, are listed here so the reproduction pack
accounts for every file in the folder.

The record name is listed in the same patch, before the check is first run, so the
check does not fail on its own output file.
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

OLD = "| `patch4_`, `patch5_`, `patch6_354_proposal.py`, `patch5_354_cite_scripts.py` | One-shot editors"
if OLD not in TARGET.read_text(encoding="utf-8"):
    OLD = ("| `patch4_354_proposal.py`, `patch5_354_cite_scripts.py`, "
           "`patch6_354_proposal.py`, `patch7_354_proposal.py` | One-shot editors")
if OLD not in TARGET.read_text(encoding="utf-8"):
    OLD = ("| `patch4_354_proposal.py`, `patch5_354_cite_scripts.py`, "
           "`patch6_354_proposal.py`, `patch7_354_proposal.py`, "
           "`patch8_354_proposal.py`, `patch9_354_proposal.py` | One-shot editors")

NEW = ("| `patch_`, `patch2_`, `patch3_`, `patch4_`, `patch6_`, `patch7_`, `patch8_`, "
       "`patch9_`, `patch10_354_proposal.py`, `patch5_354_cite_scripts.py`, "
       "`accounting_354_r1.py` | One-shot editors and the accounting check | "
       "`output_accounting_354_r1.txt` |")


def main() -> None:
    raw = TARGET.read_bytes()
    sha_before = hashlib.sha1(raw).hexdigest()
    ob, nb = OLD.encode("utf-8"), NEW.encode("utf-8")
    n = raw.count(ob)
    assert n == 1, f"anchor count {n} != 1 (anchor started {OLD[:50]!r})"
    out = raw.replace(ob, nb)
    assert out != raw
    assert out.count(b"\r") == 0
    assert out.count(b"\n") == raw.count(b"\n")
    TARGET.write_bytes(out)
    print(f"patch10 OK  {sha_before[:12]} -> {hashlib.sha1(out).hexdigest()[:12]}")
    print(f"  bytes {len(raw)} -> {len(out)}  (+{len(out) - len(raw)})")


if __name__ == "__main__":
    main()
