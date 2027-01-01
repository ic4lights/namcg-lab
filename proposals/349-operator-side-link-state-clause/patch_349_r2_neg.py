# patch_349_r2_neg.py -- asserted, idempotent byte surgery on
# make_payload_349_r2.py, fixing three VACUOUS NEG guards found by the
# generator's own dead-control abort on the first round-2 run.
#
# THE DEFECT.  Three of the seven NEG regexes were written inside a RAW string
# as rb"...\(...\)", so the regex engine saw `\(` = "one literal parenthesis",
# while the payload text is a BACKSLASH followed by a parenthesis.  Those three
# guards could therefore never match anything, and their injected controls were
# dead: the round-1 wording could have been put back and the generator would
# still have printed GENERATOR PASS.  Caught by the 6b dead-control abort, not
# by reading -- the item-117 failure class, another instance in this repo.
#
# THE FIX.  (a) the three regexes carry `\\\(`, which the engine reads as an
# escaped backslash followed by an escaped parenthesis;  (b) the NEG table
# becomes a list of (name, regex, literal) TRIPLES, removing the
# `_LIT_NEG.get(rx)` dict-key coupling that would have returned None silently
# had only the regex been changed.
#
# A SECOND DEFECT, found by the first repair.  The C1 control of the first version
# of this patch validated a regex it BUILT LOCALLY while the generator had a
# DIFFERENT one installed: the control passed, the installed guard stayed dead.
# A control must test the artifact, never a transcription of it.  C1 below now
# reads the NEG table back OUT of the edited generator and execs it, so it tests
# the bytes that will actually run.
#
# CONTROLS.  C1/C2 are run against the REAL round-1 bytes
# (payload_src_349_r1.tex), not against a hand-typed copy: each fixed regex
# MUST match the round-1 wording and each OLD regex MUST NOT, which together
# pin both the diagnosis and the repair.  C3 checks the edited generator
# compiles and that no stale symbol survived.
#
# Idempotent: every replacement is asserted to occur exactly once, and a second
# run reports ALREADY APPLIED.  The caller backs up the pre-edit bytes to
# make_payload_349_r2.py.v1.bak before running this (MINOR 10 discipline).
#
# Run from the repository root:
#   python -I proposals/349-operator-side-link-state-clause/patch_349_r2_neg.py

import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "make_payload_349_r2.py")
R1SRC = os.path.join(HERE, "payload_src_349_r1.tex")
R2SRC = os.path.join(HERE, "payload_src_349_r2.tex")

BS = chr(92).encode()      # one backslash, built without a literal escape
BS2 = BS * 2               # two: a raw-string regex escape for a literal backslash
BS3 = BS * 3               # three: BS2 + `\(`, i.e. literal backslash + literal paren

pre = open(TARGET, "rb").read()
print("PRE  %d B  sha1 %s" % (len(pre), hashlib.sha1(pre).hexdigest()))

# ---------------------------------------------------------------- old blocks
OLD_NEG = (
    b'NEG = [\n'
    b'    ("neg:four-statements-are-new", rb"Four statements are new"),\n'
    b'    ("neg:scalar-reduction-used-above", rb"scalar reduction of the label index used above"),\n'
    b'    ("neg:scalar-reduction-short", rb"on the scalar reduction of the label index"),\n'
    b'    ("neg:T1-unbounded-unqualified",\n'
    b'     rb"and ' + BS + b'(T_1' + BS + b') is unbounded on the zero-mode subspace' + BS + b'. Moreover"),\n'
    b'    ("neg:no-relative-bound-unqualified", rb"grows without bound: ' + BS + b'(P_1' + BS + b') admits no"),\n'
    b'    ("neg:ratio-growth-mislabel",\n'
    b'     rb"the ratio growth recorded above is a ' + BS + b'(y' + BS + b')-dependence diagnostic rather than"),\n'
    b'    ("neg:exactly-second-order", rb"exactly second-order differential"),\n'
    b']\n'
)

