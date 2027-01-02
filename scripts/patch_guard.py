#!/usr/bin/env python3
"""Lift the author-edits-only protection on part of .claude/.

WHY THIS EXISTS
---------------
.claude/hooks/guard.py protects .claude/commands/, .claude/hooks/,
.claude/settings* and the agent definitions. That protection is enforced by the
guard itself, so no agent can lift it from inside a session: an Edit is denied
by the protected-path rule, and a shell write is denied by the write-target
inspection. The author has to make the change. This script is the one-command
tool for doing it instead of hand-editing.

TWO VARIANTS
------------
narrow (default)
    Lift .claude/commands/ only. The run-cycle protocol becomes editable by
    agents. .claude/hooks/guard.py, .claude/settings* and the agent
    definitions stay author-only. RECOMMENDED: it is enough to let an agent
    apply a run-cycle.md change, and it keeps both the permission boundary and
    the guard's self-protection intact.

--full
    Lift all of .claude/. WARNING: this also makes .claude/settings* (the
    permission boundary, which can grant an agent new authority) and
    .claude/hooks/guard.py (the enforcer of every other rule, including the
    git-write blocks and the chapters/ flag) editable by any agent. An agent
    that can edit the guard can disable the guard. Prefer narrow unless you
    have a specific reason.

WHAT THE PATCH ACTUALLY DOES
----------------------------
Two independent rules govern Edit/Write, and BOTH have to change:

    if r.startswith(MANUSCRIPT):        ... chapters/bib flag
    elif r.startswith(PROTECTED):       deny "author edits only"
    elif not r.startswith(ALLOWED_ALWAYS):
        deny "path not in the allowed write set"

Removing a path from PROTECTED alone is NOT enough: the write-set rule then
denies it. So the patch removes the entry from PROTECTED *and* adds it to
ALLOWED_ALWAYS. The Bash branch is separate (it blocks write operators aimed
near a protected token), so --full additionally drops the explicit
".claude/agents/" entry that branch appends.

USAGE
-----
    python scripts/patch_guard.py             # narrow
    python scripts/patch_guard.py --full      # all of .claude/
    python scripts/patch_guard.py --dry-run   # show what would change
    python scripts/patch_guard.py --revert    # restore the backup

The script backs up guard.py first, refuses to run unless the file matches the
expected pre-state exactly, is idempotent, and verifies the result by PROBING
the hook with test payloads and checking its exit code -- not by reading the
patched file back and assuming.
"""
import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUARD = os.path.join(ROOT, ".claude", "hooks", "guard.py")


# ---------------------------------------------------------------- pre-state
OLD_ALLOWED = (
    'ALLOWED_ALWAYS = ("scripts/", "proposals/", "scratch/", "reports/", '
    '".claude/state/", "../visual/swarm/mail/inbox/", "../visual/incoming/")'
)

OLD_PROTECTED = (
    'PROTECTED = ("agents/", "archive/", ".claude/hooks/", ".claude/commands/", '
    '".claude/settings",\n'
    '             "CLAUDE.md", "MILESTONE.md", "code/", "figs/", "frontmatter/", '
    '"namcg-book7.tex")'
)

OLD_PROT_LINE = '    _PROT = tuple(t.lower() for t in PROTECTED) + (".claude/agents/",)'


# ------------------------------------------------------------- new variants
NARROW_ALLOWED = (
    'ALLOWED_ALWAYS = ("scripts/", "proposals/", "scratch/", "reports/", '
    '".claude/state/", ".claude/commands/", "../visual/swarm/mail/inbox/", '
    '"../visual/incoming/")'
)

NARROW_PROTECTED = (
    'PROTECTED = ("agents/", "archive/", ".claude/hooks/", ".claude/settings",\n'
    '             "CLAUDE.md", "MILESTONE.md", "code/", "figs/", "frontmatter/", '
    '"namcg-book7.tex")'
)

FULL_ALLOWED = (
    'ALLOWED_ALWAYS = ("scripts/", "proposals/", "scratch/", "reports/", '
    '".claude/state/", ".claude/", "../visual/swarm/mail/inbox/", '
    '"../visual/incoming/")'
)

