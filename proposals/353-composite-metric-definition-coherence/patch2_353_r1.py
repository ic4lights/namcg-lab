#!/usr/bin/env python3
"""One-shot cleanup of two citation lines in proposal-r1.md (round 1).

The two notation-table rows in "Two corrections to the scan record" item 2 carried a
pseudo-rendered unicode prefix ahead of the exact TeX source. Only the TeX source is
what verify_353_r1.py tests, so the prefix is dropped and each line is reduced to the
mandated citation form: path, L<number>, dash, verbatim text in single quotes.

Before writing, the script self-checks that each cleaned line's quoted text is an
exact substring of the corresponding line of frontmatter/notation.tex.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch2_353_r1.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

ROWS = [
    ("frontmatter/notation.tex", 18,
     r"\(e^A_\mu\) & emergent vierbein \(\langle\partial_\mu\Phi^{IA}\rangle\) & Ch.~4 \\"),
    ("frontmatter/notation.tex", 19,
     r"\(g_{\mu\nu}\) & composite metric \(\eta_{AB}e^A_\mu e^B_\nu\) & Ch.~4 \\"),
]

OLD0 = ("   - `frontmatter/notation.tex` L18 - '$e^A_\\mu$ & emergent vierbein "
        "$\\langle\\partial_\\mu\\Phi^{IA}\\rangle$ & Ch.~4 \\\\' (TeX source: "
        "`\\(e^A_\\mu\\) & emergent vierbein \\(\\langle\\partial_\\mu\\Phi^{IA}\\rangle\\) "
        "& Ch.~4 \\\\`)\n")
OLD1 = ("   - `frontmatter/notation.tex` L19 - '$g_{\\mu\\nu}$ & composite metric "
        "$\\eta_{AB}e^A_\\mu e^B_\\nu$ & Ch.~4 \\\\' (TeX source: "
        "`\\(g_{\\mu\\nu}\\) & composite metric \\(\\eta_{AB}e^A_\\mu e^B_\\nu\\) "
        "& Ch.~4 \\\\`)\n")


def main():
    src = (HERE.parent.parent / "frontmatter" / "notation.tex").read_bytes()
    lines = src.split(b"\r\n")
    new_lines = []
    for rel, ln, quoted in ROWS:
        line = "   - `%s` L%d - '%s'\n" % (rel, ln, quoted)
        # self-check: the quoted text must be an exact substring of that source line
        assert quoted in lines[ln - 1].decode("utf-8"), \
            "quote does not match %s L%d" % (rel, ln)
        new_lines.append(line)
        print("  citation self-check OK  %s L%d" % (rel, ln))
    NEW = new_lines[0] + new_lines[1]

    b = TARGET.read_bytes()
    o0, o1 = OLD0.encode("utf-8"), OLD1.encode("utf-8")
    assert b.count(o0) == 1, "OLD0 matched %d times" % b.count(o0)
    assert b.count(o1) == 1, "OLD1 matched %d times" % b.count(o1)
    b = b.replace(o0, NEW.encode("utf-8"))
    b = b.replace(o1, b"")
    assert b.count(o1) == 0 and b.count(OLD0.encode("utf-8")) == 0
    assert b.count(NEW.encode("utf-8")) == 1
    TARGET.write_bytes(b)
    print("POST %d B" % len(b))
    print("PATCH2-353 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())