# -*- coding: utf-8 -*-
"""
make_payload_325_r2.py - Package 325 round 2 payload generator.

Same canonical splice as round 1 (PRE pinned by sha1+length, unique
two-line Problem A missing-step anchor, kit guards with every positive
control), applied to the corrected payload source payload_src_r2.tex,
which carries the four gatekeeper corrected snippets verbatim plus the
F9 and F10(iii) corrections.  Writes the spliced file and the splice
report inside the proposal folder only.

Extra guards, each with an injected positive control:
  G1  anchor uniqueness (the kit's splice_before asserts it; the control
      uses the 9-fold-occurring one-line paragraph stem and must raise);
  G2  escape survival (kit function; the control injects the item-144
      CR-eating corruption and the diff must be non-empty);
  G3  verbatim snippet containment (all four corrected snippets of
      review-r1.md must occur in the payload up to whitespace; the
      control perturbs one character of snippet 2 and must not be found).

Run from the repository root:
    python -I -B proposals/325-a-nonconstant-background-algebra-lift/make_payload_325_r2.py
"""
import io
import os
import re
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

STEM_N = 9  # live count of the one-line paragraph stem in PRE (review F10-i)

# The four corrected snippets of review-r1.md, "## Corrected snippet".
SNIPPETS = [
    ("S1 (F1)",
     b"Because the cut, the slice coordinate and the slice\n"
     b"tuple are functions of the one commuting tuple \\(J^Y\\), their spectral\n"
     b"projections commute and the fibre of the cut over the slice is well\n"
     b"defined."),
    ("S2 (F2)",
     b"for symbols of degree at most \\(2\\); the centre of the subalgebra\n"
     b"commuting with it is the momenta smeared in the closure of the\n"
     b"projection of the range of the dressed derivative onto the relabelled\n"
     b"cut, which at the constant block is, formally modulo the generators that\n"
     b"vanish on the boundary, the normal electric flux through the relabelled\n"
     b"boundary, and is carried along as at the constant block."),
    ("S3a (F3)",
     b"For coordinate matrices within Hilbert--Schmidt distance of a Darboux\n"
     b"tuple, with the positive-definite form \\(h\\) and its selection taken as\n"
     b"inputs and the background profile \\(b\\) smooth, the Presentation-A\n"
     b"algebra of Definition~\\ref{def:rhoD} is constructed on nonconstant\n"
     b"backgrounds at first order in the background gradient."),
    ("S3b (F3)",
     b"difference from \\(1_R(J^Y)\\) is supported within distance\n"
     b"\\(\\epsilon\\lVert\\theta_0 b\\rVert_\\infty\\) of \\(\\partial R\\), and the derivative"),
    ("S4 (F4)",
     b"The support obstruction for \\(b_2\\neq0\\) recorded in the paragraph on\n"
     b"the slice, the momenta and the state on the range of \\(P_\\omega\\) concerns\n"
     b"the cut of \\(X\\) and the slice of the constant block and the fibres of\n"
     b"\\(J^X_2\\): within the dressed tuple the cut and the slice are functions of\n"
     b"one commuting tuple and commute exactly, for every background profile."),
]


def squash(b):
    return re.sub(rb"\s+", b" ", b)


def main():
    out = []

    def say(s):
        out.append(s)
        print(s)

    pre = pk.read("chapters/appH-microscopic-proofs.tex", sha1=PRE_SHA1, length=PRE_LEN)
    say("PRE pinned: sha1 %s, %d B" % (PRE_SHA1, PRE_LEN))

    src = io.open(os.path.join(HERE, "payload_src_r2.tex"), "rb").read()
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

    # G1: anchor uniqueness control (one-line stem occurs 9 times)
    stem = b"\\paragraph{Missing step.}"
    n_stem = pre.count(stem)
    say("G1 one-line stem occurs %d times; two-line anchor occurs %d times"
        % (n_stem, pre.count(ANCHOR)))
    assert n_stem == STEM_N, "stem count %d != pinned %d" % (n_stem, STEM_N)
    assert n_stem > 1 and pre.count(ANCHOR) == 1
    try:
        pk.splice_before(pre, stem, payload)
        say("G1/CTRL non-unique anchor splice: DID NOT RAISE")
        raise SystemExit(1)
    except AssertionError as e:
        say("G1/CTRL non-unique anchor splice raised: %s" % (e,))

    # G3: verbatim containment of the four corrected snippets
    flat = squash(payload)
    for name, snip in SNIPPETS:
        ok = squash(snip) in flat
        say("G3 %s verbatim in payload: %s" % (name, "YES" if ok else "NO"))
        assert ok, "snippet %s not found verbatim" % name
    ctrl = SNIPPETS[1][1].replace(b"subalgebra", b"sub-algebra")
    say("G3/CTRL perturbed S2 found: %s" % ("YES" if squash(ctrl) in flat else "NO"))
    assert squash(ctrl) not in flat, "snippet control did not fire"

    post = pk.splice_before(pre, ANCHOR, payload)
    lines = pk.splice_report(pre, payload, post, ANCHOR)
    for l in lines:
        say(l)
    say("POST sha1 %s, %d B (PRE + %d B payload)" % (pk.sha1(post), len(post),
                                                     len(payload)))

    dst = os.path.join(HERE, "appH-spliced-r2.tex")
    with open(dst, "wb") as fh:
        fh.write(post)
    say("wrote %s" % dst)

    with io.open(os.path.join(HERE, "output_payload_r2.txt"), "w",
                 encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")
    say("wrote output_payload_r2.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())