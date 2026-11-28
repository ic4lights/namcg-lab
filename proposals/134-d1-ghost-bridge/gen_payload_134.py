# Generator 134 r1 (adapted from the item-133 r2 generator): normalise payload-134-src.tex
# to CRLF -> payload-134.tex, splice it before the unique anchor in
# chapters/appH-microscopic-proofs.tex (canonical: replace(anchor, payload + anchor, 1)),
# emit appH-spliced-134.tex for the OUT-OF-REPO compile cert. Read-only on the
# repository. Every guard has an injected positive control that must fire
# (GUARD-FIRED) or the run fails.
import glob
import hashlib
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = r"C:\Users\redgi\Projects\namcg-lab@gpu"
APP = os.path.join(REPO, "chapters", "appH-microscopic-proofs.tex")
BIB = os.path.join(REPO, "bib", "namcg.bib")
SRC = os.path.join(HERE, "payload-134-src.tex")
PAY = os.path.join(HERE, "payload-134.tex")
NEWBIB = os.path.join(HERE, "bib-134-new.bib")
OUT = os.path.join(HERE, "appH-spliced-134.tex")
ANCHOR = r"\section{Problem E: signature}"
PRE_SHA1 = "a665da404d156f078c1f494c7ef5d0edcedce0d1"
STATUS = "Problem~D remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL."
LEDGER_D = "Status: OPEN. Priority: CRITICAL PATH. Completion:\r\nPROGRAMME CONDITIONAL."
KEEP = [
    r"the background-gauge ghost, the derived curvature sign and the harmonic gauge",
    r"\mathsf R_{ab}{}^{ae}=-\mathrm{Ric}_b{}^e",
    r"\paragraph{First-order equivariant class: local \(\mathrm{SO}(3,1)\) inside the unitary group",
]
FORBID = ["DERIVED", "closes Problem", "Problem~D is closed", "researcher", "proposal", "gatekeeper"]
KEYRE = re.compile(r"@\w+\{([^,\s]+),")


def h(b, alg):
    return hashlib.new(alg, b).hexdigest()


def guard_anchor_count(text, anchor):
    c = text.count(anchor)
    if c != 1:
        raise AssertionError("anchor count %d != 1" % c)
    return True


def label_guard(pay_text, labels):
    refs = set(re.findall(r"\\(?:eq|)ref\{([^}]+)\}", pay_text))
    bad = sorted(r for r in refs if r not in labels)
    if bad:
        raise AssertionError("undefined refs %s" % bad)
    return sorted(refs)


def cite_guard(pay_text, old_keys, new_keys):
    cites = sorted(set(c.strip() for grp in re.findall(r"\\cite\{([^}]+)\}", pay_text) for c in grp.split(",")))
    missing = [c for c in cites if c not in old_keys and c not in new_keys]
    if missing:
        raise AssertionError("unresolved cite keys %s" % missing)
    dup = [k for k in new_keys if k in old_keys]
    if dup:
        raise AssertionError("new bib keys already present %s" % dup)
    return cites


def crlf_guard(pay):
    if b"\n" in pay.replace(b"\r\n", b""):
        raise AssertionError("bare LF")
    if not pay.endswith(b"\r\n\r\n"):
        raise AssertionError("payload must end CRLF CRLF")
    if pay.startswith(b"\xef\xbb\xbf"):
        raise AssertionError("BOM")
    if any(c > 127 for c in pay):
        raise AssertionError("non-ASCII byte")
    if re.search(rb"[ \t]\r\n", pay):
        raise AssertionError("trailing whitespace")
    return True


def status_guard(pay_text):
    if pay_text.count(STATUS) != 1:
        raise AssertionError("status sentence count != 1")
    for f in FORBID:
        if f in pay_text:
            raise AssertionError("forbidden token %r" % f)
    if pay_text.count("OPEN") != 1:
        raise AssertionError("OPEN must occur exactly once (closing sentence)")
    if not pay_text.rstrip().endswith(STATUS):
        raise AssertionError("status sentence must close the block")
    return True


def keep_guard(new, old):
    for k in KEEP:
        if old.count(k) < 1 or old.count(k) != new.count(k):
            raise AssertionError("kept substring changed: %r" % k[:30])
    return True


def size_guard(live, nb, pay):
    if len(nb) != len(live) + len(pay):
        raise AssertionError("POST size != PRE + payload")
    return True


def ctrl(name, fn):
    try:
        fn()
    except AssertionError as e:
        print("GUARD-FIRED %s: %s" % (name, e))
        return
    print("CONTROL-DEAD %s" % name)
    sys.exit(1)


