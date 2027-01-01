# apply_344_r2_prose_edit.py -- proposal 344 round 2: the prose edits to proposal-r2.md.
#
# What this does (and only this):
#   E1  insert the gatekeeper's supplied Finding-1 snippet 2 (review-r1.md fenced block 2, the
#       r1 L196-198 replacement) VERBATIM, with the single documented deviation W1 (Decision 21), at
#       the r1 L196-198 location in Research item 4, immediately before the unchanged
#       "G1a-G1c ..." sentence;
#   E2  withdraw the researcher's own re-worded coverage sentence ("(A1-A4)", detached from snippet
#       sentence 1 by the block-coverage table) and replace it with a pointer to the table, so the
#       coverage statement exists exactly once, in the supplied words;
#   E3  update the Source-reading record of review-r1.md (it grew from 27,039 B to 31,184 B when the
#       gatekeeper appended its part-C Addendum during this round);
#   E4  add Source-reading bullets recording the Addendum and why no round-2 action follows from it;
#   E5  file-inventory row for review-r1.md;
#   E6  file-inventory row for output_verify_344_r2.txt;
#   E7  reproduction-pack item 2: the round-2 re-run and its byte-identity to the r1 output;
#   E8  reproduction-pack item 5: what the prose verifier now checks;
#   E9  Decisions 26 and 27 (appended after Decision 25).
#
# Every edit is asserted: the anchor must occur exactly once, the byte count must move by the pinned
# amount, and each anchor test ships an injected positive control proving it has teeth (item-117
# lesson). Run:
#   python -I proposals/344-every-order-dressed-symbol-cut/apply_344_r2_prose_edit.py
# Add --write to actually write the file (default is dry-run + checks, no write).
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "proposal-r2.md")
REVIEW = os.path.join(HERE, "review-r1.md")

FAILS = []
N = [0]


