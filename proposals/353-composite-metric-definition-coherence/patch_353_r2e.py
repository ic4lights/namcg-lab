#!/usr/bin/env python3
"""Close out the round-2 script ledger: name `patch_353_r2d.py` and disclose its run.

`patch_353_r2c.py` was the last sync written before the pack finished running, so the spent-script
row and the capped-or-dropped table did not yet name `patch_353_r2d.py`. Both are updated here by
exactly-once anchor. The new capped-runs row states why the resync existed: the proposal quoted a
stale shorthand count, and a proposal that quotes a stale count is the same defect as one that
quotes an unmeasured count, which is what finding F1 was about.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch_353_r2e.py
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R2 = os.path.join(HERE, "proposal-r2.md")


def find1(lines, pred, what):
    hits = [i for i, l in enumerate(lines) if pred(l)]
    assert len(hits) == 1, ("anchor not unique", what, len(hits))
    return hits[0]


def main():
    sys.dont_write_bytecode = True
    with open(R2, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    assert "\r" not in text
    lines = text.split("\n")
    print("proposal-r2.md before: %d B, sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))

    i = find1(lines, lambda s: s.startswith("| `patch_353_r2.py`, `patch_353_r2b.py`, "
                                            "`patch_353_r2c.py` | spent |"),
              "spent row")
    lines[i] = ("| `patch_353_r2.py`, `patch_353_r2b.py`, `patch_353_r2c.py`, "
                "`patch_353_r2d.py`, `patch_353_r2e.py` | spent | spent |")
    print("1. spent-script row now names all five round-2 patch scripts")

    i = find1(lines, lambda s: s.startswith("| `patch_353_r2c.py` |"), "r2c capped row")
    add = [
        "| `patch_353_r2d.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch_353_r2d.py` | 120 s | rc=0, wall 0.2 s. Resynced the six count strings this proposal quotes about itself to freshly measured values, using the audit's own regexes, and asserted a fixed point. It found the shorthand count stale at 99 against a measured 101, because the `patch_353_r2.py` runs 1-4 row above names two manuscript lines. Recorded because a proposal that quotes a stale count is the same defect as one that quotes an unmeasured count, which is what finding F1 was about |",
        "| `patch_353_r2e.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch_353_r2e.py` | 120 s | rc=0 if this row is present: the row is written by the run it describes, so its presence in the table is the evidence and nothing stronger is claimed. It names `patch_353_r2d.py` in the spent row and discloses that run above |",
    ]
    lines[i + 1:i + 1] = add
    print("2. capped-or-dropped table gained %d rows" % len(add))

    out = "\n".join(lines)
    assert "\r" not in out
    blob = out.encode("utf-8")
    with open(R2, "wb") as fh:
        fh.write(blob)
    print("proposal-r2.md after: %d B, %d lines, sha1 %s"
          % (len(blob), len(lines), hashlib.sha1(blob).hexdigest()))
    print("PATCH-353-R2E OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())