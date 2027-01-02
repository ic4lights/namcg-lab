#!/usr/bin/env python3
"""Audit of proposal-r1.md's OWN citations, round 1.

verify_353_r1.py checks a citation list held inside the script. This script closes the
loop: it parses every citation actually written in proposal-r1.md in the mandated form

    `path` L<number> - 'verbatim text'

and tests each one as an exact substring of the claimed line of the claimed file, after
splitting on CRLF. It exists because three in-place patches to proposal-r1.md were typed
through shell strings and one of them lost a token to bash command substitution; the
audit is what would have caught that, and what the gatekeeper can re-run after any further
edit to the proposal.

Three further passes:

  (B) shorthand coverage. The argument also uses the shorthand `chNN L<n>`. Each is
      resolved through ALIAS and must be covered by a full citation somewhere in the
      pack: in proposal-r1.md itself or in the CITES list of verify_353_r1.py. A
      shorthand whose line is covered nowhere is reported.
  (C) positive controls. Citations built from the real ones with the line number shifted
      by one, and with one character of the quoted text corrupted, must each FAIL. If a
      control passes, the parser is broken and every PASS is void.
  (D) a negative control: the POST text of edit E3b must NOT appear at ch02 L120 of the
      live file, which would mean the correction had already been integrated.

Run:  python -I proposals/353-composite-metric-definition-coherence/audit_353_r1.py
"""
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
TARGET = os.path.join(HERE, "proposal-r1.md")

CITE_RX = re.compile(r"`([A-Za-z0-9_./\-]+\.(?:tex|md|py))`\s+L(\d+)\s+-\s+'([^']*)'")
SHORT_RX = re.compile(r"\bch(\d{2})\s+L(\d+)")
MIN_FULL_CITATIONS = 60

ALIAS = {
    "ch01": "chapters/ch01-geometrogenesis.tex",
    "ch02": "chapters/ch02-preliminaries.tex",
    "ch03": "chapters/ch03-matrix-action.tex",
    "ch04": "chapters/ch04-vierbein-emergence.tex",
    "ch05": "chapters/ch05-lorentz-decomposition.tex",
    "ch09": "chapters/ch09-ultraviolet.tex",
    "ch10": "chapters/ch10-lorentz-locking.tex",
    "ch16": "chapters/ch16-falsifiers.tex",
    "ch17": "chapters/ch17-agenda.tex",
    "ch18": "chapters/ch18-epilogue.tex",
}


def read_lines(rel):
    path = os.path.join(ROOT, rel)
    if not os.path.exists(path):
        return None
    with open(path, "rb") as fh:
        raw = fh.read()
    eol = b"\r\n" if raw.count(b"\r\n") else b"\n"
    return raw.split(eol)


def check(rel, ln, sub):
    lines = read_lines(rel)
    if lines is None:
        return False, "file not found"
    if not 1 <= ln <= len(lines):
        return False, "line out of range (file has %d)" % len(lines)
    return (sub in lines[ln - 1].decode("utf-8", "replace")), \
        lines[ln - 1].decode("utf-8", "replace")


def verify_cites_list():
    """Import the CITES list from verify_353_r1.py without running its main()."""
    path = os.path.join(HERE, "verify_353_r1.py")
    spec = importlib.util.spec_from_file_location("v353", path)
    mod = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(mod)
    return mod.CITES


def main():
    sys.dont_write_bytecode = True
    with open(TARGET, "rb") as fh:
        text = fh.read().decode("utf-8")
    found = [(rel, int(ln), sub) for rel, ln, sub in CITE_RX.findall(text)]
    print("=" * 72)
    print("(A) full citations in proposal-r1.md")
    print("parsed %d citations" % len(found))
    if len(found) < MIN_FULL_CITATIONS:
        print("  FAIL  fewer than the expected %d; the parser is probably wrong"
              % MIN_FULL_CITATIONS)
        return 1
    fails = []
    npass = 0
    for rel, ln, sub in found:
        ok, info = check(rel, ln, sub)
        if ok:
            npass += 1
        else:
            fails.append("cite")
            print("  BAD   %s L%d\n        want: %s\n        got : %s"
                  % (rel, ln, sub[:70], str(info)[:90]))
    print("  %d OK, %d BAD" % (npass, len(fails)))

    print("=" * 72)
    print("(B) shorthand coverage")
    try:
        vcites = verify_cites_list()
        covered = {(rel, ln) for rel, ln, _s in vcites}
        print("verify_353_r1.py CITES covers %d (path, line) pairs" % len(covered))
    except Exception as exc:  # noqa: BLE001
        print("  could not import the CITES list: %r" % (exc,))
        covered = set()
    covered = {(rel, ln) for rel, ln, _s in vcites}
    for rel, ln, sub in found:
        covered.add((rel, ln))
    sh = SHORT_RX.findall(text)
    miss = []
    for a, b in sh:
        rel = ALIAS.get("ch" + a)
        if rel is None:
            miss.append(("no alias", "ch" + a, b))
        elif (rel, int(b)) not in covered:
            miss.append(("uncovered", "ch" + a, b))
    print("  %d shorthand `chNN L<n>` tokens; %d uncovered" % (len(sh), len(miss)))
    for kind, ch, ln in miss:
        print("    %-10s %s L%s" % (kind, ch, ln))
        fails.append("shorthand")

    print("=" * 72)
    print("(C) positive controls (each MUST fail)")
    nctrl = 0
    for rel, ln, sub in found:
        okA, _ = check(rel, ln + 1, sub)
        bad = sub[:-1] + ("X" if sub[-1] != "X" else "Y")
        okB, _ = check(rel, ln, bad)
        if okA or okB:
            nctrl += 1
            print("  CTRL-FAIL %s L%d (line+1 matched: %s; corrupted text matched: %s)"
                  % (rel, ln, okA, okB))
            fails.append("control")
    # Meta-control: the same check() must REJECT an injected wrong citation. If it
    # accepts one, then the 0 spurious passes above means the check is vacuous
    # rather than discriminating.
    injected = (found[0][0], found[0][1] + 7, found[0][2])
    ok_inj, _ = check(*injected)
    print("  meta-control: injected wrong citation rejected: %s" % (not ok_inj))
    if ok_inj:
        fails.append("meta-control")
        print("  META-CTRL-FAIL  the injected citation was accepted")
    print("  %d controls run on %d citations; %d spurious passes (0 is correct)"
          % (2 * len(found), len(found), nctrl))

    print("=" * 72)
    print("(D) negative control")
    neg = ("chapters/ch02-preliminaries.tex", 120,
           r"e^A_\mu(x)\equiv\langle\Phi^{A}{}_\mu(x)\rangle")
    ok, _ = check(*neg)
    print("  POST text of E3b at ch02 L120 of the LIVE file: %s"
          % ("CTRL-FAIL (already integrated?)" if ok else "CTRL-OK (absent)"))
    if ok:
        fails.append("negative")

    print("=" * 72)
    if fails:
        print("AUDIT-353 FAIL - %d problem(s): %s" % (len(fails), sorted(set(fails))))
        return 1
    print("AUDIT-353 PASS - %d/%d full citations verified against the live bytes; "
          "%d shorthand tokens covered; %d controls run with 0 spurious passes; "
          "negative control OK"
          % (npass, len(found), len(sh), 2 * len(found)))
    return 0


if __name__ == "__main__":
    sys.exit(main())