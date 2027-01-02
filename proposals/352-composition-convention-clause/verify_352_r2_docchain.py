"""Full-chain reversibility check on proposal-r2.md, with no hard-coded hash of
that file.

`proposal-r2.md` has been edited three times after its first draft:

  1. patch_352_r2_pairs.py        11 replacements  (citation repairs)
  2. patch_352_r2_recording.py     4 replacements  (record the citation round)
  3. patch_352_r2_chain_note.py    1 replacement   (this chain's own note)

This script reverses all three in reverse order and asserts the result is the
47094-byte first draft, carrying exactly the 10 unparsed citation-shaped lines
recorded in the proposal; then re-applies them forward and asserts the
re-applied bytes equal the file on disk.  Because it checks structure rather
than a pinned digest of the document, it stays valid as the proposal grows.

The replacement lists are exec'd out of the three patch scripts rather than
copied, so this check cannot drift from the edits it verifies.  Nothing is
written.
"""
import hashlib
import io
import os
import sys

REAL = sys.stdout
sys.stdout = io.TextIOWrapper(REAL.buffer, encoding="utf-8", errors="replace")
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "proposal-r2.md")
SCRIPTS = os.path.normpath(os.path.join(HERE, "..", "..", "scripts"))

FIRST_DRAFT_LEN = 47094
FIRST_DRAFT_SHA1 = "f236988f3cddb3ab38906f19ea15abce1863be5a"
FIRST_DRAFT_BAD_LINES = [60, 74, 78, 94, 102, 125, 176, 210, 252, 404]

# reverse chronological order: the list is reversed for the forward pass
CHAIN = ["patch_352_r2_chain_note.py",
         "patch_352_r2_recording2.py",
         "patch_352_r2_recording.py",
         "patch_352_r2_pairs.py"]

A, B = "\nR = []\n", "\nfails = []\n"
QDEF = "LQ, RQ = chr(0x201C), chr(0x201D)"

fails = []


def load_replacements(fname):
    """Exec just the literal R = [] ... fails = [] segment of a patch script.

    The segment is everything after the first `R = []` line and before the
    first `fails = []` line, so it holds only the replacement literals.  The
    curly-quote definition, when the script has one, is re-exec'd ahead of it;
    `R = []` is re-initialised first so the appended tuples land in a fresh list.
    """
    path = os.path.join(HERE, fname)
    src = open(path, "rb").read().decode("utf-8")
    if src.count(A) != 1 or src.count(B) != 1:
        raise ValueError("%s: segment markers not unique (A=%d B=%d)"
                         % (fname, src.count(A), src.count(B)))
    seg = src.split(A)[1].split(B)[0]
    head = (QDEF + "\n") if QDEF in src else ""
    code = head + "R = []" + seg
    ns = {}
    exec(compile(code, path, "exec"), ns)
    return ns["R"]


sys.path.insert(0, SCRIPTS)
import verify_pairs as vp  # noqa: E402


def bad_lines(t):
    return [n for n, l in enumerate(t.split("\n"), 1)
            if len(vp.SHAPED_RE.findall(l)) != len(vp.PAIR_RE.findall(l))]


chains = []
for fname in CHAIN:
    try:
        R = load_replacements(fname)
    except Exception as exc:
        print("FAIL  %s: %s" % (fname, exc))
        sys.exit(1)
    print("loaded %2d replacement(s) from %s" % (len(R), fname))
    chains.append((fname, R))

raw = open(TARGET, "rb").read()
cur = raw.decode("utf-8")
print("on disk  %d B  sha1 %s  %d line(s)"
      % (len(raw), hashlib.sha1(raw).hexdigest(), cur.count("\n") + 1))

# ---- reverse ---------------------------------------------------------------
work = cur
for fname, R in chains:
    for name, old, new in R:
        c = work.count(new)
        if c != 1:
            fails.append("%s / %s: new occurs %d times while reversing, expected 1"
                         % (fname, name, c))
            print("  FAIL  reverse %s / %s (new count %d)" % (fname, name, c))
            work = None
            break
        work = work.replace(new, old, 1)
    if work is None:
        break
    print("  OK    reversed %s (%d replacement(s))" % (fname, len(R)))

if work is not None:
    wb = work.encode("utf-8")
    h = hashlib.sha1(wb).hexdigest()
    bl = bad_lines(work)
    ok_len = (len(wb) == FIRST_DRAFT_LEN)
    ok_sha = (h == FIRST_DRAFT_SHA1)
    ok_bl = (bl == FIRST_DRAFT_BAD_LINES)
    print("  %s  first draft  %d B  sha1 %s"
          % ("OK  " if (ok_len and ok_sha) else "FAIL", len(wb), h))
    print("  %s  unparsed citation-shaped lines  %s" % ("OK  " if ok_bl else "FAIL", bl))
    if not ok_len:
        fails.append("reversal length %d, expected %d" % (len(wb), FIRST_DRAFT_LEN))
    if not ok_sha:
        fails.append("reversal sha1 %s, expected %s" % (h, FIRST_DRAFT_SHA1))
    if not ok_bl:
        fails.append("reversal bad lines %s, expected %s" % (bl, FIRST_DRAFT_BAD_LINES))

    # ---- forward -----------------------------------------------------------
    fwd = work
    for fname, R in reversed(chains):
        for name, old, new in R:
            c = fwd.count(old)
            if c != 1:
                fails.append("%s / %s: old occurs %d times while re-applying, expected 1"
                             % (fname, name, c))
                print("  FAIL  forward %s / %s (old count %d)" % (fname, name, c))
                fwd = None
                break
            fwd = fwd.replace(old, new, 1)
        if fwd is None:
            break
    if fwd is not None:
        fb = fwd.encode("utf-8")
        ok = (fb == raw)
        print("  %s  forward re-application reproduces the file on disk byte for byte "
              "(%d B, sha1 %s)" % ("OK  " if ok else "FAIL", len(fb),
                                   hashlib.sha1(fb).hexdigest()))
        if not ok:
            fails.append("forward re-application does not reproduce the on-disk bytes")

    # ---- teeth -------------------------------------------------------------
    n_now = len(bad_lines(cur))
    n_rev = len(bad_lines(work))
    if n_now == 0 and n_rev == 10:
        print("  CTRL-FIRED  the predicate is clean on disk (%d) and fires on the "
              "reversed first draft (%d), so neither result is vacuous" % (n_now, n_rev))
    else:
        fails.append("control: disk=%d reversed=%d, expected 0 and 10" % (n_now, n_rev))
        print("  FAIL  control: disk=%d reversed=%d" % (n_now, n_rev))

if fails:
    print("\nFAILURES: %d" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)

print("\nnothing written")
print("VERDICT: ALL OK")
sys.stdout.flush()