def main():
    live = io.open(APP, "rb").read()
    if h(live, "sha1") != PRE_SHA1:
        raise AssertionError("PRE sha1 mismatch: %s" % h(live, "sha1"))
    print("G0 PRE pinned: OK sha1=%s bytes=%d" % (PRE_SHA1, len(live)))
    text = live.decode("utf-8")
    i0 = text.find(r"\section{Problem D: local Lorentz}")
    i1 = text.find(r"\paragraph{Missing step.}", i0)
    if i0 < 0 or text[i0:i1].count(LEDGER_D) != 1:
        raise AssertionError("D ledger label not found verbatim in sec:status-D")
    print("G0b D ledger label present verbatim (status sentence matches it)")
    raw = io.open(SRC, "rb").read()
    pay = raw.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    io.open(PAY, "wb").write(pay)
    crlf_guard(pay)
    pt = pay.decode("ascii")
    print("C1 payload CRLF/no-BOM/ASCII/no trailing ws/ends CRLF CRLF: OK bytes=%d lines=%d sha1=%s"
          % (len(pay), pay.count(b"\r\n"), h(pay, "sha1")))
    status_guard(pt)
    print("G2 one scoped status sentence closing the block, no closure/process tokens: OK")
    guard_anchor_count(text, ANCHOR)
    print("G1 anchor unique: OK")
    labels = set()
    for p in glob.glob(os.path.join(REPO, "chapters", "*.tex")) + [os.path.join(REPO, "namcg-book7.tex")]:
        labels.update(re.findall(r"\\label\{([^}]+)\}", io.open(p, "rb").read().decode("utf-8", "replace")))
    used = label_guard(pt, labels)
    print("G3 refs resolve: OK %s" % used)
    old_keys = set(KEYRE.findall(io.open(BIB, "rb").read().decode("utf-8", "replace")))
    nb_text = io.open(NEWBIB, "rb").read().decode("ascii")
    new_keys = KEYRE.findall(nb_text)
    cites = cite_guard(pt, old_keys, new_keys)
    print("G3b cites resolve: OK %s ; new keys %s ; bib-134-new.bib sha1=%s"
          % (cites, new_keys, h(io.open(NEWBIB, "rb").read(), "sha1")))
    if re.search(r"\\label\{", pt):
        raise AssertionError("payload must add no label")
    ctrl("C2-duplicate-anchor", lambda: guard_anchor_count(text + ANCHOR, ANCHOR))
    ctrl("C3-fake-ref", lambda: label_guard(r"\ref{eq:nope134}", labels))
    ctrl("C3b-fake-cite", lambda: cite_guard(r"\cite{Nope134}", old_keys, new_keys))
    ctrl("C3c-dup-key", lambda: cite_guard("", old_keys, new_keys + ["HanadaKawaiKimura2006"]))
    ctrl("C4-lf", lambda: crlf_guard(pay.replace(b"\r\n", b"\n")))
    ctrl("C4b-nonascii", lambda: crlf_guard(pay[:-4] + "\u00e9".encode("utf-8") + b"\r\n\r\n"))
    ctrl("C5-status-twice", lambda: status_guard(pt + STATUS))
    ctrl("C6-forbidden", lambda: status_guard(pt.replace("Four statements follow.", "DERIVED Four statements follow.")))
    ctrl("C7-kept-dropped", lambda: keep_guard(text.replace(KEEP[0], ""), text))
    ctrl("C8-size", lambda: size_guard(live, live + pay + b"x", pay))
    new = text.replace(ANCHOR, pt + ANCHOR, 1)
    keep_guard(new, text)
    print("G4 kept substrings unchanged: OK (%d)" % len(KEEP))
    nb = new.encode("utf-8")
    size_guard(live, nb, pay)
    if nb.count(b"\r\n") != live.count(b"\r\n") + pay.count(b"\r\n") or b"\n" in nb.replace(b"\r\n", b""):
        raise AssertionError("POST EOL accounting")
    io.open(OUT, "wb").write(nb)
    idx = nb.find(ANCHOR.encode())
    print("JOIN bytes before anchor: %r" % nb[idx - 8:idx])
    print("PRE  sha1=%s sha256=%s bytes=%d" % (h(live, "sha1"), h(live, "sha256"), len(live)))
    print("POST sha1=%s sha256=%s bytes=%d delta=%d payload=%d"
          % (h(nb, "sha1"), h(nb, "sha256"), len(nb), len(nb) - len(live), len(pay)))
    print("PAYLOAD sha1=%s sha256=%s" % (h(pay, "sha1"), h(pay, "sha256")))
    if io.open(APP, "rb").read() != live:
        raise AssertionError("live appH changed")
    print("G5 live appH untouched: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
