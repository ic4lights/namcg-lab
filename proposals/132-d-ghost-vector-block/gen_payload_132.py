# Generator 132: splice payload-132.tex (CRLF) before the unique anchor
# paragraph in chapters/appH-microscopic-proofs.tex. Emits
# appH-spliced-132.tex for the OUT-OF-REPO compile cert. Read-only on the
# repository; writes only inside this proposal folder.
import glob
import hashlib
import io
import os
import re
import sys

REPO = r"C:\Users\redgi\Projects\namcg-lab@gpu"
APP = os.path.join(REPO, "chapters", "appH-microscopic-proofs.tex")
PAY = "payload-132.tex"
OUT = "appH-spliced-132.tex"

ANCHOR = "\section{Problem E: signature}"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def guard_anchor_count(text, anchor, where):
    c = text.count(anchor)
    if c != 1:
        raise AssertionError("anchor count %d != 1 in %s" % (c, where))
    return True


def payload_label_guard(pay_text, label_set):
    refs = set(re.findall(r"\\(?:eq|v|)ref\{([^}]+)\}", pay_text))
    bad = sorted(r for r in refs if r not in label_set)
    if bad:
        raise AssertionError("payload refs undefined: %s" % bad)
    return sorted(refs)


def main():
    live = io.open(APP, "rb").read()
    text = live.decode("utf-8")
    raw_pay = io.open(PAY, "rb").read()
    # normalize payload to CRLF
    pay = raw_pay.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    if b"\r" not in pay or pay.count(b"\n") != pay.count(b"\r\n"):
        raise AssertionError("payload not pure CRLF after normalization")
    if not pay.endswith(b"\r\n\r\n"):
        raise AssertionError("payload must end CRLF CRLF")
    print("C1 payload-CRLF: OK (bytes %d, lines %d)"
          % (len(pay), pay.count(b"\r\n")))

    # G1 anchor uniqueness on live bytes
    guard_anchor_count(text, ANCHOR, "live appH")
    print("G1 anchor-unique: OK (count 1)")

    # G3 label guard against the whole chapters tree
    label_set = set()
    for p in glob.glob(os.path.join(REPO, "chapters", "*.tex")) + \
            [os.path.join(REPO, "namcg-book7.tex")]:
        t = io.open(p, "rb").read().decode("utf-8", "replace")
        label_set.update(re.findall(r"\\label\{([^}]+)\}", t))
    used = payload_label_guard(pay.decode("utf-8"), label_set)
    print("G3 refs-resolve: OK refs=%s" % used)

    # INJECTED POSITIVE CONTROLS
    try:
        guard_anchor_count(text + ANCHOR, ANCHOR, "control dup")
        raise SystemExit("CONTROL FAIL: duplicate-anchor not caught")
    except AssertionError as e:
        print("GUARD-FIRED C2 duplicate-anchor control: %s" % e)
    try:
        payload_label_guard(pay.decode("utf-8")
                            + " \\ref{eq:nope132}\n", label_set)
        raise SystemExit("CONTROL FAIL: fake ref not caught")
    except AssertionError as e:
        print("GUARD-FIRED C3 fake-ref control: %s" % e)

    # splice: replace(anchor, payload + anchor)
    assert text.count(ANCHOR) == 1
    new = text.replace(ANCHOR, pay.decode("utf-8") + ANCHOR)
    nb = new.encode("utf-8")
    if len(nb) != len(live) + len(pay):
        raise AssertionError("POST size != PRE + payload")
    io.open(OUT, "wb").write(nb)
    print("PRE  sha256=%s bytes=%d" % (sha(live), len(live)))
    print("POST sha256=%s bytes=%d  (delta=%d, payload=%d)"
          % (sha(nb), len(nb), len(nb) - len(live), len(pay)))
    print("OK spliced -> %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
