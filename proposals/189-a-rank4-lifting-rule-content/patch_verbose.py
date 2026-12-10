# -*- coding: utf-8 -*-
"""patch_verbose.py -- add per-check PASS lines to the s189 verification scripts.

One-time patch for proposal 189 r1: the check() helper in s189_core.py and
s189_transfer.py printed only on failure, so the saved outputs carried just the
summary line. This patch adds an 'ok' print for each passing check and each
fired tooth, leaving the final summary line byte-identical. Idempotent: a
second run is a no-op (the marker is already present).

Run:  python proposals/189-a-rank4-lifting-rule-content/patch_verbose.py
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# s189_core.py check() (docstring + default args), as read from the file
OLD_CORE = (
    "    \"\"\"Register a check; tooth_ok is the injected counterexample that must FAIL.\"\"\"\n"
    "    global FIRED, DEAD\n"
    "    if cond:\n"
    "        FIRED += 1\n"
    "    else:\n"
    "        DEAD += 1\n"
    "        print('  FAIL  %s' % name)\n"
    "    if tooth_name is not None:\n"
    "        # tooth_ok True means the counterexample was correctly rejected\n"
    "        if tooth_ok:\n"
    "            FIRED += 1\n"
    "        else:\n"
    "            DEAD += 1\n"
    "            print('  FAIL  tooth %s (counterexample not rejected)' % tooth_name)\n"
)
NEW_CORE = (
    "    \"\"\"Register a check; tooth_ok is the injected counterexample that must FAIL.\"\"\"\n"
    "    global FIRED, DEAD\n"
    "    if cond:\n"
    "        FIRED += 1\n"
    "        print('  ok    %s' % name)\n"
    "    else:\n"
    "        DEAD += 1\n"
    "        print('  FAIL  %s' % name)\n"
    "    if tooth_name is not None:\n"
    "        # tooth_ok True means the counterexample was correctly rejected\n"
    "        if tooth_ok:\n"
    "            FIRED += 1\n"
    "            print('  ok    tooth %s' % tooth_name)\n"
    "        else:\n"
    "            DEAD += 1\n"
    "            print('  FAIL  tooth %s (counterexample not rejected)' % tooth_name)\n"
)

# s189_transfer.py check() (no docstring, default args)
OLD_TRANS = (
    "def check(name, cond, tooth_name=None, tooth_ok=None):\n"
    "    global FIRED, DEAD\n"
    "    if cond:\n"
    "        FIRED += 1\n"
    "    else:\n"
    "        DEAD += 1\n"
    "        print('  FAIL  %s' % name)\n"
    "    if tooth_name is not None:\n"
    "        if tooth_ok:\n"
    "            FIRED += 1\n"
    "        else:\n"
    "            DEAD += 1\n"
    "            print('  FAIL  tooth %s (counterexample not rejected)' % tooth_name)\n"
)
NEW_TRANS = (
    "def check(name, cond, tooth_name=None, tooth_ok=None):\n"
    "    global FIRED, DEAD\n"
    "    if cond:\n"
    "        FIRED += 1\n"
    "        print('  ok    %s' % name)\n"
    "    else:\n"
    "        DEAD += 1\n"
    "        print('  FAIL  %s' % name)\n"
    "    if tooth_name is not None:\n"
    "        if tooth_ok:\n"
    "            FIRED += 1\n"
    "            print('  ok    tooth %s' % tooth_name)\n"
    "        else:\n"
    "            DEAD += 1\n"
    "            print('  FAIL  tooth %s (counterexample not rejected)' % tooth_name)\n"
)

MARKER = "print('  ok    %s' % name)"


def patch(path, old, new):
    full = os.path.join(HERE, path)
    data = io.open(full, 'r', encoding='utf-8', newline='').read()
    if MARKER in data:
        print('%s: already patched, no-op' % path)
        return True
    crlf = '\r\n' in data
    work = data.replace('\r\n', '\n')
    if old not in work:
        print('%s: ANCHOR NOT FOUND -- aborting without writing' % path)
        return False
    assert work.count(old) == 1, '%s: anchor not unique' % path
    out = work.replace(old, new, 1)
    if crlf:
        out = out.replace('\n', '\r\n')
    io.open(full, 'w', encoding='utf-8', newline='').write(out)
    print('%s: patched (per-check ok lines)' % path)
    return True


def main():
    ok = patch('s189_core.py', OLD_CORE, NEW_CORE)
    ok = patch('s189_transfer.py', OLD_TRANS, NEW_TRANS) and ok
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())