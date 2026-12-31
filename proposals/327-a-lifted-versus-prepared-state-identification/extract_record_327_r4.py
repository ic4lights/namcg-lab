# -*- coding: utf-8 -*-
r"""
extract_record_327_r4.py

Extracts the 327 ledger record fence from proposal-r3.md and rebuilds it in the
form pinned by review-r3.md for finding N9:

  * the `## 327-...` ATX heading is joined to a single line (the r3 fence splits
    it across two lines, which Markdown does not parse as one heading);
  * the block carries a trailing LF (standing ledger-append lesson: a missing
    trailing LF merged the `## 188` header on 2026-12-10).

The body is left BYTE-IDENTICAL to the r3 fence body.  Three forms are
re-derived here and compared against the pins recorded in review-r3.md:

  form 1  r3 fence as supplied, no trailing LF     5,733 B  df235a4c...
  form 2  r3 fence + 1 trailing LF                 5,734 B  438ae212...
  form 3  N9 one-line heading + trailing LF        5,734 B  34968bf2...  (recommended)

Writes ledger_record_327_r4.txt (form 3) into this folder for the orchestrator.
Nothing outside this folder is written.  Deterministic, no RNG.

  python -I -B .../extract_record_327_r4.py             # build + 13 guards
  python -I -B .../extract_record_327_r4.py --selftest  # 12 positive controls

Every guard has an injected mutation that must make it FAIL; a DEAD control
means the guard is vacuous.
"""
import hashlib
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "proposal-r3.md")
OUT = os.path.join(HERE, "ledger_record_327_r4.txt")

PIN = {
    "r3 fence, no trailing LF": (5733,
        "df235a4c69f67f8d6b466c4c1f73d543e078f207650e70731074c8cca721a0b0"),
    "r3 fence + trailing LF": (5734,
        "438ae212a655ccfc00faaa07f8327ccf6d37b583949b5336c845e66afb5eb539"),
    "N9 one-line heading + trailing LF": (5734,
        "34968bf2e9027263123f0d62962a0a18119cce2c354ac63cf9b7b7d964a99ff4"),
}
WRAP_FRAG = "conditional sub-lemma; no manuscript edit; not integrated)"


def fences(text):
    """All fenced blocks as (lang, body-without-the-fences)."""
    out = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        m = re.match(r"^```(\w*)\s*$", lines[i])
        if not m:
            i += 1
            continue
        j = i + 1
        body = []
        while j < len(lines) and not re.match(r"^```\s*$", lines[j]):
            body.append(lines[j])
            j += 1
        out.append((m.group(1), "\n".join(body)))
        i = j + 1
    return out


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load_r3():
    txt = io.open(SRC, encoding="utf-8", newline="").read()
    blk = [b for (_l, b) in fences(txt) if b.startswith("## 327-")]
    if len(blk) != 1:
        raise SystemExit("FAIL: expected exactly one 327 ledger fence, found %d"
                         % len(blk))
    return blk[0]


def build_n9(r3):
    """Form 3: single-line heading, r3 body byte-identical, trailing LF."""
    lines = r3.split("\n")
    return lines[0] + " " + lines[1] + "\n" + "\n".join(lines[2:]) + "\n"


def evaluate(n9, r3):
    """The 13 guards.  Returns [(tag, value_or_bool, ok)]."""
    L = n9.split("\n")
    caveat_i = n9.find("Forward-looking caveat recorded (D8):")
    status_i = n9.find("Status: Problem A remains")
    return [
        ("heading is one line",
         L[0].startswith("## 327-") and L[0].endswith("not integrated)"), True),
        ("heading length == 133", len(L[0]) == 133, len(L[0])),
        ("exactly one '## ' line",
         sum(1 for l in L if l.startswith("## ")) == 1,
         sum(1 for l in L if l.startswith("## "))),
        ("body byte-identical to r3 body", L[1:-1] == r3.split("\n")[2:], True),
        ("trailing LF, no blank tail",
         n9.endswith("\n") and not n9.endswith("\n\n"), True),
        ("pure ASCII", all(ord(c) < 128 for c in n9), True),
        ("CR-free", "\r" not in n9, True),
        ("no BOM", not n9.startswith("﻿"), True),
        ("no ordinal in the heading", "234" not in L[0], True),
        ("D8 caveat before the final Status:",
         caveat_i != -1 and status_i != -1 and caveat_i < status_i,
         "caveat@%d status@%d" % (caveat_i, status_i)),
        ("no trace identity in the record", "tr(C_0)(W^T-W)" not in n9, True),
        ("single Milestone line", n9.count("Milestone: none.") == 1,
         n9.count("Milestone: none.")),
        ("no wrapped-heading fragment left over",
         not any(l.strip() == WRAP_FRAG for l in L), True),
    ]


