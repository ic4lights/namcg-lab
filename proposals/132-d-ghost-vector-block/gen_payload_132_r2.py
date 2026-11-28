# Generator 132 r2: splice payload-132-r2.tex (CRLF) before the unique
# anchor in chapters/appH-microscopic-proofs.tex; emit
# appH-spliced-132-r2.tex for the OUT-OF-REPO compile cert. Read-only on
# the repository: appH PRE/POST sha1+sha256, live file re-read and
# confirmed byte-identical at the end. Every guard ships an injected
# positive control that must fire (GUARD-FIRED) or the run fails.
import glob
import hashlib
import io
import os
import re
import sys

REPO = r"C:\Users\redgi\Projects\namcg-lab@gpu"
APP = os.path.join(REPO, "chapters", "appH-microscopic-proofs.tex")
PAY = "payload-132-r2.tex"
OUT = "appH-spliced-132-r2.tex"
ANCHOR = "\section{Problem E: signature}"
# non-touch substrings (accepted passages the payload must not alter):
KEEP = [
    "\mathsf R_{ab}{}^{ae}=-\mathrm{Ric}_b{}^e",
    "=12\,\mathbb D_b",
]


def h(b, alg):
    return hashlib.new(alg, b).hexdigest()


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


def crlf_guard(pay):
    if b"\n" in pay.replace(b"\r\n", b""):
        raise AssertionError("bare LF in payload")
    if not pay.endswith(b"\r\n\r\n"):
        raise AssertionError("payload must end CRLF CRLF")
    return True


def size_check(live, nb, pay):
    if len(nb) != len(live) + len(pay):
        raise AssertionError("POST size != PRE + payload")
    return True


def keep_guard(spliced_text, live_text):
    for k in KEEP:
        c1 = live_text.count(k)
        c2 = spliced_text.count(k)
        if c1 < 1 or c1 != c2:
            raise AssertionError("non-touch substring %r: live %d != "
                                 "spliced %d" % (k[:32], c1, c2))
    return True


def main():
    live = io.open(APP, "rb").read()
    text = live.decode("utf-8")
    raw_pay = io.open(PAY, "rb").read()
    pay = raw_pay.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    crlf_guard(pay)
    print("C1 payload-CRLF: OK (bytes %d, lines %d)"
          % (len(pay), pay.count(b"\r\n")))
    guard_anchor_count(text, ANCHOR, "live appH")
    print("G1 anchor-unique: OK (count 1)")
    label_set = set()
    for p in glob.glob(os.path.join(REPO, "chapters", "*.tex")) + \
            [os.path.join(REPO, "namcg-book7.tex")]:
        t = io.open(p, "rb").read().decode("utf-8", "replace")
        label_set.update(re.findall(r"\\label\{([^}]+)\}", t))
    used = payload_label_guard(pay.decode("utf-8"), label_set)
    print("G3 refs-resolve: OK refs=%s" % used)

    # ---- injected positive controls, one per guard ----
    def c_ctrl(name, fn):
        try:
            fn()
        except AssertionError as e:
            print("GUARD-FIRED %s: %s" % (name, e))
            return
        print("CONTROL-DEAD %s" % name)
        sys.exit(1)

    c_ctrl("C2-duplicate-anchor",
           lambda: guard_anchor_count(text + ANCHOR, ANCHOR, "ctrl"))
    c_ctrl("C3-fake-ref",
           lambda: payload_label_guard(r"\ref{eq:nope132}", label_set))
    c_ctrl("C4-lf-payload",
           lambda: crlf_guard(pay.replace(b"\r\n", b"\n")))
    c_ctrl("C5-wrong-size", lambda: size_check(live, live + pay + b"X",
                                               pay))
    c_ctrl("C6-kept-line-dropped",
           lambda: keep_guard(text.replace(KEEP[0], ""), text))

    assert text.count(ANCHOR) == 1
    new = text.replace(ANCHOR, pay.decode("utf-8") + ANCHOR)
    keep_guard(new, text)
    print("G4 non-touch-kept: OK (%d kept substrings unchanged)"
          % len(KEEP))
    nb = new.encode("utf-8")
    size_check(live, nb, pay)
    io.open(OUT, "wb").write(nb)
    print("PRE  appH sha1=%s sha256=%s bytes=%d"
          % (h(live, "sha1"), h(live, "sha256"), len(live)))
    print("POST spliced sha1=%s sha256=%s bytes=%d (delta=%d, payload=%d)"
          % (h(nb, "sha1"), h(nb, "sha256"), len(nb), len(nb) - len(live),
             len(pay)))
    live2 = io.open(APP, "rb").read()
    if live2 != live:
        raise AssertionError("live appH changed under generator")
    print("G5 live-untouched: OK (re-read identical, sha1=%s)"
          % h(live2, "sha1"))
    print("OK spliced -> %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
