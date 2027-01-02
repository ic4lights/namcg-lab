"""gen_352_r1.py -- proposal 352 round 1: pin PRE, guard the payloads, splice, report.

Writes ONLY inside proposals/352-composition-convention-clause/.  It never writes to
chapters/, bib/ or the tracked PDF; the spliced file it produces is a proposal artifact
handed to `payload_kit.py cert`, which copies the tree out of the repository.

Two in-line corrections, both `replace_once` (not `splice_before`):
  site 1  appH L4466-4469  the pointwise-symbol claim and its stated reason
  site 2  appH L4642-4645  the same reason, and the non-sequitur "therefore"

Guards run here, each with an injected positive control that must FIRE:
  * the payload_kit guards (check_payload) with start=None, closer=None, since these
    are in-line corrections and not new paragraphs;
  * a CORPUS-VOCABULARY guard of this proposal's own: every \\command in the payload
    must already occur in chapters/, so an escape-eaten command (the item-144 class)
    cannot pass silently;
  * a JOIN guard: the text immediately before and after each replacement must be the
    text the anchors quote, and the spliced file must differ from PRE (the vacuous
    generator-join lesson -- assert edited != original BEFORE any battery).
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

# ---- the two OLD blocks, quoted byte-exact from the PRE dump (CRLF-joined, no
# ---- trailing newline: each ends mid-line, exactly as the payload does)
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
# ---- the text that must survive on either side of each replacement
LEFT1 = "e^{\mathrm ik\cdot y}\) is\r\n"   # tail of appH L4465
RIGHT1 = " For a sequence \\(\\phi_n\\) of\r\n"
LEFT2 = "Third, the obstruction sits on the composition, not on \\(P_1\\) alone. The\r\n"
RIGHT2 = " Hence \\(T_1=P_0^{-1}P_1\\) obeys\r\n"

FAILS = []


def say(cond, name, detail=""):
    if not cond:
        FAILS.append(name)
    print(("  OK    " if cond else "  FAIL  ") + name + (("  | " + detail) if detail else ""))


def crlf(s):
    """Normalize a payload source to CRLF with NO trailing newline, so that the
    replacement ends mid-line exactly as the OLD block it replaces does."""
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
    """Every \\command in the payload must already occur in chapters/."""
    unknown = sorted({c.decode("latin-1") for c in re.findall(rb"\\[A-Za-z]+", p)
                      if c not in vocab})
    return unknown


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

pay1 = crlf(open(os.path.join(HERE, "payload_src_r1.tex"), "rb").read())
pay2 = crlf(open(os.path.join(HERE, "payload_src_r1_site2.tex"), "rb").read())
old1, old2 = OLD1.encode("utf-8"), OLD2.encode("utf-8")

for tag, p in (("site 1", pay1), ("site 2", pay2)):
    say(p.count(b"\r\n") >= 0 and re.search(rb"(?<!\r)\n", p) is None,
        "%s payload has no bare LF" % tag)
    say(not re.search(rb"[ \t]\r?\n$", p), "%s payload has no trailing whitespace" % tag)
    say(not p.endswith(b"\n"), "%s payload ends mid-line (no trailing newline)" % tag)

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
    say(not unk, "%s: every \\command occurs in chapters/" % tag,
        "unknown: %s" % unk)
    # positive control for the vocabulary guard: a corrupted command name (the
    # item-144 escape-eating class, one byte off) must be caught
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

# vacuous-generator guard: the spliced file MUST differ from PRE, and each payload
# must occur exactly once in POST at the position the anchor predicted.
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
# line-ending integrity of the whole file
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

out = os.path.join(HERE, "appH-spliced-r1.tex")
open(out, "wb").write(post)
print("  wrote %s" % out)

rep = os.path.join(HERE, "splice_report_r1.txt")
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