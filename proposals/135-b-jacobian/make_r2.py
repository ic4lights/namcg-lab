#!/usr/bin/env python3
"""Item 135 r2: build insert-r2.tex (CRLF) from payload_src_r2.tex and the two splice byte
strings, run hygiene asserts with injected positive controls, and simulate the two
canonical splices on an in-memory copy of the live appH, in this order:
  S1 (065 sentence edit):  MID  = PRE.replace(OLD1, NEW1, 1)
  S2 (paragraph insert):   POST = MID.replace(ANCHOR2, payload + ANCHOR2, 1)
Writes insert-r2.tex, s1-old-r2.txt, s1-new-r2.txt in this folder and, if given
an output path as argv[1] (this folder or outside the repository), the spliced file there.
Run: python proposals/135-b-jacobian/make_r2.py [OUT_SPLICED_PATH]
"""
import hashlib
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parent.parent
appH = root / "chapters" / "appH-microscopic-proofs.tex"
PRE_SHA1 = "598ed1dc841023a71826582385e3ce61ac8a5565"
BS = chr(92)
ANCHOR2 = (BS + "paragraph{Nearest published statements and the reduced-action charge mechanism").encode()
OLD1 = b"it must be retained, and it is not computed anywhere in this book."
NEW1 = (b"it must be retained; for field redefinitions at finite " + (BS + "(N" + BS + ")").encode()
        + b" it is evaluated in the paragraph on measure Jacobians in the replica insertion identity below,"
        b" and for Moyal corrections and the measure of the matrix integral it is not computed anywhere in this book.")
NEWTITLE = (BS + "paragraph{Measure Jacobians in the replica insertion identity:").encode()
CLOSER = "Problem~B remains open and PROGRAMME CONDITIONAL."
DOUBLED = re.compile(re.escape(BS + BS) + "(ref|eqref|LUV|paragraph|emph)")


def sha(b):
    return hashlib.sha1(b).hexdigest()


src = (here / "payload_src_r2.tex").read_bytes()
assert b"\r" not in src, "source must be LF"
text = src.decode("utf-8")
payload = text.replace("\n", "\r\n").encode("utf-8")

STALE = ("formally self-adjoint",
         "contribution of the connection sector to the induced action and to the area term both",
         "Chapter~" + BS + "ref{ch:vierbein-emergence}",
         "not the pullback of a fixed one",
         "through the " + BS + "(n" + BS + ")-dependence of")
NEED = ("in " + BS + "(L^2(w_{n,0}" + BS + ",",
        "with the domain used on each cover, is self-adjoint and real",
        "Assumption~" + BS + "ref{ass:emergent-op}",
        "contributions of the connection sector",
        "departure of " + BS + "(c_n" + BS + ") from " + BS + "(nc_1" + BS + ")")


def hygiene(b):
    errs = []
    t = b.decode("utf-8")
    if not all(ord(c) < 128 for c in t):
        errs.append("non-ASCII")
    if b.startswith(b"\xef\xbb\xbf"):
        errs.append("BOM")
    if re.search(b"(?<!\r)\n", b):
        errs.append("bare LF")
    if b.count(b"\r") != b.count(b"\n"):
        errs.append("bare CR")
    if any(ord(c) < 32 and c not in "\r\n" for c in t):
        errs.append("control byte")
    if t.count(CLOSER) != 1:
        errs.append("closer count %d" % t.count(CLOSER))
    if not t.rstrip("\r\n").endswith(CLOSER):
        errs.append("closer not last")
    if not b.endswith(b"\r\n\r\n") or b.endswith(b"\r\n\r\n\r\n"):
        errs.append("must end with exactly one blank line")
    for o, c in ((BS + "(", BS + ")"), (BS + "[", BS + "]"), ("{", "}")):
        if t.count(o) != t.count(c):
            errs.append("unbalanced " + o + c)
    for w in ("researcher", "proposal", "gatekeeper", "as proposed", "Appendix H"):
        if re.search(r"\b" + re.escape(w.lower()) + r"\b", t.lower()):
            errs.append("process word " + w)
    if DOUBLED.search(t):
        errs.append("doubled backslash before macro")
    if not t.startswith(BS + "paragraph{"):
        errs.append("does not start with paragraph")
    for s in STALE:
        if s in t:
            errs.append("stale r1 wording: " + s[:30])
    for s in NEED:
        if s not in t:
            errs.append("missing r2 wording: " + s[:30])
    return errs


def hygiene_s1(b):
    errs = []
    if not all(c < 128 for c in b) or b"\r" in b or b"\n" in b or any(c < 32 for c in b):
        errs.append("S1 bytes must be single-line printable ASCII")
    t = b.decode()
    if t.count(BS + "(") != t.count(BS + ")"):
        errs.append("S1 unbalanced math")
    if "not computed anywhere in this book." not in t or "field redefinitions" not in t:
        errs.append("S1 wording")
    if "Moyal corrections, field redefinitions" in t:
        errs.append("S1 still lists field redefinitions as uncomputed")
    return errs


