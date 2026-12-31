#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rebuild_check_328_r2.py - reproducibility proof for the one-shot builder.

`patch_verify_328_r2.py` refuses to re-run once verify_328_r2.py exists, so the
build cannot simply be repeated.  This script closes that gap WITHOUT touching
the target: it imports the builder as a module, re-runs `build()` and
`post_guards()` in memory on the round-1 source, and compares the produced text
byte-for-byte (and by sha256) with the verify_328_r2.py that is on disk.

Exit 0 only if the in-memory rebuild is identical to the shipped file.  This
also detects any hand edit made to verify_328_r2.py after the build.

Run:
    python -I -B rebuild_check_328_r2.py
"""

import hashlib
import importlib.util
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUILDER = os.path.join(HERE, "patch_verify_328_r2.py")
R1 = os.path.join(HERE, "verify_328_r1.py")
R2 = os.path.join(HERE, "verify_328_r2.py")


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


def main():
    spec = importlib.util.spec_from_file_location("patch_verify_328_r2", BUILDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    src = io.open(R1, "r", encoding="utf-8", newline="").read()
    out = mod.build(src)

    problems = mod.post_guards(out)
    print("%-5s %-14s | builder post-guards on the in-memory rebuild: %s"
          % ("PASS" if not problems else "FAIL", "GUARDS",
             problems if problems else "no CR; regex literal intact; A17/A18/A19/D3b/D6/D7 once each; compiles"))

    disk = io.open(R2, "rb").read()
    mem = out.encode("utf-8")
    same = disk == mem
    print("%-5s %-14s | in-memory rebuild %s / %d B" % ("PASS" if same else "FAIL", "REBUILD",
                                                        sha(mem)[:16], len(mem)))
    print("%-5s %-14s | on-disk verify_328_r2.py %s / %d B" % ("PASS" if same else "FAIL", "ONDISK",
                                                               sha(disk)[:16], len(disk)))
    ok = same and not problems
    print("--- rebuild check: %s ---" % ("IDENTICAL, 0 failures" if ok else "MISMATCH"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())