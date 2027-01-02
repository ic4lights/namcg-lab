"""Correct three check-count cells in the verification-script table.

The table rows added by patch_352_r2_recording.py and patch_352_r2_recording2.py
reported round counts that did not match the saved outputs:

  - the `patch_352_r2_pairs.py` re-run row said "3 OK"; the saved run prints
    2 OK lines and 1 CTRL-FIRED line;
  - the `verify_352_r2_docchain.py` row said "7 OK"; the saved run prints
    7 OK lines and 1 CTRL-FIRED line;
  - the `recover_352_r2_pairs_v1.py` row said "1 OK / 0 failures"; that run
    reports 1 HIT and 1 MISS and exits rc=2 by design, because the 14893 B
    version was produced by a byte patch and so appears in no Write record.

Reporting a count the saved output does not contain is the failure mode this
round exists to prevent, so the cells are corrected at the source and the two
patches re-applied, rather than patched over in the document.  The pre-edit
bytes of both patches are preserved as `*_v1.py`.

The first version of this script guarded the correction with a positional
character comparison and reported 8721 differing positions for a one-cell edit,
because every position after an insertion shifts.  That guard was wrong and
failed a correct edit.  It is replaced by a field-level check: split both the
old and the new row on "|", require the same field count, require exactly one
field to differ, and require that field to be the count cell.  The check now
runs BEFORE anything is written, so a bad correction cannot reach disk.

Exactly-once per cell, replayable: a cell already corrected is APPLIED-SKIPPED.
"""
import hashlib
import io
import os
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))

# (file, count-cell index, old row, new row)
CELLS = [
    ("patch_352_r2_recording.py",
     "| `patch_352_r2_pairs.py` re-run | the 11 citation repairs are already in "
     "place; shaped == parsed on every line; teeth control fires | 3 OK | 0 | 120 s | 0.2 s |",
     "| `patch_352_r2_pairs.py` re-run | the 11 citation repairs are already in "
     "place; shaped == parsed on every line; teeth control fires | 2 OK + 1 CTRL | 0 | 120 s | 0.2 s |"),
    ("patch_352_r2_recording2.py",
     "| `verify_352_r2_docchain.py` | all four document patches reverse to the "
     "first draft and re-apply byte-for-byte; pins no digest of the proposal "
     "itself | 7 OK | 0 | 200 s | 0.2 s |",
     "| `verify_352_r2_docchain.py` | all four document patches reverse to the "
     "first draft and re-apply byte-for-byte; pins no digest of the proposal "
     "itself | 7 OK + 1 CTRL | 0 | 200 s | 0.2 s |"),
    ("patch_352_r2_recording2.py",
     "| `recover_352_r2_pairs_v1.py` | recovers the original 14895 B bytes of "
     "`patch_352_r2_pairs.py` from the session transcript | 1 OK | 0 | 200 s | 0.3 s |",
     "| `recover_352_r2_pairs_v1.py` | recovers the original 14895 B bytes of "
     "`patch_352_r2_pairs.py` from the session transcript; the 14893 B version "
     "was written by a byte patch and appears in no Write record, so this run "
     "reports 1 HIT and 1 MISS and exits rc=2 by design | 1 HIT, 1 MISS | 0 | 200 s | 0.3 s |"),
]


def one_field_changed(old_row, new_row):
    """Return the index of the single differing field, or None."""
    a, b = old_row.split("|"), new_row.split("|")
    if len(a) != len(b):
        return None
    diff = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
    if len(diff) != 1:
        return None
    return diff[0]


