# check_319.py - corpus checks for proposal 319 (route (a) scoping package).
# Verifies: (a) every label cited by the proposal exists exactly once;
# (b) anchor uniqueness for the future recording-paragraph insertion point;
# (c) uniqueness of every quoted phrase the proposal relies on;
# (d) appH byte state matches the item-229 POST pin recorded in reports/ledger.md.
# Read-only over chapters/. Run: python -I check_319.py
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
CH = ROOT / "chapters"

LABELS = [
    "ass:dictionary", "eq:dictionary", "eq:dict-again", "eq:Dmu-Phi",
    "eq:Smatrix", "eq:Smicro", "eq:Phi-transform", "def:matrix-coords",
    "def:matrix-coords-ext", "ass:frame-lock", "ass:lorentzian",
    "ass:emergent-op", "def:rhoD", "eq:g-from-e", "sec:ch17-done",
    "sec:status-A", "sec:status-D", "sec:status-F", "rem:ch3-moyal-check",
    "rem:ch3-trace-quadratic", "eq:VEV", "eq:split-preview", "eq:gauge-eom",
    "eq:LUV-def", "sec:ch3-relate",
]

ANCHORS = [
    ("appH-microscopic-proofs.tex", "\\paragraph{Missing step.}"),
    ("appH-microscopic-proofs.tex", "(a)~a derivation of Assumption"),
    ("appH-microscopic-proofs.tex", "problems without it."),
    ("appH-microscopic-proofs.tex", "\\section{Problem B: replica Ward identity}"),
]

PHRASES = [
    ("ch03-matrix-action.tex",
     "it is the additional structure that Presentation"),
    ("ch03-matrix-action.tex",
     "The existence of such a map is enough for now"),
    ("ch03-matrix-action.tex",
     "this is a matching condition, not an established result"),
    ("ch03-matrix-action.tex",
     "sign of the kinetic term is an independent datum"),
    ("ch03-matrix-action.tex",
     "That derivation is not supplied in full in"),
    ("appH-microscopic-proofs.tex",
     "they do not exhibit a noncentral condensate of the matrix model of this book"),
    ("appH-microscopic-proofs.tex",
     "They do not show that the matrix integral selects this background"),
    ("appH-microscopic-proofs.tex",
     "the continuum limit is \\(N\\to\\infty\\) at fixed modes with \\(\\theta\\to0\\)"),
    ("appH-microscopic-proofs.tex",
     "a Poisson-dressing identification, not a consequence of Equation"),
    ("appH-microscopic-proofs.tex",
     "is not derivable within this transfer class on real data and is a datum"),
]

# Problem A ledger label, line-based (the status line string is shared by three
# problems; appH line 16 is Problem A's, verified against the current tree).
STATUS_LINE = (16, "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.")

# item-229 POST pin, reports/ledger.md (entry 229)
PIN_SHA256_PREFIX = "5be30a0035bd9fbe"
PIN_BYTES = 1797401
PIN_CRLF = 10792

fails = 0


def check(ok, msg):
    global fails
    print(("PASS " if ok else "FAIL ") + msg)
    if not ok:
        fails += 1


def main():
    text = {}
    for f in sorted(CH.glob("*.tex")):
        text[f.name] = f.read_bytes()

    for lab in LABELS:
        pat = ("\\label{%s}" % lab).encode()
        hits = [n for n, b in text.items() if pat in b]
        check(len(hits) == 1, "label %s defined exactly once: %s" % (lab, hits))

    for name, anchor in ANCHORS:
        n = text[name].count(anchor.encode())
        if name == "appH-microscopic-proofs.tex" and anchor == "\\paragraph{Missing step.}":
            check(n == 9, "anchor %r occurs %d times (one per problem; expected 9)" % (anchor, n))
        else:
            check(n == 1, "anchor %r unique in %s (count %d)" % (anchor, name, n))

    for name, phrase in PHRASES:
        n = text[name].count(phrase.encode())
        check(n == 1, "phrase %r unique in %s (count %d)" % (phrase[:60], name, n))

    apph_lines = text["appH-microscopic-proofs.tex"].decode("utf-8").split("\n")
    ln, st = STATUS_LINE
    check(apph_lines[ln - 1].rstrip("\r") == st,
          "appH line %d is the Problem A status line (verbatim, CRLF stripped)" % ln)

    apph = text["appH-microscopic-proofs.tex"]
    sha = hashlib.sha256(apph).hexdigest()
    check(sha.startswith(PIN_SHA256_PREFIX),
          "appH sha256 %s... matches item-229 POST pin %s..." % (sha[:16], PIN_SHA256_PREFIX))
    check(len(apph) == PIN_BYTES, "appH byte count %d == pin %d" % (len(apph), PIN_BYTES))
    crlf = apph.count(b"\r\n")
    bare_lf = apph.count(b"\n") - crlf
    check(crlf == PIN_CRLF, "appH CRLF count %d == pin %d" % (crlf, PIN_CRLF))
    check(bare_lf == 0, "appH bare LF count %d == 0" % bare_lf)
    check(not apph.startswith(b"\xef\xbb\xbf"), "appH has no UTF-8 BOM")

    print("TOTAL FAILURES:", fails)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())