NEW_NEG = (
    b'# (name, regex searched on the whitespace-normalized view, round-1 wording\n'
    b'# to inject).  A regex that must match a literal TeX backslash carries three\n'
    b'# backslashes, so the engine reads an escaped backslash followed by an\n'
    b'# escaped parenthesis; see the docstring of patch_349_r2_neg.py for the\n'
    b'# vacuous-guard defect this repairs.\n'
    b'NEG = [\n'
    b'    ("neg:four-statements-are-new",\n'
    b'     rb"Four statements are new", b"Four statements are new."),\n'
    b'    ("neg:scalar-reduction-used-above",\n'
    b'     rb"scalar reduction of the label index used above",\n'
    b'     b"the scalar reduction of the label index used above"),\n'
    b'    ("neg:scalar-reduction-short",\n'
    b'     rb"on the scalar reduction of the label index",\n'
    b'     b"on the scalar reduction of the label index"),\n'
    b'    ("neg:T1-unbounded-unqualified",\n'
    b'     rb"and ' + BS3 + b'(T_1' + BS3 + b') is unbounded on the zero-mode subspace' + BS + b'. Moreover",\n'
    b'     b"and ' + BS + b'(T_1' + BS + b') is unbounded on the zero-mode subspace. Moreover"),\n'
    b'    ("neg:no-relative-bound-unqualified",\n'
    b'     rb"grows without bound: ' + BS3 + b'(P_1' + BS3 + b') admits no",\n'
    b'     b"grows without bound: ' + BS + b'(P_1' + BS + b') admits no"),\n'
    b'    ("neg:ratio-growth-mislabel",\n'
    b'     rb"the ratio growth recorded above is a ' + BS3 + b'(y' + BS3 + b')-dependence diagnostic rather than",\n'
    b'     b"the ratio growth recorded above is a ' + BS + b'(y' + BS + b')-dependence diagnostic rather than"),\n'
    b'    ("neg:exactly-second-order",\n'
    b'     rb"exactly second-order differential", b"exactly second-order differential"),\n'
    b']\n'
)

# idempotent: the dict is deleted on the first run, so its absence is a pass
_i0 = pre.find(b'_LIT_NEG = {\n')
if _i0 < 0:
    OLD_LIT_BLOCK = b""
else:
    _i1 = pre.find(b'\n}\n', _i0)
    assert _i1 > _i0, "end of _LIT_NEG dict not found"
    OLD_LIT_BLOCK = pre[_i0:_i1 + 3]

OLD_LOOP = (
    b'for name, rx in NEG:\n'
    b'    LIT = _LIT_NEG.get(rx)\n'
    b'    assert LIT is not None, "no injection literal for neg guard " + name\n'
    b'    INJ[name] = (PL.rstrip(b"\\n") + b"\\n" + LIT + b"\\n\\n").replace(b"\\n", b"\\r\\n")\n'
)
NEW_LOOP = (
    b'for name, rx, LIT in NEG:\n'
    b'    INJ[name] = (PL.rstrip(b"\\n") + b"\\n" + LIT + b"\\n\\n").replace(b"\\n", b"\\r\\n")\n'
)

OLD_SET = b'assert set(INJ) == {n for n, _ in NEG} | {n for n, _ in BAN}, \\'
NEW_SET = b'assert set(INJ) == {n for n, _, _ in NEG} | {n for n, _ in BAN}, \\'

OLD_XG = (
    b'    for name, rx in NEG:\n'
    b'        if re.search(rx, v, re.IGNORECASE):\n'
    b'            bad.append(name)\n'
)
NEW_XG = (
    b'    for name, rx, _lit in NEG:\n'
    b'        if re.search(rx, v, re.IGNORECASE):\n'
    b'            bad.append(name)\n'
)

# repair of the regex the FIRST run of this patch installed: it carried
# two backslashes before the period, which the engine reads as "literal
# backslash + any character", while the payload text has a plain period.
# Idempotent: after the repair the anchor is gone and the new form is
# present.
REPAIR_OLD = b'     rb"and ' + BS3 + b'(T_1' + BS3 + b') is unbounded on the zero-mode subspace' + BS2 + b'. Moreover",\n'
REPAIR_NEW = b'     rb"and ' + BS3 + b'(T_1' + BS3 + b') is unbounded on the zero-mode subspace' + BS + b'. Moreover",\n'

EDITS = [
    ("NEG table -> triples", OLD_NEG, NEW_NEG),
    ("repair installed T1 regex \\\\ -> \\ before the period", REPAIR_OLD, REPAIR_NEW),
    ("extra_guards NEG loop -> 3-tuples", OLD_XG, NEW_XG),
    ("delete the _LIT_NEG dict", OLD_LIT_BLOCK, b""),
    ("6b loop -> tuple unpack", OLD_LOOP, NEW_LOOP),
    ("INJ coverage assert -> 3-tuples", OLD_SET, NEW_SET),
]

