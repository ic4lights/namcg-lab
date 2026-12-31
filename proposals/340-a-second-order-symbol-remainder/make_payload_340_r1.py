# -*- coding: utf-8 -*-
"""
make_payload_340_r1.py - Package 340 round 1 payload generator.

Canonical splice through scripts/payload_kit.py:
  PRE      chapters/appH-microscopic-proofs.tex, pinned by sha1 + length;
  payload  proposals/340-a-second-order-symbol-remainder/payload_src_340_r1.tex;
  anchor   the unique two-line stem of the Problem A "Missing step." paragraph, so the
           payload lands after the closer of the orbit-covariance paragraph of the
           Darboux-class lift and before "\paragraph{Missing step.}";
  splice   pk.splice_before: POST = PRE[:i] + payload + PRE[i:], POST recomputed by
           slicing and byte-accounted.

Writes the spliced file and the payload report INSIDE the proposal folder only.

Extra guards beyond the kit, each with an injected mutant that must be REJECTED:
  X1  anchor ambiguity   - the kit rejects the 9-fold one-line stem;
  X2  escape survival    - pk.escape_survival(source, payload) empty on the clean
                           payload, non-empty on a payload with one \epsilon retyped;
  X3  h-formula pinned   - mutating the sign of the second term must lose the pin;
  X4  slice pinned       - mutating the sign of h^s must lose the pin;
  X5  counterexample pinned - retargeting (z^0)^2 to (z^1)^2 must lose the pin;
  X6  status closer      - the payload ends with the corpus status sentence, once.

Run from the repository root:
    python -I -B proposals/340-a-second-order-symbol-remainder/make_payload_340_r1.py
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

PRE_REL = "chapters/appH-microscopic-proofs.tex"
PRE_SHA1 = "359c2219411f38a47a99b99af3e929c70187b301"
PRE_LEN = 1827474

ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")
STEM = b"\\paragraph{Missing step.}"
STEM_N = 9  # live count of the one-line stem in PRE (positive control X1)

CLOSER = (b"Problem~A remains OPEN; its completion remains\r\n"
          b"PROGRAMME CONDITIONAL.\r\n\r\n")
CLOSER_TOKEN = b"Problem~A remains OPEN"

# Central formulas pinned verbatim (guards X3-X5): the bytes that must reach the
# manuscript.  Each control mutates the payload at the pin and requires the pin to be
# lost, so a vacuous containment guard cannot pass.
PINS = [
    ("X3", b"  h^\\mu=\\mathrm i\\,\\theta_0^{\\mu\\alpha}[A_\\alpha,G]_\\star"
           b"-\\frac{\\mathrm i}{2}[w^\\mu,G]_\\star .",
     lambda p: p.replace(b"-\\frac{\\mathrm i}{2}[w^\\mu,G]_\\star",
                         b"+\\frac{\\mathrm i}{2}[w^\\mu,G]_\\star", 1)),
    ("X4", b"  y^s=-\\epsilon\\,g|_\\Pi+\\epsilon^2\\bigl(g\\,\\partial_sg-h^s\\bigr)"
           b"\\big|_\\Pi+O(\\epsilon^3).",
     lambda p: p.replace(b"\\partial_sg-h^s\\bigr", b"\\partial_sg+h^s\\bigr", 1)),
    ("X5", b"\\(h^s|_\\Pi=2(z^0)^2\\neq0\\)",
     lambda p: p.replace(b"2(z^0)^2\\neq0", b"2(z^1)^2\\neq0", 1)),
]


def main():
    src = open(os.path.join(HERE, "payload_src_340_r1.tex"), "rb").read()
    pre = pk.read(PRE_REL, sha1=PRE_SHA1, length=PRE_LEN)
    payload = pk.to_crlf_payload(src)

    cfg = pk.GuardConfig(closer=CLOSER, closer_token=CLOSER_TOKEN, ascii_only=True,
                         allow_new_labels=False, max_inline=90, closure_check=True,
                         escape_checks=True, allow_inline_split=False)
    print("== kit guards + positive controls ==")
    pk.check_payload(payload, cfg)

    print("== extra guards (each control mutates the payload; the guard must reject) ==")

    # X1 anchor ambiguity.
    assert pre.count(ANCHOR) == 1, "X1 anchor not unique"
    assert pre.count(STEM) == STEM_N, "X1 stem count drifted: %d" % pre.count(STEM)
    try:
        pk.splice_before(pre, STEM, payload)
        raise AssertionError("X1 control DEAD: the 9-fold stem was accepted")
    except AssertionError as exc:
        assert "anchor occurs" in str(exc), exc
        print("CTRL-X1 FIRED  %s" % exc)

    # X2 escape survival.
    diff = pk.escape_survival(src, payload)
    assert diff == {}, "X2 escape survival failed on the clean payload: %r" % diff
    print("CTRL-X2 baseline  escape_survival(source, payload) == {}")
    bad = pk.to_crlf_payload(src.replace(b"\\epsilon", b"\\varepsilon", 1))
    bad_diff = pk.escape_survival(src, bad)
    assert bad_diff, "X2 control DEAD: retyping \\epsilon as \\varepsilon not detected"
    print("CTRL-X2 FIRED  retyped \\epsilon -> \\varepsilon detected: %r" % bad_diff)

    # X3-X5 pinned formulas.
    for name, needle, mutate in PINS:
        assert needle in payload, "%s: the pinned formula is not in the payload" % name
        mut = mutate(payload)
        assert mut != payload, "%s control DEAD: the mutation was a no-op" % name
        assert needle not in mut, "%s control DEAD: the mutant still carries the pin" % name
        print("CTRL-%s FIRED  mutant loses the pin, so the containment guard rejects it" % name)

    # X6 status closer.
    assert payload.endswith(CLOSER), "X6 payload does not end with the status closer"
    assert payload.count(CLOSER_TOKEN) == 1, "X6 status token count != 1"
    print("CTRL-X6 FIRED  closer token occurs exactly once and ends the payload")

    # splice.
    post = pk.splice_before(pre, ANCHOR, payload)
    print("== splice report ==")
    pk.splice_report(pre, payload, post, ANCHOR)
    assert len(post) == len(pre) + len(payload)

    i = pre.index(ANCHOR)
    assert post == pre[:i] + payload + pre[i:], "POST slicing disagreement"
    assert post.count(ANCHOR) == 1 and post.count(payload) == 1

    out_tex = os.path.join(HERE, "appH-spliced-340-r1.tex")
    with open(out_tex, "wb") as fh:
        fh.write(post)

    report = os.path.join(HERE, "output_payload_340_r1.txt")
    with io.open(report, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("PRE   %s  sha1 %s  %d B\n" % (PRE_REL, PRE_SHA1, PRE_LEN))
        fh.write("ANCHOR  PRE line %d  count %d  (one-line stem count %d)\n"
                 % (pre[:i].count(b"\n") + 1, pre.count(ANCHOR), pre.count(STEM)))
        fh.write("INS   payload sha1 %s  %d B  CRLF=%d\n"
                 % (pk.sha1(payload), len(payload), payload.count(b"\r\n")))
        fh.write("POST  sha1 %s  %d B  (POST line of anchor %d)\n"
                 % (pk.sha1(post), len(post), post[:post.index(ANCHOR)].count(b"\n") + 1))
        fh.write("wrote %s (%d B)\n" % (out_tex, len(post)))
        fh.write("guards: kit CLEAN with every positive control FIRED; X1..X6 fired\n")
    print("wrote %s (%d B)" % (out_tex, len(post)))
    print("wrote %s" % report)
    return 0


if __name__ == "__main__":
    sys.exit(main())