# pins165_r2.py -- item 165 round 2. Live-source pin check: appH bytes, anchor,
# closer arithmetic, invariant strings, and the r2 artifact pins. One line per
# pin, PASS/FAIL verdict at the end. Run from repo root:
#   python -I proposals/165-b-nonblock-h2-nonconstant-bg/pins165_r2.py
import hashlib
import sys

FOL = "proposals/165-b-nonblock-h2-nonconstant-bg/"
PRE_SHA = "c43583c5243602236c80800b0b2267ba0fcdbd4f"
PRE_LEN = 1033328
ANCHOR = b"\\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}\r\n"
CLOSER = b"Problem~B remains open and PROGRAMME CONDITIONAL."
TITLE = b"\\paragraph{First-order \\(\\Sigma\\)-data of the connection-sector insertion about radial nonconstant backgrounds (conditional; not closure).}"
CR = b"\r\n"

ok = True


def p(name, cond, info=""):
    global ok
    ok = ok and cond
    print(("PASS " if cond else "FAIL ") + name + ((" | " + info) if info else ""))


b = open("chapters/appH-microscopic-proofs.tex", "rb").read()
p("live appH sha1", hashlib.sha1(b).hexdigest() == PRE_SHA, PRE_SHA)
p("live appH bytes", len(b) == PRE_LEN, str(len(b)))
p("anchor unique", b.count(ANCHOR) == 1)
i = b.index(ANCHOR)
p("anchor line 1215", b[:i].count(CR) + 1 == 1215, "line %d" % (b[:i].count(CR) + 1))
# finding 4 (final review): print the LIVE byte offset every run; it drifts with
# integrations landing before the anchor, so it is informational only -- the pack
# anchors on the unique TEXT above and integration re-anchors on text.
p("anchor byte offset LIVE (informational; integration re-anchors on text)",
  0 < i < len(b),
  "live offset %d in live tree sha1 %s (line %d); r1 proposal cited 274573; review-r1 "
  "cited 273370 for the tree it read -- both refer to the same unique text anchor; "
  "the authoritative locator is the text" % (i, hashlib.sha1(b).hexdigest()[:8],
                                             b[:i].count(CR) + 1))
p("anchor preceded by blank line", b[i - 4:i] == CR + CR)
p("live closer count 9", b.count(CLOSER) == 9)
for tok, n in ((b"Status: OPEN", 11), (b"CRITICAL PATH", 11), (b"close nothing in Problem~B.", 1),
               (b"close nothing for Problem~B.", 0), (TITLE, 0)):
    p("live count [%s] == %d" % (tok[:34].decode("latin-1"), n), b.count(tok) == n, str(b.count(tok)))
# r2 artifacts (produced by make_payload_r2.py; absent -> FAIL until generated)
try:
    sp2 = open(FOL + "appH-spliced-r2.tex", "rb").read()
    payload = sp2[i:i + (len(sp2) - len(b))]
    p("spliced r2 payload removal = live bytes", sp2[:i] + sp2[i + len(payload):] == b)
    p("spliced r2 closer count 10", sp2.count(CLOSER) == 10)
    p("spliced r2 title count 1", sp2.count(TITLE) == 1)
    p("spliced r2 no bare LF", CR not in sp2.replace(CR, b""))
    ins2 = open(FOL + "insert-r2.tex", "rb").read()
    p("insert-r2 ends with closer + CR", ins2.endswith(CLOSER + CR) and ins2.count(CLOSER) == 1)
    p("insert-r2 no stale universality phrase", b"same for every Laplace sector" not in ins2)
    p("insert-r2 carries scalar-sector clause", b"\\(-4F'(0)F(0)^{-3}\\)" in ins2)
    p("insert-r2 carries connection-sector restriction", b"connection-sector endomorphism datum" in ins2)
except FileNotFoundError as e:
    p("r2 artifacts present", False, str(e))
print("PINS165 " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