FULL_PROTECTED = (
    'PROTECTED = ("archive/",\n'
    '             "CLAUDE.md", "MILESTONE.md", "code/", "figs/", "frontmatter/", '
    '"namcg-book7.tex")'
)

FULL_PROT_LINE = '    _PROT = tuple(t.lower() for t in PROTECTED)'


def fail(msg):
    sys.stderr.write("ABORT: " + msg + "\n")
    sys.exit(1)


def replace_once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        fail("expected exactly one occurrence of %s, found %d. "
             "The file is not in the expected pre-state; nothing was written."
             % (label, n))
    return text.replace(old, new)


def build(variant, src):
    """Return (new_text, changes) for the chosen variant, or raise."""
    changes = []
    out = src
    if variant == "narrow":
        out = replace_once(out, OLD_ALLOWED, NARROW_ALLOWED, "ALLOWED_ALWAYS")
        changes.append("ALLOWED_ALWAYS  += .claude/commands/")
        out = replace_once(out, OLD_PROTECTED, NARROW_PROTECTED, "PROTECTED")
        changes.append("PROTECTED       -= .claude/commands/")
    else:
        out = replace_once(out, OLD_ALLOWED, FULL_ALLOWED, "ALLOWED_ALWAYS")
        changes.append("ALLOWED_ALWAYS  += .claude/  (all of .claude/)")
        out = replace_once(out, OLD_PROTECTED, FULL_PROTECTED, "PROTECTED")
        changes.append("PROTECTED       -= agents/, .claude/hooks/, .claude/commands/, .claude/settings")
        out = replace_once(out, OLD_PROT_LINE, FULL_PROT_LINE, "_PROT (Bash branch)")
        changes.append("_PROT (Bash)    -= explicit .claude/agents/")
    return out, changes


def probe(path, old="a", new="b"):
    """Ask the hook what it would do with an Edit to path. 0 = allow, 2 = block.

    old/new are sent as the Edit payload. The default is a neutral two-character
    swap; pass a status marker as `old` with an empty `new` to test that the
    hard-rule-2 protection still fires.
    """
    payload = json.dumps({
        "tool_name": "Edit",
        "tool_input": {"file_path": path, "old_string": old, "new_string": new},
    }).encode("utf-8")
    env = dict(os.environ, CLAUDE_PROJECT_DIR=ROOT)
    try:
        r = subprocess.run([sys.executable, GUARD], input=payload,
                           capture_output=True, env=env, timeout=30)
    except Exception as exc:
        return None, "probe failed to run: %s" % exc
    return r.returncode, r.stderr.decode("utf-8", "replace").strip()


