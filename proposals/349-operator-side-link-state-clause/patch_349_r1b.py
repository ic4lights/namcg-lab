"""patch_349_r1b.py -- the r1b revision of package 349, applied by asserted byte
surgery, never by hand edit.  Idempotent: a second run reports ALREADY APPLIED.

Run:  python -I scripts/run_capped.py --timeout 120 -- python -I proposals/349-operator-side-link-state-clause/patch_349_r1b.py
Expected final line: PATCH PASS

WHY THIS REVISION EXISTS -- three defects, all found by re-reading my own
artifacts against the pack, none of them in the mathematics.

(1) THE PAYLOAD DROPPED A QUALIFIER ITS OWN PACK CARRIED.  The round-1 payload
    source stated the Lemma D conclusion as

        with \(Q_{vv}\) a nonzero constant-coefficient operator, so the
        operator-norm Neumann criterion fails for every \(\epsilon\ne0\).

    "Q_vv is a nonzero OPERATOR" does not entail "the t^2 term does not
    annihilate the field of the translation family".  The argument needs
    \(Q_{vv}\phi\ne0\), and the pack already said so inside the F3 check
    message ("grows at least quadratically whenever Q_vv phi != 0") without
    carrying it into the payload.  The payload now says "whenever
    \(Q_{vv}\phi\ne0\)", and the new check F5 proves the qualifier is satisfied
    by the witness the pack uses.  No mathematical content changed.

(2) THE NEW CHECK F5 WAS FIRST WRITTEN WITH A FORMAT BUG THAT MADE IT VACUOUS.
    The first insertion read

        ok("F5 ... %.4f ..." "field",
           (qvvS, 100.0 * qvvS / phiSn, phiSn, qvvC), qvvS > 0.0 and qvvC == 0.0)

    The argument tuple was passed as a THIRD POSITIONAL argument instead of
    being applied with %, so ok() received cond = a non-empty tuple, which is
    always truthy: the check printed PASS with the %.4f placeholders unexpanded
    and the condition was never evaluated.  That is exactly the item-117
    failure mode, and it was caught by reading the saved output rather than by
    the harness.  The fixed form applies the %, and defect (3) removes the
    failure CLASS.

(3) THE HARNESS ACCEPTED A NON-BOOL CONDITION.  ok(name, cond, detail="") and
    ctrl(name, fired, detail="") now assert isinstance(cond, (bool, np.bool_)),
    so a stray tuple, list or ndarray can never pass a check again.  This is a
    change to the harness, not to a check, and all 61 checks and controls are
    re-run under it.

WHAT IT DOES.
  1. backs up the pinned round-1 bytes of each file it edits, asserting the old
     sha1 first (the item-118 lesson: an in-place edit of a hash-pinned file
     must leave the auditable old version behind);
  2. applies asserted single-occurrence replacements to the payload source, the
     verify script and the generator;
  3. recomputes the SRC / INS / POST pins from the patched source and rewrites
     them in the generator, then prints every hash and length so the proposal
     can record both versions.

Round-1 pins (preserved in the .v1.bak files):
  payload_src_349_r1.tex      4911 B  sha1 5ca926ae1636e921575e41205e2ba3578e2d1491
  verify_349_r1.py           39697 B  sha1 98ce4f2b11f9d81435ace99eb45e07fa16765f9e
  make_payload_349_r1.py     25738 B  sha1 b7b7b3c1bf18e4c7a9b79ff454ebc182562ede24
Round-1b pins (recomputed and printed at the end of a successful run):
  payload_src_349_r1.tex      4917 B  sha1 38e9873d3e41c04ebb01e7cdcde1ee0856d00f3f
  make_payload_349_r1.py     25736 B  sha1 273d6aad7fabe07b716a0800c03e17a4776e752c
  INS  (CRLF payload)        5008 B  sha1 9842a5da12190a3bc6bb9c5bad1508ab5fa445e8  89 CRLF
  POST (spliced appH)     1879202 B  sha1 e8f4b9cd317ff5465cfd6e12360a5895a72d8105  11897 CRLF
  payload at POST lines 4492-4580, anchor at POST line 4581
"""
import hashlib
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

