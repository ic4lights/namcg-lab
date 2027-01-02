"""Proposal 354 r1 generator: two in-line corrections to chapters/ch17-agenda.tex.

Edit 1 (F-24): the two-valued c_star disclosure at ch17 L580-L582 asserts that
  c_star = 1 appears in the manuscript. It does not. Replace with the true
  one-value statement, sourced to appE.
Edit 2 (F-13): the unqualified universal "None of the appendices introduces a
  new physical hypothesis" at ch17 L808-L809 is false (appE L161 introduces
  ass:sqrt-mod). Scope the factual claim to the appendices named above; leave
  the normative rule sentence unscoped.

No status, priority or completion label is touched. No equation is removed.
Writes the spliced candidate into the proposal folder only; the repository is
not modified.

Run from the repo root:
    python -I proposals/354-ch17-self-description-accuracy/gen_354_r1.py
"""
import os
import re
import sys
import hashlib
import difflib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

CRLF = b"\r\n"
REL = "chapters/ch17-agenda.tex"

out = []


def say(s=""):
    out.append(s)
    print(s)


# ---------------------------------------------------------------- PRE pin
pre = pk.read(REL)
pre_sha = hashlib.sha1(pre).hexdigest()
say("PRE  %s  bytes=%d  sha1=%s  CRLF=%d  bareLF=%d"
    % (REL, len(pre), pre_sha, pre.count(CRLF), len(re.findall(rb"(?<!\r)\n", pre))))
assert len(pre) == 40850, "PRE length changed from the pinned 40850; re-anchor"
assert pre_sha == "6da033e1db39ac3b0a5363af4c6d7b52ae972359", "PRE sha1 changed; re-anchor"

# ---------------------------------------------------------------- Edit 1: F-24
OLD1 = (b"The values \\(c_\\star=1\\) and" + CRLF
        + b"\\(c_\\star=1/(2\\pi)\\) both appear in this manuscript; neither is" + CRLF
        + b"adopted, and a scaling")

NEW1 = (b"Appendix~\\ref{app:rar-bridge} states" + CRLF
        + b"\\(g_s\\sim\\kappa_{\\mathrm{IR}}/(2\\pi)\\) and calls its order-one factor" + CRLF
        + b"a working convention that it does not fix; no value of" + CRLF
        + b"\\(c_\\star\\) is fixed in the book, and a scaling")

# ---------------------------------------------------------------- Edit 2: F-13
OLD2 = (b"None of the appendices" + CRLF
        + b"introduces a new physical hypothesis.")

NEW2 = (b"None of the appendices named above" + CRLF
        + b"introduces a new physical hypothesis.")

# ---------------------------------------------------------------- guards
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None,
                     ascii_only=True, labels=None, cite_keys=set(),
                     closure_check=True, escape_checks=True)
cfg.labels = pk.chapter_labels()
say()
say("label set size from chapters/: %d" % len(cfg.labels))
for lab in (b"app:rar-bridge", b"ass:sqrt-mod"):
    assert lab in cfg.labels, "label %s not in chapter_labels()" % lab
    say("  label present: %s" % lab.decode())

for nm, pay, old in (("F-24 NEW1", NEW1, OLD1), ("F-13 NEW2", NEW2, OLD2)):
    say()
    say("--- payload %s (%d B), replacing %d B ---" % (nm, len(pay), len(old)))
    pk.check_payload(pay, cfg)
    esc = pk.escape_survival(old, pay)
    say("escape_survival vs the text it replaces: %s" % (esc if esc else "no difference"))
    say("  (a non-empty map is EXPECTED here: the correction changes content.")
    say("   What must not appear is a corrupted command such as \\rho becoming CR.)")

# ---------------------------------------------------------------- splice
say()
say("--- anchor uniqueness (must be exactly 1 each) ---")
for nm, old in (("OLD1", OLD1), ("OLD2", OLD2)):
    n = pre.count(old)
    say("  %s occurs %d time(s) at byte %d (line %d)"
        % (nm, n, pre.find(old), pk.line_of(pre, pre.find(old))))
    assert n == 1, "%s occurs %d times" % (nm, n)

