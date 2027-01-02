#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Integrator splice for proposal 355 (ch10 eq:diagonal, remove v^{-1}).

Default: DRY RUN (derives, guards, compares; writes nothing).
--write: performs the in-place byte splice only if every guard passes.

Guards are written so that they CAN fail. Negative controls are included.
"""
import hashlib
import sys
import re

TARGET = "chapters/ch10-lorentz-locking.tex"
CERT = "proposals/355-ch10-diagonal-stabilizer-vfactor/chapters__ch10-lorentz-locking.tex.spliced.tex"

PIN_PRE_BYTES = 18582
PIN_PRE_SHA1 = "a13d4797891deb9a140f28fc5ef387ae6cd822e8"
PIN_POST_BYTES = 18576
PIN_POST_SHA1 = "b2ef337f7098599616d2c1db1acfab1c1a81cb34"

# Content anchors (CRLF-joined), as raw bytes. No line numbers.
A1_LINE = b"  =-\\,v^{-1}\\delta^I{}_B\\,\\beta^B{}_C\\,\\delta^C{}_J"
A1_POST = b"  =-\\,\\delta^I{}_B\\,\\beta^B{}_C\\,\\delta^C{}_J"
A3 = (b"  \\alpha^I{}_J\r\n"
      b"  =-\\,v^{-1}\\delta^I{}_B\\,\\beta^B{}_C\\,\\delta^C{}_J\r\n"
      b"   \\Big|_{\\text{locked \\(4\\times 4\\) block}},")
A3_POST = (b"  \\alpha^I{}_J\r\n"
           b"  =-\\,\\delta^I{}_B\\,\\beta^B{}_C\\,\\delta^C{}_J\r\n"
           b"   \\Big|_{\\text{locked \\(4\\times 4\\) block}},")
CTRL_A2 = b"v^{-2}"          # wrong exponent: must count 0
CTRL_A3 = b"v^{+1}"          # wrong sign/exponent: must count 0
CTRL_LABEL = b"\\label{eq:nope-355}"  # must count 0

STATUS_TOKENS = [b"Status:", b"Priority:", b"Completion:", b"CRITICAL PATH",
                 b"PROGRAMME CONDITIONAL", b"OPEN"]

fails = []
notes = []


def chk(cond, msg):
    if cond:
        notes.append("PASS " + msg)
    else:
        fails.append("FAIL " + msg)


def census(b):
    return {
        "bytes": len(b),
        "sha1": hashlib.sha1(b).hexdigest(),
        "CRLF": b.count(b"\r\n"),
        "loneLF": b.count(b"\n") - b.count(b"\r\n"),
        "loneCR": b.count(b"\r") - b.count(b"\r\n"),
        "BOM": b[:3] == b"\xef\xbb\xbf",
        "lines": len(b.split(b"\r\n")),
        "label": len(re.findall(rb"\\label\{", b)),
        "ref": len(re.findall(rb"\\ref\{", b)),
        "eqref": len(re.findall(rb"\\eqref\{", b)),
        "cite": len(re.findall(rb"\\cite[a-zA-Z]*\{", b)),
        "longest_line": max(len(x) for x in b.split(b"\r\n")),
        "status": {t.decode(): b.count(t) for t in STATUS_TOKENS},
    }


def main():
    do_write = "--write" in sys.argv

    pre = open(TARGET, "rb").read()
    cpre = census(pre)
    chk(cpre["bytes"] == PIN_PRE_BYTES, "PRE bytes == %d (got %d)" % (PIN_PRE_BYTES, cpre["bytes"]))
    chk(cpre["sha1"] == PIN_PRE_SHA1, "PRE sha1 == %s (got %s)" % (PIN_PRE_SHA1, cpre["sha1"]))
    chk(cpre["CRLF"] == 415, "PRE CRLF == 415 (got %d)" % cpre["CRLF"])
    chk(cpre["loneLF"] == 0, "PRE lone LF == 0 (got %d)" % cpre["loneLF"])
    chk(cpre["loneCR"] == 0, "PRE lone CR == 0 (got %d)" % cpre["loneCR"])
    chk(not cpre["BOM"], "PRE has no BOM")

    # ---- anchor guards, with negative controls ----
    n1 = pre.count(A1_LINE)
    n3 = pre.count(A3)
    npost = pre.count(A1_POST)
    npost3 = pre.count(A3_POST)
    c2 = pre.count(CTRL_A2)
    c3 = pre.count(CTRL_A3)
    c4 = pre.count(CTRL_LABEL)
    chk(n1 == 1, "single-line anchor occurs exactly once (got %d)" % n1)
    chk(n3 == 1, "three-line anchor occurs exactly once (got %d)" % n3)
    chk(npost == 0, "POST line absent from PRE (got %d)" % npost)
    chk(npost3 == 0, "POST three-line form absent from PRE (got %d)" % npost3)
    chk(c2 == 0, "CONTROL wrong exponent v^{-2} counts 0 (got %d) [non-vacuous]" % c2)
    chk(c3 == 0, "CONTROL v^{+1} counts 0 (got %d) [non-vacuous]" % c3)
    chk(c4 == 0, "CONTROL label eq:nope-355 counts 0 (got %d) [non-vacuous]" % c4)
    # the anchor must be inside the equation labelled eq:diagonal
    i_lab = pre.find(b"\\label{eq:diagonal}")
    i_anc = pre.find(A1_LINE)
    chk(i_lab != -1 and i_anc != -1 and i_lab < i_anc and i_anc - i_lab < 120,
        "anchor sits inside eq:diagonal (label at %d, anchor at %d)" % (i_lab, i_anc))
    # exactly one occurrence of the bare factor v^{-1} on the anchor line
    a1_lines = [x for x in pre.split(b"\r\n") if x == A1_LINE]
    chk(len(a1_lines) == 1 and a1_lines[0].count(b"v^{-1}") == 1,
        "anchor line contains exactly one v^{-1}")

    # ---- independent derivation: remove that one occurrence ----
    derived = pre.replace(A1_LINE, A1_POST, 1)
    chk(derived != pre, "DERIVED differs from PRE (splice actually changed bytes)")
    chk(len(derived) - len(pre) == -6, "delta is exactly -6 bytes (got %d)" % (len(derived) - len(pre)))
    # a second, structurally different route: cut the 6 bytes 'v^{-1}' at its index.
    # Line layout: i+0..1 spaces, i+2 '=', i+3 '-', i+4 '\', i+5 ',', i+6..i+11 'v^{-1}'.
    k = i_anc + 6
    chk(pre[k:k + 6] == b"v^{-1}", "index route: the 6 bytes at the computed offset are v^{-1} (got %r)" % pre[k:k + 6])
    cut = pre[:k] + pre[k + 6:]
    chk(cut == derived, "second route (index cut) agrees with replace route")
    chk(cut.count(b"v^{-1}") == pre.count(b"v^{-1}") - 1, "v^{-1} count drops by exactly 1")

    pl = pre.split(b"\r\n")
    dl = derived.split(b"\r\n")
    chk(len(pl) == len(dl), "line count unchanged (%d vs %d)" % (len(pl), len(dl)))
    diff = [(i, pl[i], dl[i]) for i in range(min(len(pl), len(dl))) if pl[i] != dl[i]]
    chk(len(diff) == 1, "exactly one line differs (got %d)" % len(diff))
    if diff:
        i, a, b_ = diff[0]
        chk(i + 1 == 90, "the differing line is line 90 (got %d)" % (i + 1))
        chk(len(a) == 51 and len(b_) == 45, "differing line 51 -> 45 bytes (got %d -> %d)" % (len(a), len(b_)))
        chk(b_ == A1_POST, "the new line is byte-identical to the POST line")
    chk(census(derived)["CRLF"] == cpre["CRLF"], "CRLF count unchanged by splice")
    chk(census(derived)["loneLF"] == 0, "no lone LF introduced")
    chk(census(derived)["loneCR"] == 0, "no lone CR introduced")
    chk(census(derived)["BOM"] is False, "no BOM introduced")
    chk(census(derived)["longest_line"] <= cpre["longest_line"],
        "no line grew (longest %d -> %d)" % (cpre["longest_line"], census(derived)["longest_line"]))

    cder = census(derived)
    chk(cder["bytes"] == PIN_POST_BYTES, "DERIVED bytes == %d (got %d)" % (PIN_POST_BYTES, cder["bytes"]))
    chk(cder["sha1"] == PIN_POST_SHA1, "DERIVED sha1 == %s (got %s)" % (PIN_POST_SHA1, cder["sha1"]))

    # ---- compare against the gatekeeper's spliced certificate ----
    cert = open(CERT, "rb").read()
    ccert = census(cert)
    chk(cert == derived, "DERIVED is byte-identical to the certificate file")
    chk(ccert["bytes"] == PIN_POST_BYTES, "CERT bytes == %d (got %d)" % (PIN_POST_BYTES, ccert["bytes"]))
    chk(ccert["sha1"] == PIN_POST_SHA1, "CERT sha1 == %s (got %s)" % (PIN_POST_SHA1, ccert["sha1"]))
    chk(ccert["CRLF"] == 415 and ccert["loneLF"] == 0 and not ccert["BOM"],
        "CERT EOL/BOM: CRLF=%d loneLF=%d BOM=%s" % (ccert["CRLF"], ccert["loneLF"], ccert["BOM"]))

    # ---- census before/after ----
    for k in ("label", "ref", "eqref", "cite"):
        chk(cder[k] == cpre[k], "%s count unchanged: %d -> %d" % (k, cpre[k], cder[k]))
    chk(cder["status"] == cpre["status"], "status/priority/completion token counts unchanged")

    # ---- report ----
    print("=== CENSUS PRE  ===")
    for k in sorted(cpre):
        print("  %-13s %s" % (k, cpre[k]))
    print("=== CENSUS POST ===")
    for k in sorted(cder):
        print("  %-13s %s" % (k, cder[k]))
    print()
    for n in notes:
        print(n)
    print()
    if fails:
        for f in fails:
            print(f)
        print("GUARDS FAILED: %d -- no write performed" % len(fails))
        return 1
    print("ALL %d GUARDS PASSED" % len(notes))
    if do_write:
        open(TARGET, "wb").write(derived)
        post = open(TARGET, "rb").read()
        print("WROTE %s : %d bytes sha1 %s" % (TARGET, len(post), hashlib.sha1(post).hexdigest()))
        chk2 = post == derived and hashlib.sha1(post).hexdigest() == PIN_POST_SHA1
        print("POST-VERIFY:", "OK" if chk2 else "MISMATCH")
        return 0 if chk2 else 1
    print("DRY RUN: nothing written")
    return 0


if __name__ == "__main__":
    sys.exit(main())