# Each entry: (path, expected_rc, description, old_string, new_string).
# The manuscript control sends a status marker in `old` and nothing in `new`,
# which the hook must refuse on ANY branch. That makes it independent of whether
# the author-kept flag is present and of whether HEAD is main or a working
# branch, unlike a neutral edit whose outcome flips with both.
_STATUS = ("CRITICAL PATH", "")
EXPECT_NARROW = [
    (".claude/commands/run-cycle.md", 0, "loop protocol: now editable", "a", "b"),
    (".claude/hooks/guard.py",        2, "the enforcer: still author-only", "a", "b"),
    (".claude/settings.json",         2, "permission boundary: still author-only", "a", "b"),
    (".claude/agents/gatekeeper.md",  2, "agent definition: still author-only", "a", "b"),
    ("reports/ledger.md",             0, "ordinary writable path: unaffected", "a", "b"),
    ("chapters/ch10-lorentz-locking.tex", 2, "hard rule 2 still blocks a status-marker removal",
     _STATUS[0], _STATUS[1]),
]
EXPECT_FULL = [
    (".claude/commands/run-cycle.md", 0, "loop protocol: editable", "a", "b"),
    (".claude/hooks/guard.py",        0, "the enforcer: NOW EDITABLE (see warning)", "a", "b"),
    (".claude/settings.json",         0, "permission boundary: NOW EDITABLE (see warning)", "a", "b"),
    (".claude/agents/gatekeeper.md",  0, "agent definition: editable", "a", "b"),
    ("reports/ledger.md",             0, "ordinary writable path: unaffected", "a", "b"),
    ("chapters/ch10-lorentz-locking.tex", 2, "hard rule 2 still blocks a status-marker removal",
     _STATUS[0], _STATUS[1]),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--full", action="store_true",
                    help="lift all of .claude/, not just .claude/commands/")
    ap.add_argument("--dry-run", action="store_true",
                    help="show what would change; write nothing")
    ap.add_argument("--revert", action="store_true",
                    help="restore guard.py from the backup and re-probe")
    args = ap.parse_args()

    if not os.path.exists(GUARD):
        fail("cannot find %s" % GUARD)
    raw = open(GUARD, "rb").read()
    if raw.count(b"\n") != raw.count(b"\r\n"):
        fail("guard.py is not pure CRLF (%d LF, %d CRLF). Refusing to guess at "
             "a line-ending rewrite." % (raw.count(b"\n"), raw.count(b"\r\n")))
    # Work on an LF view so the match strings below are simple, then restore CRLF
    # on write. Editing in the file's own encoding would have rewritten all 196
    # lines instead of the three this patch touches.
    src = raw.decode("utf-8").replace("\r\n", "\n")
    variant = "full" if args.full else "narrow"
    expect = EXPECT_FULL if args.full else EXPECT_NARROW

    if args.revert:
        bak = latest_backup()
        if not bak or not os.path.exists(bak):
            fail("no backup found beside guard.py; cannot revert")
        shutil.copyfile(bak, GUARD)
        print("restored %s from %s" % (GUARD, bak))
        run_probes(expect, title="after revert")
        return

    already = (NARROW_PROTECTED in src) or (FULL_PROTECTED in src)
    if already and args.dry_run is False:
        print("guard.py already carries a patched PROTECTED tuple; nothing to do.")
        print("run with --revert to restore the backup, or inspect it by hand.")
        run_probes(expect, title="current state")
        return

    new, changes = build(variant, src)
    print("variant: %s" % variant)
    for c in changes:
        print("  " + c)

    if args.dry_run:
        print("\n--dry-run: nothing written.")
        return

    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    bak = "%s.pre-%s.bak" % (GUARD, stamp)
    shutil.copyfile(GUARD, bak)
    print("\nbackup: %s" % os.path.relpath(bak, ROOT))

    with open(GUARD, "wb") as fh:
        fh.write(new.replace("\n", "\r\n").encode("utf-8"))
    print("patched: %s" % os.path.relpath(GUARD, ROOT))

    # stale bytecode would mask the change on the next hook invocation
    cache = os.path.join(ROOT, ".claude", "hooks", "__pycache__")
    if os.path.isdir(cache):
        shutil.rmtree(cache, ignore_errors=True)
        print("cleared .claude/hooks/__pycache__ so the new source is loaded")

    run_probes(expect, title="after patch")


def latest_backup():
    """Newest *.bak beside guard.py, or None. The lambda this replaced raised
    IndexError on an empty directory instead of reporting no backup."""
    d = os.path.dirname(GUARD)
    if not os.path.isdir(d):
        return None
    cands = sorted(os.path.join(d, x) for x in os.listdir(d) if ".bak" in x)
    return cands[-1] if cands else None


def run_probes(expect, title):
    print("\n%s -- probing the hook directly:" % title)
    bad = 0
    for path, want, desc, old, new in expect:
        rc, err = probe(os.path.join(ROOT, path), old, new)
        if rc is None:
            print("  ??   %-42s %s" % (path, desc))
            bad += 1
            continue
        got = "allow" if rc == 0 else ("BLOCK" if rc == 2 else "rc=%d" % rc)
        ok = (rc == want)
        print("  %s  %-9s %-42s %s" % ("ok " if ok else "FAIL", got, path, desc))
        if not ok:
            bad += 1
            if err:
                print("       hook said: %s" % err[:160])
    print("")
    if bad:
        print("%d probe(s) did not match expectations." % bad)
        print("If this looks wrong, restore with: python scripts/patch_guard.py --revert")
        sys.exit(1)
    print("All probes matched. The patch took effect.")


if __name__ == "__main__":
    main()