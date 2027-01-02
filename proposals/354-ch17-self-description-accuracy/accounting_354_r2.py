"""accounting_354_r2.py - script-accounting check for proposal 354, round 2.

Supersedes accounting_354_r1.py, which is r1-scoped BY DESIGN: it reads
proposal-r1.md as the sole proposal text, so after round 2 adds files to the folder it
reports those files as unaccounted. That is an artefact of the round structure, not a
regression, and accounting_354_r1.py is left untouched so the r1 record stands.

Q1  Every `.py` in the folder is named in proposal-r1.md OR proposal-r2.md.
Q2  Every `output_*` / `*.out` record is named in one of them.
Q3  The candidate `ch17-spliced-*.tex` is named.
Q4  No stray files. Exempt: the three .md documents.
Q5  proposal-r1.md and review-r1.md still hash to their round-1 pins (the hard
    constraint that r1 survives byte-identical).

Pure substring and hash tests. No mathematics. Reads nothing outside this folder
except the two hashes, which are of files inside this folder.
"""
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
EXEMPT = {"proposal-r1.md", "proposal-r2.md", "review-r1.md"}
PINS = {
    "proposal-r1.md": ("0582f4e04b0c95ed4a384b667791b3b9a3476139", 48384),
    "review-r1.md": ("6d9c3cc97f50955ad833a3635e9452008c01c2aa", 32222),
}
FAIL = []


def report(title, names):
    print("=== %s ===" % title)
    for n in names:
        where = []
        for prop in ("proposal-r1.md", "proposal-r2.md"):
            if n in (HERE / prop).read_text(encoding="utf-8"):
                where.append(prop)
        hit = bool(where)
        print("  [%s] %-46s %s" % ("OK " if hit else "FAIL", n,
                                    "+".join(where) if where else "NOT NAMED"))
        if not hit:
            FAIL.append("not named in either proposal: %s" % n)
    print("  total: %d" % len(names))


def main():
    allfiles = sorted(p for p in HERE.iterdir() if p.is_file())
    pys = [p.name for p in allfiles if p.suffix == ".py"]
    recs = [p.name for p in allfiles
            if p.name.startswith("output_") or p.name.endswith(".out")]
    cand = [p.name for p in allfiles if p.name.startswith("ch17-spliced-")]

    report("Q1: every .py named in proposal-r1.md or proposal-r2.md", pys)
    report("Q2: every record named", recs)
    report("Q3: the candidate named", cand)

    print("=== Q4: no stray files in the folder ===")
    accounted = set(pys) | set(recs) | set(cand) | EXEMPT
    stray = sorted(p.name for p in allfiles if p.name not in accounted)
    print("  stray files: %s" % (stray if stray else "NONE"))
    for n in stray:
        FAIL.append("unaccounted file: %s" % n)

    print("=== Q5: round-1 documents still byte-identical ===")
    for name, (want_sha, want_len) in sorted(PINS.items()):
        b = (HERE / name).read_bytes()
        got = hashlib.sha1(b).hexdigest()
        ok = got == want_sha and len(b) == want_len
        print("  [%s] %-18s %d B sha1 %s" % ("OK " if ok else "FAIL", name,
                                              len(b), got))
        if not ok:
            FAIL.append("%s changed: %d B / %s (pin %d B / %s)"
                        % (name, len(b), got, want_len, want_sha))

    print()
    print("ACCOUNTING FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  -", f)
    print("ACCOUNTING", "PASS" if not FAIL else "FAIL")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())