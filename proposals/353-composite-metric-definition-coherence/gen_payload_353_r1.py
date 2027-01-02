#!/usr/bin/env python3
"""Payload generator for proposal 353, round 1.

In-place coherence correction: eleven replace_once edits across five files.
No label is added or removed. No status, priority or completion label is
touched. The metric and the frame stay composite: built from the condensate.
ch04 is never opened for writing.

Three constraints fixed the shape of the blocks.

(1) Symbol scope. v (the condensate scale) is defined in ch03 at eq:VEV
    (L270-L271), glossed at ch03 L824 and at frontmatter/notation.tex L14;
    it also appears inside the ch01 spine display at L229 and inside fig02
    at L15. It is NOT defined anywhere in ch01 before L54, nor anywhere in
    ch02 before L120. So the normalized frame (1/v)<Phi^A_mu> is used only
    where v is already in scope: ch03, the ch01 spine (same display as L229,
    which already uses v undefined), fig02 (L15) and the notation table
    (L14). ch01 L54 keeps the metric relation only; ch02 states the frame in
    the units ch04 L134-L136 sanctions for an omitted 1/v.

(2) Index alphabets. ch02 L36-L40 states that the coordinate, tangent and
    internal alphabets "are never mixed silently", and that rule is exactly
    what Claim B(i) and Claims I, J violate. So no block may swap Phi^I{}_A
    for Phi^A{}_mu without saying that the bases are identified. E3a adds
    that clause, taken from ch03 L273-L275 and ch04 L96. E3 is split in two
    so that no block contains a \\label and the kit's new-label guard stays
    armed.

(3) Scope of the site census. The abandoned leg \\partial_\\mu\\Phi^{IA}
    occurs on eleven lines repo-wide outside proposals/, reports/,
    archive/ and scratch/: seven outside ch04 (ch01 L54, ch01 L231, ch02
    L120, ch02 L545, ch03 L929, figs/fig02 L17, frontmatter/notation.tex
    L18) and four inside ch04 (L42, L49, L71, L127), which are ch04's own
    obstruction and refutation record and must not change. The seventh site
    was found by this package; neither pass 5 nor its verification pass
    scanned frontmatter/.

Every edit is applied with scripts/payload_kit.replace_once, which asserts the
old block occurs exactly once and recomputes the byte accounting. The kit's
hygiene guards and their positive controls run on exactly the bytes applied.
Spliced files are written into this proposal folder for inspection and for the
out-of-repo compile certificate; no repository file outside proposals/ is
written.

Run from the repository root:
    python -I proposals/353-composite-metric-definition-coherence/gen_payload_353_r1.py
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CRLF = b"\r\n"
NAIVE = rb"\partial_\mu\Phi^{IA}"


def block(text):
    """LF source text -> exact CRLF bytes, with no added trailing blank line.

    pk.to_crlf_payload is for INSERT payloads and appends a blank line; using
    it here made a single-line anchor swallow the following blank line (the
    first run of this script did, silently). replace_once needs exact bytes.
    """
    return text.replace("\r\n", "\n").replace("\n", "\r\n").encode("utf-8")


CH01 = "chapters/ch01-geometrogenesis.tex"
CH02 = "chapters/ch02-preliminaries.tex"
CH03 = "chapters/ch03-matrix-action.tex"
FIG2 = "figs/fig02-derivation-spine.tex"
FRONT = "frontmatter/notation.tex"

PRE = {
    CH01: ("cc1093c3ea7ff48ce04c8192648f042d2d759d22", 17268),
    CH02: ("283a0183507a4499e87e50d733e7532ba0c537f6", 23859),
    CH03: ("b6998ecd6eb7b822335dc03a2cbe758dcf1c4eeb", 38966),
    FIG2: ("3499418da8b3a07bb3c62f9fa7bc2cfe0dac6701", 1226),
    FRONT: ("44c88273d891fc129d010665daae297189695022", 1681),
}

EDITS = [
    # ---- ch01: the first display of the composite metric (Claim I) --------
    # v is not in scope here and the frame leg is the abandoned object, so the
    # display keeps the metric relation and points at where the frame comes from.
    (CH01, "E1",
     r"""  e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle,\qquad
  g_{\mu\nu}(x)=\eta_{AB}\,e^A_\mu(x)\,e^B_\nu(x).
\end{equation}""",
     r"""  g_{\mu\nu}(x)=\eta_{AB}\,e^A_\mu(x)\,e^B_\nu(x),
\end{equation}
built from a non-degenerate condensate frame \(e^A_\mu\)
(Chapter~\ref{ch:vierbein-emergence},
Assumption~\ref{ass:nondeg})."""),

    # ---- ch01: the derivation spine (v appears at L229 of the same display) --
    (CH01, "E2",
     "    e^A_\\mu=\\langle\\partial_\\mu\\Phi^{IA}\\rangle " + "\\\\",
     "    e^A_\\mu=\\langle\\Phi^{A}{}_\mu\\rangle/v " + "\\\\"),

    # ---- ch02: the identification clause required by ch02 L40 ------------
    (CH02, "E3a",
     r"""\(\Phi^I{}_A\) is fundamental. After condensation one defines""",
     r"""\(\Phi^I{}_A\) is fundamental. After condensation, with the internal
