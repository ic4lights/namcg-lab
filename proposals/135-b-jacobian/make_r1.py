#!/usr/bin/env python3
"""Build insert-r1.tex (CRLF) from payload_src_r1.tex, run hygiene asserts with injected
positive controls, and simulate the canonical splice replace(anchor, payload+anchor, 1)
on an in-memory copy of the live appH.  Writes only insert-r1.tex (and, if given an
output path as argv[1], the spliced file there; the path must be outside the repository).
Run: python proposals/135-b-jacobian/make_r1.py [OUT_SPLICED_PATH]
"""
import hashlib
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parent.parent
appH = root / "chapters" / "appH-microscopic-proofs.tex"
PRE_SHA1 = "598ed1dc841023a71826582385e3ce61ac8a5565"
BS = chr(92)  # one backslash, built without escape sequences
ANCHOR = (BS + "paragraph{Nearest published statements and the reduced-action charge mechanism").encode()
CLOSER = "Problem~B remains open and PROGRAMME CONDITIONAL."
DOUBLED = re.compile(re.escape(BS + BS) + "(ref|eqref|LUV|paragraph|emph)")

src = (here / "payload_src_r1.tex").read_bytes()
assert b"\r" not in src, "source must be LF"
text = src.decode("utf-8")
payload = text.replace("\n", "\r\n").encode("utf-8")


def hygiene(b):
    errs = []
    t = b.decode("utf-8")
    if not all(ord(c) < 128 for c in t):
        errs.append("non-ASCII")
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
        if w.lower() in t.lower():
            errs.append("process word " + w)
    if DOUBLED.search(t):
        errs.append("doubled backslash before macro")
    if not t.startswith(BS + "paragraph{"):
        errs.append("does not start with paragraph")
    return errs


errs = hygiene(payload)
assert not errs, errs
controls = {
    "bare LF": payload.replace(b"\r\n", b"\n", 1),
    "non-ASCII": payload.replace(b"Poincar", "Poincaré".encode(), 1),
    "closer count": payload + CLOSER.encode() + b"\r\n\r\n",
    "unbalanced math": payload.replace((BS + ")").encode(), b"", 1),
    "process word": payload.replace(b"Keep the", b"As proposed keep the", 1),
    "doubled backslash": payload.replace((BS + "ref{").encode(), (BS + BS + "ref{").encode(), 1),
    "blank line": payload.rstrip(b"\r\n") + b"\r\n",
    "control byte": payload.replace(b"Keep", b"K\x07eep", 1),
    "start": b" " + payload,
}
for name, bad in controls.items():
    assert bad != payload, "control did not mutate: " + name
    assert hygiene(bad), "positive control did not fire: " + name
print("hygiene: clean; %d injected controls all fired" % len(controls))

labels = set()
lab_re = re.compile(re.escape(BS) + r"label\{([^}]+)\}")
for f in (root / "chapters").glob("*.tex"):
    labels |= set(lab_re.findall(f.read_text(encoding="utf-8", errors="replace")))
ref_re = re.compile(re.escape(BS) + r"(?:eq)?ref\{([^}]+)\}")
refs = ref_re.findall(text)
assert refs, "ref regex vacuous"
assert ref_re.findall(BS + "ref{x}") == ["x"], "ref regex self-test"
missing = [r for r in refs if r not in labels]
assert not missing, missing
print("refs:", sorted(set(refs)), "all defined")

(here / "insert-r1.tex").write_bytes(payload)
pre = appH.read_bytes()
assert hashlib.sha1(pre).hexdigest() == PRE_SHA1, "PRE sha1 mismatch: " + hashlib.sha1(pre).hexdigest()
assert pre.count(ANCHOR) == 1, "anchor count %d" % pre.count(ANCHOR)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == b"\r\n\r\n", "anchor not preceded by a blank line"
post = pre.replace(ANCHOR, payload + ANCHOR, 1)
assert len(post) == len(pre) + len(payload)
assert post.count(payload) == 1 and post.count(ANCHOR) == 1
assert not re.search(b"(?<!\r)\n", post)
print("payload  bytes=%d sha1=%s CRLF=%d" % (len(payload), hashlib.sha1(payload).hexdigest(), payload.count(b"\r\n")))
print("PRE      bytes=%d sha1=%s" % (len(pre), hashlib.sha1(pre).hexdigest()))
print("POST     bytes=%d sha1=%s" % (len(post), hashlib.sha1(post).hexdigest()))
print("anchor line (1-based) PRE=%d POST=%d" % (pre[:i].count(b"\n") + 1, pre[:i].count(b"\n") + 1 + payload.count(b"\n")))
if len(sys.argv) > 1:
    out = Path(sys.argv[1]).resolve()
    assert root.resolve() not in out.parents, "refusing to write spliced file inside the repository"
    out.write_bytes(post)
    print("spliced file written to", out)
