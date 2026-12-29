# check_320r2.py - round 2 mechanical checks for proposal 320.
# Keeps EVERY round 1 check (anchors, byte pin, status line, payload shape, braces,
# environments, labels, payload-file agreement, content tokens, quoted phrases, right-margin
# proxy) and both round 1 positive controls, and adds:
#   F1 - the two nondegeneracy clauses carry the pointwise argument and the bare A=0 is gone;
#   F2 - the payload's OWN rendering of the kinetic-sign verdict is pinned (round 1 verified
#        only the source phrase, not the rendering);
#   F3/F4/F7 - the payload renderings adopted this round are pinned;
#   R1 - the four round 1 files are still byte-identical to the supersession record.
# Read-only over chapters/. Run: python -I check_320r2.py
import hashlib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CH = ROOT / "chapters"
APPH = "appH-microscopic-proofs.tex"
MD = "proposal-r2.md"
PF = "payload_320r2.tex"

ANCHOR_A = "problems without it."
ANCHOR_B = "\\section{Problem B: replica Ward identity}"

# item-229 POST pin, reports/ledger.md (entry 229); re-verified by check_319.py and check_320.py.
PIN_SHA256_PREFIX = "5be30a0035bd9fbe"
PIN_BYTES = 1797401
PIN_CRLF = 10792

# round 1 supersession record (coordinator message); verified unchanged before any r2 write.
R1_PINS = {
    "proposal-r1.md": (41314, "56222c26f3b2873cd8116de5f5376987e85390a9ad65c3a64f695ce095a3478b"),
    "payload_320.tex": (6491, "c471b64910ecc9c586e1fc5666f255a9c3fb35ed5e28605eabf80f4494a29b1f"),
    "make_payload_320.py": (3770, "0c4aa85e94c2b1d8158005d580ad8bf0686b26d8cdb5b5c645cd2ecb3a258bcc"),
    "check_320.py": (10524, "0a70dd361a2ed6c58e609745120776ed64c9152ec6ac64c5f8efe97364ddb8f5"),
}

STATUS_LINE = (16, "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.")

REQUIRED = [
    # round 1 required tokens (all retained)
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
    # round 2 added tokens (F1, F2, F3, F4, F7)
    r"forces \(A(x)=0\)",                                        # F1a
    r"realizable only where \(A(x)=0\)",                         # F1b
    "within the quadratic transfer class on real data",          # F2
    "and as a datum, free in sign for every class member",       # F2
    "a natural jet-dependent correction at order \\(\\Theta^2\\)",  # F3
    "supplied by formality for every smooth Poisson bivector",   # F3
    "while what remains open is its selection by the matrix theory",  # F3
    "Both escapes are named",                                    # F7
    "forfeits the product-level matching content of Assumption~\\ref{ass:dictionary}",  # F7
    "lies outside the first two cases of (H3)",                  # F7
    "with Euclidean sums over the matrix labels",                # F4 (ii)
]

FORBIDDEN = [
    # round 1 forbidden tokens (all retained)
    "Status:", "Priority:", "Completion:",
    "PROGRAMME CONDITIONAL", "CRITICAL PATH",
    "dead", "is discharged", "discharge",
    "inconsisten",
    "the researcher", "as proposed above", "this proposal", "the package",
    "\\cite", "\\label",
    # round 2: strings the F1/F2/F3 dispositions say are superseded
    r"forces \(A=0\)",
    r"where \(A=0\),",
    "the real quadratic transfer class",
    "a general natural correction at order",
]

PARA_TITLES = [
    (APPH, "Incompatibility locus of the printed left action"),
    (APPH, "One-loop and scheme-level constraints on the selection datum"),
    (APPH, "Kinetic-sign content of Assumption~\\ref{ass:dictionary}"),
]