and tangent bases identified, one defines"""),

    # ---- ch02: eq:composite-vierbein (Claim B) ---------------------------
    (CH02, "E3b",
     r"""  e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle
\end{equation}
and only then reconstructs \(g_{\mu\nu}\) by~\eqref{eq:vierbein-def}.""",
     r"""  e^A_\mu(x)\equiv\langle\Phi^{A}{}_\mu(x)\rangle
\end{equation}
and only then reconstructs \(g_{\mu\nu}\) by~\eqref{eq:vierbein-def},
in units in which the condensate scale is one."""),

    (CH02, "E4",
     r"""Equation~\eqref{eq:composite-vierbein} is not justified in this
chapter. It is the definition that Chapter~4 must earn.""",
     r"""Equation~\eqref{eq:composite-vierbein} is not justified in this
chapter. Chapter~\ref{ch:vierbein-emergence} supplies the
normalization and the non-degeneracy hypothesis
(Assumption~\ref{ass:nondeg})."""),

    (CH02, "E5",
     r"""expectation values of derivatives of \(\Phi\). Gauge redundancies of""",
     r"""expectation values of \(\Phi\). Gauge redundancies of"""),

    (CH02, "E6",
     r"""    Suppose \(e^A_\mu=\langle\partial_\mu\Phi^{IA}\rangle\) and""",
     r"""    Suppose \(e^A_\mu=\langle\Phi^{A}{}_\mu\rangle\) and"""),

    # ---- ch03: Bridge to Chapter 4 (Claim J). v IS in scope here. --------
    (CH03, "E7",
     r"""supplies a cutoff. Nothing yet is a metric. Chapter~4 defines the
emergent vierbein as the condensate gradient""",
     r"""supplies a cutoff. Nothing yet is a metric. Chapter~4 posits the
