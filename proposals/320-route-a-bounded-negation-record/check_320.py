# check_320.py - mechanical checks for proposal 320 (delta recording package).
# Verifies: (1) the two insertion anchors are unique in appH and correctly ordered;
# (2) the appH byte state equals the item-229 POST pin and line 16 is the Problem A status;
# (3) the payload paragraph in proposal-r1.md is well-formed LaTeX (braces, environments,
#     labels), matches payload_320.tex after EOL normalisation, and satisfies the
#     hard-constraint token checks and a right-margin proxy;
# (4) a positive control proving the brace check has teeth.
# Read-only over chapters/. Run: python -I check_320.py
import hashlib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CH = ROOT / "chapters"
APPH = "appH-microscopic-proofs.tex"

ANCHOR_A = "problems without it."
ANCHOR_B = "\\section{Problem B: replica Ward identity}"

# item-229 POST pin, reports/ledger.md (entry 229); re-verified by check_319.py at 319 r4.
PIN_SHA256_PREFIX = "5be30a0035bd9fbe"
PIN_BYTES = 1797401
PIN_CRLF = 10792

STATUS_LINE = (16, "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.")

REQUIRED = [
    "five named supplies",
    "(H1)", "(H2)", "(H3)", "(H4)",
    "not one theorem",
    "no suppression statement is made",
    "corpus-absence claim and not a theorem",
    "the two conclusion types are not interchangeable",
    "remains OPEN",
    "symbolic placeholder that has never been specified",
    "S_{\\mathrm{matter}}",
    "the paragraph on the one-loop and scheme-level constraints on the selection datum",
    "the paragraph on the incompatibility locus of the printed left action",
    "the paragraph on the kinetic-sign content of Assumption~\\ref{ass:dictionary}",
    "(-,+,+,+)",
    "None of these records closes route~(a) or any part of the missing step",
]

FORBIDDEN = [
    "Status:", "Priority:", "Completion:",
    "PROGRAMME CONDITIONAL", "CRITICAL PATH",
    "dead", "is discharged", "discharge",
    "inconsisten",
    "the researcher", "as proposed above", "this proposal", "the package",
    "\\cite", "\\label",
]

# Paragraph names the payload cites must be real paragraph titles in the tree.
PARA_TITLES = [
    (APPH, "Incompatibility locus of the printed left action"),
    (APPH, "One-loop and scheme-level constraints on the selection datum"),
    (APPH, "Kinetic-sign content of Assumption~\\ref{ass:dictionary}"),
]

# quoted manuscript phrases the payload reproduces; each must occur exactly once in chapters/.
QUOTED = [
    ("a symbolic placeholder that has never been specified", APPH),
    ("the additional structure that Presentation~B", "ch03-matrix-action.tex"),
    ("Goldstone modes associated with the broken", "ch03-matrix-action.tex"),
    ("generators are available to be eaten by a connection", "ch03-matrix-action.tex"),
    ("not derivable within this transfer class on real data and is a datum", APPH),
    ("do not exhibit a noncentral condensate of the matrix model of this book", APPH),
    ("do not show that the matrix integral selects this background", APPH),
    ("do not supply a continuum limit of the matrix model", APPH),
    ("a right-action product no commutator produces", APPH),
    ("the continuum limit is \\(N\\to\\infty\\) at fixed modes with \\(\\theta\\to0\\)", APPH),
]

MATH_LIMIT = 80  # source characters per inline \(...\) span; right-margin proxy only.

fails = 0


def check(ok, msg):
    global fails
    print(("PASS " if ok else "FAIL ") + msg)
    if not ok:
        fails += 1


def brace_balance(s):
    depth = 0
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0:
                return depth
        i += 1
    return depth


def env_balance(s):
    stack = []
    for m in re.finditer(r"\\(begin|end)\{([^}]*)\}", s):
        kind, name = m.group(1), m.group(2)
        if kind == "begin":
            stack.append(name)
        else:
            if not stack or stack[-1] != name:
                return False
            stack.pop()
    return not stack


def payload_block():
    text = (HERE / "proposal-r1.md").read_bytes().decode("utf-8")
    lines = text.split("\n")
    blocks, cur = [], None
    for ln in lines:
        if cur is None:
            if ln.rstrip() == "```latex":
                cur = []
        elif ln.rstrip() == "```":
            blocks.append(cur)
            cur = None
        else:
            cur.append(ln)
    return blocks