SRC = os.path.join(HERE, "payload_src_349_r1.tex")
VER = os.path.join(HERE, "verify_349_r1.py")
GEN = os.path.join(HERE, "make_payload_349_r1.py")

SRC_SHA1_R1 = "5ca926ae1636e921575e41205e2ba3578e2d1491"
SRC_LEN_R1 = 4911
SRC_SHA1_R1B = "38e9873d3e41c04ebb01e7cdcde1ee0856d00f3f"
SRC_LEN_R1B = 4917
VER_SHA1_R1 = "98ce4f2b11f9d81435ace99eb45e07fa16765f9e"
VER_LEN_R1 = 39697


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def read(p):
    with open(p, "rb") as fh:
        return fh.read()


def backup(p, tag):
    """Copy the old bytes aside under a versioned name; never overwrite one."""
    base = os.path.basename(p)
    dst = os.path.join(HERE, base.replace(".py", ".py." + tag)
                       if p.endswith(".py") else base.replace(".tex", ".tex." + tag))
    if os.path.exists(dst):
        print("  backup already exists, not overwritten: %s" % os.path.basename(dst))
    else:
        with open(dst, "wb") as fh:
            fh.write(read(p))
        print("  backup %s  (%d B, sha1 %s)"
              % (os.path.basename(dst), len(read(p)), sha1(read(p))))
    return dst


def sub1(data, old, new, tag, allow_noop=False):
    """Asserted single-occurrence byte replacement, idempotent: if `old` is
    absent and `new` is present an earlier run already applied the patch, which
    is reported rather than failed.  A pin whose value did not move is a
    permitted no-op only when allow_noop is set."""
    if data.count(old) == 0:
        assert data.count(new) >= 1, \
            "%s: occurrence absent and not already applied" % tag
        print("  %-38s ALREADY APPLIED" % tag)
        return data
    assert data.count(old) == 1, \
        "%s: expected exactly 1 occurrence, found %d" % (tag, data.count(old))
    out = data.replace(old, new)
    if out == data:
        assert allow_noop, "%s: replacement was a no-op" % tag
        print("  %-38s pin value identical, no byte moved" % tag)
        return out
    print("  %-38s %d B -> %d B  (delta %+d)"
          % (tag, len(data), len(out), len(out) - len(data)))
    return out


print("== 0. pins of the bytes on disk ==")
src0 = read(SRC)
ver0 = read(VER)
gen0 = read(GEN)
assert (sha1(src0), len(src0)) in ((SRC_SHA1_R1, SRC_LEN_R1),
                                   (SRC_SHA1_R1B, SRC_LEN_R1B)), \
    "payload source %s %d B matches neither the round-1 nor the round-1b pin" % (
        sha1(src0), len(src0))
print("  payload source      %d B  sha1 %s" % (len(src0), sha1(src0)))
print("  verify script       %d B  sha1 %s" % (len(ver0), sha1(ver0)))
print("  generator           %d B  sha1 %s" % (len(gen0), sha1(gen0)))
if (sha1(ver0), len(ver0)) == (VER_SHA1_R1, VER_LEN_R1):
    print("  verify script is at the round-1 pin; the r1b edits will be applied")
elif b"% (qvvS, 100.0 * qvvS / phiSn, phiSn, qvvC)," in ver0:
    print("  verify script already carries the fixed F5")
else:
    raise SystemExit("verify script is in an unknown state: sha1 %s %d B"
                     % (sha1(ver0), len(ver0)))

print("\n== 1. backups of the round-1 bytes ==")
backup(SRC, "v1.bak")
backup(VER, "v1.bak")
backup(GEN, "v1.bak")

# --------------------------------------------------------------- 2a payload
print("\n== 2a. payload source: the Lemma D conclusion ==")
OLD_P = (b"with \\(Q_{vv}\\) a nonzero constant-coefficient operator, so the "
         b"operator-norm\nNeumann criterion fails for every \\(\\epsilon\\ne0\\).\n")
NEW_P = (b"with \\(Q_{vv}\\) constant-coefficient; whenever \\(Q_{vv}\\phi\\ne0\\) "
         b"the\noperator-norm Neumann criterion fails for every "
         b"\\(\\epsilon\\ne0\\).\n")