fails = []
for fname, old, new in CELLS:
    path = os.path.join(HERE, fname)
    raw = open(path, "rb").read()
    text = raw.decode("utf-8")
    c_old, c_new = text.count(old), text.count(new)
    if c_old == 0 and c_new == 1:
        print("  APPLIED-SKIPPED  %s" % fname)
        continue
    if not (c_old == 1 and c_new == 0):
        fails.append("%s: old=%d new=%d, expected (1,0) or (0,1)" % (fname, c_old, c_new))
        print("  FAIL  %s (old %d, new %d)" % (fname, c_old, c_new))
        continue
    idx = one_field_changed(old, new)
    if idx is None:
        fails.append("%s: the two rows differ in more than one field" % fname)
        print("  FAIL  %s: more than one field differs" % fname)
        continue
    fields = old.split("|")
    if fields[idx].strip() not in ("3 OK", "7 OK", "1 OK"):
        fails.append("%s: the changed field is %r, not a count cell" % (fname, fields[idx]))
        print("  FAIL  %s: changed field %r is not the count cell" % (fname, fields[idx]))
        continue
    out_text = text.replace(old, new, 1)
    out = out_text.encode("utf-8")
    # the rest of the file must be untouched: removing the one row from each
    # side must leave identical text
    assert out_text.replace(new, "", 1) == text.replace(old, "", 1), "collateral change"
    open(path, "wb").write(out)
    print("  OK    %s: field %d %r -> %r; %d B -> %d B (sha1 %s -> %s)"
          % (fname, idx, fields[idx].strip(), new.split("|")[idx].strip(),
             len(raw), len(out), hashlib.sha1(raw).hexdigest()[:12],
             hashlib.sha1(out).hexdigest()[:12]))

# ---- teeth: every count cell must match a saved output ---------------------
SAVED = {
    "patch_352_r2_pairs.py re-run": "output_patch_352_r2_pairs_rerun.txt",
    "patch_352_r2_pairs.py": "output_patch_352_r2_pairs_rerun.txt",
    "patch_352_r2_pairs_roundtrip.py": "output_patch_352_r2_pairs_roundtrip.txt",
    "verify_352_r2_docchain.py": "output_verify_352_r2_docchain.txt",
    "recover_352_r2_pairs_v1.py": "output_recover_352_r2_pairs_v1.txt",
    "recover_352_r2_pairs_v1b.py": "output_recover_352_r2_pairs_v1b.txt",
}


def count_lines(path, prefix):
    t = open(path, "rb").read().decode("utf-8", "replace")
    return sum(1 for l in t.split("\n") if l.strip().startswith(prefix))


row_re = re.compile(r"^\| `([^`]+)`([^|]*)\|[^|]*\| ([^|]+)\| ([^|]+)\|", re.M)
checked = 0
for fname in ("patch_352_r2_recording.py", "patch_352_r2_recording2.py"):
    src = open(os.path.join(HERE, fname), "rb").read().decode("utf-8")
    for m in row_re.finditer(src):
        script = m.group(1).strip()
        checks = m.group(3).strip()
        saved = SAVED.get(script)
        if saved is None:
            print("  --   %s: no saved output mapped; cell read %r" % (script, checks))
            continue
        path = os.path.join(HERE, saved)
        if not os.path.isfile(path):
            print("  --   %s: saved output %s absent, cell not checked" % (script, saved))
            continue
        nok = count_lines(path, "OK ")
        nctrl = count_lines(path, "CTRL-FIRED")
        nhit = count_lines(path, "HIT ")
        nmiss = count_lines(path, "MISS ")
        m2 = re.match(r"^(\d+) OK", checks)
        bad = None
        if m2:
            if int(m2.group(1)) != nok:
                bad = "table says %d OK, %s has %d" % (int(m2.group(1)), saved, nok)
            if "CTRL" in checks and nctrl != 1:
                bad = "table claims a CTRL, %s has %d" % (saved, nctrl)
        elif "HIT" in checks:
            if ("1 HIT" not in checks) or nhit != 1 or nmiss != 1:
                bad = "table says 1 HIT 1 MISS, %s has %d HIT %d MISS" % (saved, nhit, nmiss)
        else:
            bad = "unrecognised count cell %r" % checks
        if bad:
            fails.append("%s: %s" % (script, bad))
            print("  FAIL  %s: %s" % (script, bad))
        else:
            checked += 1
            print("  OK    %s: cell %r matches %s (%d OK, %d CTRL, %d HIT, %d MISS)"
                  % (script, checks, saved, nok, nctrl, nhit, nmiss))

if checked < 4:
    fails.append("only %d count cell(s) cross-checked, expected 4" % checked)

if fails:
    print("\nFAILURES: %d" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)

print("\nVERDICT: ALL OK (%d cell(s) cross-checked against saved outputs)" % checked)