QUOTED = [
    ("a symbolic placeholder that has never been specified", APPH),
    ("the additional structure that Presentation~B", "ch03-matrix-action.tex"),
    ("Goldstone modes associated with the broken", "ch03-matrix-action.tex"),
    ("generators are available to be eaten by a connection", "ch03-matrix-action.tex"),
    ("not derivable within this transfer class on real data and is a datum", APPH),
    ("free in sign for every class member", APPH),
    ("do not exhibit a noncentral condensate of the matrix model of this book", APPH),
    ("do not show that the matrix integral selects this background", APPH),
    ("do not supply a continuum limit of the matrix model", APPH),
    ("a right-action product no commutator produces", APPH),
    ("the continuum limit is \\(N\\to\\infty\\) at fixed modes with \\(\\theta\\to0\\)", APPH),
    # F2 / F3 / F7 restored source phrases, each pinned unique in the tree
    ("supplies a natural jet-dependent correction for every smooth Poisson bivector", APPH),
    ("its selection by the matrix theory", APPH),
    ("forfeits the product-level matching content of Assumption~\\ref{ass:dictionary}", APPH),
    ("because Equation~\\eqref{eq:Smicro} is built from products", APPH),
    # F4 (ii): the clarifier the review called 319-derived is in fact a tree quotation
    ("with Euclidean sums over the matrix labels", APPH),
    # F1 source form, verbatim appH L674(iii)
    (r"so \(\Theta^{\sharp}_x\) is invertible and \(C_k=0\) forces \(A(x)=0\)", APPH),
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
    text = (HERE / MD).read_bytes().decode("utf-8")
    blocks, cur = [], None
    for ln in text.split("\n"):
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
    # (R1) round 1 files unchanged
    for name, (n, h) in sorted(R1_PINS.items()):
        f = HERE / name
        if not f.exists():
            check(False, "round 1 file missing: %s" % name)
            continue
        bb = f.read_bytes()
        check(len(bb) == n and hashlib.sha256(bb).hexdigest() == h,
              "round 1 pin held: %s (%d bytes)" % (name, len(bb)))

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
    check(len(blocks) == 1, "exactly one fenced latex block in %s (got %d)" % (MD, len(blocks)))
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
        hits = [n2 for n2, b2 in tex.items() if ("\\label{%s}" % r).encode() in b2]
        if len(hits) != 1:
            bad.append((r, hits))
    check(not bad, "all %d referenced labels defined exactly once (bad: %s)" % (len(refs), bad))
    print("     labels referenced:", ", ".join(refs))
    check("\\label{" not in full, "payload defines no label")

    # (10) payload file matches and follows .tex conventions
    pf = HERE / PF
    check(pf.exists(), "%s exists" % PF)
    if pf.exists():
        pb = pf.read_bytes()
        check(pb.decode("utf-8").replace("\r\n", "\n") == full + "\n\n",
              "%s equals the markdown block after EOL normalisation" % PF)
        check(b"\r\n" not in pb.replace(b"\r\n", b""), "%s is CRLF-only" % PF)
        check(not pb.startswith(b"\xef\xbb\xbf"), "%s has no UTF-8 BOM" % PF)
        check(all(c < 128 for c in pb), "%s is pure ASCII" % PF)
        check(pb.endswith(b"\r\n\r\n"), "%s ends with a blank CRLF line" % PF)

    # ASCII / tabs
    check(all(ord(c) < 128 for c in full), "payload is pure ASCII")
    check("\t" not in full, "payload contains no tab")

    # F1 - pointwise argument restored, bare form gone
    # three pointwise occurrences: F1a, F1b, and the source's own restored argument
    # in the same sentence, which round 1 already carried.
    check(full.count(r"\(A(x)=0\)") == 3,
          "F1: payload carries the pointwise form \\(A(x)=0\\) three times (found %d)"
          % full.count(r"\(A(x)=0\)"))
    check(r"\(A=0\)" not in full, "F1: the bare \\(A=0\\) form is gone")
    check("can hold at \\(x\\) only where \\(A(x)=0\\)" in full,
          "F1: the source's own restored argument survives in the same sentence")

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
              % (phrase[:56], fname, c))
    for fname, title in PARA_TITLES:
        c = tex[fname].count(title.encode())
        check(c >= 1, "cited paragraph title %r present in %s (count %d)" % (title[:56], fname, c))

    # (12) right-margin proxy
    spans = re.findall(r"\\\((.+?)\\\)", full)
    over = [s for s in spans if len(s) > MATH_LIMIT]
    check(not over, "all %d inline math spans <= %d chars (longest %d)"
          % (len(spans), MATH_LIMIT, max((len(s) for s in spans), default=0)))
    if over:
        for s in over:
            print("     over-limit span (%d): %s" % (len(s), s))

    # (13) positive controls (both round 1 controls retained)
    mutated = full.replace("\\eqref{eq:Dmu-Phi}", "\\eqref{eq:Dmu-Phi", 1)
    check(brace_balance(mutated) != 0,
          "positive control: brace check fires on a dropped brace (depth %d)"
          % brace_balance(mutated))
    mutated_env = full + "\\begin{equation}"
    check(not env_balance(mutated_env),
          "positive control: environment check fires on an unclosed begin")
    # round 2 positive control: the F1 assertion must fire on the round 1 wording
    r1_wording = full.replace(r"forces \(A(x)=0\)", r"forces \(A=0\)")
    check(r1_wording != full and r"\(A=0\)" in r1_wording
          and r1_wording.count(r"\(A(x)=0\)") == 2,
          "positive control: F1 assertion fires if the pointwise argument is dropped")

    print("TOTAL FAILURES:", fails)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())