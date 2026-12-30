# -*- coding: utf-8 -*-
"""
make_payload_326_r1.py - Package 326 round 1 payload generator.

Canonical splice (PRE pinned by sha1+length, unique two-line Problem A
missing-step anchor, kit guards with every positive control), applied to
payload_src_326_r1.tex: the refinement paragraph recording the two
package-325 review relaxations pursued as a positive derivation --
(1) orbit covariance / selection-free construction, (2) the dressed
structural centre obtained by re-running the CCR linear algebra on the
lifted one-particle data.  Writes the spliced file and the splice report
inside the proposal folder only.

Extra guards, each with an injected positive control:
  G1  anchor uniqueness (the kit's splice_before asserts it; the control
      uses the 9-fold-occurring one-line paragraph stem and must raise);
  G2  escape survival (kit function; the control injects the item-144
      CR-eating corruption and the diff must be non-empty);
  G3  verbatim containment of the three load-bearing snippets of the
      payload (canonical density, boundary caveat, dressed derivative);
      the control perturbs one character of each and must not be found.

Run from the repository root:
    python -I -B proposals/326-a-darboux-lift-relaxation/make_payload_326_r1.py
"""
import contextlib
import hashlib
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

# PRE = live appH after the package-325 integration (working tree, uncommitted).
PRE_SHA1 = "c676abd35f9cfce817b9fcf0df7046170e57ef8e"
PRE_SHA256 = "efdfe5ba1fb98698c65b4996c0653b25c4dec29988c7b48f6d515c203ffa65d4"
PRE_LEN = 1816389

ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~"
          b"\\ref{sec:ch17-done}:")

CLOSER = (b"Problem~A remains OPEN;\r\n"
          b"its completion remains PROGRAMME CONDITIONAL.\r\n\r\n")

STEM_N = 9  # live count of the one-line paragraph stem in PRE (verify Part A)

# Load-bearing snippets of the payload, verbatim (squash-normalised match).
SNIPPETS = [
    ("S1 canonical density",
     b"\\[\\operatorname{div}(\\theta_0 b)=\\tfrac12\\,\\theta_0 F,"
     b"\\qquad F=dA,\\]"),
    ("S2 boundary caveat",
     b"formally and modulo the generators that vanish on the boundary"),
    ("S3 dressed gauge derivative",
     b"\\(\\mathrm i\\theta_0^{\\alpha\\beta}\\partial_\\alpha"
     b"\\sigma^\\mu\\partial_\\beta\\)"),
]

# Perturbations: one-character-class changes that must NOT be found.
PERTURBATIONS = [
    (b"\\tfrac12", b"\\tfrac13"),
    (b"vanish", b"vanished"),
    (b"\\sigma^\\mu", b"\\sigma^\\nu"),
]


def squash(b):
    return re.sub(rb"\s+", b" ", b)


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def main():
    out = []

    def say(s):
        out.append(s)
        print(s)

    pre = pk.read("chapters/appH-microscopic-proofs.tex",
                  sha1=PRE_SHA1, length=PRE_LEN)
    assert sha256(pre) == PRE_SHA256, "PRE sha256 mismatch"
    say("PRE pinned: sha1 %s, sha256 %s, %d B"
        % (PRE_SHA1, PRE_SHA256[:16], PRE_LEN))

    src = io.open(os.path.join(HERE, "payload_src_326_r1.tex"), "rb").read()
    payload = pk.to_crlf_payload(src)
    say("INS  sha1 %s, %d B, CRLF=%d"
        % (pk.sha1(payload), len(payload), payload.count(b"\r\n")))
    assert payload.endswith(CLOSER), "payload does not end with the closer"

    cfg = pk.GuardConfig(closer=CLOSER,
                         closer_token=b"Problem~A remains OPEN")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        pk.check_payload(payload, cfg, verbose=True)
    for line in buf.getvalue().splitlines():
        say(line)

    # G2: escape survival, with positive control (item-144 CR-eating).
    diff = pk.escape_survival(src, payload)
    say("G2 escape survival src->payload diff: %r" % (diff,))
    assert diff == {}, diff
    bad = pk.escape_survival(src.replace(b"\\theta", b"\r\nho"), payload)
    say("G2/CTRL CR-eating corruption detected: %s" % ("YES" if bad else "NO"))
    assert bad, "escape-survival control did not fire"

    # G1: anchor uniqueness control (one-line stem occurs STEM_N times).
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

    # G3: verbatim containment of the load-bearing snippets.
    flat = squash(payload)
    for (name, snip), (old, new) in zip(SNIPPETS, PERTURBATIONS):
        ok = squash(snip) in flat
        say("G3 %s verbatim in payload: %s" % (name, "YES" if ok else "NO"))
        assert ok, "snippet %s not found verbatim" % name
        ctrl = squash(snip.replace(old, new))
        found = ctrl in flat
        say("G3/CTRL %s perturbation (%r->%r) found: %s"
            % (name, old, new, "YES" if found else "NO"))
        assert not found, "perturbation control for %s did not fire" % name

    post = pk.splice_before(pre, ANCHOR, payload)
    for l in pk.splice_report(pre, payload, post, ANCHOR):
        say(l)
    # independent POST recomputation by slicing (splice POST accounting)
    i = pre.index(ANCHOR)
    post_slice = pre[:i] + payload + pre[i:]
    assert post_slice == post, "independent slice disagreement"
    say("POST sha256 %s, %d B (PRE + %d B payload)"
        % (sha256(post), len(post), len(payload)))

    dst = os.path.join(HERE, "appH-spliced-r1.tex")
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