def main():
    tex = {f.name: f.read_bytes() for f in sorted(CH.glob("*.tex"))}
    apph = tex[APPH]

    # (1)(2)(3) anchors, order, line numbers, byte pin, status line
    ca = apph.count(ANCHOR_A.encode())
    cb = apph.count(ANCHOR_B.encode())
    check(ca == 1, "anchor %r occurs exactly once in %s (count %d)" % (ANCHOR_A, APPH, ca))
    check(cb == 1, "anchor %r occurs exactly once in %s (count %d)" % (ANCHOR_B, APPH, cb))

    text = apph.decode("utf-8")
    lines = text.split("\n")
    la = [i + 1 for i, l in enumerate(lines) if ANCHOR_A in l]
    lb = [i + 1 for i, l in enumerate(lines) if ANCHOR_B in l]
    check(len(la) == 1 and len(lb) == 1 and la[0] < lb[0],
          "anchor order: %r at line %s, %r at line %s" % (ANCHOR_A, la, ANCHOR_B, lb))
    if la and lb:
        between = "\n".join(lines[la[0]:lb[0] - 1])
        check(between.strip() == "",
              "only whitespace between the two anchors (%d line(s))" % (lb[0] - 1 - la[0]))

    sha = hashlib.sha256(apph).hexdigest()
    check(sha.startswith(PIN_SHA256_PREFIX),
          "appH sha256 %s... matches item-229 POST pin %s..." % (sha[:16], PIN_SHA256_PREFIX))
    check(len(apph) == PIN_BYTES, "appH byte count %d == pin %d" % (len(apph), PIN_BYTES))
    crlf = apph.count(b"\r\n")
    bare = apph.count(b"\n") - crlf
    check(crlf == PIN_CRLF, "appH CRLF count %d == pin %d" % (crlf, PIN_CRLF))
    check(bare == 0, "appH bare LF count %d == 0" % bare)
    check(not apph.startswith(b"\xef\xbb\xbf"), "appH has no UTF-8 BOM")
    n, st = STATUS_LINE
    check(lines[n - 1].rstrip("\r") == st,
          "appH line %d is the Problem A status line (verbatim, CRLF stripped)" % n)

    # (6) payload block shape
    blocks = payload_block()
    check(len(blocks) == 1, "exactly one fenced latex block in proposal-r1.md (got %d)" % len(blocks))
    if not blocks:
        print("TOTAL FAILURES:", fails)
        return 1
    pl = blocks[0]
    check(len(pl) == 2, "payload is heading + one body line (got %d lines)" % len(pl))
    head = pl[0] if pl else ""
    body = pl[1] if len(pl) > 1 else ""
    check(head.startswith("\\paragraph{") and head.endswith("}"),
          "payload first line is a \\paragraph{...} heading")
    check(body.strip() == body and body != "", "payload body line has no edge whitespace")
    check(body.endswith("remains OPEN."), "payload body ends with the scoped status sentence")

    full = head + "\n" + body

    # (7) braces, (8) environments
    check(brace_balance(full) == 0, "braces balanced (depth %d)" % brace_balance(full))
    check(env_balance(full), "environments balanced (none open)")
    check("\\begin{" not in full and "\\end{" not in full,
          "payload opens no environment (single paragraph, no display)")

    # (9) labels
    refs = sorted(set(re.findall(r"\\(?:ref|eqref|pageref|autoref)\{([^}]*)\}", full)))
    bad = []
    for r in refs:
        hits = [n2 for n2, b in tex.items() if ("\\label{%s}" % r).encode() in b]
        if len(hits) != 1:
            bad.append((r, hits))
    check(not bad, "all %d referenced labels defined exactly once (bad: %s)" % (len(refs), bad))
    print("     labels referenced:", ", ".join(refs))
    check("\\label{" not in full, "payload defines no label")

    # (10) payload file matches and follows .tex conventions
    pf = HERE / "payload_320.tex"
    check(pf.exists(), "payload_320.tex exists")
    if pf.exists():
        pb = pf.read_bytes()
        check(pb.decode("utf-8").replace("\r\n", "\n") == full + "\n\n",
              "payload_320.tex equals the markdown block after EOL normalisation")
        check(b"\r\n" not in pb.replace(b"\r\n", b""), "payload_320.tex is CRLF-only")
        check(not pb.startswith(b"\xef\xbb\xbf"), "payload_320.tex has no UTF-8 BOM")
        check(all(c < 128 for c in pb), "payload_320.tex is pure ASCII")
        check(pb.endswith(b"\r\n\r\n"), "payload_320.tex ends with a blank CRLF line")

    # ASCII / tabs
    check(all(ord(c) < 128 for c in full), "payload is pure ASCII")
    check("\t" not in full, "payload contains no tab")

    # (11) content tokens
    missing = [t for t in REQUIRED if t not in full]
    check(not missing, "all %d required content tokens present (missing: %s)" % (len(REQUIRED), missing))
    present_bad = [t for t in FORBIDDEN if t in full]
    check(not present_bad, "no forbidden token present (found: %s)" % present_bad)
    check(re.search(r"\bL\d{3,4}\b", full) is None, "payload carries no line-number cite")
    check("appH" not in full, "payload carries no internal file cite")

    # quoted phrases and paragraph titles
    for phrase, fname in QUOTED:
        c = tex[fname].count(phrase.encode())
        check(c == 1, "quoted phrase %r occurs exactly once in %s (count %d)"
              % (phrase[:52], fname, c))
    for fname, title in PARA_TITLES:
        c = tex[fname].count(title.encode())
        check(c >= 1, "cited paragraph title %r present in %s (count %d)" % (title[:52], fname, c))

    # (12) right-margin proxy
    spans = re.findall(r"\\\((.+?)\\\)", full)
    over = [s for s in spans if len(s) > MATH_LIMIT]
    check(not over, "all %d inline math spans <= %d chars (longest %d)"
          % (len(spans), MATH_LIMIT, max((len(s) for s in spans), default=0)))
    if over:
        for s in over:
            print("     over-limit span (%d): %s" % (len(s), s))

    # (13) positive control: the brace check must FIRE on a defect
    mutated = full.replace("\\eqref{eq:Dmu-Phi}", "\\eqref{eq:Dmu-Phi", 1)
    check(brace_balance(mutated) != 0,
          "positive control: brace check fires on a dropped brace (depth %d)"
          % brace_balance(mutated))
    mutated_env = full + "\\begin{equation}"
    check(not env_balance(mutated_env),
          "positive control: environment check fires on an unclosed begin")

    print("TOTAL FAILURES:", fails)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())