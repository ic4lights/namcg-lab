"""patch12 for proposal 354 r1.  FINAL patch.

Three jobs:

  J1  add `accounting_354_r1.py` to the reproduction pack (it was in the script
      table but had no re-run command);
  J2  record its verdict among the expected invariant outputs, quoting no file
      counts (adding a patch changes the count of `.py` files, so any count written
      here would be stale the moment this patch lands - the tally lives in
      `output_accounting_354_r1.txt`);
  J3  add this file to the one-shot-editor list, so that the accounting check
      (`accounting_354_r1.py`, which requires every `.py` in the folder to be named
      in the proposal) passes after this patch instead of failing on it.

J3 closes the regress: no further patch is added after this one.
"""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

JOBS = [
    (
        "python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/consistency_354_r1.py\n```\n",
        "python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/consistency_354_r1.py\n"
        "python scripts/run_capped.py --timeout 120 -- python -I proposals/354-ch17-self-description-accuracy/accounting_354_r1.py\n"
        "```\n",
    ),
    (
        "- `consistency_354_r1.py`: 92 `[OK ]` lines, `CONSISTENCY FAILURES: 0`, `CONSISTENCY PASS`.",
        "- `accounting_354_r1.py`: `ACCOUNTING FAILURES: 0` and `ACCOUNTING PASS`, with "
        "`stray files: NONE`. It checks that every `.py` in this folder, every saved "
        "record, and the candidate are named in this proposal, so the reproduction pack "
        "accounts for the whole folder. It is the check that found the two table "
        "defects described in the script table; both are fixed and it now passes. It is "
        "re-runnable and reads nothing outside this folder. Its per-file tally is in "
        "`output_accounting_354_r1.txt` and is deliberately not quoted here.\n"
        "- `consistency_354_r1.py`: 92 `[OK ]` lines, `CONSISTENCY FAILURES: 0`, `CONSISTENCY PASS`.",
    ),
    (
        "`patch11_354_proposal.py`, `accounting_354_r1.py` |",
        "`patch11_354_proposal.py`, `patch12_354_proposal.py`, `accounting_354_r1.py` |",
    ),
]


def main() -> None:
    raw = TARGET.read_bytes()
    sha_before = hashlib.sha1(raw).hexdigest()
    out = raw
    for i, (old, new) in enumerate(JOBS, 1):
        ob, nb = old.encode("utf-8"), new.encode("utf-8")
        n = out.count(ob)
        assert n == 1, f"job {i}: anchor count {n} != 1"
        out = out.replace(ob, nb)
    assert out != raw
    assert out.count(b"\r") == 0
    assert out.count(b"\n") - raw.count(b"\n") == sum(
        new.count("\n") - old.count("\n") for old, new in JOBS)
    TARGET.write_bytes(out)
    print(f"patch12 OK  {sha_before[:12]} -> {hashlib.sha1(out).hexdigest()[:12]}")
    print(f"  bytes {len(raw)} -> {len(out)}  (+{len(out) - len(raw)})")


if __name__ == "__main__":
    main()
