# -*- coding: utf-8 -*-
"""
make_payload_325_r1.py - Package 325 round 1 payload generator.

Pins PRE by sha1+length, loads the payload source, runs the shared kit
guards with every positive control, splices canonically before the unique
two-line Problem A missing-step anchor, writes the spliced file and the
splice report inside the proposal folder only, and runs two extra guards
of its own with positive controls:
  G1  anchor uniqueness (the kit's splice_before asserts it; the control
      uses the 8-fold-occurring one-line paragraph stem and must raise);
  G2  escape survival (kit function; the control injects the item-144
      CR-eating corruption and the diff must be non-empty).

Run from the repository root:
    python -I -B proposals/325-a-nonconstant-background-algebra-lift/make_payload_325_r1.py
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

PRE_SHA1 = "f4f130e1afbcb35ac0be1d6b03c934ebee9630f4"
PRE_LEN = 1811292

ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")

CLOSER = (b"Problem~A remains OPEN; its completion remains PROGRAMME\r\n"
          b"CONDITIONAL.\r\n\r\n")


def main():
    out = []

    def say(s):
        out.append(s)
        print(s)

    pre = pk.read("chapters/appH-microscopic-proofs.tex", sha1=PRE_SHA1, length=PRE_LEN)
    say("PRE pinned: sha1 %s, %d B" % (PRE_SHA1, PRE_LEN))

    src = io.open(os.path.join(HERE, "payload_src_r1.tex"), "rb").read()
    payload = pk.to_crlf_payload(src)
    say("INS  sha1 %s, %d B, CRLF=%d" % (pk.sha1(payload), len(payload),
                                         payload.count(b"\r\n")))

    cfg = pk.GuardConfig(closer=CLOSER, closer_token=b"Problem~A remains OPEN")
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        pk.check_payload(payload, cfg, verbose=True)
    for line in buf.getvalue().splitlines():
        say(line)

    # G2: escape survival, with positive control
    diff = pk.escape_survival(src, payload)
    say("G2 escape survival src->payload diff: %r" % (diff,))
    assert diff == {}, diff
    bad = pk.escape_survival(src.replace(b"\\theta", b"\r\nho"), payload)
    say("G2/CTRL CR-eating corruption detected: %s" % ("YES" if bad else "NO"))
    assert bad, "escape-survival control did not fire"

    # G1: anchor uniqueness control (one-line stem occurs 8 times)
    stem = b"\\paragraph{Missing step.}"
    n_stem = pre.count(stem)
    say("G1 one-line stem occurs %d times; two-line anchor occurs %d times"
        % (n_stem, pre.count(ANCHOR)))
    assert n_stem > 1 and pre.count(ANCHOR) == 1
    try:
        pk.splice_before(pre, stem, payload)
        say("G1/CTRL non-unique anchor splice: DID NOT RAISE")
        raise SystemExit(1)
    except AssertionError as e:
        say("G1/CTRL non-unique anchor splice raised: %s" % (e,))

    post = pk.splice_before(pre, ANCHOR, payload)
    pk.splice_report(pre, payload, post, ANCHOR)
    say("POST sha1 %s, %d B (PRE + %d B payload)" % (pk.sha1(post), len(post),
                                                     len(payload)))

    dst = os.path.join(HERE, "appH-spliced.tex")
    with open(dst, "wb") as fh:
        fh.write(post)
    say("wrote %s" % dst)

    with io.open(os.path.join(HERE, "output_payload_r1.txt"), "w",
                 encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")
    say("wrote output_payload_r1.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())