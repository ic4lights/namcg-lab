# -*- coding: utf-8 -*-
"""
r4_record_edit.py -- round-4 CLERICAL record edits to proposal-r3.md (item 245).

Applies EXACTLY the two verbatim replacement texts the gatekeeper supplied in
review-r3.md, section "## Corrected snippet" (Edit 1 = the Change-1 POST-pin
model paragraph; Edit 2 = the D9 integrator-instruction sentence). The two
replacement blocks are extracted programmatically from review-r3.md so that no
transcription of the gatekeeper's text can enter this package.

No new mathematics, no scope change, no status/priority/completion label change.
The manuscript payload (payload_r3.tex and the fenced block inside
proposal-r3.md) MUST NOT change: this script hashes it before and after and
asserts byte-identity with the round-3 pins.

Usage:
    python -I -X utf8 r4_record_edit.py            # dry run, prints a diff
    python -I -X utf8 r4_record_edit.py --apply    # write proposal-r3.md
"""
import difflib
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROP = os.path.join(HERE, "proposal-r3.md")
REVIEW = os.path.join(HERE, "review-r3.md")
PAYLOAD = os.path.join(HERE, "payload_r3.tex")

PAYLOAD_SHA1 = "e9c291b83adff55d90a2d7d4ea2b26944117719a"
PAYLOAD_BYTES = 1710
PAYLOAD_LINES = 24

APPLY = "--apply" in sys.argv[1:]

_nfail = 0


def check(cond, msg):
    global _nfail
    if cond:
        print("ok   : " + msg)
    else:
        _nfail += 1
        print("FAIL : " + msg)
    return cond


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


# ---------------------------------------------------------------- guards ----
def expect_absent(hay, needle):
    if needle in hay:
        raise AssertionError("needle present but must be absent: %r" % needle)


def expect_present(hay, needle):
    if needle not in hay:
        raise AssertionError("needle absent but must be present: %r" % needle)


def scan_fenced_blocks(text):
    """Return the contents of every ```-fenced block, in order (no trailing NL)."""
    blocks = []
    i = 0
    while True:
        a = text.find("```\n", i)
        if a < 0:
            return blocks
        b = text.find("\n```", a + 4)
        if b < 0:
            die("unterminated fence")
        blocks.append(text[a + 4:b])
        i = b + 4  # step past the closing fence, not onto it
    return blocks


def run_positive_controls():
    """Every guard used below is proved to fire on a deliberately bad input."""
    for needle in ("1,760", "1,391,256"):
        try:
            expect_absent("xx " + needle + " yy", needle)
        except AssertionError:
            print("ctrl : expect_absent FIRED on present needle %r" % needle)
        else:
            die("positive control failed: expect_absent did not fire on %r" % needle)
    try:
        expect_present("nothing here", "1,737")
    except AssertionError:
        print("ctrl : expect_present FIRED on absent needle")
    else:
        die("positive control failed: expect_present did not fire on absent needle")
    try:
        if "dup dup".count("dup") != 1:
            raise AssertionError("marker not unique")
    except AssertionError:
        print("ctrl : uniqueness guard FIRED on a duplicated marker")
    else:
        die("positive control failed: uniqueness guard did not fire")
    # fence scanner control: a synthetic pair of blocks must come back as two,
    # with the closing fence never re-read as an opening fence.
    sample = "pre\n```\nAAA\nBBB\n```\nmid\n```\nCCC\n```\npost\n"
    got = scan_fenced_blocks(sample)
    if got == ["AAA\nBBB", "CCC"]:
        print("ctrl : fence scanner control OK (2 blocks, closing fence not re-read)")
    else:
        die("fence scanner control failed: %r" % (got,))
    try:
        scan_fenced_blocks("```\nnever closed\n")
    except SystemExit:
        print("ctrl : unterminated-fence guard FIRED")
    else:
        die("positive control failed: unterminated-fence guard did not fire")


