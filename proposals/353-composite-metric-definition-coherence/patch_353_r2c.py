#!/usr/bin/env python3
"""Final sync of proposal-r2.md with what round 2 actually ran.

`patch_353_r2.py` and `patch_353_r2b.py` wrote the proposal before the whole pack had been run.
Three things are only known now and are recorded here, by exactly-once anchor:

  * the round-2 capture list gains `out-r2-audit-r1.txt`, because round 2 re-runs the ROUND-1
    audit as well (proposal-r1.md survives untouched and is still a reviewed artefact);
  * the reproduction pack gains step 3a for that re-run, with its verbatim expected line;
  * the "Capped or dropped runs" table gains the four failed `patch_353_r2.py` runs, the two
    sync runs, and the round-2 measurement of residual R10 / finding F4: the certificate run left
    `%TEMP%\\namcg353-cert-r1` present with 0 entries, exactly as R10 predicts, and it was removed
    by hand afterwards with `%TEMP%\\namcg353*` re-measured empty.

The F4 row of the change-log table is made concrete at the same time, because "records the same
outcome" is not a measurement.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch_353_r2c.py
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
    print("proposal-r2.md before: %d B, %d lines, sha1 %s"
          % (len(raw), len(lines), hashlib.sha1(raw).hexdigest()))

    # ---- 1. capture list row
    i = find1(lines, lambda s: s.startswith("| `out-r2-census.txt`, `out-r2-patch.txt`"),
              "capture list row")
    lines[i] = ("| `out-r2-census.txt`, `out-r2-patch.txt`, `out-r2-verify.txt`, "
                "`out-r2-audit.txt`, `out-r2-audit-r1.txt`, `out-r2-cert.txt` | not pinned | "
                "not pinned - the `run_capped` footer is a clock reading (see below) |")
    print("1. capture list row updated")

    # ---- 2. spent-script row
    i = find1(lines, lambda s: s.startswith("| `patch_353_r2.py`, `patch_353_r2b.py` | spent |"),
              "spent row")
    lines[i] = ("| `patch_353_r2.py`, `patch_353_r2b.py`, `patch_353_r2c.py` | spent | spent |")
    print("2. spent-script row updated")

    # ---- 3. capped-or-dropped rows
    i = find1(lines, lambda s: s.startswith("| `patch_353_r2.py` | `python -I scripts/run_capped.py"),
              "patch r2 capped row")
    add = [
        "| `patch_353_r2.py`, runs 1-4 | `python -I scripts/run_capped.py --timeout 280 -- python -I .../patch_353_r2.py` | 280 s | **four rc=1 runs, all script defects, all before any write**: (1) `cite()` had no suffix spec, so the two manuscript lines carrying an ASCII apostrophe (ch04 L285, ch09 L399) tripped its own guard; (2) the shorthand-bullet scan compared a `.strip()`ed line against a string with leading spaces and ran off the end of the line list; (3) the author-decision scan looked for \"which is not recommended.\" where the round-1 line reads \"which is why it is not recommended.\"; (4) the payload-invariant guard FIRED, because the check itself used the wrong bound - it compared the span from `## Proposed changes` to `## Decisions Taken` rather than to `## Verification scripts`. Run 4 is the guard working on a bad check, and it is recorded here because a guard that has never fired is the vacuous-guard class this folder has hit four times. Run 5: rc=0, wall 0.3 s |",
        "| `patch_353_r2b.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch_353_r2b.py` | 120 s | rc=0, wall 0.2 s. Syncs the shipped-script row for `audit_353_r2.py` and the two step-3 lines that quote its output, after pass (F) changed from \"banned strings absent\" to \"every occurrence framed\" and the pass (E) controls were retagged `CTRL-EXPECTED` |",
        "| `patch_353_r2c.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch_353_r2c.py` | 120 s | rc=0. Adds the `out-r2-audit-r1.txt` capture entry, step 3a, and the R10/F4 measurement below |",
        "| step 4 (certificate), round 2 | `python -I scripts/run_capped.py --timeout 580 -- python -I .../cert_353_r1.py` | 580 s | rc=0, wall 20.8 s; every invariant line identical to round 1 (`out-r2-cert.txt` against `out-r1-cert.txt`). Left `%TEMP%\\namcg353-cert-r1` present with 0 entries, exactly as R10 predicts and as the gatekeeper's F4 reports; removed by hand afterwards, and `%TEMP%\\namcg353*` re-measured empty as one of the last actions of this round |",
    ]
    lines[i + 1:i + 1] = add
    print("3. capped-or-dropped table gained %d round-2 rows" % len(add))

    # ---- 4. F4 change-log row made concrete
    i = find1(lines, lambda s: s.startswith("| F4 | disclosure |"), "F4 change-log row")
    old = "Round 2 re-ran step 4 and records the same outcome |"
    new = ("Round 2 re-ran step 4 and measured it: the directory was present with 0 entries "
           "afterwards and was removed by hand, `%TEMP%\\namcg353*` re-measured empty (under "
           "\"Capped or dropped runs\") |")
    assert lines[i].count(old) == 1, lines[i][-200:]
    lines[i] = lines[i].replace(old, new)
    print("4. F4 change-log row made concrete")

    # ---- 5. step 3a in the reproduction pack
    i = find1(lines, lambda s: s.startswith("**4. Compile certificate**"), "step 4 heading")
    add = [
        "**3a. Round-1 citation audit, re-run** - `proposal-r1.md` survives untouched and is still a",
        "reviewed artefact, so round 2 re-runs its audit rather than assuming it still holds. The",
        "two audits share no target.",
        "",
        "```",
        "python -I proposals/353-composite-metric-definition-coherence/audit_353_r1.py",
        "```",
        "",
        "Expected invariant output (exit 0), final line verbatim:",
        "```",
        "AUDIT-353 PASS - 79/79 full citations verified against the live bytes; 86 shorthand tokens covered; 158 controls run with 0 spurious passes; negative control OK",
        "```",
        "Capture: `out-r2-audit-r1.txt`. Both audits run in round 2 and both pass: 144/144 on",
        "`proposal-r2.md` and 79/79 on `proposal-r1.md`.",
        "",
    ]
    lines[i:i] = add
    print("5. reproduction pack gained step 3a (%d lines)" % len(add))

    out = "\n".join(lines)
    assert "\r" not in out
    blob = out.encode("utf-8")
    with open(R2, "wb") as fh:
        fh.write(blob)
    print("proposal-r2.md after: %d B, %d lines, sha1 %s"
          % (len(blob), len(lines), hashlib.sha1(blob).hexdigest()))
    print("PATCH-353-R2C OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())