src1 = sub1(src0, OLD_P, NEW_P, "payload: Lemma D conclusion")
assert src1.count(b"\n") == src0.count(b"\n"), "payload line count moved"
assert not src1.startswith(b"\xef\xbb\xbf"), "BOM introduced"
assert b"\r" not in src1, "CR introduced into the LF source"
assert all(len(ln) <= 98 for ln in src1.split(b"\n")), "a line exceeds 98 chars"
src1.decode("ascii")

# --------------------------------------------------------------- 2b verify
print("\n== 2b. verify script: check F5 ==")
ANCH = b"   gr[-1][1] / gr[0][1] > 6.0)\n"
F5_MARK = b"% (qvvS, 100.0 * qvvS / phiSn, phiSn, qvvC),"
F5 = ANCH + b'''
qvvS = l2(to_grid(diff_apply(QvvL, [sp.Integer(0)] * 4, sp.Integer(0), phS)))
qvvC = l2(to_grid(diff_apply(QvvL, [sp.Integer(0)] * 4, sp.Integer(0),
                             sp.Integer(1))))
phiSn = l2(to_grid(phS))
ok("F5 the t^2 coefficient of F4 is nonzero on the RECORDED witness: "
   "||Q_vv phi_S|| = %.4f, %.4f%% of ||phi_S|| = %.4f, while Q_vv annihilates "
   "every constant field (%.1f).  So the growth measured in F4 is the Q_vv term "
   "and not a grid artifact, the payload qualifier 'whenever Q_vv phi != 0' is "
   "satisfied by the witness this pack uses, and F5 has teeth on the constant "
   "field"
   % (qvvS, 100.0 * qvvS / phiSn, phiSn, qvvC),
   qvvS > 0.0 and qvvC == 0.0)
'''
if F5_MARK in ver0:
    ver1 = ver0
    print("  %-38s ALREADY APPLIED" % "verify: check F5")
else:
    ver1 = sub1(ver0, ANCH, F5, "verify: check F5")
    assert F5_MARK in ver1

# ------------------------------------------------------- 2c verify harness
print("\n== 2c. verify script: the harness rejects a non-bool condition ==")
OLD_OK = b'def ok(name, cond, detail=""):\n    N[0] += 1\n'
NEW_OK = (b'def _isbool(cond):\n'
          b'    """A condition must be a real bool.  A truthy non-bool (a tuple,\n'
          b'    a list, an ndarray) would pass a check vacuously: that is how the\n'
          b'    first insertion of F5 in this file reported PASS without ever\n'
          b'    evaluating its condition."""\n'
          b'    return isinstance(cond, (bool, np.bool_))\n\n\n'
          b'def ok(name, cond, detail=""):\n'
          b'    assert _isbool(cond), (\n'
          b'        "ok() condition is %s, not a bool: %s"\n'
          b'        % (type(cond).__name__, str(name)[:60]))\n'
          b'    N[0] += 1\n')
OLD_CTRL = (b'def ctrl(name, fired, detail=""):\n'
            b'    """Injected positive control: `fired` must be True, else this is a failure."""\n'
            b'    N[0] += 1\n')
NEW_CTRL = (b'def ctrl(name, fired, detail=""):\n'
            b'    """Injected positive control: `fired` must be True, else this is a failure."""\n'
            b'    assert _isbool(fired), (\n'
            b'        "ctrl() condition is %s, not a bool: %s"\n'
            b'        % (type(fired).__name__, str(name)[:60]))\n'
            b'    N[0] += 1\n')
ver1 = sub1(ver1, OLD_OK, NEW_OK, "verify: ok() bool assertion")
ver1 = sub1(ver1, OLD_CTRL, NEW_CTRL, "verify: ctrl() bool assertion")
compile(ver1.decode("utf-8"), VER, "exec")

# ------------------------------------------------------- 2d generator guard
print("\n== 2d. generator: the REQ guard that quoted the old sentence ==")
gen1 = sub1(gen0, b'("s3:Qvv-nonzero", b"nonzero constant-coefficient operator"),',
            b'("s3:Qvv-phi-nonzero", b"whenever \\\\(Q_{vv}\\\\phi\\\\ne0\\\\)"),',
            "generator: REQ guard s3")