# ---------------------------------------------------- positive-control set
# (name, mutation of the N9 text, guard tag that must FAIL)
MUTATIONS = [
    ("heading re-split across two lines (the r3 defect)",
     lambda s: s.replace("ACCEPTED (corrected conditional",
                         "ACCEPTED (corrected\nconditional", 1),
     "heading is one line"),
    ("wrapped-heading fragment present (the r3 defect, body view)",
     lambda s: s.replace("ACCEPTED (corrected conditional",
                         "ACCEPTED (corrected\n" + WRAP_FRAG + "\nxx", 1),
     "no wrapped-heading fragment left over"),
    ("heading length 133 -> 135",
     lambda s: (lambda L: L[0] + " x" + "\n" + "\n".join(L[1:]))(s.split("\n")),
     "heading length == 133"),
    ("a second '## ' line injected",
     lambda s: s + "## junk\n", "exactly one '## ' line"),
    ("one body character altered",
     lambda s: s.replace("Date 2026-12-30.", "Date 2026-12-31.", 1),
     "body byte-identical to r3 body"),
    ("trailing LF removed", lambda s: s.rstrip("\n"),
     "trailing LF, no blank tail"),
    ("em-dash injected (non-ASCII)",
     lambda s: s.replace("Date 2026-12-30.", "Date 2026-12-30 — x", 1),
     "pure ASCII"),
    ("CR injected", lambda s: s.replace("Date", "Date\r", 1), "CR-free"),
    ("BOM prepended", lambda s: "﻿" + s, "no BOM"),
    ("ordinal 234 inserted in the heading",
     lambda s: s.replace("## 327-", "## 234-327-", 1),
     "no ordinal in the heading"),
    ("D8 caveat moved after the Status line",
     lambda s: (lambda i, j: s[:i] + s[j:] + s[i:j])(
         s.find("Forward-looking caveat"), s.find("Status: Problem A")),
     "D8 caveat before the final Status:"),
    ("trace identity re-injected into the record",
     lambda s: s.replace("Date 2026-12-30.",
                         "Date 2026-12-30. -tr(C_0)(W^T-W)", 1),
     "no trace identity in the record"),
]


def pin_lines(r3):
    """The three pin comparisons; returns (all_ok, [(tag, ok)])."""
    out = []
    ok = True
    for tag, data, key in (
            ("form 1 (r3 fence)", r3.encode("utf-8"), "r3 fence, no trailing LF"),
            ("form 2 (r3 fence + LF)", (r3 + "\n").encode("utf-8"),
             "r3 fence + trailing LF"),
            ("form 3 (N9 + LF)", build_n9(r3).encode("utf-8"),
             "N9 one-line heading + trailing LF")):
        n, h = len(data), sha(data)
        en, eh = PIN[key]
        good = (n == en and h == eh)
        ok &= good
        out.append((tag, n, h, good, en))
    return ok, out


def main():
    r3 = load_r3()
    if "--selftest" in sys.argv:
        print("self-test: each injected mutation must make its guard FAIL")
        dead = 0
        for name, mut, tag in MUTATIONS:
            mutated = mut(build_n9(r3))
            res = dict((t, v) for t, v, _x in evaluate(mutated, r3))
            fired = (res.get(tag) is False)
            print(("FIRED  " if fired else "DEAD   ") + "%-58s -> %s" % (name, tag))
            if not fired:
                dead += 1
        # the pins must also be non-vacuous: a corrupted form must mismatch
        corrupt_ok, rows = pin_lines(r3 + "\nextra\n")
        print("%s  corrupted form still pins %s"
              % ("FIRED  " if not corrupt_ok else "DEAD   ", corrupt_ok))
        if corrupt_ok:
            dead += 1
        base = evaluate(build_n9(r3), r3)
        nfail = sum(1 for _t, v, _x in base if v is not True)
        print("baseline re-run: %d guards, %d failures" % (len(base), nfail))
        print("--- selftest summary: %d mutations, %d dead controls; "
              "baseline %d failures ---" % (len(MUTATIONS), dead, nfail))
        return 1 if (dead or nfail) else 0

    ok, rows = pin_lines(r3)
    for tag, n, h, good, en in rows:
        print("%-34s %6d B  %s  PIN %s" % (tag, n, h[:16],
              "MATCH" if good else "MISMATCH (want %d B)" % en))
    n9 = build_n9(r3)
    checks = evaluate(n9, r3)
    bad = sum(1 for _t, v, _x in checks if v is not True)
    for tag, val, shown in checks:
        print("  %-52s %s" % (tag, shown if val is True else
                              ("OK" if val else "FAIL")))
    if bad or not ok:
        print("FAIL: %d guard(s) failed; file not written" % bad)
        return 1
    with open(OUT, "wb") as f:
        f.write(n9.encode("utf-8"))
    back = open(OUT, "rb").read()
    same = back == n9.encode("utf-8")
    print("wrote %s : %d B  %s  roundtrip %s"
          % (os.path.basename(OUT), len(back), sha(back)[:16],
             "OK" if same else "FAIL"))
    print("--- summary: %d guards, %d failures ---" % (len(checks),
                                                       bad + (0 if same else 1)))
    return 0 if same else 1


if __name__ == "__main__":
    raise SystemExit(main())