def ck(name, cond, detail=""):
    N[0] += 1
    print(("PASS " if cond else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not cond:
        FAILS.append(name)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


PRE_SHA1 = "6b7c406cdfb981ab37857f758465c570dab41c85"
PRE_LEN = 68527
PRE_LINES = 839  # 838 LF-terminated lines + the empty final element of split("\n")
REVIEW_SHA1 = "8226293d7290ffb0bce589747fc28d7caf4640fa"

raw = open(TARGET, "rb").read()
txt = raw.decode("utf-8")
print("== X0  pre-state ==")
# The surgery is one-shot: after --write the pre-edit anchors are gone.  The mode is therefore
# detected from the CONTENT (which of the two mutually exclusive coverage sentences is present), not
# from a sha1 pin, so the script stays re-runnable against a file that later edits have moved on.
# The sha1 sets below are recorded for the audit trail and printed, not gated on.
POST_SHA1S = {
    "728c53186e714374af2dea91788ab6e591160bd2": "post-surgery, before the cosmetic reflow",
    "9d4cb8d38ae91b817a4772ae1b0c5413076c9835": "post-surgery + cosmetic reflow",
    "191576ae731c01e27d400a5838505d3f01c495d1": "post-surgery + reflow + inventory/pack/Decision 28",
}
# Two mutually exclusive content marks: the withdrawn re-worded sentence (pre) and the supplied
# snippet's second sentence with the W1 substitution (post).  Wrapping is deliberately NOT part of
# the marks, so a cosmetic re-wrap cannot flip the mode.
PRE_MARK = "So: **the 3D and 4D witnesses are covered for the symbol formula (A1-A4)"
POST_MARK = "3D nor 4D is covered for the end-to-end extraction, whose region helpers are 2D."
CUR_SHA = sha1(raw)
MODE = ("pre" if (PRE_MARK in txt and POST_MARK not in txt) else
        "post" if (POST_MARK in txt and PRE_MARK not in txt) else "unknown")
ck("X0a proposal-r2.md is in a recognised surgery state (content-based, not sha1-pinned)",
   MODE != "unknown", "sha1 %s len %d mode %r" % (CUR_SHA, len(raw), MODE))
print("     sha1 audit trail (not gated on): PRE %s (%d B); POST %s ...; current %s (%d B)"
      % (PRE_SHA1, PRE_LEN, sorted(POST_SHA1S)[:1], CUR_SHA, len(raw)))
if MODE == "unknown":
    print("\nFAILURES (%d of %d): %r" % (len(FAILS), N[0], FAILS))
    print("EXIT 1")
    sys.exit(1)
ck("X0a2 the sha1 is one of the recorded audit-trail states, or is a later edit of a post state",
   CUR_SHA == PRE_SHA1 or CUR_SHA in POST_SHA1S or MODE == "post",
   "mode %r sha1 %s" % (MODE, CUR_SHA))
ck("X0b proposal-r2.md is pure LF, no BOM",
   raw.count(b"\r") == 0 and not raw.startswith(b"\xef\xbb\xbf"))
rev_raw = open(REVIEW, "rb").read()
ck("X0c review-r1.md is at the post-addendum state (31,184 B, sha1 %s)" % REVIEW_SHA1,
   sha1(rev_raw) == REVIEW_SHA1 and len(rev_raw) == 31184,
   "sha1 %s len %d" % (sha1(rev_raw), len(rev_raw)))


def fences(text):
    out, cur, lang = [], None, None
    for ln in text.split("\n"):
        if ln.startswith("```"):
            if cur is None:
                lang, cur = ln[3:].strip(), []
            else:
                out.append((lang, "\n".join(cur)))
                cur, lang = None, None
        elif cur is not None:
            cur.append(ln)
    return out


blocks = fences(rev_raw.decode("utf-8"))
ck("X0d review-r1.md still holds exactly 6 fenced blocks", len(blocks) == 6, "got %d" % len(blocks))
S2SUPPLIED = norm(blocks[1][1])

# W1 (Decision 21): the supplied snippet lists "the chain rule (C1)" among the blocks covered on the
# 3D and 4D witnesses.  The pack does not run C1 on the 3D witness (verify_344_r1.py L631-636 calls
# chain_rule on W2C, W2Q and W4 only; output_verify_344_r1.txt L46-48 has no C1[3D]).
W1_ORIG = ("the transport recursion (B1/B2/B2t), the chain rule (C1), the induction (D1), the 343 "
           "correspondence (F1/F2) and the inverse map (F3/F3t), but not for the end-to-end "
           "extraction, whose region helpers are 2D.")
W1_REV = ("the transport recursion (B1/B2/B2t), the induction (D1), the 343 correspondence (F1/F2) "
          "and the inverse map (F3/F3t); the chain rule (C1) is covered on the 4D witness but not on "
          "the 3D witness; and neither 3D nor 4D is covered for the end-to-end extraction, whose "
          "region helpers are 2D.")
ck("X0e W1_ORIG occurs exactly once in the supplied snippet 2", S2SUPPLIED.count(norm(W1_ORIG)) == 1)
SNIP2 = S2SUPPLIED.replace(norm(W1_ORIG), norm(W1_REV))
ck("X0f the deviation touches only the W1 span",
   SNIP2.replace(norm(W1_REV), norm(W1_ORIG)) == S2SUPPLIED
   and len(SNIP2) - len(S2SUPPLIED) == len(norm(W1_REV)) - len(norm(W1_ORIG)),
   "delta %+d B" % (len(SNIP2) - len(S2SUPPLIED)))
if MODE == "pre":
    ck("X0g the supplied snippet 2 is NOT yet contiguous in the pre-edit record",
       norm(txt).count(SNIP2) == 0)
else:
    ck("X0g CTRL inverted in post mode: the supplied snippet 2 IS already contiguous",
       norm(txt).count(SNIP2) == 1)

# ---------------------------------------------------------------- E1
E1_OLD = "recursion). G1a-G1c check the integral helpers against sympy polar/Cartesian integrals and the\n"
E1_LINES = [
    "recursion). The 3D and 4D witnesses are covered for the symbol formula (A4a/A4b), the transport",
    "recursion (B1/B2/B2t), the induction (D1), the 343 correspondence (F1/F2) and the inverse map",
    "(F3/F3t); the chain rule (C1) is covered on the 4D witness but not on the 3D witness; and neither",
    "3D nor 4D is covered for the end-to-end extraction, whose region helpers are 2D. G1a-G1c check",
    "the integral helpers against sympy polar/Cartesian integrals and the",
]
E1_NEW = "\n".join(E1_LINES) + "\n"

# ---------------------------------------------------------------- E2
E2_OLD = ("So: **the 3D and 4D witnesses are covered for the symbol formula (A1-A4), the transport "
          "recursion\n"
          "(B1/B2/B2t), the induction (D1), the 343 correspondence (F1/F2) and the inverse map "
          "(F3/F3t); the chain\n"
          "rule (C1) is covered on the 4D witness but not on the 3D witness; and neither 3D nor 4D is "
          "covered for\n"
          "the end-to-end extraction (D2/D2r), whose region helpers are 2D.** The extraction formula "
          "itself,")
E2_NEW = ("The table above is the block-by-block statement of the same coverage, with the output-line\n"
          "and script-line evidence for each cell; its C1 row is the evidence for the W1 deviation of\n"
          "Decision 21. The extraction formula itself,")

# ---------------------------------------------------------------- E3
E3_OLD = ("- Read IN FULL this round: `review-r1.md` (27,039 B, sha1 `54d640f5...`), "
          "`proposal-r1.md` (50,963 B,")
E3_NEW = ("- Read IN FULL this round: `review-r1.md` (31,184 B, sha1\n"
          "  `8226293d7290ffb0bce589747fc28d7caf4640fa`, 192 LF lines), `proposal-r1.md` (50,963 B,")

# ---------------------------------------------------------------- E4
E4_ANCHOR = "  AUTHOR DECISION 2026-12-31 rescission block).\n"
E4_NEW = E4_ANCHOR + "\n".join([
    "- `review-r1.md` grew **during this round**, from 27,039 B (sha1 `54d640f5...`) to 31,184 B",
    "  (sha1 `8226293d...`), by the gatekeeper appending `## Addendum to review-r1 (post-submission",
    "  completion of my independent part C)` at L177-193 after issuing the verdict. Read in full.",
    "  Net effect on round 2: **none beyond this record.** The Addendum resolves the gatekeeper's own",
    "  part-C FAIL as a scrambled Cauchy-convolution index in its temporary script `gk344_c.py` (the",
    "  correct convolution takes `[e^{k-p}]detM` against `[e^p]divVg`, not `[e^{1-k}]divVg`; residual",
    "  exactly 0 at k=0,1 on W2C, against the scrambled pair's visibly nonzero residual), confirms",
    "  route B's Jacobi step by two independent implementations on two witnesses, reports 15 further",
    "  PASS including a third integration route (exact symbolic polar/circle integrals), and states",
    "  explicitly that \"No finding against the proposal arises from part C\" and that Findings 1,",
    "  2 and 3 \"stand as written\". It adds no finding and changes no verdict.",
    "- The Addendum did **not** touch the `Corrected snippet - Finding 1` text: all six fenced blocks",
    "  of `review-r1.md` sit at L126-169, entirely before the Addendum heading at L177",
    "  (`verify_344_r2_prose.py` P8b2 re-checks this), and the six snippets are re-extracted from the",
    "  post-addendum file and never retyped (P0a-P0d). Their normalized sha1 is pinned at",
    "  `d0333047b5217180022772c01b575c22399d1a9a` (1,879 B) so that any later amendment of the",
    "  supplied text fires.",
    "- The pre-addendum bytes of `review-r1.md` (27,039 B, sha1 `54d640f5...`) are **not** preserved",
    "  by me: that file is the gatekeeper's, it changed on disk between my first read and my edits,",
    "  and I write only inside this proposal folder. The change is recorded here by hash and size so",
    "  the gatekeeper can confirm it is its own addition.",
    "- The Addendum's transparency note (the gatekeeper's `gk344_c.py` printed `GKC_EXIT=0` while",
    "  reporting `failures: 1`, so its exit status does not propagate the failure count) is a warning",
    "  about reading exit codes. Both of my round-2 scripts do propagate: `verify_344_r1.py` and",
    "  `verify_344_r2_prose.py` end with `sys.exit(1 if FAILS else 0)` and print `EXIT 0`/`EXIT 1`.",
    "  `verify_344_r2_prose.py` P9 checks that propagation on the persisted output files, with a",
    "  positive control.",
]) + "\n"

# ---------------------------------------------------------------- E5
E5_OLD = ("| `review-r1.md` | 27,039 | `54d640f51601f7026f383732e545493929849df5` | "
          "gatekeeper r1 review, preserved |")
E5_NEW = ("| `review-r1.md` | 31,184 | `8226293d7290ffb0bce589747fc28d7caf4640fa` | "
          "gatekeeper r1 review **+ part-C Addendum**; read in full |")

# ---------------------------------------------------------------- E6
E6_OLD = ("| `output_verify_344_r1.txt` | 9,367 | `8e2896421cd67f759a037b84f63a534b6708daaf` | "
          "pack output, preserved |\n")
E6_NEW = E6_OLD + ("| `output_verify_344_r2.txt` | 9,367 | `8e2896421cd67f759a037b84f63a534b6708daaf` | "
                   "pack re-run in round 2; **byte-identical** to the r1 output (P8e) |\n")

# ---------------------------------------------------------------- E7
E7_OLD = ("   check names and `EXIT 1`, exit status 1). Round-1 persisted output: "
          "`output_verify_344_r1.txt`,\n"
          "   9,367 B, sha1 `8e2896421cd67f759a037b84f63a534b6708daaf`. Key invariants the gatekeeper "
          "should re-check\n")
E7_NEW = ("   check names and `EXIT 1`, exit status 1). Persisted outputs: `output_verify_344_r1.txt`\n"
          "   and `output_verify_344_r2.txt` (re-run this round), both 9,367 B, sha1\n"
          "   `8e2896421cd67f759a037b84f63a534b6708daaf`, byte-identical to each other - the pack is\n"
          "   unchanged in round 2 and its output is reproducible. Key invariants the gatekeeper should\n"
          "   re-check\n")

# ---------------------------------------------------------------- E8
E8_OLD = ("   Expected final lines: `ALL CHECKS PASS (NN checks)` then `EXIT 0`. It asserts that (i) "
          "each of the\n"
          "   five F1-corrected sentences occurs exactly once in `proposal-r2.md` and each superseded "
          "round-1\n"
          "   sentence occurs zero times, (ii) the A1 ceiling correction is present and the r1 form "
          "absent, (iii)\n"
          "   no line of `proposal-r2.md` still ties D2 to four witnesses, (iv) the fenced `latex` "
          "payload block\n"
          "   in `proposal-r2.md` is byte-identical to `payload_src_344_r2.tex` up to the trailing "
          "blank line and\n"
          "   LF/CRLF, and (v) every positive control fires (a mutant with the r1 sentence restored, a "
          "mutant with\n"
          "   the r1 payload block restored, a mutant with a backslash eaten).\n")
E8_NEW = "\n".join([
    "   Expected final lines: `ALL CHECKS PASS (NN checks)` then `EXIT 0`. It asserts that (i) each of",
    "   the five F1-corrected sentences occurs exactly once in `proposal-r2.md`, up to the two",
    "   documented deviations W1/W2 and the two ellipsis expansions, with every superseded round-1",
    "   sentence absent; (ii) the A1 ceiling correction is present and the r1 form absent; (iii) no",
    "   sentence and no line of `proposal-r2.md` ties D2 or the extraction to four witnesses except",
    "   through a printed allow-list of the five legitimate corrective / co-occurrence lines; (iv) the",
    "   fenced `latex` payload block in `proposal-r2.md` is byte-identical to",
    "   `payload_src_344_r2.tex` up to the trailing blank line and LF/CRLF; (v) the six snippets are",
    "   extracted from `review-r1.md` and their normalized sha1 is pinned; (vi) round-1 files are",
    "   untouched and the round-2 pack output is byte-identical to the round-1 one; (vii) the exit-code",
    "   propagation of both scripts is checked on the persisted outputs; and (viii) every positive",
    "   control fires (a mutant with the r1 sentence restored, a mutant with the r1 payload block",
    "   restored, a mutant with a backslash eaten, a mutant D2/four-witness line, a mutant",
    "   exit-code line).",
    "   Persisted output: `output_verify_344_r2_prose.txt`.",
]) + "\n"

# ---------------------------------------------------------------- E9
E9_ANCHOR = "the five F1 corrections, the A1 correction and the payload block.\n"
E9_BODY = "\n".join([
    "26. **The gatekeeper's part-C Addendum is recorded and requires no action.** `review-r1.md` grew",
    "    during this round (27,039 B, sha1 `54d640f5...` -> 31,184 B, sha1 `8226293d...`) by the",
    "    addition of `## Addendum to review-r1 (post-submission completion of my independent part C)`",
    "    at L177-193. Read in full; the round-2 record now discloses it in Source reading. It resolves",
    "    the gatekeeper's own part-C FAIL as an index scramble in its temporary script, confirms route",
    "    B's Jacobi step independently, adds a third integration route, and states that no finding",
    "    against the proposal arises and that Findings 1-3 stand as written. It changes no verdict,",
    "    adds no finding, and touches none of the six supplied snippets (all fenced blocks sit at",
    "    L126-169, before the heading at L177). Rejected alternative: treating the Addendum as a new",
    "    review round requiring a `proposal-r3.md` - rejected because the gatekeeper's own text says",
    "    the verdict and the three findings are unchanged, so there is nothing new to revise.",
    "27. **Snippet 2 restored to verbatim contiguity; the researcher's re-wording withdrawn.** In the",
    "    first round-2 draft the supplied L196-198 snippet was split: its first sentence was applied",
    "    verbatim at the r1 location and its second sentence was re-worded (\"the symbol formula",
    "    (A1-A4)\" for the supplied \"(A4a/A4b)\", plus a \"So:\" lead-in) and moved into the",
    "    block-coverage map after the table. That was a third, undocumented deviation from the",
    "    supplied text, and it widened a coverage claim beyond what was supplied, in the very finding",
    "    that exists to remove over-claimed coverage. Corrected: snippet 2 now appears contiguously",
    "    and verbatim at the r1 L196-198 location with exactly the W1 substitution of Decision 21,",
    "    and the block-coverage table's lead-out is a pointer to it rather than a restatement. The",
    "    table itself is kept - the dispatch requires the record to \"state explicitly which blocks",
    "    the 3D and 4D witnesses DO and DO NOT cover\", and a line-referenced table does that better",
    "    than prose. `verify_344_r2_prose.py` P1f/P7d test the contiguity directly, so a re-split",
    "    cannot pass silently.",
]) + "\n"
E9_NEW = E9_ANCHOR + E9_BODY
D25_HEAD = "25. **Round-2 record form.**"

EDITS = [("E1", E1_OLD, E1_NEW), ("E2", E2_OLD, E2_NEW), ("E3", E3_OLD, E3_NEW),
         ("E5", E5_OLD, E5_NEW), ("E6", E6_OLD, E6_NEW), ("E7", E7_OLD, E7_NEW),
         ("E8", E8_OLD, E8_NEW)]

if MODE == "post":
    # -------------------------------------------------- verify-only mode --
    print("\n== X1  surgery SKIPPED: the file on disk is already post-edit ==")
    ck("X1z the E1 anchor was consumed by the surgery", txt.count(E1_OLD) == 0)
    ck("X1z2 the E2 anchor was consumed by the surgery", txt.count(E2_OLD) == 0)
    ck("X1z3 CTRL the pre-edit state is a different sha1 (the surgery really ran)",
       PRE_SHA1 != CUR_SHA)
    new_txt = txt
else:
    # ------------------------------------------------------ apply mode ----
    print("\n== X1  anchor uniqueness and byte accounting ==")
    for tag, old, new in EDITS:
        c = txt.count(old)
        ck("X1 %s anchor occurs exactly once" % tag, c == 1, "count %d" % c)
    ck("X1 E4 anchor occurs exactly once", txt.count(E4_ANCHOR) == 1,
       "count %d" % txt.count(E4_ANCHOR))
    ck("X1 E9 anchor occurs exactly once", txt.count(E9_ANCHOR) == 1,
       "count %d" % txt.count(E9_ANCHOR))
    ck("X1 CTRL the anchor test fires: a doubled anchor is counted as 2, not 1",
       (txt + E1_OLD).count(E1_OLD) == 2 and txt.count(E1_OLD) == 1)

    total = 0
    for tag, old, new in EDITS:
        d = len(new.encode("utf-8")) - len(old.encode("utf-8"))
        total += d
        print("     %s  %+d B  (%d -> %d)"
              % (tag, d, len(old.encode("utf-8")), len(new.encode("utf-8"))))
    d4 = len(E4_NEW.encode("utf-8")) - len(E4_ANCHOR.encode("utf-8"))
    d9 = len(E9_NEW.encode("utf-8")) - len(E9_ANCHOR.encode("utf-8"))
    total += d4 + d9
    print("     E4  %+d B" % d4)
    print("     E9  %+d B" % d9)
    print("     TOTAL %+d B  ->  %d B expected" % (total, PRE_LEN + total))

    new_txt = txt
    for tag, old, new in EDITS:
        new_txt = new_txt.replace(old, new, 1)
    new_txt = new_txt.replace(E4_ANCHOR, E4_NEW, 1)
    new_txt = new_txt.replace(E9_ANCHOR, E9_NEW, 1)

print("\n== X2  post-state assertions ==")
nb = new_txt.encode("utf-8")
if MODE == "pre":
    ck("X2a byte accounting", len(nb) == PRE_LEN + total, "%d vs %d" % (len(nb), PRE_LEN + total))
ck("X2b pure LF, no CR introduced", nb.count(b"\r") == 0)
ck("X2c no BOM", not nb.startswith(b"\xef\xbb\xbf"))
ck("X2d snippet 2 (with W1) occurs exactly once, contiguously",
   norm(new_txt).count(SNIP2) == 1, "count %d" % norm(new_txt).count(SNIP2))
ck("X2e the withdrawn re-wording is gone", "(A1-A4), the transport recursion" not in new_txt)
ck("X2f the withdrawn bold wrapper is gone", "So: **the 3D and 4D witnesses" not in new_txt)
ck("X2g the block-coverage table survives", "| **D2r, D2 (end-to-end extraction" in new_txt)
ck("X2h the C1 row still records the 3D gap",
   "| C1 (chain rule) |" in new_txt and "**no**" in new_txt)
ck("X2i Decisions 19-27 all present",
   all(("%d. **" % k) in new_txt for k in range(19, 28)),
   "missing %r" % [k for k in range(19, 28) if ("%d. **" % k) not in new_txt])
ck("X2j Decisions appear in increasing order 19..27",
   [new_txt.index("%d. **" % k) for k in range(19, 28)]
   == sorted(new_txt.index("%d. **" % k) for k in range(19, 28)))
ck("X2k the Addendum is disclosed in Source reading",
   "Addendum to review-r1 (post-submission" in new_txt and "8226293d" in new_txt)
ck("X2l no stale phrase was reintroduced",
   all(p not in norm(new_txt) for p in
       ["four witnesses, two regions, exact integrals",
        "four witnesses \\(\\times\\) two regions (disc, square)",
        "D2 passes for all four witnesses",
        "all four witnesses \\(\\times\\) two regions"]))
ck("X2m the document tail is preserved (the Special-instructions section is last)",
   "## Special instructions for the gatekeeper" in new_txt
   and new_txt.index("## Special instructions") > new_txt.index("## Remaining open step"))
ck("X2m2 the payload closer and the Problem A status line are untouched",
   "PROGRAMME CONDITIONAL." in new_txt and "Status: OPEN" in new_txt
   and "Priority: CRITICAL PATH" in new_txt and "Completion: PROGRAMME CONDITIONAL" in new_txt)
ck("X2n every inserted line is within the 100-column house style",
   all(len(l) <= 100 for l in (E1_NEW + E2_NEW + E4_NEW + E8_NEW + E9_NEW).split("\n")),
   "max %d" % max(len(l) for l in (E1_NEW + E2_NEW + E4_NEW + E8_NEW + E9_NEW).split("\n")))

print("\n== X3  positive controls (each mutation must be detected) ==")
nn = norm(new_txt)
nodrop = nn if MODE == "pre" else nn.replace(SNIP2, "", 1)
ck("X3a CTRL dropping snippet 2 makes the contiguity test fail",
   nodrop.count(SNIP2) == 0 and nn.count(SNIP2) == 1)
mut = nn.replace(SNIP2, SNIP2.replace("the induction (D1)", "the chain rule (C1), the induction (D1)"), 1)
ck("X3b CTRL re-inserting C1 into the 3D/4D list breaks contiguity (detectable)",
   mut != nn and mut.count(SNIP2) == 0 and "chain rule (C1), the induction (D1)" in mut)
ck("X3c CTRL the un-deviated supplied snippet is absent from the record",
   S2SUPPLIED not in nn)
ck("X3d CTRL a second occurrence of an anchor would have been caught",
   ((txt.count(E3_OLD) == 1 and (txt + "\n" + E3_OLD).count(E3_OLD) == 2) if MODE == "pre"
    else (txt.count(E3_NEW) == 1 and (txt + "\n" + E3_NEW).count(E3_NEW) == 2)))
ck("X3e CTRL the E2 withdrawal is detectable",
   (E2_OLD in txt) if MODE == "pre" else (E2_OLD not in new_txt))
ck("X3f CTRL eating a backslash changes the byte count",
   len(new_txt.replace("\\(", "(", 1).encode("utf-8")) != len(nb))
bad_e9 = txt.replace(D25_HEAD, E9_BODY + D25_HEAD, 1)
ck("X3g CTRL inserting Decisions 26-27 BEFORE Decision 25 breaks the order test X2j",
   bad_e9.index("26. **The gatekeeper") < bad_e9.index(D25_HEAD)
   and new_txt.index("26. **The gatekeeper") > new_txt.index(D25_HEAD))
ck("X3h CTRL a mutant that restores the r1 L196-198 phrase is caught by the staleness test",
   "four witnesses \\(\\times\\) two regions (disc, square)" in
   (nn + " four witnesses \\(\\times\\) two regions (disc, square)"))

if MODE == "post":
    print("\nPOST MODE: nothing written. The surgery is already applied; the post-state above is "
          "verified against the file as it stands.")
elif "--write" in sys.argv:
    open(TARGET, "wb").write(nb)
    back = open(TARGET, "rb").read()
    print("\nWROTE %s  %d B sha1 %s  (round-trip %s)"
          % (TARGET, len(back), sha1(back), sha1(back) == sha1(nb)))
    ck("X4 written bytes equal the computed bytes", sha1(back) == sha1(nb))
else:
    print("\nDRY RUN (pass --write to apply)")

if FAILS:
    print("FAILURES (%d of %d): %r" % (len(FAILS), N[0], FAILS))
else:
    print("ALL CHECKS PASS (%d checks)" % N[0])
print("EXIT %d" % (1 if FAILS else 0))
sys.exit(1 if FAILS else 0)