i1, i2 = pre.index(OLD1), pre.index(OLD2)
assert i1 < i2, "edits are not in file order"
assert i1 + len(OLD1) <= i2, "edits overlap"
say("  edits are disjoint and ordered: OLD1 ends at byte %d, OLD2 starts at %d"
    % (i1 + len(OLD1), i2))

mid = pk.replace_once(pre, OLD1, NEW1)
post = pk.replace_once(mid, OLD2, NEW2)

indep = pre[:i1] + NEW1 + pre[i1 + len(OLD1):i2] + NEW2 + pre[i2 + len(OLD2):]
assert indep == post, "independent slice recomputation disagrees with replace_once chain"
say("POST recomputed independently by slicing: MATCH")

say()
say("PRE  bytes=%d sha1=%s" % (len(pre), pre_sha))
post_sha = hashlib.sha1(post).hexdigest()
say("POST bytes=%d sha1=%s  delta=%+d bytes" % (len(post), post_sha, len(post) - len(pre)))
say("     OLD1 %d B -> NEW1 %d B (%+d) ; OLD2 %d B -> NEW2 %d B (%+d)"
    % (len(OLD1), len(NEW1), len(NEW1) - len(OLD1),
       len(OLD2), len(NEW2), len(NEW2) - len(OLD2)))
assert len(post) == len(pre) + (len(NEW1) - len(OLD1)) + (len(NEW2) - len(OLD2))

say("POST CRLF=%d bareLF=%d  (PRE CRLF=%d)" % (post.count(CRLF),
                                               len(re.findall(rb"(?<!\r)\n", post)),
                                               pre.count(CRLF)))
assert not re.search(rb"(?<!\r)\n", post), "POST has a bare LF"
assert not post.startswith(b"\xef\xbb\xbf"), "POST has a BOM"

say()
say("--- line-level diff PRE vs POST ---")
pl, ql = pre.split(CRLF), post.split(CRLF)
say("PRE lines=%d  POST lines=%d" % (len(pl), len(ql)))
for d in difflib.unified_diff([x.decode("utf-8") for x in pl],
                              [x.decode("utf-8") for x in ql],
                              "PRE", "POST", lineterm="", n=2):
    say("  " + d)

say()
say("--- source line lengths of the replaced lines (right-margin discipline) ---")
for nm, lines in (("NEW1", NEW1.split(CRLF)), ("NEW2", NEW2.split(CRLF))):
    for s in lines:
        say("  %s [%3d chars] %s" % (nm, len(s), s.decode("utf-8")))
allL = [len(x) for x in ql]
say("POST ch17 line-length profile: max=%d mean=%.1f lines>72=%d"
    % (max(allL), sum(allL) / len(allL), sum(1 for x in allL if x > 72)))

say()
say("--- status / priority / completion label guard ---")
for lab in [b"OPEN", b"CRITICAL PATH", b"PROGRAMME CONDITIONAL", b"COMPLETION",
            b"Status:", b"Priority:", b"Completion:"]:
    a, b = pre.count(lab), post.count(lab)
    say("  %-22s PRE=%d POST=%d %s" % (lab.decode(), a, b, "OK" if a == b else "CHANGED"))
    assert a == b, "label count changed for %s" % lab

say()
say("POST L575-L590:")
for i in range(575, 591):
    say("  L%d: %s" % (i, ql[i - 1].decode("utf-8")))
say("POST L799-L812:")
for i in range(799, min(813, len(ql) + 1)):
    say("  L%d: %s" % (i, ql[i - 1].decode("utf-8")))

dst = os.path.join(HERE, "ch17-spliced-r1.tex")
with open(dst, "wb") as f:
    f.write(post)
say()
say("WROTE candidate %s (%d B) sha1=%s" % (dst, len(post), post_sha))
say("REPOSITORY UNMODIFIED: no write outside %s" % os.path.basename(HERE))

with open(os.path.join(HERE, "output_gen_354_r1.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")