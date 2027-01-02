"""Package 350 round 1: payload hygiene, canonical splice and report.

Run from the repository root:

    python scripts/run_capped.py --timeout 280 -- python -I proposals/350-bounded-geometry-weighted-norm-symbols/gen_350_r1.py

Writes ONLY inside proposals/350-bounded-geometry-weighted-norm-symbols/.
Reads chapters/appH-microscopic-proofs.tex under the ledger's post-349 pin and
refuses to splice against a moved tree.  No repository file is written and no
git command is run.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk  # noqa: E402

REL = "chapters/appH-microscopic-proofs.tex"
PRE_SHA1 = "09101be1b23e84a354baa252f0316096b93979b5"
PRE_LEN = 1880287

# The anchor is the opening of the paragraph that follows the obstruction
# paragraph; it occurs exactly once in PRE and is preceded by a CRLF blank line.
ANCHOR = ("These are statements within the affine dressing subclass of the"
          ).encode("ascii")

# The closer is the final three source lines of the payload, in CRLF, because
# to_crlf_payload normalizes the source to CRLF before the guard runs.  Using
# bare LF here was the first failure of this generator: the guard reported
# ['closer'] and the positive control for 'closer' would then have been dead.
CLOSER = (b"This paragraph\r\nleaves Problem~A OPEN, CRITICAL PATH for the "
          b"matrix-derived label, and its\r\ncompletion PROGRAMME CONDITIONAL.")

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print("PRE %s %d B %d CRLF" % (pk.sha1(pre)[:16], len(pre), pre.count(b"\r\n")))

src = open(os.path.join(HERE, "payload_src_r1.tex"), "rb").read()
payload = pk.to_crlf_payload(src)
print("payload source %d B -> CRLF payload %d B, %d lines"
      % (len(src), len(payload), payload.count(b"\r\n")))

cfg = pk.GuardConfig(
    start=b"\\paragraph{",
    closer=CLOSER + b"\r\n\r\n",
    closer_token=b"completion PROGRAMME CONDITIONAL.",
    ascii_only=True,
    allow_new_labels=False,
    max_inline=90,
    closure_check=True,
    escape_checks=True,
    allow_inline_split=False,
)
pk.check_payload(payload, cfg)

# Independence check on the closer: the payload must really end with it.
assert payload.endswith(cfg.closer), "closer mismatch"
# Anchor uniqueness, stated independently of splice_before.
assert pre.count(ANCHOR) == 1, "anchor count %d" % pre.count(ANCHOR)
i = pre.index(ANCHOR)
assert pre[i - 4:i] == b"\r\n\r\n", "anchor not preceded by a blank line"
# The sentence the payload must NOT disturb stays put and stays unique.
for keep in (b"the bounded-geometry relaxation named above remains open",
             b"bounded-geometry hypothesis",
             b"recorded here and left open",
             # This one spans a CRLF in PRE (appH L4472 ends 'and the', L4473
             # begins 'operator-norm ...'), so the pin is the within-line part.
             b"operator-norm Neumann criterion is unavailable"):
    assert pre.count(keep) == 1, "kept sentence count %d for %r" % (pre.count(keep), keep)
print("kept-sentence uniqueness: 4/4 exactly once in PRE")

post = pk.splice_before(pre, ANCHOR, payload)
print("POST %s %d B %d CRLF  delta +%d B, +%d CRLF lines"
      % (pk.sha1(post)[:16], len(post), post.count(b"\r\n"),
         len(post) - len(pre), post.count(b"\r\n") - pre.count(b"\r\n")))
assert len(post) == len(pre) + len(payload)
assert post.count(ANCHOR) == 1 and post.count(payload) == 1

out = os.path.join(HERE, "appH-spliced-r1.tex")
open(out, "wb").write(post)
print("wrote %s (%d B)" % (out, len(post)))

# Escape survival: the backslash-command multiset of the source file and of the
# payload must be identical, so no \rho-style corruption entered between them.
diff = pk.escape_survival(src, payload)
assert not diff, "escape survival differences: %r" % (diff,)
print("escape survival: identical backslash-command multiset (%d distinct commands)"
      % len(set(__import__("re").findall(rb"\\[A-Za-z]+", src))))

pk.splice_report(pre, payload, post, ANCHOR)
print("GEN_350_R1 OK")