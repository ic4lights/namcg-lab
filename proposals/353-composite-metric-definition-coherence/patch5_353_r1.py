#!/usr/bin/env python3
"""One-shot corrections found by audit_353_r1.py, round 1.

The audit reported three things; this script fixes all three.

  F1  proposal-r1.md carried one pseudo-rendered citation: the frontmatter/notation.tex
      L14 row was quoted with unicode math ahead of the TeX source, so the exact
      substring test failed. The TeX source is kept and the prefix dropped.

  F2  eleven shorthand `chNN L<n>` tokens in the argument referred to lines that no full
      citation in the pack covered. Ten distinct (path, line) pairs are added to the CITES
      list of verify_353_r1.py, and EXPECTED_CITATIONS goes from 165 to 175. Every added
      quote is checked here against the live bytes before anything is written.

  F3  audit_353_r1.py's control summary said "0 fired" when 0 meant "0 spurious passes",
      which reads as though the controls had not run. The wording is fixed and a meta
      control is added: an injected wrong citation must be rejected by the same check()
      that accepts the real ones, which is what proves the check is not vacuous.

History: an earlier version of this file built F1_OLD with a backtick where the live line
has an apostrophe, and a follow-up script inserted the wrong character. This version was
reconstructed from a byte-level divergence dump (diag_353_f1.py) and its anchor is
self-checked against the live bytes below before anything is written.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch5_353_r1.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PROPOSAL = HERE / "proposal-r1.md"
VERIFY = HERE / "verify_353_r1.py"
AUDIT = HERE / "audit_353_r1.py"

# ---- F1 -------------------------------------------------------------------
# Decoded, F1_OLD must equal the live line exactly:
#   and in the front matter: `frontmatter/notation.tex` L14 - '$v$ & condensate
#   vacuum expectation value & Ch.~3 \\' (TeX source: `\(v\) & condensate vacuum
#   expectation value & Ch.~3 \\`).
F1_OLD = ("and in the front matter: `frontmatter/notation.tex` L14 - "
          "'$v$ & condensate vacuum expectation value & Ch.~3 \\\\"
          "' (TeX source: "
          "`\\(v\\) & condensate vacuum expectation value & Ch.~3 \\\\`).")
# Decoded, F1_NEW is the mandated citation form with the TeX source only:
#   and in the front matter: `frontmatter/notation.tex` L14 - '\(v\) & condensate
#   vacuum expectation value & Ch.~3 \\'.
F1_NEW = ("and in the front matter: `frontmatter/notation.tex` L14 - "
          "'\\(v\\) & condensate vacuum expectation value & Ch.~3 \\\\').")

# ---- F2 -------------------------------------------------------------------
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
    "    # --- added by patch5_353_r1.py: lines the proposal's shorthand refers to ---\n"
)

# ---- F3 -------------------------------------------------------------------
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


def lines_of(rel):
    raw = (ROOT / rel).read_bytes()
    eol = b"\r\n" if raw.count(b"\r\n") else b"\n"
    return raw.split(eol)


def main():
    # F2 self-check: every added quote must be an exact substring of its line.
    cache = {}
    for rel, ln, quoted in ADDED:
        if rel not in cache:
            cache[rel] = lines_of(rel)
        assert quoted in cache[rel][ln - 1].decode("utf-8"), \
            "added quote does not match %s L%d" % (rel, ln)
        print("  F2 quote self-check OK  %s L%d" % (rel.split("/")[-1], ln))

    # F1 self-check against the LIVE bytes, not against a reconstruction.
    live = PROPOSAL.read_bytes()
    o, n = F1_OLD.encode("utf-8"), F1_NEW.encode("utf-8")
    assert live.count(o) == 1, "F1_OLD matched %d live times" % live.count(o)
    assert live.count(n) == 0, "F1_NEW already present"
    assert "$v$" not in F1_NEW and "TeX source" not in F1_NEW
    assert n.startswith(b"and in the front matter: `frontmatter/notation.tex` L14 - '")
    assert n.endswith(b"Ch.~3 \\\\').".replace(b"\\\\", b"\\"))
    print("  F1 anchor and replacement self-checked against the live bytes")

    # ---- apply F1 ----------------------------------------------------------
    PROPOSAL.write_bytes(live.replace(o, n))
    print("  F1 applied to proposal-r1.md")

    # ---- apply F2 ----------------------------------------------------------
    b = VERIFY.read_bytes()
    tail = CITES_TAIL.encode("utf-8")
    assert b.count(tail) == 1, "CITES tail anchor matched %d times" % b.count(tail)
    ins = BLOCK_HEADER.encode("utf-8")
    for rel, ln, quoted in ADDED:
        ins += ('    ("%s", %d,\n     r"%s"),\n' % (rel, ln, quoted)).encode("utf-8")
    ins += b"]\n"
    b = b.replace(tail, tail[:-2] + ins)
    old_count = b"EXPECTED_CITATIONS = 165"
    assert b.count(old_count) == 1, "EXPECTED anchor %d" % b.count(old_count)
    b = b.replace(old_count, b"EXPECTED_CITATIONS = 175")
    VERIFY.write_bytes(b)
    print("  F2 applied to verify_353_r1.py (EXPECTED_CITATIONS 165 -> 175)")

    # ---- apply F3 ----------------------------------------------------------
    b = AUDIT.read_bytes()
    o3, n3 = F3_OLD.encode("utf-8"), F3_NEW.encode("utf-8")
    assert b.count(o3) == 1, "F3 anchor matched %d times" % b.count(o3)
    AUDIT.write_bytes(b.replace(o3, n3))
    print("  F3 applied to audit_353_r1.py")

    print("PATCH5-353 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())