#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rebuild_check_328_r3.py - reproducibility proof for BOTH round-3 one-shot builds.

Round 3 ships two one-shot builders, and both refuse to re-run once their target
exists, so neither build can simply be repeated.  This script closes that gap
WITHOUT touching either target: it imports each builder as a module, re-runs
`build()` and `post_guards()` in memory on the pinned source, and compares the
produced text byte-for-byte (and by sha256) with the file that is on disk.

  build 1: patch_verify_328_r3.py     verify_328_r2.py  -> verify_328_r3.py
  build 2: patch_proposal_328_r3.py   proposal-r2.md    -> proposal-r3.md

Exit 0 only if both in-memory rebuilds are identical to the shipped files.  This
also detects any hand edit made to either target after its build.

Run:
    python -I -B rebuild_check_328_r3.py
"""

import hashlib
import importlib.util
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# (label, builder file, source file, shipped target)
BUILDS = [
    ("verify", os.path.join(HERE, "patch_verify_328_r3.py"),
     os.path.join(HERE, "verify_328_r2.py"),
     os.path.join(HERE, "verify_328_r3.py")),
    ("proposal", os.path.join(HERE, "patch_proposal_328_r3.py"),
     os.path.join(HERE, "proposal-r2.md"),
     os.path.join(HERE, "proposal-r3.md")),
]


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check(label, builder_path, src_path, dst_path):
    """Return the number of failures for one build."""
    mod = load(builder_path, os.path.basename(builder_path)[:-3])
    src = io.open(src_path, "r", encoding="utf-8", newline="").read()
    out = mod.build(src)
    problems = mod.post_guards(out)

    print("%-5s %-14s | %s: builder post-guards on the in-memory rebuild: %s"
          % ("PASS" if not problems else "FAIL", "GUARDS-" + label, label,
             problems if problems else "no problems reported"))

    disk = io.open(dst_path, "rb").read()
    mem = out.encode("utf-8")
    same = disk == mem
    print("%-5s %-14s | in-memory rebuild %s / %d B"
          % ("PASS" if same else "FAIL", "REBUILD-" + label, sha(mem)[:16], len(mem)))
    print("%-5s %-14s | on-disk %s %s / %d B"
          % ("PASS" if same else "FAIL", "ONDISK-" + label,
             os.path.basename(dst_path), sha(disk)[:16], len(disk)))
    return 0 if (same and not problems) else 1


def main():
    failures = 0
    for label, builder_path, src_path, dst_path in BUILDS:
        for p in (builder_path, src_path, dst_path):
            if not os.path.exists(p):
                print("FAIL MISSING  | %s does not exist" % os.path.basename(p))
                return 1
        failures += check(label, builder_path, src_path, dst_path)
    print("--- rebuild check: %s ---"
          % ("IDENTICAL, 0 failures" if failures == 0 else "%d failures" % failures))
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())