# ------------------------------------------------- review-r3.md extraction --
def extract_replacements():
    rev = open(REVIEW, "rb").read().decode("utf-8")
    if "## Corrected snippet" not in rev:
        die("review-r3.md has no '## Corrected snippet' section")
    sec = rev[rev.index("## Corrected snippet"):]
    blocks = scan_fenced_blocks(sec)
    if not check(len(blocks) == 2,
                 "review-r3.md 'Corrected snippet' holds exactly 2 fenced blocks (got %d)"
                 % len(blocks)):
        die("cannot proceed")
    A = blocks[0].split("\n")
    B = blocks[1].split("\n")

    check(len(A) == 11, "Edit-1 block has 11 lines (got %d)" % len(A))
    check(all(l.startswith("  ") for l in A), "Edit-1 block keeps the gatekeeper's 2-space indent")
    for needle in ("1,737", "1,391,233", "7,137 + 25 = 7,162",
                   "160d9fbb9f18f592a39de3f4d9dd7f572bae869e", "review-r2.md",
                   "pk.to_crlf_payload"):
        check(needle in blocks[0], "Edit-1 block contains %r" % needle)
    for needle in ("1,760", "1,391,256"):
        try:
            expect_absent(blocks[0], needle)
            print("ok   : Edit-1 block free of superseded figure %r" % needle)
        except AssertionError:
            check(False, "Edit-1 block must not contain %r" % needle)

    check(len(B) == 3, "Edit-2 block has 3 lines (got %d)" % len(B))
    for needle in ("1,737", "1,391,233", "Change 1"):
        check(needle in blocks[1], "Edit-2 block contains %r" % needle)
    for needle in ("1,760", "1,391,256"):
        try:
            expect_absent(blocks[1], needle)
            print("ok   : Edit-2 block free of superseded figure %r" % needle)
        except AssertionError:
            check(False, "Edit-2 block must not contain %r" % needle)
    return A, B


# ------------------------------------------------------- payload integrity --
def payload_fenced_block(text):
    fence = "```latex\n"
    if text.count(fence) != 1:
        die("expected exactly one ```latex fence in proposal-r3.md (got %d)"
            % text.count(fence))
    a = text.index(fence) + len(fence)
    b = text.index("\n```", a)
    return text[a:b].encode("utf-8")


def verify_payload(tag, text):
    blk = payload_fenced_block(text)
    disk = open(PAYLOAD, "rb").read()
    check(hashlib.sha1(blk).hexdigest() == PAYLOAD_SHA1,
          "%s: fenced block sha1 = %s" % (tag, hashlib.sha1(blk).hexdigest()))
    check(len(blk) == PAYLOAD_BYTES,
          "%s: fenced block %d B (pin %d B)" % (tag, len(blk), PAYLOAD_BYTES))
    check(blk.count(b"\n") == PAYLOAD_LINES - 1 and not blk.endswith(b"\n"),
          "%s: fenced block %d lines, no trailing LF" % (tag, blk.count(b"\n") + 1))
    check(b"\r" not in blk, "%s: fenced block carries no CR" % tag)
    check(blk == disk, "%s: fenced block byte-identical to payload_r3.tex" % tag)
    check(hashlib.sha1(disk).hexdigest() == PAYLOAD_SHA1 and len(disk) == PAYLOAD_BYTES,
          "%s: payload_r3.tex on disk still %s / %d B"
          % (tag, hashlib.sha1(disk).hexdigest(), len(disk)))


