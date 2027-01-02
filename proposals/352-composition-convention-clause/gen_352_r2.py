"""gen_352_r2.py -- proposal 352, ROUND 2 payload splice.

Same machinery as gen_352_r1.py: pin PRE by sha1 and length, hold both OLD blocks
byte-exact, assert each occurs exactly once, assert the join text on both sides,
run the payload_kit guards plus the corpus-vocabulary guard, then splice with
replace_once.

ROUND-2 ADDITION: two text guards that did not exist in round 1, each with a
control that FIRES ON THE ROUND-1 WORDING and PASSES ON THE ROUND-2 WORDING.

  FORBID  -- phrasings the round-1 gatekeeper review rejects:
      "under the standard rule"   MAJOR-1(iii): names a convention with a definite
                                  article that the corpus never fixed (0 prior hits)
      "and not on"                MAJOR-1(i): the false clause "the derivatives fall
                                  on 1/L and not on sigma_{P_1}"
      "at fixed \\(k\\ne0\\)"       MAJOR-2: the unscoped unboundedness quantifier,
                                  false on the hyperplane {k_1 = 0}

  REQUIRE -- the phrasings the repair must contain:
      "\\(k\\)-derivatives fall on \\(1/L\\)"   MAJOR-1: says where the k-derivatives go
      "\\(y\\)-derivatives on"                  MAJOR-1: says where the y-derivatives go
      site 1 only: "wherever \\(\\nabla_y\\sigma_{P_1}\\ne0\\)"
                                                MAJOR-2: scopes the unboundedness

The control is not a mutation of the new text: it runs the FORBID guard over the
ACTUAL round-1 payload files, so the guard is shown to catch the real rejected
wording, and runs the REQUIRE guard over the new files with one phrase deleted to
show the requirement has teeth.

RUN:  python -I scripts/run_capped.py --timeout 280 -- \
        python -I proposals/352-composition-convention-clause/gen_352_r2.py
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.join("scripts"))
import payload_kit as pk

HERE = os.path.join("proposals", "352-composition-convention-clause")
REL = os.path.join("chapters", "appH-microscopic-proofs.tex")

PRE_SHA1 = "5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56"
PRE_LEN = 1885536

# ---- the two OLD blocks, unchanged from round 1: they are MANUSCRIPT text, and
# ---- the round-2 revision changes the payload, not what is being replaced.
OLD1 = (
    "exactly of degree one in \\(y\\), and the composition \\(P_0^{-1}P_1\\) has the\r\n"
    "pointwise symbol \\(\\sigma_{P_1}/L\\), because \\(1/L\\) is \\(y\\)-independent and\r\n"
    "every Moyal correction vanishes: the symbol is an unbounded polynomial\r\n"
    "in \\(y\\) at fixed \\(k\\ne0\\)."
)
OLD2 = (
    "symbol of \\(P_0^{-1}\\) is \\(1/L(k)\\), which is \\(y\\)-independent, so every term\r\n"
    "of the composition beyond the pointwise product \\(\\sigma_{P_1}/L\\) carries a\r\n"
    "\\(y\\)-derivative of \\(1/L\\) and vanishes; \\(P_0^{-1}\\) is therefore a Fourier\r\n"
    "multiplier and commutes with translation."
)
LEFT1 = "e^{\\mathrm ik\\cdot y}\\) is\r\n"          # tail of appH L4465
RIGHT1 = " For a sequence \\(\\phi_n\\) of\r\n"
LEFT2 = "Third, the obstruction sits on the composition, not on \\(P_1\\) alone. The\r\n"
RIGHT2 = " Hence \\(T_1=P_0^{-1}P_1\\) obeys\r\n"

FAILS = []


def say(cond, name, detail=""):
    if not cond:
        FAILS.append(name)
    print(("  OK    " if cond else "  FAIL  ") + name + (("  | " + detail) if detail else ""))


def crlf(s):
    """Normalize a payload source to CRLF with NO trailing newline."""
    return s.replace(b"\r\n", b"\n").rstrip(b"\n").replace(b"\n", b"\r\n")


# ---------------------------------------------------------------- corpus vocabulary
print("=" * 78)
print("CORPUS VOCABULARY (for the escape-eating guard)")
print("=" * 78)
vocab = set()
for _dp, _dirs, _fs in os.walk(os.path.join(pk.ROOT, "chapters")):
    for _f in _fs:
        if _f.endswith(".tex"):
            vocab.update(re.findall(rb"\\[A-Za-z]+",
                                    open(os.path.join(_dp, _f), "rb").read()))
print("  distinct \\commands in chapters/: %d" % len(vocab))


def vocab_guard(p):
    unknown = sorted({c.decode("latin-1") for c in re.findall(rb"\\[A-Za-z]+", p)
                      if c not in vocab})
    return unknown


# ---------------------------------------------------------------- round-2 text guards
FORBID = [
    (rb"under the standard rule",
     "MAJOR-1(iii): 'the standard rule' names a convention with a definite article "
     "that the corpus never fixed (0 prior hits in chapters/)"),
    (rb"and not on",
     "MAJOR-1(i): the false round-1 clause 'the derivatives fall on 1/L and not on "
     "sigma_{P_1}'"),
    (rb"at fixed \(k\ne0\)",
     "MAJOR-2: the unscoped unboundedness quantifier, false on {k_1 = 0}"),
]
REQUIRE = {
    "site 1": [rb"\(k\)-derivatives fall on \(1/L\)",
               rb"\(y\)-derivatives on",
               rb"wherever \(\nabla_y\sigma_{P_1}\ne0\)"],
    "site 2": [rb"\(k\)-derivatives fall on \(1/L\)",
               rb"\(y\)-derivatives on"],
}


def forbid_guard(p):
    return [why for pat, why in FORBID if pat in p]


def require_missing(p, tag):
    return [pat.decode() for pat in REQUIRE[tag] if pat not in p]


# ---------------------------------------------------------------- read and pin
print("")
print("=" * 78)
print("PRE PIN")
print("=" * 78)
pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print("  PRE   sha1 %s  %d B  CRLF=%d  bare-LF=%d"
      % (pk.sha1(pre), len(pre), pre.count(b"\r\n"),
         pre.count(b"\n") - pre.count(b"\r\n")))
say(pre.count(b"\n") - pre.count(b"\r\n") == 0, "PRE has no bare LF")

pay1 = crlf(open(os.path.join(HERE, "payload_src_r2.tex"), "rb").read())
pay2 = crlf(open(os.path.join(HERE, "payload_src_r2_site2.tex"), "rb").read())
old_pay1 = crlf(open(os.path.join(HERE, "payload_src_r1.tex"), "rb").read())
old_pay2 = crlf(open(os.path.join(HERE, "payload_src_r1_site2.tex"), "rb").read())
old1, old2 = OLD1.encode("utf-8"), OLD2.encode("utf-8")
for tag, p in (("site 1", pay1), ("site 2", pay2)):
    say(p.count(b"\n") - p.count(b"\r\n") == 0, "%s payload has no bare LF" % tag)
    say(not re.search(rb"[ \t]\r?\n$", p), "%s payload has no trailing whitespace" % tag)
    say(not p.endswith(b"\n"), "%s payload ends mid-line (no trailing newline)" % tag)

# ---------------------------------------------------------------- round-2 guards
print("")
print("=" * 78)
print("ROUND-2 TEXT GUARDS (FORBID / REQUIRE, with controls on the ROUND-1 text)")
print("=" * 78)
for tag, new, old in (("site 1", pay1, old_pay1), ("site 2", pay2, old_pay2)):
    say(not forbid_guard(new), "%s: FORBID guard PASSES on the round-2 payload" % tag,
        "hits: %s" % forbid_guard(new))
    say(bool(forbid_guard(old)),
        "%s: FORBID guard FIRES on the round-1 payload (control, not vacuous)" % tag,
        "%d pattern(s): %s" % (len(forbid_guard(old)),
                               [w.split(":")[0] for w in forbid_guard(old)]))
    say(not require_missing(new, tag),
        "%s: REQUIRE guard PASSES on the round-2 payload" % tag,
        "missing: %s" % require_missing(new, tag))
    say(bool(require_missing(old, tag)),
        "%s: REQUIRE guard FIRES on the round-1 payload (control, not vacuous)" % tag,
        "missing: %s" % require_missing(old, tag))
# per-pattern teeth: delete one required phrase from the NEW payload and the
# REQUIRE guard must report exactly that phrase.
for tag, p in (("site 1", pay1), ("site 2", pay2)):
    for pat in REQUIRE[tag]:
        mut = p.replace(pat, b"X", 1)
        say(mut != p and pat.decode() in require_missing(mut, tag),
            "%s: REQUIRE teeth -- deleting %r is caught"
            % (tag, pat.decode()[:34]),
            "missing: %s" % require_missing(mut, tag))
# per-pattern teeth the other way: insert a forbidden phrase into the NEW payload.
for tag, p in (("site 1", pay1), ("site 2", pay2)):
    for pat, why in FORBID:
        if pat in p:
            say(False, "%s: forbidden phrase already present %r" % (tag, pat))
            continue
        mut = p.replace(b"\r\n", b" " + pat + b" ", 1)
        say(mut != p and bool(forbid_guard(mut)),
            "%s: FORBID teeth -- inserting %r is caught"
            % (tag, pat.decode()[:34]), "hits: %d" % len(forbid_guard(mut)))

# ---------------------------------------------------------------- anchors
print("")
print("=" * 78)
print("ANCHORS AND JOIN GUARDS")
print("=" * 78)
for tag, old, left, right in (("site 1", old1, LEFT1.encode(), RIGHT1.encode()),
                              ("site 2", old2, LEFT2.encode(), RIGHT2.encode())):
    say(pre.count(old) == 1, "%s: OLD block occurs exactly once" % tag,
        "count = %d" % pre.count(old))
    i = pre.index(old)
    say(pre[i - len(left):i] == left, "%s: text immediately before is as quoted" % tag)
    j = i + len(old)
    say(pre[j:j + len(right)] == right, "%s: text immediately after is as quoted" % tag)
    say(pre.count(left + old) == 1, "%s: LEFT+OLD is unique" % tag)

# ---------------------------------------------------------------- payload guards
print("")
print("=" * 78)
print("PAYLOAD GUARDS (payload_kit, with this proposal's vocabulary guard)")
print("=" * 78)
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None,
                     labels=pk.chapter_labels(), cite_keys=None,
                     ascii_only=True, allow_new_labels=False,
                     max_inline=90, closure_check=True, escape_checks=True,
                     allow_inline_split=False, token_counts=None)
for tag, p in (("site 1", pay1), ("site 2", pay2)):
    print("-- %s (%d B, sha1 %s)" % (tag, len(p), pk.sha1(p)))
    pk.check_payload(p, cfg)
    unk = vocab_guard(p)
    say(not unk, "%s: every \\command occurs in chapters/" % tag, "unknown: %s" % unk)
    for good, bad in ((rb"\sigma", rb"\siga"), (rb"\nabla", rb"\nabl"),
                      (rb"\cdot", rb"\cdot")):
        mut = p.replace(good, bad, 1)
        if mut != p:
            say(bool(vocab_guard(mut)),
                "%s: vocabulary control FIRES on %s -> %s"
                % (tag, good.decode(), bad.decode()),
                "unknown: %s" % vocab_guard(mut))

# ---------------------------------------------------------------- splice
print("")
print("=" * 78)
print("SPLICE")
print("=" * 78)
post = pk.replace_once(pre, old1, pay1)
post = pk.replace_once(post, old2, pay2)

say(post != pre, "POST differs from PRE (the splice is not a no-op)")
say(len(post) == len(pre) - len(old1) + len(pay1) - len(old2) + len(pay2),
    "POST byte accounting", "%d vs %d" % (len(post),
    len(pre) - len(old1) + len(pay1) - len(old2) + len(pay2)))
say(post.count(pay1) == 1 and post.count(pay2) == 1, "each payload occurs once in POST")
say(post.count(old1) == 0 and post.count(old2) == 0, "neither OLD block survives in POST")
i1 = post.index(pay1)
say(post[i1 - len(LEFT1.encode()):i1] == LEFT1.encode(), "site 1 LEFT join intact in POST")
say(post[i1 + len(pay1):i1 + len(pay1) + len(RIGHT1.encode())] == RIGHT1.encode(),
    "site 1 RIGHT join intact in POST")
i2 = post.index(pay2)
say(post[i2 - len(LEFT2.encode()):i2] == LEFT2.encode(), "site 2 LEFT join intact in POST")
say(post[i2 + len(pay2):i2 + len(pay2) + len(RIGHT2.encode())] == RIGHT2.encode(),
    "site 2 RIGHT join intact in POST")
say(post.count(b"\n") - post.count(b"\r\n") == 0, "POST has no bare LF")
say(not re.search(rb"[ \t]\r?\n", post), "POST has no trailing whitespace")

print("")
print("  PRE   sha1 %s  %d B  %d CRLF" % (pk.sha1(pre), len(pre), pre.count(b"\r\n")))
print("  INS1  sha1 %s  %d B" % (pk.sha1(pay1), len(pay1)))
print("  INS2  sha1 %s  %d B" % (pk.sha1(pay2), len(pay2)))
print("  POST  sha1 %s  %d B  %d CRLF" % (pk.sha1(post), len(post), post.count(b"\r\n")))
print("  site 1 PRE line %d -> POST line %d"
      % (pre[:pre.index(old1)].count(b"\n") + 1, post[:i1].count(b"\n") + 1))
print("  site 2 PRE line %d -> POST line %d"
      % (pre[:pre.index(old2)].count(b"\n") + 1, post[:i2].count(b"\n") + 1))

out = os.path.join(HERE, "appH-spliced-r2.tex")
open(out, "wb").write(post)
print("  wrote %s" % out)

rep = os.path.join(HERE, "splice_report_r2.txt")
with open(rep, "w", encoding="utf-8") as fh:
    fh.write("PRE   sha1 %s  %d B\n" % (pk.sha1(pre), len(pre)))
    fh.write("INS1  sha1 %s  %d B  (appH L4466-4469)\n" % (pk.sha1(pay1), len(pay1)))
    fh.write("INS2  sha1 %s  %d B  (appH L4642-4645)\n" % (pk.sha1(pay2), len(pay2)))
    fh.write("POST  sha1 %s  %d B\n" % (pk.sha1(post), len(post)))
    fh.write("delta = %+d B\n" % (len(post) - len(pre)))
print("  wrote %s" % rep)

print("")
print("=" * 78)
print("FAILURES: %d" % len(FAILS))
for f in FAILS:
    print("   " + f)
print("VERDICT   : " + ("ALL OK" if not FAILS else "FAILURES PRESENT"))
sys.exit(1 if FAILS else 0)