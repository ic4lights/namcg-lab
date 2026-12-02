# fix_d1_r2.py -- one-shot audited record fix for proposals/157 round 2 (review-r1 finding 1).
# Replaces the false-intermediate-equalities D1 rho-evenness chain in proposal-r1.md with the
# gatekeeper-authorized corrected snippet from review-r1.md "## Corrected snippet" (extracted
# byte-exactly by extract_snippet_r2.py; NEW pinned to 175 LF-form bytes in the clean control).
# Run:  python -I fix_d1_r2.py --selftest   (guard positive controls; NO file writes)
#       python -I fix_d1_r2.py              (apply once; refuses unless pre-pin matches)
import hashlib
import sys

TARGET = r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\157-a-h3-state-compatibility\proposal-r1.md"
PIN_SHA1 = "1872c9179229f11a93c22cb624432f6e33cb8a41"
PIN_SIZE = 28535

NL = "\n"
OLD = NL.join([
    r"\(\rho(-k,\sigma)=a_-(-k,\sigma)\,\overline{a_+(k,-\sigma)}",
    r"=\overline{a_+(k,-\sigma)}\,a_-(k,\sigma)=\rho(k,\sigma)\), even under",
    r"\(k\mapsto-k\).",
])
# Corrected snippet, byte-exact from review-r1.md fenced block (LF form):
NEW = NL.join([
    r"\(\rho(-k,\sigma)=a_-(-k,\sigma)\overline{a_+(-k,-\sigma)}",
    r"=a_-(-k,\sigma)\,a_-(k,\sigma)=\overline{a_+(k,-\sigma)}\,a_-(k,\sigma)=\rho(k,\sigma)\), even under",
    r"\(k\mapsto-k\).",
])
NEW_LEN = 175  # review-r1 fenced block bytes (LF form, fences excluded)
FORBIDDEN = ["W#", r"W\#", "even in sigma", "even in \\sigma", "theta even in sigma"]
BACKSLASH_SURVIVALS = [r"\rho", r"\overline", r"\mapsto", r"\sigma", r"\,", r"\,a_-"]
EVEN_UNDER_PRE = 6   # count of "even under" pre-fix (probe_r2.py)
MAPSTO_PRE = 10      # count of "k\mapsto-k" pre-fix (probe_r2.py)


class GuardFail(Exception):
    pass


def sha1(b):
    return hashlib.sha1(b).hexdigest()


class Pin(object):
    """Mutable pin so controls can exercise guards_pre past G1/G2; apply path uses the real pin."""
    sha1, size = PIN_SHA1, PIN_SIZE


def crlf(s):
    return s.replace("\n", "\r\n")


def guards_pre(data):
    """data: bytes as read from disk. Returns LF-normalized text or raises GuardFail."""
    if sha1(data) != Pin.sha1 or len(data) != Pin.size:
        raise GuardFail("G1 wrong-pre-pin: sha1=%s size=%d (expected %s / %d)"
                        % (sha1(data), len(data), Pin.sha1, Pin.size))
    if data.count(b"\n") != data.count(b"\r\n") or b"\r\r" in data:
        raise GuardFail("G2 not-CRLF-only (bare LF or stray CR present)")
    text = data.decode("utf-8").replace("\r\n", "\n")
    if text.count(OLD) != 1:
        raise GuardFail("G3 old-chain count=%d (expected 1)" % text.count(OLD))
    if text.count(NEW) != 0:
        raise GuardFail("G4 corrected-chain already present pre-fix (count=%d)" % text.count(NEW))
    for f in FORBIDDEN:
        if f in NEW:
            raise GuardFail("G5 forbidden form in NEW payload: %r" % f)
    return text


def guards_post(new_bytes, even_under=EVEN_UNDER_PRE, mapsto=MAPSTO_PRE):
    """new_bytes: CRLF bytes as they would sit on disk post-write."""
    if new_bytes.count(crlf(NEW).encode("utf-8")) != 1:
        raise GuardFail("P1 corrected-chain count=%d != 1 post-write"
                        % new_bytes.count(crlf(NEW).encode("utf-8")))
    if new_bytes.count(crlf(OLD).encode("utf-8")) != 0:
        raise GuardFail("P2 old-chain still present post-write")
    if new_bytes.count(b"even under") != even_under:
        raise GuardFail("P3 endpoint phrase 'even under' count changed (endpoint not intact)")
    if new_bytes.count(b"\n") != new_bytes.count(b"\r\n") or b"\r\r" in new_bytes:
        raise GuardFail("P4 EOL corruption post-write (bare LF or stray CR)")
    if new_bytes.count(b"k\\mapsto-k") != mapsto:
        raise GuardFail("P5 k\\mapsto-k spelling count changed")
    for s in BACKSLASH_SURVIVALS:
        if s.encode("utf-8") not in new_bytes:
            raise GuardFail("P6 backslash-survival failure: %r missing" % s)


