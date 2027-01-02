#!/usr/bin/env python3
"""Apply the three corrections reported by audit_353_r1.py, round 1.

Supersedes the patch5/patch6/patch7 chain, which kept tripping over backslash and
backtick escaping while trying to hardcode a citation line that contains both. F1 is
done STRUCTURALLY here instead: the live line is parsed, the TeX code span is extracted,
and the line is rebuilt in the mandated citation form. No TeX text is hardcoded, so no
escaping can corrupt it.

  F1  proposal-r1.md: the frontmatter/notation.tex L14 citation carried a
      pseudo-rendered unicode quote ahead of the TeX source, so the exact substring
      test failed. Rebuild the line as  `path` L14 - '<tex source>'.
  F2  verify_353_r1.py: add the ten (path, line) pairs that the proposal's shorthand
      `chNN L<n>` refers to but no full citation covered; EXPECTED_CITATIONS 165 -> 175.
      Every added quote is checked against the live bytes before anything is written.
  F3  audit_353_r1.py: reword the control summary (0 means 0 spurious passes, not that
      the controls did not run) and add a meta-control proving the check is not vacuous.

Run:  python -I proposals/353-composite-metric-definition-coherence/apply_353_r1_fixes.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PROPOSAL = HERE / "proposal-r1.md"
VERIFY = HERE / "verify_353_r1.py"
AUDIT = HERE / "audit_353_r1.py"
NOTATION = ROOT / "frontmatter" / "notation.tex"

MARK = "L14 - "
SRC_MARK = "(TeX source: `"
SPAN_END = "`)."

ADDED = [
    ("chapters/ch01-geometrogenesis.tex", 52, r"\begin{equation}"),
    ("chapters/ch01-geometrogenesis.tex", 250, r"  \label{fig:spine}"),
    ("chapters/ch02-preliminaries.tex", 82, r"  \label{eq:vierbein-def}"),
    ("chapters/ch02-preliminaries.tex", 573,
     r"The language is now in place. A metric may be primitive or composite."),
    ("chapters/ch04-vierbein-emergence.tex", 2, r"\label{ch:vierbein-emergence}"),
    ("chapters/ch04-vierbein-emergence.tex", 36, r"  \label{eq:const-vev}"),
    ("chapters/ch04-vierbein-emergence.tex", 63,
     r"  \Phi^{IA}(x)=\bigl(v+\sigma(x)\bigr)\,\Lambda^A{}_I(x),"),
    ("chapters/ch04-vierbein-emergence.tex", 117, r"  \label{def:vierbein}"),
    ("chapters/ch05-lorentz-decomposition.tex", 34,
     r"  \Phi^{IA}(x)=\bigl(v+\sigma(x)\bigr)\,\Lambda^A{}_I(x),"),
    ("chapters/ch10-lorentz-locking.tex", 202,
     r"  gauge \(\Phi^{IA}=(v+\sigma)\delta^{IA}\) plus tensor and vector"),
]

CITES_TAIL = (
    '    ("scratch/scan-3a/known-corrections.md", 8,\n'
    '     r"State of the world as of 2027-01-02: proposal 352 is ACCEPT at round 2 but NOT"),\n'
    ']\n'
)
BLOCK_HEADER = (
    "\n"
    "    # --- added by apply_353_r1_fixes.py: lines the proposal's shorthand refers to ---\n"
)

F3_OLD = '    print("  %d controls run on %d citations, %d fired" % (2 * len(found), len(found), nctrl))\n'
F3_NEW = (
    '    # Meta-control: the same check() must REJECT an injected wrong citation. If it\n'
    '    # accepts one, then the 0 spurious passes above means the check is vacuous\n'
    '    # rather than discriminating.\n'
    '    injected = (found[0][0], found[0][1] + 7, found[0][2])\n'
    '    ok_inj, _ = check(*injected)\n'
    '    print("  meta-control: injected wrong citation rejected: %s" % (not ok_inj))\n'
    '    if ok_inj:\n'
    '        fails.append("meta-control")\n'
    '        print("  META-CTRL-FAIL  the injected citation was accepted")\n'
    '    print("  %d controls run on %d citations; %d spurious passes (0 is correct)"\n'
    '          % (2 * len(found), len(found), nctrl))\n'
)


def lines_of(path):
    raw = Path(path).read_bytes()
    eol = b"\r\n" if raw.count(b"\r\n") else b"\n"
    return raw.split(eol)


def fix_f1():
    live = PROPOSAL.read_bytes()
    hits = [l for l in live.split(b"\n")
            if MARK.encode() in l and b"$v$" in l and b"condensate vacuum expectation" in l]
    assert len(hits) == 1, "F1: %d candidate lines" % len(hits)
    line = hits[0].decode("utf-8")
    k = line.index(MARK) + len(MARK)
    prefix, rest = line[:k], line[k:]
    assert rest.startswith("'"), "F1: unexpected rest %r" % rest[:20]
    i = rest.index(SRC_MARK) + len(SRC_MARK)
    j = rest.index(SPAN_END, i)
    span = rest[i:j]
    # The extracted span must be the exact live text of notation.tex L14.
    src = lines_of(NOTATION)[13].decode("utf-8")
    assert span == src, "F1: extracted span %r != notation.tex L14 %r" % (span, src)
    new = prefix + "'" + span + "'."
    assert "$v$" not in new and "TeX source" not in new
    o, n = line.encode("utf-8"), new.encode("utf-8")
    assert live.count(o) == 1 and live.count(n) == 0
    PROPOSAL.write_bytes(live.replace(o, n))
    print("  F1 applied; rebuilt line:", repr(new))


def fix_f2():
    cache = {}
    for rel, ln, quoted in ADDED:
        r = ROOT / rel
        if rel not in cache:
            cache[rel] = lines_of(r)
        assert quoted in cache[rel][ln - 1].decode("utf-8"), \
            "F2: added quote does not match %s L%d" % (rel, ln)
    print("  F2: %d added quotes self-checked against the live bytes" % len(ADDED))
    b = VERIFY.read_bytes()
    tail = CITES_TAIL.encode("utf-8")
    assert b.count(tail) == 1, "F2: CITES tail anchor %d" % b.count(tail)
    ins = BLOCK_HEADER.encode("utf-8")
    for rel, ln, quoted in ADDED:
        ins += ('    ("%s", %d,\n     r"%s"),\n' % (rel, ln, quoted)).encode("utf-8")
    ins += b"]\n"
    b = b.replace(tail, tail[:-2] + ins)
    old = b"EXPECTED_CITATIONS = 165"
    assert b.count(old) == 1, "F2: EXPECTED anchor %d" % b.count(old)
    VERIFY.write_bytes(b.replace(old, b"EXPECTED_CITATIONS = 175"))
    print("  F2 applied; EXPECTED_CITATIONS 165 -> 175")


def fix_f3():
    b = AUDIT.read_bytes()
    o, n = F3_OLD.encode("utf-8"), F3_NEW.encode("utf-8")
    assert b.count(o) == 1, "F3: anchor %d" % b.count(o)
    AUDIT.write_bytes(b.replace(o, n))
    print("  F3 applied")


def main():
    fix_f1()
    fix_f2()
    fix_f3()
    print("APPLY-353-FIXES OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())