# ------------------------------------------------------------------- edits --
def apply_edits(t, A, B):
    # ---- Edit 1: the POST-pin model paragraph in the Change-1 section ----
    m_start = "Under that join the arithmetic is:"
    m_end = "and that no line lost its CR."
    m_pre = "payload's last line and the anchor."
    check(t.count(m_start) == 1, "Edit-1 start marker occurs exactly once")
    check(t.count(m_end) == 1, "Edit-1 end marker occurs exactly once")
    i = t.index(m_start)
    j = t.index(m_end)
    if not check(j > i, "Edit-1 end marker follows its start marker"):
        die("Edit-1 markers out of order")
    ls = t.rfind("\n", 0, i) + 1
    prefix = t[ls:i]
    if not check(prefix.rstrip().endswith(m_pre),
                 "Edit-1 line-initial text preserved: %r" % prefix.rstrip()):
        die("unexpected Edit-1 prefix")
    end = j + len(m_end)
    if not check(t[end:end + 1] == "\n", "Edit-1 region ends at a line break"):
        die("Edit-1 region not line-terminated")
    old1 = t[ls:end + 1]
    check(t.count(old1) == 1, "Edit-1 old region occurs exactly once")
    new1 = prefix.rstrip() + "\n" + "\n".join(A) + "\n"

    # ---- Edit 2: the D9 sentence ----
    n_start = "Recorded here so the integrator's POST arithmetic uses 22 and"
    n_pre = "The phrase alone is 21."
    n_end = "does not exist in\nthe payload."
    check(t.count(n_start) == 1, "Edit-2 start marker occurs exactly once")
    check(t.count(n_end) == 1, "Edit-2 end marker occurs exactly once")
    i2 = t.index(n_start)
    j2 = t.index(n_end)
    if not check(j2 > i2, "Edit-2 end marker follows its start marker"):
        die("Edit-2 markers out of order")
    k2 = t.rfind(n_pre, 0, i2)
    if not check(k2 >= 0 and t[k2:i2] == n_pre + " ",
                 "Edit-2 preceding sentence preserved verbatim: %r" % t[k2:i2]):
        die("unexpected Edit-2 prefix")
    end2 = j2 + len(n_end)
    if not check(t[end2:end2 + 1] == "\n", "Edit-2 region ends at a line break"):
        die("Edit-2 region not line-terminated")
    old2 = t[k2:end2 + 1]
    check(t.count(old2) == 1, "Edit-2 old region occurs exactly once")
    new2 = n_pre + "\n" + "\n".join(B) + "\n"

    t2 = t.replace(old1, new1, 1).replace(old2, new2, 1)

    # ---- round-trip guard: undoing both edits must reproduce the original ----
    check(t2.count(new1) == 1 and t2.count(new2) == 1, "both new regions occur exactly once")
    t_back = t2.replace(new1, old1, 1).replace(new2, old2, 1)
    check(t_back == t, "round-trip: undoing the two edits reproduces the original file exactly")
    return t2


def main():
    run_positive_controls()
    A, B = extract_replacements()

    raw = open(PROP, "rb").read()
    t = raw.decode("utf-8")
    before_sha1 = hashlib.sha1(raw).hexdigest()
    print("\n== proposal-r3.md BEFORE ==")
    print("   sha1 %s  %d B  %d lines  CR %d"
          % (before_sha1, len(raw), raw.count(b"\n"), raw.count(b"\r")))
    check("\r" not in t, "proposal-r3.md carries no CR (LF-only record file)")
    verify_payload("BEFORE", t)
    for needle in ("1,760", "1,391,256"):
        check(t.count(needle) > 0,
              "superseded figure %r present before the edit (count %d)"
              % (needle, t.count(needle)))

    t2 = apply_edits(t, A, B)

    print("\n== proposal-r3.md AFTER (in memory) ==")
    check("\r" not in t2, "no CR introduced")
    for needle in ("1,760", "1,391,256"):
        try:
            expect_absent(t2, needle)
            print("ok   : superseded figure %r no longer occurs anywhere in proposal-r3.md"
                  % needle)
        except AssertionError:
            check(False, "superseded figure %r still present" % needle)
    for needle in ("1,737", "1,391,233", "160d9fbb9f18f592a39de3f4d9dd7f572bae869e"):
        check(needle in t2, "corrected figure %r present after the edit (count %d)"
              % (needle, t2.count(needle)))
    verify_payload("AFTER", t2)

    if not APPLY:
        print("\n-- dry run: no file written --")
        d = difflib.unified_diff(t.split("\n"), t2.split("\n"),
                                 fromfile="proposal-r3.md (before)",
                                 tofile="proposal-r3.md (after)", lineterm="", n=2)
        for line in d:
            print(line)
        print("\n%s  (%d failed check%s)"
              % ("ALL CHECKS PASSED" if _nfail == 0 else "CHECKS FAILED",
                 _nfail, "" if _nfail == 1 else "s"))
        return 0 if _nfail == 0 else 1

    out = t2.encode("utf-8")
    with open(PROP, "wb") as fh:
        fh.write(out)
    after_sha1 = hashlib.sha1(out).hexdigest()
    print("\n== written ==")
    print("   sha1 %s  %d B  %d lines  CR %d"
          % (after_sha1, len(out), out.count(b"\n"), out.count(b"\r")))

    # independent re-read from disk
    reread = open(PROP, "rb").read()
    check(reread == out, "file on disk byte-identical to what was written")
    verify_payload("ON-DISK", reread.decode("utf-8"))
    check(b"1,760" not in reread and b"1,391,256" not in reread,
          "on-disk file free of the superseded figures")
    print("\n%s  (%d failed check%s)"
          % ("ALL CHECKS PASSED" if _nfail == 0 else "CHECKS FAILED",
             _nfail, "" if _nfail == 1 else "s"))
    return 0 if _nfail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())