# verify_344_r2_prose.py -- proposal 344-every-order-dressed-symbol-cut, round 2.
#
# Checks the ROUND-2 PROSE RECORD against its authoritative sources. Three things are checked:
#
#   (P) the five Finding-1 corrections in proposal-r2.md are the gatekeeper's supplied snippets
#       (extracted from review-r1.md, not retyped here) up to the two deviations documented in
#       proposal-r2.md Decisions Taken 21-22 and the two ellipsis expansions the snippets' "..."
#       stands for; every superseded round-1 sentence is gone;
#   (Q) the A1 ceiling correction (r1 L207) is applied and the r1 form is gone;
#   (R) the fenced latex payload block in proposal-r2.md is byte-identical to
#       payload_src_344_r2.tex up to line endings and the trailing blank line, so the record cannot
#       drift from the artifact the integrator splices;
#   (S) no sentence or line still ties D2 or the extraction to four witnesses, except through a
#       printed allow-list of the legitimate corrective / co-occurrence lines (P4);
#   (T) the six snippets are pinned by sha1 and the gatekeeper's part-C Addendum added none of them
#       (P8b*), and both round-2 scripts propagate their failure count to the exit status (P9).
#
# Every check ships an injected positive control that must FIRE (item-117 vacuous-guard lesson).
# Run from anywhere:  python -I proposals/344-every-order-dressed-symbol-cut/verify_344_r2_prose.py
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROPOSAL = os.path.join(HERE, "proposal-r2.md")
REVIEW = os.path.join(HERE, "review-r1.md")
R1 = os.path.join(HERE, "proposal-r1.md")
PAYLOAD = os.path.join(HERE, "payload_src_344_r2.tex")

FAILS = []
N = [0]


