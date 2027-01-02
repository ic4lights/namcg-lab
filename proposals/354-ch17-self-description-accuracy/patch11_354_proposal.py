"""patch11 for proposal 354 r1.

Two defects in the table, both found by accounting_354_r1.py:

  D1  patch10 replaced only the FIRST cell of the one-shot-editor row, leaving the
      original row's trailing cells dangling.  The result is a 5-cell row in a
      3-column table.  Fixed by replacing the whole line.

  D2  Four saved records were not named anywhere in the proposal, so the
      accounting check flagged them: output_cites_354_r1_console.txt,
      output_cites2_354_r1_console.txt, output_postcheck_354_r1_console.txt and
      verify_354_console.out.  These are the stdout captures kept alongside the
      records the scripts write themselves; they carry the kit's `payload guards`
      and `CTRL-FIRED` lines, which the scripts' own output files do not.  Added
      as a row.

The whole-line replacement asserts the old line occurs exactly once and that the
result has exactly three cells.
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

OLD_LINE = (
    "| `patch_`, `patch2_`, `patch3_`, `patch4_`, `patch6_`, `patch7_`, `patch8_`, "
    "`patch9_`, `patch10_354_proposal.py`, `patch5_354_cite_scripts.py`, "
    "`accounting_354_r1.py` | One-shot editors and the accounting check | "
    "`output_accounting_354_r1.txt` | applied to this proposal and to the two "
    "citation scripts. **Not re-runnable by design**: each asserts its anchor occurs "
    "exactly once, so a second run raises `AssertionError` instead of double-applying "
    "| (no output file; each printed its sha1 transition) |\n"
)

NEW_LINES = (
    "| `patch_354_proposal.py`, `patch2_354_proposal.py`, `patch3_354_proposal.py`, "
    "`patch4_354_proposal.py`, `patch5_354_cite_scripts.py`, `patch6_354_proposal.py`, "
    "`patch7_354_proposal.py`, `patch8_354_proposal.py`, `patch9_354_proposal.py`, "
    "`patch10_354_proposal.py`, `patch11_354_proposal.py`, `accounting_354_r1.py` | "
    "One-shot editors and the accounting check. **The editors are not re-runnable by "
    "design**: each asserts its anchor occurs exactly once, so a second run raises "
    "`AssertionError` instead of double-applying. `accounting_354_r1.py` is "
    "re-runnable and is the check that found D1 and D2 | "
    "`output_accounting_354_r1.txt` |\n"
    "| (stdout captures) | The stdout of `gen_354_r1.py`, `postcheck_354_r1.py`, "
    "`cites_354_r1.py` and `cites2_354_r1.py`, kept alongside the records those "
    "scripts write themselves. They carry the kit's `payload guards: CLEAN` and the "
    "40 `CTRL-FIRED` lines and the citation verdicts, which the scripts' own output "
    "files do not | `output_gen_354_r1_console.txt`, "
    "`output_postcheck_354_r1_console.txt`, `output_cites_354_r1_console.txt`, "
    "`output_cites2_354_r1_console.txt`, `verify_354_console.out` |\n"
)


def main() -> None:
    raw = TARGET.read_bytes()
    sha_before = hashlib.sha1(raw).hexdigest()
    ob, nb = OLD_LINE.encode("utf-8"), NEW_LINES.encode("utf-8")
    n = raw.count(ob)
    assert n == 1, f"anchor count {n} != 1"
    out = raw.replace(ob, nb)
    assert out != raw
    text = out.decode("utf-8")
    for line in NEW_LINES.splitlines():
        if line.startswith("|"):
            assert line.count("|") == 4, f"row is not 3-column: {line[:70]!r}"
    assert out.count(b"\r") == 0
    assert out.count(b"\n") == raw.count(b"\n") + 1, "exactly one line added"
    TARGET.write_bytes(out)
    print(f"patch11 OK  {sha_before[:12]} -> {hashlib.sha1(out).hexdigest()[:12]}")
    print(f"  bytes {len(raw)} -> {len(out)}  (+{len(out) - len(raw)})")


if __name__ == "__main__":
    main()