def apply_fix(text):
    return text.replace(OLD, NEW, 1)


def fixed_bytes():
    base = open(TARGET, "rb").read()
    text = base.decode("utf-8").replace("\r\n", "\n")
    return crlf(apply_fix(text)).encode("utf-8")


# ---------------- controls ----------------

def with_pin(data_bytes, fn):
    """Run fn(data_bytes) with the module pin temporarily set to that data's own identity."""
    saved = (Pin.sha1, Pin.size)
    Pin.sha1, Pin.size = sha1(data_bytes), len(data_bytes)
    try:
        return fn(data_bytes)
    finally:
        Pin.sha1, Pin.size = saved


def selftest():
    fired = 0
    total = 0

    def expect_fire(name, fn):
        nonlocal fired, total
        total += 1
        try:
            fn()
        except GuardFail as e:
            fired += 1
            print("CTRL-%s FIRED: %s" % (name, e))
        else:
            print("CTRL-%s DID NOT FIRE  <-- DEAD GUARD, FINDING" % name)

    base = open(TARGET, "rb").read()
    fixed = fixed_bytes()

    def c1():  # wrong pre-pin: content otherwise valid
        bad = base[:-1] + bytes([base[-1] ^ 0x01])
        guards_pre(bad)
    expect_fire("C1-wrong-pre-pin", c1)

    def c2():  # old chain already absent (already-fixed content)
        with_pin(fixed, guards_pre)
    expect_fire("C2-old-chain-absent", c2)

    def c3():  # old chain present twice
        dup = base + crlf(OLD).encode("utf-8")
        with_pin(dup, guards_pre)
    expect_fire("C3-old-chain-twice", c3)

    def c4():  # corrected chain already present before fix (G4 body on fixed content)
        if fixed.decode("utf-8").count(crlf(NEW)) != 0:
            raise GuardFail("G4 corrected-chain already present pre-fix")
    expect_fire("C4-corrected-present", c4)

    def c5():  # bare-LF byte stream under a matching pin
        with_pin(base.replace(b"\r\n", b"\n"), guards_pre)
    expect_fire("C5-bare-LF", c5)

    def c6():  # corrected chain present twice caught by post-guard P1 upper side
        guards_post(crlf(NEW).encode("utf-8") + fixed)
    expect_fire("C6-corrected-twice", c6)

    def c7():  # stray-CR corruption OUTSIDE the chain caught by post-guard P4
        guards_post(fixed.replace(b"\r\n", b"\r\r\n", 1))
    expect_fire("C7-stray-CR-corruption", c7)

    def c8():  # forbidden form riding along in NEW caught by G5
        saved = NEW
        globals()["NEW"] = saved + " even in sigma"
        try:
            guards_pre(base)
        finally:
            globals()["NEW"] = saved
    expect_fire("C8-forbidden-in-NEW", c8)

    def c9():  # endpoint-phrase count change OUTSIDE the chain caught by P3
        guards_post(fixed.replace(b"even under", b"x", 1))  # first occurrence, before chain
    expect_fire("C9-endpoint-phrase-lost", c9)

    def c10():  # wrong-sign EOL join (LF-only output) caught by post-guard P4
        guards_post(fixed.replace(b"\r\n", b"\n"))
    expect_fire("C10-LF-only-output", c10)

    # clean control: real pre-fix data passes every guard and yields the exact expected bytes
    text = guards_pre(base)
    new_bytes = crlf(apply_fix(text)).encode("utf-8")
    guards_post(new_bytes)
    total += 1
    expected = base.replace(crlf(OLD).encode("utf-8"), crlf(NEW).encode("utf-8"), 1)
    assert new_bytes == expected, "clean-pass byte mismatch"
    assert new_bytes == fixed
    assert len(new_bytes) == PIN_SIZE - len(crlf(OLD).encode("utf-8")) + len(crlf(NEW).encode("utf-8"))
    assert len(NEW.encode("utf-8")) == NEW_LEN, "NEW not byte-exact vs review-r1 block"
    fired += 1
    print("CTRL-C11-clean-pass FIRED-as-required (clean input passes; byte delta exact)")
    print("OLD LF-form bytes:", len(OLD), "NEW LF-form bytes:", len(NEW))
    print("FIRED=%d/%d" % (fired, total))
    sys.exit(0 if fired == total else 1)


def main():
    data = open(TARGET, "rb").read()
    text = guards_pre(data)
    with open(TARGET, "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write(apply_fix(text))
    out = open(TARGET, "rb").read()
    guards_post(out)
    print("old sha1 %s size %d" % (sha1(data), len(data)))
    print("new sha1 %s size %d" % (sha1(out), len(out)))
    print("delta bytes: OLD(CRLF)=%d NEW(CRLF)=%d net=%+d"
          % (len(crlf(OLD).encode("utf-8")), len(crlf(NEW).encode("utf-8")),
             len(out) - len(data)))
    print("FIX OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        main()
