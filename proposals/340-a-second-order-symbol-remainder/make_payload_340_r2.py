# -*- coding: utf-8 -*-
"""
make_payload_340_r2.py - Package 340 round 2 payload generator.

Round 2 applies the four gatekeeper corrections S-1..S-4 (review-r1.md Sec. 6) to the
round-1 payload source and nothing else:

  S-1 (B1)  the 4D Poisson-reduction display: the round-1 form carried a spurious factor
            2 and dropped the antisymmetrisation; round 2 states the double sum over
            alpha, beta != s and its antisymmetrised alpha < beta form.
  S-2 (B2)  the degree bound on h^mu: max(deg A + deg G - 2, 2 deg G - 3), because the
            w-part -(i/2)[w^mu,G]_star has Poisson degree 2 deg G - 3.
  S-3 (M1)  "the exact slice is O(eps^3)" -> "the second-order coefficient of the slice
            vanishes: y^s = -eps g|_Pi + O(eps^3)".
  S-4 (M4)  the closing status sentence is reworded so that it is no longer the rendered
            twin of the closer of the paragraph immediately before the insertion point.

The r1 source is NOT modified; it stays byte-pinned and auditable.  This script proves
that the r2 source is exactly r1 + S-1..S-4 (guard X0, with an injected mutant), then runs
the kit guards and the extra guards X1..X10, each with an injected positive control that
must FIRE, and performs the canonical splice.

Run from the repository root:
    python -I -B proposals/340-a-second-order-symbol-remainder/make_payload_340_r2.py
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

# Round-2 closer (correction S-4).  The round-1 closer was the rendered twin of the
# closer of the paragraph immediately preceding the insertion point (appH L3699-3700).
CLOSER = (b"This determination leaves Problem~A OPEN and its completion\r\n"
          b"PROGRAMME CONDITIONAL.\r\n\r\n")
CLOSER_TOKEN = b"leaves Problem~A OPEN"

# ---------------------------------------------------------------- the four corrections
# Each is applied to the round-1 source bytes (after EOL normalisation) and must match
# exactly once.  Guard X0 proves payload_src_340_r2.tex == r1 + S-1..S-4 exactly.
CORRECTIONS = [
    ("S-1",  # B1: 4D Poisson reduction, spurious factor 2 and missing antisymmetrisation
     b"  2\\mathrm i\\sum_{\\alpha<\\beta,\\ \\alpha,\\beta\\neq s}\\theta_0^{\\alpha\\beta}\n"
     b"  (\\partial_\\alpha f)(\\partial_\\beta h)\\big|_\\Pi ,\n",
     b"  \\mathrm i\\sum_{\\alpha,\\beta\\neq s}\\theta_0^{\\alpha\\beta}\n"
     b"  (\\partial_\\alpha f)(\\partial_\\beta h)\\big|_\\Pi\n"
     b"  =\\mathrm i\\sum_{\\alpha<\\beta,\\ \\alpha,\\beta\\neq s}\\theta_0^{\\alpha\\beta}\n"
     b"  \\bigl[(\\partial_\\alpha f)(\\partial_\\beta h)"
     b"-(\\partial_\\beta f)(\\partial_\\alpha h)\\bigr]\n"
     b"  \\Big|_\\Pi ,\n"),
    ("S-2",  # B2: degree bound on h^mu misses the w-part
     b"most \\(3\\), and \\(h^\\mu\\) has degree at most \\(\\deg A+\\deg G-2\\); the cut, the\n",
     b"most \\(3\\), and \\(h^\\mu\\) has degree at most\n"
     b"\\(\\max(\\deg A+\\deg G-2,\\ 2\\deg G-3)\\); the cut, the\n"),
    ("S-3",  # M1: "the exact slice is O(eps^3)" is false as written
     b"is odd as well, so \\(h^s|_\\Pi=0\\) and \\(\\partial_sg|_\\Pi=0\\) "
     b"and the exact slice is\n"
     b"\\(O(\\epsilon^3)\\). In dimension four with "
     b"\\(\\theta_0^{01}=\\theta_0^{23}=1\\) and slice\n",
     b"is odd as well, so \\(h^s|_\\Pi=0\\) and \\(\\partial_sg|_\\Pi=0\\), "
     b"and the second-order\n"
     b"coefficient of the slice vanishes: "
     b"\\(y^s=-\\epsilon\\,g|_\\Pi+O(\\epsilon^3)\\). In\n"
     b"dimension four with \\(\\theta_0^{01}=\\theta_0^{23}=1\\) and slice\n"),
    ("S-4",  # M4: closer no longer the rendered twin of the preceding paragraph's closer
     b"Problem~A remains OPEN; its completion remains\nPROGRAMME CONDITIONAL.",
     b"This determination leaves Problem~A OPEN and its completion\n"
     b"PROGRAMME CONDITIONAL."),
]

# ---------------------------------------------------------------- central formula pins
# Bytes that must reach the manuscript.  X3-X5 are the round-1 pins (untouched by the
# corrections); X7-X9 pin the round-2 corrected statements, so a correction cannot be
# silently reverted.  Each control mutates the payload at the pin and requires the pin
# to be lost, so no vacuous containment guard can pass.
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
    # X7 (S-1): the corrected 4D Poisson reduction, single sum and antisymmetrised form.
    ("X7", b"  \\mathrm i\\sum_{\\alpha,\\beta\\neq s}\\theta_0^{\\alpha\\beta}\r\n"
           b"  (\\partial_\\alpha f)(\\partial_\\beta h)\\big|_\\Pi\r\n"
           b"  =\\mathrm i\\sum_{\\alpha<\\beta,\\ \\alpha,\\beta\\neq s}\\theta_0^{\\alpha\\beta}\r\n"
           b"  \\bigl[(\\partial_\\alpha f)(\\partial_\\beta h)"
           b"-(\\partial_\\beta f)(\\partial_\\alpha h)\\bigr]\r\n",
     lambda p: p.replace(b"  \\mathrm i\\sum_{\\alpha,\\beta\\neq s}\\theta_0^{\\alpha\\beta}\r\n",
                         b"  2\\mathrm i\\sum_{\\alpha<\\beta,\\ \\alpha,\\beta\\neq s}"
                         b"\\theta_0^{\\alpha\\beta}\r\n", 1)),
    # X8 (S-2): the corrected degree bound.
    ("X8", b"\\(\\max(\\deg A+\\deg G-2,\\ 2\\deg G-3)\\)",
     lambda p: p.replace(b"\\(\\max(\\deg A+\\deg G-2,\\ 2\\deg G-3)\\)",
                         b"\\(\\deg A+\\deg G-2\\)", 1)),
    # X9 (S-3): the corrected M1 sentence.
    ("X9", b"and the second-order\r\ncoefficient of the slice vanishes: "
           b"\\(y^s=-\\epsilon\\,g|_\\Pi+O(\\epsilon^3)\\).",
     lambda p: p.replace(b"and the second-order\r\ncoefficient of the slice vanishes: "
                         b"\\(y^s=-\\epsilon\\,g|_\\Pi+O(\\epsilon^3)\\).",
                         b"and the exact slice is\r\n\\(O(\\epsilon^3)\\).", 1)),
]

# Round-1 error strings.  None may occur in the round-2 payload (guard X10); the control
# re-injects one and requires the detector to fire.
FORBIDDEN = [
    ("B1-factor-2", b"2\\mathrm i\\sum_{\\alpha<\\beta,\\ \\alpha,\\beta\\neq s}"),
    ("B2-bound", b"\\(\\deg A+\\deg G-2\\);"),
    ("M1-exact-slice", b"and the exact slice is"),
    ("M4-closer", b"Problem~A remains OPEN; its completion remains"),
]


def scan_forbidden(p):
    return [name for name, s in FORBIDDEN if s in p]


def main():
    r1 = open(os.path.join(HERE, "payload_src_340_r1.tex"), "rb").read()
    r2 = open(os.path.join(HERE, "payload_src_340_r2.tex"), "rb").read()
    pre = pk.read(PRE_REL, sha1=PRE_SHA1, length=PRE_LEN)

    print("== X0: the round-2 source is exactly round-1 + S-1..S-4 ==")
    r1n = r1.replace(b"\r\n", b"\n")          # r1 carries one embedded CRLF at the closer
    assert r1n.count(b"\r") == 0, "X0: unexpected CR in the normalised r1 source"
    derived, log = r1n, []
    for name, old, new in CORRECTIONS:
        assert derived.count(old) == 1, "%s: anchor occurs %d times in the r1 source" \
            % (name, derived.count(old))
        before = len(derived)
        derived = derived.replace(old, new, 1)
        log.append("%s  %d -> %d B  (%+d)" % (name, before, len(derived),
                                              len(derived) - before))
        print("   %s applied: %s" % (name, log[-1]))
    assert derived == r2, ("X0: payload_src_340_r2.tex differs from r1 + S-1..S-4; "
                           "%d derived B vs %d file B" % (len(derived), len(r2)))
    # X0 teeth: an extra, undocumented edit of the r2 source must be rejected.
    mutant = r2.replace(b"which is not zero in general", b"which is not zero ever", 1)
    assert mutant != r2 and derived != mutant, "X0 control DEAD: the mutant was not detected"
    print("CTRL-X0 FIRED  an undocumented r2 edit (%d B) is rejected by the delta check"
          % (len(mutant) - len(r2)))
    print("CTRL-X0 baseline  r2 source == r1 + S-1..S-4 exactly (%d B)" % len(r2))

    payload = pk.to_crlf_payload(r2)

    print("== kit guards + positive controls ==")
    cfg = pk.GuardConfig(closer=CLOSER, closer_token=CLOSER_TOKEN, ascii_only=True,
                         allow_new_labels=False, max_inline=90, closure_check=True,
                         escape_checks=True, allow_inline_split=False)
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
    diff = pk.escape_survival(r2, payload)
    assert diff == {}, "X2 escape survival failed on the clean payload: %r" % diff
    print("CTRL-X2 baseline  escape_survival(source, payload) == {}")
    bad = pk.to_crlf_payload(r2.replace(b"\\epsilon", b"\\varepsilon", 1))
    bad_diff = pk.escape_survival(r2, bad)
    assert bad_diff, "X2 control DEAD: retyping \\epsilon as \\varepsilon not detected"
    print("CTRL-X2 FIRED  retyped \\epsilon -> \\varepsilon detected: %r" % bad_diff)

    # X3-X9 pinned formulas.
    for name, needle, mutate in PINS:
        assert needle in payload, "%s: the pinned formula is not in the payload" % name
        mut = mutate(payload)
        assert mut != payload, "%s control DEAD: the mutation was a no-op" % name
        assert needle not in mut, "%s control DEAD: the mutant still carries the pin" % name
        print("CTRL-%s FIRED  mutant loses the pin, so the containment guard rejects it"
              % name)

    # X6 status closer, with a mutant (round 1 had no mutant here).
    assert payload.endswith(CLOSER), "X6 payload does not end with the status closer"
    assert payload.count(CLOSER_TOKEN) == 1, "X6 status token count != 1"
    mut6 = payload.replace(CLOSER_TOKEN, b"leaves the remainder open", 1)
    assert mut6 != payload and not mut6.endswith(CLOSER) \
        and mut6.count(CLOSER_TOKEN) == 0, "X6 control DEAD"
    print("CTRL-X6 FIRED  closer token occurs exactly once, ends the payload, and a "
          "reworded mutant loses both")

    # X10 the round-1 error strings are gone.
    assert scan_forbidden(payload) == [], "X10: %r" % scan_forbidden(payload)
    mut10 = payload.replace(b"which is not zero in general",
                            FORBIDDEN[0][1] + b" which is not zero in general", 1)
    fired = scan_forbidden(mut10)
    assert fired == [FORBIDDEN[0][0]], "X10 control DEAD: re-injection not detected: %r" % fired
    print("CTRL-X10 FIRED  re-injecting %s is detected (clean payload: none of %d present)"
          % (FORBIDDEN[0][0], len(FORBIDDEN)))

    # splice.
    post = pk.splice_before(pre, ANCHOR, payload)
    print("== splice report ==")
    pk.splice_report(pre, payload, post, ANCHOR)
    assert len(post) == len(pre) + len(payload)

    i = pre.index(ANCHOR)
    assert post == pre[:i] + payload + pre[i:], "POST slicing disagreement"
    assert post.count(ANCHOR) == 1 and post.count(payload) == 1

    out_tex = os.path.join(HERE, "appH-spliced-340-r2.tex")
    with open(out_tex, "wb") as fh:
        fh.write(post)

    report = os.path.join(HERE, "output_payload_340_r2.txt")
    with io.open(report, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("PRE   %s  sha1 %s  %d B\n" % (PRE_REL, PRE_SHA1, PRE_LEN))
        fh.write("SRC   r1 sha1 %s  %d B (untouched);  r2 sha1 %s  %d B\n"
                 % (pk.sha1(r1), len(r1), pk.sha1(r2), len(r2)))
        fh.write("DELTA r1 -> r2: %s\n" % "; ".join(log))
        fh.write("ANCHOR  PRE line %d  count %d  (one-line stem count %d)\n"
                 % (pre[:i].count(b"\n") + 1, pre.count(ANCHOR), pre.count(STEM)))
        fh.write("INS   payload sha1 %s  %d B  CRLF=%d\n"
                 % (pk.sha1(payload), len(payload), payload.count(b"\r\n")))
        fh.write("POST  sha1 %s  %d B  (POST line of anchor %d)\n"
                 % (pk.sha1(post), len(post), post[:post.index(ANCHOR)].count(b"\n") + 1))
        fh.write("wrote %s (%d B)\n" % (out_tex, len(post)))
        fh.write("guards: kit CLEAN with every positive control FIRED; X0,X1..X10 fired\n")
    print("wrote %s (%d B)" % (out_tex, len(post)))
    print("wrote %s" % report)
    return 0


if __name__ == "__main__":
    sys.exit(main())