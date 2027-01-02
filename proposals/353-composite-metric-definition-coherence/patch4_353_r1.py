#!/usr/bin/env python3
"""One-shot correction of two non-conforming citations in proposal-r1.md (round 1).

Both were written with the quoted text split across lines and with a chapter shorthand in
place of the path, so they are not in the mandated form

    `path` L<number> - 'verbatim text'

and audit_353_r1.py could not parse them. Each is replaced by one or two full citations
whose quoted text is checked here against the live bytes before the proposal is written.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch4_353_r1.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
TARGET = HERE / "proposal-r1.md"

CH04 = "chapters/ch04-vierbein-emergence.tex"
APP = "chapters/appH-microscopic-proofs.tex"

OLD1 = (
    "1. **Problem C's missing step** \u2014 a corrected Repair I frame. ch04 L148-L149 - 'corrected Repair~I\n"
    "   would need additional background tensors or an' / 'independent coframe, which is part of\n"
    "   Problem~C.' This package does not touch it.\n"
)
NEW1 = (
    "1. **Problem C's missing step** \u2014 a corrected Repair I frame. This package does not touch it:\n"
    "   `%s` L148 - 'corrected Repair~I would need additional background tensors or an'\n"
    "   `%s` L149 - 'independent coframe, which is part of Problem~C.'\n" % (CH04, CH04)
)

OLD2 = (
    "3. **Problem A** \u2014 Assumption `ass:dictionary` is still not derived from the matrix model\n"
    "   (appH L17-L20), and nothing here bears on that.\n"
)
NEW2 = (
    "3. **Problem A** \u2014 Assumption `ass:dictionary` is still not derived from the matrix model, and\n"
    "   nothing here bears on that:\n"
    "   `%s` L18 - 'of Section~\\ref{sec:ch17-done}: Assumption~\\ref{ass:dictionary}'\n"
    "   `%s` L20 - 'without invoking it. Neither is achieved; the general'\n" % (APP, APP)
)


def lines_of(rel):
    raw = (ROOT / rel).read_bytes()
    eol = b"\r\n" if raw.count(b"\r\n") else b"\n"
    return raw.split(eol)


def main():
    ch04 = lines_of(CH04)
    app = lines_of(APP)
    for rel, lines, ln, quoted in (
            (CH04, ch04, 148, "corrected Repair~I would need additional background tensors or an"),
            (CH04, ch04, 149, "independent coframe, which is part of Problem~C."),
            (APP, app, 18, r"of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}"),
            (APP, app, 20, "without invoking it. Neither is achieved; the general")):
        assert quoted in lines[ln - 1].decode("utf-8"), \
            "quote does not match %s L%d" % (rel, ln)
        print("  quote self-check OK  %s L%d" % (rel.split("/")[-1], ln))

    b = TARGET.read_bytes()
    for name, old, new in (("OLD1", OLD1, NEW1), ("OLD2", OLD2, NEW2)):
        o, n = old.encode("utf-8"), new.encode("utf-8")
        assert b.count(o) == 1, "%s matched %d times" % (name, b.count(o))
        b = b.replace(o, n)
        print("  %s replaced" % name)
    TARGET.write_bytes(b)
    print("POST %d B" % len(b))
    print("PATCH4-353 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())