out = pre
for tag, old, new in EDITS:
    if not old:
        print("ALREADY APPLIED : %s  (nothing to delete)" % tag)
        continue
    n = out.count(old)
    if n == 0:
        # The generator may already carry a SUPERSEDED form of an edit: the
        # first run of this patch installed the triples but with two
        # backslashes before the period, which the REPAIR edit below then
        # fixes.  Accept that variant for the NEG-table edit alone, so a
        # re-run is idempotent instead of aborting on a form it has not seen.
        alts = [new]
        if tag.startswith("NEG table"):
            alts.append(NEW_NEG.replace(b' subspace' + BS + b'. Moreover",',
                                        b' subspace' + BS2 + b'. Moreover",', 1))
        assert new == b"" or any(out.count(a) >= 1 for a in alts), \
            "%s: neither form present" % tag
        print("ALREADY APPLIED : %s" % tag)
        continue
    assert n == 1, "%s: anchor occurs %d times (expected 1)" % (tag, n)
    out = out.replace(old, new, 1)
    print("EDITED        : %s  (-%d +%d B)" % (tag, len(old), len(new)))

# ---------------------------------------------------------------- controls
def norm(b):
    return re.sub(rb"\s+", b" ", b)


r1n = norm(open(R1SRC, "rb").read())
r2n = norm(open(R2SRC, "rb").read())

# C1: read the NEG table AS INSTALLED from the edited generator, never from a
# transcription built here.  The first version of this patch validated a regex it
# built locally while installing a DIFFERENT one (two backslashes where one was
# meant, before the period), the local control passed, and the installed guard
# stayed dead.  A control must test the artifact.
_j0 = out.find(b"NEG = [\n")
assert _j0 >= 0, "NEG table not found in the edited generator"
_j1 = out.find(b"\n]\n", _j0)
assert _j1 > _j0, "end of NEG table not found"
_ns = {}
exec(out[_j0:_j1 + 3], _ns)
NEG = _ns["NEG"]
assert len(NEG) == 7, "NEG table has %d entries, expected 7" % len(NEG)
print("\n== C1 controls on the INSTALLED NEG table, read back from the generator ==")
for _name, _rx, _lit in NEG:
    _ln = norm(_lit)
    assert _ln in r1n, "%s: injected wording absent from the round-1 bytes" % _name
    assert re.search(_rx, r1n, re.IGNORECASE), "%s: regex does not match round 1" % _name
    assert re.search(_rx, _ln, re.IGNORECASE), \
        "%s: regex does not match its own literal" % _name
    assert not re.search(_rx, r2n, re.IGNORECASE), \
        "%s: regex matches the LIVE round-2 payload" % _name
    print("C1 CTRL OK    : %-36s matches round-1 bytes, matches its own literal, "
          "absent from round 2" % _name)

# C2: the diagnosis witness.  The three OLD vacuous regexes must NOT match the
# round-1 bytes -- that is why their controls were dead -- but MUST match a
# backslash-free copy, which is the token they were in fact looking for.
VACUOUS = [
    rb"and \(T_1\) is unbounded on the zero-mode subspace\. Moreover",
    rb"grows without bound: \(P_1\) admits no",
    rb"the ratio growth recorded above is a \(y\)-dependence diagnostic rather than",
]
for j, rx in enumerate(VACUOUS):
    assert not re.search(rx, r1n, re.IGNORECASE), \
        "C2.%d: the OLD regex unexpectedly matched round 1; the diagnosis is wrong" % j
    print("C2 CTRL OK    : old vacuous regex %d does NOT match the round-1 bytes, "
          "which is exactly why its control was dead" % j)
flat = b"and (T_1) is unbounded on the zero-mode subspace. Moreover"
assert re.search(VACUOUS[0], flat), \
    "C2b: the old regex does not match even a backslash-free copy; the diagnosis " \
    "is incomplete"
print("C2b CTRL OK   : the old regex matches only a backslash-free copy, confirming "
      "it searched for the wrong token")

# C3 the edited generator must compile and carry no stale symbol
compile(out, TARGET, "exec")
assert out.count(b"NEG = [") == 1, "NEG table count changed"
assert out.count(REPAIR_NEW) == 1, "repaired T1 regex not installed"
assert REPAIR_OLD not in out, "the wrong T1 regex survived"
assert b"_LIT_NEG" not in out, "_LIT_NEG survived the edit"
assert out.count(b"for name, rx, LIT in NEG:") == 1, "6b loop not installed"
assert out.count(b"for name, rx, _lit in NEG:") == 1, "extra_guards loop not installed"
assert b"for name, rx in NEG:" not in out, "a 2-tuple NEG loop survived"
assert out.count(b"{n for n, _, _ in NEG}") == 1, "coverage assert not installed"
print("C3 CTRL OK    : generator compiles, one NEG table, no _LIT_NEG, loop and "
      "coverage assert installed")

if out == pre:
    print("\nPATCH PASS (no byte moved; already applied)")
    sys.exit(0)

open(TARGET, "wb").write(out)
print("\nPOST %d B  sha1 %s  (%+d B)"
      % (len(out), hashlib.sha1(out).hexdigest(), len(out) - len(pre)))
print("PATCH PASS")