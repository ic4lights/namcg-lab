"""accounting_354_r1.py - script-accounting check for proposal 354.

Two questions a gatekeeper should be able to answer mechanically:

  Q1  Is every `.py` file in the proposal folder named somewhere in
      `proposal-r1.md`?  An unlisted script is an auditability defect even when the
      script itself is benign, because the reproduction pack then cannot be used to
      tell which artifacts are load-bearing.

  Q2  Is every `output_*.txt` / `*.out` record named in the proposal?  Same reason.

  Q3  Is the candidate `.tex` named?

  Q4  Is there any file in the folder that is none of the above?  `proposal-r1.md`
  itself is exempt.

Both are pure substring tests over the proposal text and the folder listing.  No
mathematics, no reads outside this folder.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
EXEMPT = {"proposal-r1.md"}
FAIL = []


def report(title, names, prop):
    print(f"=== {title} ===")
    for n in names:
        hit = n in prop
        print(f"  [{'OK ' if hit else 'FAIL'}] {n}")
        if not hit:
            FAIL.append(f"not named in proposal: {n}")
    print(f"  total: {len(names)}")


def main() -> int:
    prop = (HERE / "proposal-r1.md").read_text(encoding="utf-8")
    allfiles = sorted(p for p in HERE.iterdir() if p.is_file())
    pys = [p.name for p in allfiles if p.suffix == ".py"]
    recs = [p.name for p in allfiles
            if p.name.startswith("output_") or p.name.endswith(".out")]
    cand = [p.name for p in allfiles if p.name.startswith("ch17-spliced-")]

    report("Q1: every .py named in proposal-r1.md", pys, prop)
    report("Q2: every record named in proposal-r1.md", recs, prop)
    report("Q3: the candidate named in proposal-r1.md", cand, prop)

    print("=== Q4: no stray files in the folder ===")
    accounted = set(pys) | set(recs) | set(cand) | EXEMPT
    stray = sorted(p.name for p in allfiles if p.name not in accounted)
    print(f"  stray files: {stray if stray else 'NONE'}")
    for n in stray:
        FAIL.append(f"unaccounted file: {n}")

    print()
    print(f"ACCOUNTING FAILURES: {len(FAIL)}")
    for f in FAIL:
        print("  -", f)
    print("ACCOUNTING", "PASS" if not FAIL else "FAIL")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