errs = hygiene(payload) + hygiene_s1(NEW1)
assert not errs, errs
controls = {
    "bare LF": payload.replace(b"\r\n", b"\n", 1),
    "non-ASCII": payload.replace(b"Poincar", "Poincaré".encode(), 1),
    "BOM": b"\xef\xbb\xbf" + payload,
    "closer count": payload + CLOSER.encode() + b"\r\n\r\n",
    "unbalanced math": payload.replace((BS + ")").encode(), b"", 1),
    "process word": payload.replace(b"Keep the", b"As proposed keep the", 1),
    "doubled backslash": payload.replace((BS + "ref{").encode(), (BS + BS + "ref{").encode(), 1),
    "blank line": payload.rstrip(b"\r\n") + b"\r\n",
    "control byte": payload.replace(b"Keep", b"K\x07eep", 1),
    "start": b" " + payload,
    "stale r1 (formally)": payload.replace(b"with the domain used on each cover, is self-adjoint",
                                           b"is formally self-adjoint", 1),
    "stale r1 (chapter ref)": payload.replace(b"(Assumption~" + (BS + "ref{ass:emergent-op})").encode(),
                                              b"of Chapter~" + (BS + "ref{ch:vierbein-emergence}").encode(), 1),
    "stale r1 (grammar)": payload.replace(b"contributions of the connection sector",
                                          b"contribution of the connection sector", 1),
}
for name, bad in controls.items():
    assert bad != payload, "control did not mutate: " + name
    assert hygiene(bad), "positive control did not fire: " + name
s1_controls = {
    "S1 newline": NEW1 + b"\r\n",
    "S1 old list": NEW1.replace(b"for field redefinitions at finite",
                                b"for Moyal corrections, field redefinitions at finite", 1),
    "S1 unbalanced": NEW1.replace((BS + ")").encode(), b"", 1),
}
for name, bad in s1_controls.items():
    assert bad != NEW1, "S1 control did not mutate: " + name
    assert hygiene_s1(bad), "positive control did not fire: " + name
print("hygiene: clean; %d payload + %d S1 injected controls all fired" % (len(controls), len(s1_controls)))

labels = {}
lab_re = re.compile(re.escape(BS) + r"label\{([^}]+)\}")
for f in (root / "chapters").glob("**/*.tex"):
    for lab in lab_re.findall(f.read_text(encoding="utf-8", errors="replace")):
        labels[lab] = labels.get(lab, 0) + 1
ref_re = re.compile(re.escape(BS) + r"(?:eq)?ref\{([^}]+)\}")
assert ref_re.findall(BS + "ref{x}" + BS + "eqref{y}") == ["x", "y"], "ref regex self-test"
refs = ref_re.findall(text)
assert refs, "ref regex vacuous"
bad = [r for r in refs if labels.get(r, 0) != 1]
assert not bad, bad
print("refs:", sorted(set(refs)), "each defined exactly once")

(here / "insert-r2.tex").write_bytes(payload)
(here / "s1-old-r2.txt").write_bytes(OLD1)
(here / "s1-new-r2.txt").write_bytes(NEW1)

pre = appH.read_bytes()
assert sha(pre) == PRE_SHA1, "PRE sha1 mismatch: " + sha(pre)
assert pre.count(OLD1) == 1, "OLD1 count %d" % pre.count(OLD1)
allch = b"".join(f.read_bytes() for f in (root / "chapters").glob("**/*.tex"))
assert allch.count(OLD1) == 1, "OLD1 count in chapters/ %d" % allch.count(OLD1)
assert allch.count(ANCHOR2) == 1 and pre.count(ANCHOR2) == 1, "ANCHOR2 count"
assert pre.count(NEW1) == 0 and pre.count(NEWTITLE) == 0
i1, i2 = pre.index(OLD1), pre.index(ANCHOR2)
assert i1 < i2
assert pre[i2 - 4:i2] == b"\r\n\r\n", "anchor 2 not preceded by a blank line"
hdr = (BS + "paragraph{Schwinger--Dyson insertion, measure Jacobians and null directions").encode()
assert pre.count(hdr) == 1 and pre.index(hdr) < i1 < i2
assert pre.rfind((BS + "paragraph{").encode(), 0, i2) == pre.index(hdr), "a paragraph header lies between S1 and S2"

mid = pre.replace(OLD1, NEW1, 1)
assert len(mid) == len(pre) - len(OLD1) + len(NEW1)
assert mid.count(ANCHOR2) == 1
post = mid.replace(ANCHOR2, payload + ANCHOR2, 1)
alt = pre.replace(ANCHOR2, payload + ANCHOR2, 1).replace(OLD1, NEW1, 1)
assert alt == post, "splices do not commute"
assert len(post) == len(pre) - len(OLD1) + len(NEW1) + len(payload)
assert post.count(payload) == 1 and post.count(NEW1) == 1 and post.count(OLD1) == 0 and post.count(ANCHOR2) == 1
assert post.count(b"not computed anywhere in this book") == 1
assert not re.search(b"(?<!\r)\n", post)
assert post.index(NEW1) < post.index(NEWTITLE) < post.index(ANCHOR2)
print("S1 old   bytes=%d sha1=%s" % (len(OLD1), sha(OLD1)))
print("S1 new   bytes=%d sha1=%s" % (len(NEW1), sha(NEW1)))
print("payload  bytes=%d sha1=%s CRLF=%d" % (len(payload), sha(payload), payload.count(b"\r\n")))
print("PRE      bytes=%d sha1=%s" % (len(pre), sha(pre)))
print("MID      bytes=%d sha1=%s  (after S1)" % (len(mid), sha(mid)))
print("POST     bytes=%d sha1=%s  (S1 then S2; S2 then S1 identical)" % (len(post), sha(post)))
print("S1 line (1-based) PRE=%d; anchor2 line PRE=%d POST=%d" % (
    pre[:i1].count(b"\n") + 1, pre[:i2].count(b"\n") + 1, pre[:i2].count(b"\n") + 1 + payload.count(b"\n")))
if len(sys.argv) > 1:
    out = Path(sys.argv[1]).resolve()
    assert out.parent == here or root.resolve() not in out.parents, "spliced file only in this folder or outside the repository"
    out.write_bytes(post)
    print("spliced file written to", out)