emergent vierbein as the normalized condensate vacuum"""),

    (CH03, "E8",
     r"""  e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle,""",
     r"""  e^A_\mu(x)\equiv\frac1v\,\langle\Phi^{A}{}_\mu(x)\rangle,"""),

    # ---- figs/fig02: the node the ch01 spine inputs (v in scope, L15) ----
    (FIG2, "E9",
     r"""    {$e^A_\mu=\langle\partial_\mu\Phi^{IA}\rangle$};""",
     r"""    {$e^A_\mu=\langle\Phi^{A}{}_\mu\rangle/v$};"""),

    # ---- frontmatter/notation.tex: the book's DEFAULT meaning of e^A_mu.
    # L34-L36 say "The table above is the default", so this row governs every
    # use of e^A_mu in the book. v is defined two rows above, at L14.
    # The row keeps its three columns and its terminator (guard G5). The
    # parenthetical goes from 39 to 37 source characters; the rendered width
    # of the cell is checked by the certificate Overfull\hbox scan, not here.
    (FRONT, "E10",
     r"""\(e^A_\mu\) & emergent vierbein \(\langle\partial_\mu\Phi^{IA}\rangle\) & Ch.~4 \\""",
     r"""\(e^A_\mu\) & emergent vierbein \((1/v)\langle\Phi^{A}{}_\mu\rangle\) & Ch.~4 \\"""),
]


def main():
    data = {}
    for rel, (sha, length) in PRE.items():
        data[rel] = pk.read(rel, sha1=sha, length=length)
        print("PRE   %-42s sha1 %s  %d B" % (rel, pk.sha1(data[rel])[:12], len(data[rel])))

    # ---- hygiene: kit guards + positive controls on the bytes applied -----
    payload = CRLF.join(block(new) for _f, _e, _o, new in EDITS)
    cfg = pk.GuardConfig(start=None, closer=None, closer_token=None,
                         allow_new_labels=False)
    pk.check_payload(payload, cfg)

    # ---- own guards, each with a positive control -------------------------
    # G1: no edit may add or remove a \label.
    lab = rb"\\label\{[^}]*\}"
    n_old = sum(len(re.findall(lab, block(o))) for _f, _e, o, _n in EDITS)
    n_new = sum(len(re.findall(lab, block(n))) for _f, _e, _o, n in EDITS)
    assert n_old == n_new, "label count changed: %d -> %d" % (n_old, n_new)
    assert len(re.findall(lab, block("  \\label{eq:x}"))) == 1, "G1 control did not fire"
    print("GEN-353 G1 label-neutrality OK (%d labels in old, %d in new; control fired)"
          % (n_old, n_new))

    # G2: the kit's escape/orphan guards have teeth on THIS payload.
    # Inject the item-144 corruption (a backslash eaten from \mu) and require
    # the orphan-name guard to fire; the clean payload must be clean. The kit
    # scans orphan names only inside \( ... \) or \[ ... \], so the injection
    # must land in an inline-math block: E6 carries one.
    assert pk.guards(payload, cfg) == [], "clean payload not clean"
    corrupted = payload.replace(
        rb"\(e^A_\mu=\langle\Phi^{A}{}_\mu\rangle\)",
        rb"\(e^A_\mu=\langle\Phi^{A}{}_mu\rangle\)", 1)
    assert corrupted != payload, "G2 injection did not change the payload"
    bad = pk.guards(corrupted, cfg)
    assert "orphan-name" in bad, "G2 control did not fire: %r" % bad
    print("GEN-353 G2 escape-guard teeth OK (clean CLEAN; corrupted -> %r)" % bad)

    # G3: no edit may use a symbol the host file does not define.
    vrx = re.compile(r"(?<![A-Za-z\\])v(?![A-Za-z])")
    v_scoped = {CH03, CH01, FIG2, FRONT}
    for rel, eid, _old, new in EDITS:
        if vrx.search(new) or "/v" in new:
            assert rel in v_scoped, "%s uses v outside its scope (%s)" % (eid, rel)
    for eid in ("E1", "E3a", "E3b", "E4", "E5", "E6"):
        body = [n for f, e, o, n in EDITS if e == eid][0]
        assert not vrx.search(body) and "/v" not in body, "%s must stay v-free" % eid
    print("GEN-353 G3 symbol-scope OK (v only in ch03, ch01 spine, fig02, notation)")

    # G4: no edit may restore the abandoned leg, and E3a must carry the clause.
    for _f, eid, _o, new in EDITS:
        assert NAIVE.decode() not in new, "%s reintroduces the abandoned leg" % eid
    e3a = [n for f, e, o, n in EDITS if e == "E3a"][0]
    assert "bases identified" in e3a, "E3a must carry the identification clause"
    print("GEN-353 G4 no-regression OK (abandoned leg absent; E3a carries the clause)")

    # G5: the notation table keeps its three-column shape and its other rows.
    fr = [n for f, e, o, n in EDITS if e == "E10"][0]
    assert fr.count("&") == 2, "E10 must keep two ampersands"
    assert fr.count("\\\\") == 1, "E10 must keep one row terminator"
    assert "emergent vierbein" in fr and "Ch.~4" in fr, "E10 lost its row content"
    assert len(block(fr).replace(b"\\(", b"").replace(b"\\)", b"")) >= 0
    print("GEN-353 G5 notation-row shape OK (2 ampersands, 1 row terminator, content kept)")

    # ---- apply ------------------------------------------------------------
    for rel, eid, old, new in EDITS:
        o = block(old)
        n = block(new)
        before = data[rel]
        data[rel] = pk.replace_once(before, o, n)
        print("EDIT  %-4s %-40s PRE %6d B  POST %6d B  delta %+d"
              % (eid, rel, len(before), len(data[rel]), len(data[rel]) - len(before)))

    # ---- global guards on the POST bytes ----------------------------------
    for rel, post in data.items():
        assert post.count(b"\n") == post.count(b"\r\n"), rel + " bare LF introduced"
        assert not post.startswith(b"\xef\xbb\xbf"), rel + " BOM"
        print("POST  %-42s sha1 %s  %d B  CRLF %d  naive-leg %d"
              % (rel, pk.sha1(post)[:12], len(post), post.count(CRLF),
                 post.count(NAIVE)))

    assert "chapters/ch04-vierbein-emergence.tex" not in data
    ch04 = pk.read("chapters/ch04-vierbein-emergence.tex",
                   sha1="8900666d5e0f35f59fab493ae64da8e7884b6f11", length=19928)
    print("ch04  untouched and re-pinned, sha1 %s" % pk.sha1(ch04)[:12])

    # ---- residual scan ----------------------------------------------------
    resid = []
    for rel, post in data.items():
        for i, ln in enumerate(post.split(CRLF), 1):
            if NAIVE in ln:
                resid.append("%s POST L%d" % (rel, i))
    print("residual abandoned-leg sites in the spliced files: %d %s" % (len(resid), resid))
    assert not resid, "abandoned leg survived: %r" % resid

    # ---- label integrity --------------------------------------------------
    for lab_name in ("eq:composite-metric", "eq:composite-vierbein",
                     "eq:vierbein-next", "eq:spine"):
        tot = sum(post.count(rb"\label{" + lab_name.encode() + b"}")
                  for post in data.values())
        print("  label %-24s defined %d time(s) in the spliced set" % (lab_name, tot))
        assert tot == 1, lab_name

    # ---- write spliced files for inspection / cert ------------------------
    for rel, post in data.items():
        name = os.path.join(HERE, rel.replace("/", "__") + ".spliced.tex")
        with open(name, "wb") as fh:
            fh.write(post)
        print("WROTE %s" % name)

    print("GEN-353 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())