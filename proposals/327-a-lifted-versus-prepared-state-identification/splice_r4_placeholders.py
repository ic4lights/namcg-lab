# -*- coding: utf-8 -*-
r"""
splice_r4_placeholders.py

Fills the two placeholders in proposal-r4.md by copying bytes, not retyping:

  <<<LEDGER_RECORD>>>  ->  the N9-form ledger record built by
                           extract_record_327_r4.build_n9() from the r3 fence
  <<<DRAFT_FENCE>>>    ->  the ```latex fence of proposal-r3.md, BYTE-IDENTICAL

Each placeholder must occur exactly once; the script aborts without writing if
either anchor is missing or duplicated, and re-reads the file afterwards to
confirm the substitution.  Positive control: a deliberately mistyped anchor is
asserted NOT to match.

  python -I -B proposals/327-.../splice_r4_placeholders.py
"""
import hashlib
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R3 = os.path.join(HERE, "proposal-r3.md")
R4 = os.path.join(HERE, "proposal-r4.md")
REC = os.path.join(HERE, "ledger_record_327_r4.txt")

REC_SHA = "34968bf2e9027263123f0d62962a0a18119cce2c354ac63cf9b7b7d964a99ff4"


def read(p):
    return io.open(p, encoding="utf-8", newline="").read()


def latex_fence(md):
    f = re.findall(r"```latex\r?\n(.*?)```", md, flags=re.S)
    if len(f) != 1:
        raise SystemExit("FAIL: expected 1 latex fence in proposal-r3.md, got %d"
                         % len(f))
    return "```latex\n" + f[0] + "```"


def verify_only(md):
    """Re-run path: check the already-spliced file without writing it."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("ex", os.path.join(
        HERE, "extract_record_327_r4.py"))
    ex = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ex)
    record = ex.build_n9(ex.load_r3())
    fence = latex_fence(read(R3))
    checks = [
        ("no placeholder left", "<<<" not in md),
        ("record block present verbatim", record.rstrip("\n") in md),
        ("exactly one latex fence",
         len(re.findall(r"```latex\r?\n", md)) == 1),
        ("latex fence byte-identical to r3", latex_fence(md) == fence),
        ("CR-free", "\r" not in md),
    ]
    bad = sum(1 for _t, v in checks if not v)
    for tag, v in checks:
        print("  %-46s %s" % (tag, "OK" if v else "FAIL"))
    print("proposal-r4.md (verified, not rewritten) : %d B  sha256 %s"
          % (len(md.encode("utf-8")),
             hashlib.sha256(md.encode("utf-8")).hexdigest()[:16]))
    print("--- summary: %d guards, %d failures ---" % (len(checks), bad))
    return 1 if bad else 0


def main():
    md = read(R4)

    # positive control: a mistyped anchor must not be found
    if "<<<LEDGER_RECORTD>>>" in md or "<<<DRAFT_FENcc>>>" in md:
        print("FAIL: positive control - a mistyped anchor was found")
        return 1
    print("positive control: mistyped anchors absent  OK")

    present = [ph for ph in ("<<<LEDGER_RECORD>>>", "<<<DRAFT_FENCE>>>")
               if ph in md]
    if not present:
        # Idempotent re-run: the placeholders are already consumed.  Verify the
        # spliced result instead of writing, so the gatekeeper can re-run.
        print("no placeholder left - already spliced; verifying instead")
        return verify_only(md)

    for ph in ("<<<LEDGER_RECORD>>>", "<<<DRAFT_FENCE>>>"):
        n = md.count(ph)
        if n != 1:
            print("FAIL: placeholder %s occurs %d times (want 1)" % (ph, n))
            return 1
    print("anchors: both placeholders occur exactly once  OK")

    # the record: rebuild from the r3 fence, do not trust a stale file
    sys.path.insert(0, HERE)
    import importlib.util
    spec = importlib.util.spec_from_file_location("ex", os.path.join(
        HERE, "extract_record_327_r4.py"))
    ex = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ex)
    r3rec = ex.load_r3()
    record = ex.build_n9(r3rec)
    rb = record.encode("utf-8")
    if hashlib.sha256(rb).hexdigest() != REC_SHA or len(rb) != 5734:
        print("FAIL: rebuilt record does not match the pinned N9 form")
        return 1
    print("record rebuilt from the r3 fence: %d B  sha256 %s  PIN MATCH"
          % (len(rb), hashlib.sha256(rb).hexdigest()[:16]))
    onfile = open(REC, "rb").read()
    if onfile != rb:
        print("FAIL: ledger_record_327_r4.txt differs from the rebuilt block")
        return 1
    print("ledger_record_327_r4.txt on disk is byte-identical  OK")

    fence = latex_fence(read(R3))

    out = md.replace("<<<LEDGER_RECORD>>>", record.rstrip("\n"), 1)
    out = out.replace("<<<DRAFT_FENCE>>>", fence, 1)

    if "<<<" in out:
        print("FAIL: a placeholder survived")
        return 1
    with open(R4, "w", encoding="utf-8", newline="") as f:
        f.write(out)

    back = read(R4)
    checks = [
        ("no placeholder left", "<<<" not in back),
        ("record present with the pinned hash",
         "## 327-a-lifted-versus-prepared-state-identification - ACCEPTED "
         "(corrected conditional sub-lemma; no manuscript edit; not integrated)"
         in back),
        ("exactly one latex fence",
         len(re.findall(r"```latex\r?\n", back)) == 1),
        ("latex fence byte-identical to r3",
         latex_fence(back) == fence),
        ("record block present verbatim",
         record.rstrip("\n") in back),
        ("CR-free", "\r" not in back),
    ]
    bad = sum(1 for _t, v in checks if not v)
    for tag, v in checks:
        print("  %-46s %s" % (tag, "OK" if v else "FAIL"))
    print("proposal-r4.md : %d B  sha256 %s"
          % (len(back.encode("utf-8")),
             hashlib.sha256(back.encode("utf-8")).hexdigest()[:16]))
    print("--- summary: %d guards, %d failures ---" % (len(checks), bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())