compile(gen1.decode("utf-8"), GEN, "exec")

# --------------------------------------------------------------- 3 new pins
print("\n== 3. new pins, computed from the patched source ==")
with open(SRC, "wb") as fh:
    fh.write(src1)
with open(VER, "wb") as fh:
    fh.write(ver1)
with open(GEN, "wb") as fh:
    fh.write(gen1)

sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

pre = read(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex"))
ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")
assert pre.count(ANCHOR) == 1, "anchor not unique in PRE"
payload = pk.to_crlf_payload(src1)
post = pk.splice_before(pre, ANCHOR, payload)
pins = dict(
    SRC_SHA1=sha1(src1), SRC_LEN=len(src1),
    INS_SHA1=pk.sha1(payload), INS_LEN=len(payload),
    INS_CRLF=payload.count(b"\r\n"),
    POST_SHA1=pk.sha1(post), POST_LEN=len(post),
    POST_CRLF=post.count(b"\r\n"),
    POST_ANCHOR_LINE=pk.line_of(post, post.index(ANCHOR)),
    POST_PAYLOAD_FIRST=pk.line_of(post, post.index(payload)))
pins["POST_PAYLOAD_LAST"] = pins["POST_PAYLOAD_FIRST"] + payload.count(b"\n") - 1
print("  payload source : %d B  sha1 %s" % (pins["SRC_LEN"], pins["SRC_SHA1"]))
print("  verify script  : %d B  sha1 %s" % (len(ver1), sha1(ver1)))
print("  INS (CRLF)     : %d B  sha1 %s  %d CRLF"
      % (pins["INS_LEN"], pins["INS_SHA1"], pins["INS_CRLF"]))
print("  POST           : %d B  sha1 %s  %d CRLF"
      % (pins["POST_LEN"], pins["POST_SHA1"], pins["POST_CRLF"]))
print("  payload at POST lines %d-%d, anchor at POST line %d"
      % (pins["POST_PAYLOAD_FIRST"], pins["POST_PAYLOAD_LAST"],
         pins["POST_ANCHOR_LINE"]))

print("\n== 4. rewrite the generator pins from the computed values ==")
repl = [
    (b'SRC_SHA1 = "5ca926ae1636e921575e41205e2ba3578e2d1491"',
     b'SRC_SHA1 = "%s"' % pins["SRC_SHA1"].encode()),
    (b"SRC_LEN = 4911", b"SRC_LEN = %d" % pins["SRC_LEN"]),
    (b'INS_SHA1 = "046dc0954dd0f79647059f7a0da6499c7812e2af"',
     b'INS_SHA1 = "%s"' % pins["INS_SHA1"].encode()),
    (b"INS_LEN = 5002", b"INS_LEN = %d" % pins["INS_LEN"]),
    (b"INS_CRLF = 89", b"INS_CRLF = %d" % pins["INS_CRLF"]),
    (b'POST_SHA1 = "eee17ebeb63a384d99d4de6416d9e228787046a9"',
     b'POST_SHA1 = "%s"' % pins["POST_SHA1"].encode()),
    (b"POST_LEN = 1879196", b"POST_LEN = %d" % pins["POST_LEN"]),
    (b"POST_CRLF = 11897", b"POST_CRLF = %d" % pins["POST_CRLF"]),
    (b"POST_ANCHOR_LINE = 4581", b"POST_ANCHOR_LINE = %d" % pins["POST_ANCHOR_LINE"]),
    (b"POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST = 4492, 4580",
     b"POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST = %d, %d"
     % (pins["POST_PAYLOAD_FIRST"], pins["POST_PAYLOAD_LAST"])),
]
gen1 = read(GEN)
for old, new in repl:
    gen1 = sub1(gen1, old, new,
                "generator pin %s" % old.split(b" =")[0].decode(), allow_noop=True)
compile(gen1.decode("utf-8"), GEN, "exec")
with open(GEN, "wb") as fh:
    fh.write(gen1)

print("\nPATCH PASS")