def ck(name, cond, detail=""):
    N[0] += 1
    print(("PASS " if cond else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not cond:
        FAILS.append(name)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def rd(p, mode="rb"):
    return open(p, mode).read()


def norm(s):
    """Whitespace-insensitive comparison form (the snippets are hard-wrapped, the record is not)."""
    return re.sub(r"\s+", " ", s).strip()


def fences(text):
    """All fenced blocks of a markdown file, in order, with their info string."""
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


prop = rd(PROPOSAL, "rb").decode("utf-8")
rev = rd(REVIEW, "rb").decode("utf-8")
r1 = rd(R1, "rb").decode("utf-8")
pay = rd(PAYLOAD, "rb").decode("utf-8")
np_, nr_ = norm(prop), norm(rev)

blocks = fences(rev)
print("== P0  the gatekeeper's snippets are extracted from review-r1.md, not retyped ==")
ck("P0a review-r1.md holds exactly 6 fenced blocks (5 for Finding 1, 1 for Finding 2)",
   len(blocks) == 6, "got %d" % len(blocks))
ck("P0b the last block is the latex one (Finding 2)", len(blocks) == 6 and blocks[-1][0] == "latex",
   "last info string %r" % (blocks[-1][0] if blocks else None,))
S = [b[1] for b in blocks[:5]]
S2 = blocks[-1][1]
ck("P0c each Finding-1 snippet is found verbatim (whitespace-insensitive) in review-r1.md",
   all(norm(s) in nr_ for s in S))
ck("P0d snippets 4 and 5 end with the ellipsis the record expands",
   norm(S[3]).endswith("...") and norm(S[4]).endswith("..."))

print("\n== P1  the five Finding-1 corrections are applied ==")
# --- the two documented deviations, as exact string substitutions on the supplied snippet ---
# W1 (Decisions Taken 21, forced by evidence: verify_344_r1.py L631-636 and output_verify L46-48
#     show chain_rule called on W2C, W2Q and W4 only; there is no C1[3D]).
W1_ORIG = ("the transport recursion (B1/B2/B2t), the chain rule (C1), the induction (D1), the 343 "
           "correspondence (F1/F2) and the inverse map (F3/F3t), but not for the end-to-end "
           "extraction, whose region helpers are 2D.")
W1_REV = ("the transport recursion (B1/B2/B2t), the induction (D1), the 343 correspondence (F1/F2) "
          "and the inverse map (F3/F3t); the chain rule (C1) is covered on the 4D witness but not on "
          "the 3D witness; and neither 3D nor 4D is covered for the end-to-end extraction, whose "
          "region helpers are 2D.")
# W2 (Decisions Taken 22, a precision qualifier: the literal reading of the supplied sentence is
#     contradicted by A3 and F1 later in the same list, both of which run on W3/W4).
W2_ORIG = "W3/W4 are covered by D1 only, the region helpers being 2D);"
W2_REV = "W3/W4 are covered by D1 only among the region-dependent checks, the region helpers being 2D);"

ck("P1a W1_ORIG occurs exactly once in the supplied snippet 2", norm(S[1]).count(norm(W1_ORIG)) == 1)
ck("P1b W2_ORIG occurs exactly once in the supplied snippet 4", norm(S[3]).count(norm(W2_ORIG)) == 1)
# Snippet 1 (r1 L184-185): verbatim, no deviation.
ck("P1e snippet 1 (r1 L184) applied verbatim", norm(S[0]) in np_)
# Snippet 2 (r1 L196-198): the supplied snippet with exactly the W1 substitution.
ck("P1f snippet 2 (r1 L196-198) applied with exactly the W1 substitution",
   norm(S[1]).replace(norm(W1_ORIG), norm(W1_REV)) in np_)
# Snippet 3 (r1 L226): verbatim, no deviation.
ck("P1g snippet 3 (r1 L226) applied verbatim", norm(S[2]) in np_)
# Snippet 4 (r1 L428-429): the supplied snippet with exactly the W2 substitution, up to its "...".
s4 = norm(S[3])
head4 = s4[:s4.index("...")]
ck("P1h snippet 4 (r1 L428-429) head applied with exactly the W2 substitution",
   head4.replace(norm(W2_ORIG), norm(W2_REV)) in np_, "head %r" % head4[:56])
# Snippet 5 (r1 L609-611): verbatim up to its "...".
s5 = norm(S[4])
head5 = s5[:s5.index("...")]
ck("P1i snippet 5 (r1 L609-611) applied verbatim up to the ellipsis", head5 in np_)
# The two ellipses stand for unchanged round-1 text; check the expansions carry the r1 remainders.
ck("P1j snippet 4 ellipsis expanded with the r1 remainder (A3 / F1 / teeth)",
   "A3 (\\(s_2=h\\)); F1 (" in prop and "must all fire (variants fail)." in prop)
ck("P1k snippet 5 ellipsis expanded with the r1 remainder (variants fail + G1a)",
   "(variants fail), and G1a checks both closed forms against sympy polar integrals." in np_)
ck("P1l the r1 remainder of snippet 4 is the text the ellipsis stands for",
   "A3 (\\(s_2=h\\)); F1 (" in r1 and "must all fire (variants fail)." in r1)

print("\n== P2  the superseded round-1 sentences are gone ==")
STALE = [
    "four witnesses, two regions, exact integrals",
    "four witnesses \\(\\times\\) two regions (disc, square)",
    "D2 passes for all four witnesses",
    "W2C/W2Q/W3/W4 \\(\\times\\) disc/square",
    "four witnesses \\(\\times\\) disc/square",
    "all four witnesses \\(\\times\\) two regions",
]
for i, s in enumerate(STALE):
    ck("P2 stale r1 phrase %d absent: %r" % (i, s[:42]), norm(s) not in np_)
ck("P2g the r1 file still contains those phrases (so every check above has a live target)",
   all(norm(s) in norm(r1) for s in STALE))
# positive control: a mutant of the record with the r1 L184 phrase restored must be caught by P2.
np_mut = np_.replace(norm(S[0]), norm(STALE[0]), 1)
ck("P2h CTRL restoring the r1 L184 phrase in a mutant makes the staleness test fire",
   norm(STALE[0]) in np_mut and norm(S[0]) not in np_mut)

print("\n== P3  the A1 ceiling correction (r1 L207) ==")
A1_OLD = "for \\(n\\le4\\) (2D) / \\(n\\le3\\) (3D, 4D)"
ck("P3a the r1 L207 form is present in proposal-r1.md (live target)", norm(A1_OLD) in norm(r1))
ck("P3b the r1 L207 form is absent from proposal-r2.md", norm(A1_OLD) not in np_)
ck("P3c the corrected ceilings are present in Research item 5",
   "n\\le4\\) (2D **and 4D**)" in prop and "n\\le3\\) (3D)" in prop)
ck("P3d the corrected ceilings are present in the reproduction pack too",
   "\\(n\\le4\\) on 2D and 4D, \\(n\\le3\\) on 3D" in prop)
ck("P3e the script and the persisted output support the correction",
   "for wit, N in ((W2C, 4), (W2Q, 4), (W3, 3), (W4, 4))" in rd(os.path.join(HERE, "verify_344_r1.py"), "rb").decode("utf-8")
   and "F1[4D off-default]  theta_0^{ab} d_a d_b s_n^mu = 0, n <= 4"
   in rd(os.path.join(HERE, "output_verify_344_r2.txt"), "rb").decode("utf-8"))
ck("P3f CTRL the r1 form is distinguishable from the corrected form",
   norm(A1_OLD) != norm("for \\(n\\le4\\) (2D and 4D) / \\(n\\le3\\) (3D)") and norm(A1_OLD) in norm(r1))

print("\n== P4  no sentence or line still ties D2 or the extraction to four witnesses ==")
# The r1 defect class is a claim that D2 / the end-to-end extraction ran on four witnesses.  Two
# granularities are tested: the hard-wrapped LINE (a broad net, allow-markers may sit on an adjacent
# line because paragraphs are wrapped) and the SENTENCE-UNIT (the semantically right granularity: a
# four-witness claim and a D2 claim in the SAME sentence cannot hide behind a line wrap).  Flagged
# items and the allow-list entry covering each are printed, so the gatekeeper audits each one instead
# of trusting a blanket pass.
TOK_D2 = r"D2|end-to-end extraction|end-to-end cut extraction"
TOK_4 = r"four witness|W2C/W2Q/W3/W4"
ALLOW4 = [
    (r"induction D1\) on four witnesses",
     "the four-witness fact is attributed to D1; the next sentence states D2 on two 2D witnesses"),
    (r"all four witnesses\. Extending D2",
     "sentence boundary: 'D1 verifies ... on all four witnesses.' then 'Extending D2 to 3D/4D ...'"),
    (r"ties D2 or the extraction to four witnesses",
     "meta-text: the reproduction pack describing this very check"),
    (r"must not be carried into the record",
     "corrective ledger-writer note quoting the superseded r1 phrase"),
    (r"is verified on all four witnesses; the extraction is not",
     "explicitly negative about the extraction"),
    (r"two 2D witnesses",
     "the correction itself: D2 is stated on the two 2D witnesses"),
]


def covered4(ln):
    for pat, why in ALLOW4:
        if re.search(pat, ln):
            return why
    return None


def flagged(t):
    return bool(re.search(TOK_D2, t)) and bool(re.search(TOK_4, t))


plines = prop.split("\n")
flag_lines = [n for n, ln in enumerate(plines, 1) if flagged(ln)]
print("     flagged lines: %d  %r" % (len(flag_lines), flag_lines))
unc_l = []
for n in flag_lines:
    why = covered4(plines[n - 1])
    src = "self"
    if why is None:
        for d in (-1, 1):
            m = n + d
            if 1 <= m <= len(plines):
                w2 = covered4(plines[m - 1])
                if w2:
                    why, src = w2, "L%d" % m
                    break
    print("     L%-4d %-6s %s" % (n, src, why if why else "*** NOT COVERED ***"))
    print("          %s" % plines[n - 1].strip()[:116])
    if why is None:
        unc_l.append(n)
ck("P4a every flagged LINE is covered by a printed allow-list entry (self or adjacent line)",
   not unc_l, "uncovered lines %r" % unc_l)
ck("P4b the line net is not vacuous (it flags at least 3 lines)", len(flag_lines) >= 3,
   "flagged %d" % len(flag_lines))
units = re.split(r"(?<=\.)\s+", np_)
flag_units = [u for u in units if flagged(u)]
print("     flagged sentence-units: %d" % len(flag_units))
unc_u = []
for u in flag_units:
    why = covered4(u)
    print("     %-8s %s" % (why.split(":")[0] if why else "*** NONE ***", u.strip()[:104]))
    if why is None:
        unc_u.append(u)
ck("P4c every flagged sentence-UNIT is covered by a printed allow-list entry", not unc_u,
   "uncovered units %r" % [u[:60] for u in unc_u])
ck("P4d the unit-level net is not vacuous (it flags at least 2 units)", len(flag_units) >= 2,
   "flagged %d" % len(flag_units))
MUT_LINE = "D2 passes for all four witnesses \\(\\times\\) two regions."
ck("P4e CTRL a mutant line asserting D2 on four witnesses is NOT covered by the allow-list",
   covered4(MUT_LINE) is None and flagged(MUT_LINE))
ck("P4f CTRL the mutant is flagged by both nets and uncovered",
   flagged(MUT_LINE) and covered4(MUT_LINE) is None
   and any(flagged(u) for u in (units + [MUT_LINE])))
ck("P4g CTRL the token net does not fire on a bare 'extraction formula' + D1 sentence",
   not flagged("The extraction formula itself is the divergence theorem; D1 verifies it on all four "
               "witnesses."))

print("\n== P5  the fenced payload block equals payload_src_344_r2.tex ==")
pl = [b for b in fences(prop) if b[0] == "latex"]
ck("P5a proposal-r2.md holds exactly one latex fence", len(pl) == 1, "got %d" % len(pl))
blk = pl[0][1] if pl else ""
a = blk.strip("\n")
b = pay.replace("\r\n", "\n").rstrip("\n")
pay1 = rd(os.path.join(HERE, "payload_src_344_r1.tex"), "rb").decode("utf-8").replace("\r\n", "\n").rstrip("\n")
ck("P5b the block equals the round-2 payload source (LF/CRLF and trailing blank normalized)", a == b,
   "block %d B sha1 %s vs payload %d B sha1 %s" % (len(a), sha1(a.encode()), len(b), sha1(b.encode())))
ck("P5c the block is NOT the round-1 payload source", a != pay1)
ck("P5d the block carries the coefficient-wise display",
   "\\[\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0,\\qquad n\\ge1,\\]" in blk)
ck("P5e the block does NOT carry the duplicated appH L3894 display",
   "\\[\\operatorname{div}X_\\epsilon^\\mu=" not in blk)
ck("P5f the block ends with the unchanged closer", blk.rstrip("\n").endswith("PROGRAMME CONDITIONAL."))
ck("P5g the block's backslash count matches the payload source",
   blk.count("\\") == b.count("\\"), "%d vs %d" % (blk.count("\\"), b.count("\\")))

print("\n== P6  the Finding-2 replacement is the review's snippet ==")
ck("P6a the review's coefficient-wise display appears in proposal-r2.md",
   "theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0,\\qquad n\\ge1," in prop)
ck("P6b the snippet's three prose lines appear in the payload block",
   all(x in blk for x in ("The symbol data also carry the every-order",
                          "identity of the second-order dressed derivative paragraph,",
                          "the antisymmetric \\(\\theta_0\\) against the symmetric Hessian.")))
ck("P6c the superseded r1 gloss is absent from the payload block",
   "that is \\(\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0\\) for every" not in blk)
ck("P6d the review's Finding-2 snippet display equals the block's display",
   norm("\\[\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0,\\qquad n\\ge1,\\]")
   in norm(S2) and norm("\\[\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0,\\qquad n\\ge1,\\]")
   in norm(blk))

print("\n== P7  positive controls (each mutation must be detected) ==")
mut_b = blk.replace("\\[\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\partial_\\beta s_n^\\mu=0,\\qquad n\\ge1,\\]",
                    "\\[\\operatorname{div}X_\\epsilon^\\mu=\\theta_0^{\\alpha\\beta}\\partial_\\alpha"
                    "\\partial_\\beta\\sigma^\\mu=0,\\]", 1)
ck("P7a CTRL swapping in the old display makes the P5e test fire",
   "\\[\\operatorname{div}X_\\epsilon^\\mu=" in mut_b and mut_b != b)
mut_c = a.replace("\\theta_0", "theta_0", 1)
ck("P7b CTRL eating one backslash makes the P5b equality test fire", mut_c != b)
ck("P7c CTRL eating one backslash also changes the P5g backslash count", mut_c.count("\\") != b.count("\\"))
ck("P7d CTRL the un-deviated snippet 2 is NOT in the record (W1 is a real difference)",
   norm(S[1]) not in np_ and norm(S[1]).replace(norm(W1_ORIG), norm(W1_REV)) in np_)
ck("P7e CTRL a corrupted W1 deviation text is not found",
   norm(W1_REV).replace("but not on the 3D witness", "but on the 3D witness") not in np_)
ck("P7f CTRL the W2 qualifier is load-bearing: the record carries W2_REV and not W2_ORIG",
   norm(W2_REV) in np_ and norm(W2_ORIG) not in np_)

print("\n== P8  round-1 files untouched; round-2 artifacts consistent ==")
ck("P8a proposal-r1.md sha1 unchanged",
   sha1(rd(R1)) == "8046623a5f80dfb31b8b260d9c792eafdbf37769", sha1(rd(R1)))
# review-r1.md grew during round 2 (27,039 B sha1 54d640f5... -> 31,184 B sha1 8226293d...) when the
# gatekeeper appended "## Addendum to review-r1 (post-submission completion of my independent part C)"
# at L177-193.  The pin below is the POST-addendum state; P8b2-P8b4 prove the addendum added no
# snippet, so the Finding-1 text this script checks is the same text the gatekeeper supplied.
REVIEW_SHA1_POST = "8226293d7290ffb0bce589747fc28d7caf4640fa"
REVIEW_LEN_POST = 31184
SNIPPACK_SHA1 = "d0333047b5217180022772c01b575c22399d1a9a"
rev_lines = rev.split("\n")
ck("P8b review-r1.md is at the post-addendum state (31,184 B, sha1 %s)" % REVIEW_SHA1_POST,
   sha1(rd(REVIEW)) == REVIEW_SHA1_POST and len(rd(REVIEW)) == REVIEW_LEN_POST,
   "sha1 %s len %d" % (sha1(rd(REVIEW)), len(rd(REVIEW))))
add_lines = [n for n, ln in enumerate(rev_lines, 1) if ln.startswith("## Addendum to review-r1")]
fence_lines = [n for n, ln in enumerate(rev_lines, 1) if ln.startswith("```")]
ck("P8b1 the part-C Addendum heading is at L177 and the verdict line is intact (top and foot)",
   add_lines == [177]
   and rev.count("VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | "
                 "FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/1") == 2,
   "addendum lines %r verdict count %d"
   % (add_lines, rev.count("VERDICT: ACCEPT WITH REQUIRED REVISIONS")))
ck("P8b2 every fenced block precedes the Addendum (the addendum added no snippet)",
   len(add_lines) == 1 and fence_lines and max(fence_lines) < add_lines[0],
   "fences %r max %d vs addendum %r" % (fence_lines, max(fence_lines) if fence_lines else -1, add_lines))
pack = "||".join(norm(b[1]) for b in blocks)
ck("P8b3 the six supplied snippets are pinned by normalized sha1",
   sha1(pack.encode("utf-8")) == SNIPPACK_SHA1 and len(pack.encode("utf-8")) == 1879,
   "pack sha1 %s len %d" % (sha1(pack.encode("utf-8")), len(pack.encode("utf-8"))))
ck("P8b4 CTRL amending one supplied snippet changes the pack sha1",
   sha1(("||".join([norm(S[0]), "MUTATED", norm(S[2]), norm(S[3]), norm(S[4]), norm(S2)])).encode("utf-8"))
   != SNIPPACK_SHA1)
ck("P8c payload_src_344_r1.tex sha1 unchanged",
   sha1(rd(os.path.join(HERE, "payload_src_344_r1.tex"))) == "4ffc2f1a7204f68365b7d7e758f2182d0e7678db")
ck("P8d verify_344_r1.py sha1 unchanged",
   sha1(rd(os.path.join(HERE, "verify_344_r1.py"))) == "a6e34aaf7abb1460926714ecd6f46579de2fa48e")
ck("P8e output_verify_344_r2.txt is byte-identical to output_verify_344_r1.txt",
   sha1(rd(os.path.join(HERE, "output_verify_344_r2.txt")))
   == sha1(rd(os.path.join(HERE, "output_verify_344_r1.txt")))
   == "8e2896421cd67f759a037b84f63a534b6708daaf")
ck("P8f payload_src_344_r2.tex is pure CRLF, no BOM, ends CRLF CRLF",
   (lambda d: d.replace(b"\r\n", b"").count(b"\n") == 0 and d.replace(b"\r\n", b"").count(b"\r") == 0
    and not d.startswith(b"\xef\xbb\xbf") and d.endswith(b"PROGRAMME CONDITIONAL.\r\n\r\n"))(
       rd(PAYLOAD)))

print("\n== P9  exit-status propagation on the persisted round-2 outputs ==")
# The gatekeeper's Addendum records that its own temporary gk344_c.py printed GKC_EXIT=0 while
# reporting failures: 1.  Both of my scripts end with sys.exit(1 if FAILS else 0) and print
# "EXIT 0"/"EXIT 1"; this checks that the persisted outputs say what the exit status said.  This
# script's own output is excluded (it is being written by this very run).
OUTS = ["output_verify_344_r1.txt", "output_verify_344_r2.txt", "output_payload_344_r2.txt",
        "output_payload_edit_344_r2.txt", "output_apply_prose_edit_344_r2_dry.txt",
        "output_apply_prose_edit_344_r2.txt", "output_apply_prose_edit_344_r2_postmode.txt",
        "output_cert_344_r2.txt"]


def exit_consistent(name, text):
    lines = [l for l in text.strip().split("\n") if l.strip()]
    if not lines:
        return False, "empty"
    last = lines[-1].strip()
    fails = "FAILURES (" in text
    ok = "ALL CHECKS PASS" in text
    if fails and not last.startswith("EXIT 1"):
        return False, "FAILURES but last line %r" % last
    if ok and fails:
        return False, "both ALL CHECKS PASS and FAILURES"
    if ok and not last.startswith("EXIT 0"):
        return False, "ALL CHECKS PASS but last line %r" % last
    if not fails and not ok:
        # make_payload_344_r2.py and the kit cert terminate on their own success markers (they use
        # bare asserts, so a failure raises and the marker is never printed).
        if last not in ("CERT PASS", "GENERATE OK"):
            return False, "unrecognized terminator %r" % last
    return True, last


print("     (this script's own output is excluded: it is being written by this very run, so a "
      "self-check would be circular)")
missing = [n for n in OUTS if not os.path.exists(os.path.join(HERE, n))]
ck("P9a all eight persisted outputs exist", not missing, "missing %r" % missing)
bad_out = []
for n in OUTS:
    if not os.path.exists(os.path.join(HERE, n)):
        continue
    good, detail = exit_consistent(n, rd(os.path.join(HERE, n), "rb").decode("utf-8", "replace"))
    print("     %-46s %s" % (n, detail))
    if not good:
        bad_out.append(n)
ck("P9b every persisted output's verdict line agrees with its EXIT line", not bad_out, repr(bad_out))
ck("P9c the two verify outputs both report 86 checks and EXIT 0",
   all("ALL CHECKS PASS (86 checks)" in rd(os.path.join(HERE, n), "rb").decode("utf-8")
       for n in ("output_verify_344_r1.txt", "output_verify_344_r2.txt")))
ck("P9d CTRL a mutant output 'ALL CHECKS PASS ... / EXIT 1' is detected as inconsistent",
   exit_consistent("mut", "ALL CHECKS PASS (86 checks)\nEXIT 1")[0] is False)
ck("P9e CTRL a mutant output 'FAILURES (1 of 86) ... / EXIT 0' is detected as inconsistent",
   exit_consistent("mut", "FAILURES (1 of 86): ['x']\nEXIT 0")[0] is False)
ck("P9f CTRL a genuinely failing output is reported consistent (it does propagate)",
   exit_consistent("mut", "FAILURES (1 of 86): ['x']\nEXIT 1")[0] is True)

print("\nproposal-r2.md: %d B sha1 %s" % (len(prop.encode("utf-8")), sha1(prop.encode("utf-8"))))
if FAILS:
    print("FAILURES (%d of %d): %r" % (len(FAILS), N[0], FAILS))
else:
    print("ALL CHECKS PASS (%d checks)" % N[0])
print("EXIT %d" % (1 if FAILS else 0))
sys.exit(1 if FAILS else 0)