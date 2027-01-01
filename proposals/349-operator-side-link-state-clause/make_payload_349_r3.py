# make_payload_349_r3.py -- proposal 349 ROUND 3 payload generator.
#
# Round 3 addresses the ONE MAJOR finding of review-r2.md: S4 stated the
# unboundedness of the degree-two homogeneous multiplier k^T M_1 k over the whole
# affine subclass without the hypothesis M_1 != 0.  That inference holds only for
# a nonzero multiplier, and the declared class includes affine dressings on the
# subvariety where M_1 = 0 (equivalently w Da antisymmetric, 6-parameter), where
# pi_1 and P_1 vanish identically and are bounded.  The fix carries the hypothesis
# at both locations exactly as review-r2.md's corrected snippet specifies.  The
# round-3 payload source is built from that snippet by mk_payload_349_r3.py, which
# SLICES the block out of review-r2.md and never retypes it.  No new physics and
# no new assumption: M_1 != 0 is the pack's own nzM1 > 0 at
# verify_349_r2.py L793-797.
#
# Convention follows proposals/348-.../make_payload_348_r2.py and
# make_payload_349_r1.py: pin PRE by sha1/length/CRLF, run the payload-kit
# self-test, pin the source, check source hygiene with one injected positive
# control per guard, normalize to CRLF, check backslash survival (item 144),
# run pk.check_payload, run package-specific guards each with its own injected
# positive control, run the bounded adjacent-duplication guard with a VARYING
# span, splice before the anchor, pin INS and POST with POST recomputed
# independently by slicing, and write the spliced file for the out-of-repo
# compile certificate.
#
# ROUND-2 ADDITIONS over r1 (all carried forward unchanged into r3):
#  (a) every REQ guard gets its own DELETION control (r1 carried one
#      representative teeth control): deleting every occurrence of a guard's
#      substring must make that guard fail, else the run aborts;
#  (b) a NEG group: seven phrases that were present in ROUND 1 and are the
#      subject of a review finding must now be ABSENT, each with an injected
#      control that fires when the round-1 wording is put back.  NEG is
#      searched on the whitespace-normalized view, so re-wrapping cannot hide
#      a regression;
#  (c) section 8 pins every round-2 artefact and the LIVE appH, proving round 3
#      edited nothing in place (MINOR 10 discipline).  Round 3 adds two REQ
#      guards and two NEG guards for review-r2.md MAJOR 1.
#
# Run from the repository root:
#   python -I proposals/349-operator-side-link-state-clause/make_payload_349_r3.py
# It writes ONLY inside the proposal folder.  It never writes chapters/ or bib/.

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

NFIRE = [0]
DEAD = []


def must_pass(name, fn):
    try:
        fn()
    except Exception as e:
        DEAD.append(name)
        print("MUST-PASS FAILED: %s -> %s" % (name, e))
        raise
    NFIRE[0] += 1
    print("MUST-PASS ok  : %s" % name)


def must_fire(name, fn):
    """fn must RAISE AssertionError; if it returns, the guard it tests is dead.

    A control that fires on a TypeError/ValueError from the CONTROL ITSELF is
    not a fire: it proves nothing about the guard.  Any non-AssertionError is
    therefore reported as a dead control and aborts the run.
    """
    try:
        fn()
    except AssertionError as e:
        NFIRE[0] += 1
        print("CTRL FIRED   : %s   (%s)" % (name, str(e)[:88]))
        return
    except Exception as e:
        DEAD.append(name)
        print("CTRL ERROR    : %s   <-- fired on %s, not on the guard: %s"
              % (name, type(e).__name__, str(e)[:88]))
        raise AssertionError("control errored instead of firing: " + name)
    DEAD.append(name)
    print("CTRL DEAD     : %s   <-- the guard did not fire" % name)
    raise AssertionError("dead control: " + name)


# ------------------------------------------------------------------ 0. kit selftest
print("== 0. payload-kit selftest ==")
pk.selftest()
print("kit selftest: OK")

# ------------------------------------------------------------------ 1. source pin
SRC_SHA1 = "d2157a941972b0d2395c44691fbd2f92b1ff2ea5"
SRC_LEN = 5987
SRC_LF = 102
SRC_PATH = os.path.join(HERE, "payload_src_349_r3.tex")
src = open(SRC_PATH, "rb").read()
assert pk.sha1(src) == SRC_SHA1 and len(src) == SRC_LEN and src.count(b"\n") == SRC_LF, \
    "source pin mismatch: %s %d B %d LF" % (pk.sha1(src), len(src), src.count(b"\n"))
print("\n== 1. source pin ==\n%s  %d B  %d LF  OK" % (SRC_SHA1, SRC_LEN, SRC_LF))

_LABS = set()
for _dp, _, _fs in os.walk(os.path.join(ROOT, "chapters")):
    for _f in _fs:
        if _f.endswith(".tex"):
            _LABS.update(re.findall(rb"\\label\{([^}]*)\}",
                                    open(os.path.join(_dp, _f), "rb").read()))


def check_src(s):
    """Source hygiene.  Every clause is the subject of an injected control below."""
    assert not s.startswith(b"\xef\xbb\xbf"), "payload source has a BOM"
    assert b"\r" not in s, "payload source must be LF-only before to_crlf_payload"
    assert not any(c < 9 or (13 < c < 32) for c in s), "control byte in source"
    assert not any(ln.endswith((b" ", b"\t")) for ln in s.split(b"\n")), \
        "trailing whitespace on a source line"
    assert b"\n\n\n" not in s, "payload source has a double blank line"
    assert all(c < 128 for c in s), "payload source is not ASCII"
    assert s.startswith(b"\\paragraph{"), "payload source does not start with \\paragraph{"
    assert s.rstrip(b"\n").endswith(b"PROGRAMME CONDITIONAL."), \
        "payload source does not end with the scoped status sentence"
    assert not re.search(rb"\\\([^)]*\n[^)]*?\\\)", s), "inline math split across lines"
    for m in re.finditer(rb"\\(?:ref|eqref|autoref)\{([^}]*)\}", s):
        assert m.group(1) in _LABS, "undefined \\ref target %r" % m.group(1)
    return True


print("== 1b. source hygiene guards + injected positive controls ==")
must_pass("source hygiene accepts the live source", lambda: check_src(src))


def _split_inline(b):
    """Insert a line break immediately before the closing \\) of the first
    inline math span, so the inline-split guard is the one that fires."""
    m = re.search(rb"\\\(([^)]{1,24})\\\)", b)
    assert m is not None, "no inline math span to split"
    return b[:m.end(1)] + b"\n" + b[m.end(1):]


INJ_SRC = {
    "bom": src.replace(b"\\paragraph", b"\xef\xbb\xbf\\paragraph", 1),
    "bare-lf": src.replace(b"\n", b"\r\n", 1),
    "control-byte": src.replace(b"\\paragraph{", b"\\paragraph{\x01", 1),
    "trailing-ws": src.replace(b"\n", b" \n", 1),
    "double-blank": src.replace(b"\n\n", b"\n\n\n", 1),
    "non-ascii": src.replace(b"obstruction", "obstructioné".encode("utf-8"), 1),
    "start": b"This is not a paragraph.\n" + src,
    "closer": src.replace(b"PROGRAMME CONDITIONAL.", b"PROGRAMME CONDITIONAL-ish."),
    "inline-split": _split_inline(src),
    "undefined-ref": src.replace(b"ass:dictionary", b"ass:no-such-label", 1),
}
dead_src = []
for name in sorted(INJ_SRC):
    try:
        check_src(INJ_SRC[name])
    except AssertionError:
        NFIRE[0] += 1
        print("CTRL FIRED   : src %s" % name)
        continue
    dead_src.append(name)
    print("CTRL DEAD     : src %s" % name)
assert not dead_src, "dead source hygiene control(s): %r" % dead_src


def src_ok(data):
    assert pk.sha1(data) == SRC_SHA1, "sha1 %s" % pk.sha1(data)
    assert len(data) == SRC_LEN, "%d B" % len(data)
    assert data.count(b"\n") == SRC_LF, "%d LF" % data.count(b"\n")
    return True


must_pass("source pin accepts the live source", lambda: src_ok(src))
must_fire("source pin rejects a one-byte perturbation",
          lambda: src_ok(src[:-1] + bytes([src[-1] ^ 0x01])))
must_fire("source pin rejects a truncation", lambda: src_ok(src[:-1]))

# ------------------------------------------------------------------ 2. PRE pin
PRE_SHA1 = "dcab5d3544d8f5c7686ae089a3576b635382bc44"
PRE_LEN = 1874194
PRE_CRLF = 11808
pre = pk.read("chapters/appH-microscopic-proofs.tex", sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(b"\r\n") == PRE_CRLF, "CRLF count %d" % pre.count(b"\r\n")
assert not pre.startswith(b"\xef\xbb\xbf"), "PRE has a BOM"
print("\n== 2. PRE pin ==\n%s  %d B  %d CRLF  OK" % (PRE_SHA1, PRE_LEN, PRE_CRLF))


def pin_ok(data):
    assert pk.sha1(data) == PRE_SHA1, "sha1 %s" % pk.sha1(data)
    assert len(data) == PRE_LEN, "%d B" % len(data)
    assert data.count(b"\r\n") == PRE_CRLF, "%d CRLF" % data.count(b"\r\n")
    return True


must_pass("PRE pin accepts the live appH", lambda: pin_ok(pre))
must_fire("PRE pin rejects a one-byte perturbation",
          lambda: pin_ok(pre[:-1] + bytes([pre[-1] ^ 0x01])))
must_fire("PRE pin rejects a truncation", lambda: pin_ok(pre[:-1]))

# ------------------------------------------------------------------ 3. anchor
ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")
ANCHOR_OFF, ANCHOR_LINE = 594713, 4492
_i = pre.index(ANCHOR)
assert pre.count(ANCHOR) == 1, "anchor occurs %d times" % pre.count(ANCHOR)
assert pre[_i - 4:_i] == b"\r\n\r\n", "anchor not preceded by a CRLF blank line"
assert _i == ANCHOR_OFF, "anchor offset %d (expected %d)" % (_i, ANCHOR_OFF)
assert pk.line_of(pre, _i) == ANCHOR_LINE, "anchor line %d" % pk.line_of(pre, _i)
print("\n== 3. anchor ==\noffset %d  line %d  count 1  preceded by a blank line  OK"
      % (_i, ANCHOR_LINE))


def anchor_ok(p):
    assert p.count(ANCHOR) == 1, "anchor occurs %d times" % p.count(ANCHOR)
    j = p.index(ANCHOR)
    assert p[j - 4:j] == b"\r\n\r\n", "anchor not preceded by a blank line"
    assert j == ANCHOR_OFF, "offset %d" % j
    assert pk.line_of(p, j) == ANCHOR_LINE, "line %d" % pk.line_of(p, j)
    return True


must_pass("anchor pin accepts the live PRE", lambda: anchor_ok(pre))
must_fire("anchor pin rejects a doubled anchor", lambda: anchor_ok(pre + ANCHOR))
must_fire("anchor pin rejects a one-byte deletion elsewhere",
          lambda: anchor_ok(pre[:100] + pre[101:]))


def single_line_ambiguous():
    n = pre.count(b"\\paragraph{Missing step.}")
    assert n > 1, "single-line form occurs %d times (expected >1)" % n
    return True


must_pass("the two-line anchor is necessary: the one-line form is ambiguous",
          lambda: single_line_ambiguous())

# ------------------------------------------------------------------ 4. payload bytes
INS_SHA1 = "35d724dfd8d13ebd42eecefef35e5cabd86dcbec"
INS_LEN = 6093
INS_CRLF = 104
payload = pk.to_crlf_payload(src)
assert pk.sha1(payload) == INS_SHA1 and len(payload) == INS_LEN \
    and payload.count(b"\r\n") == INS_CRLF, \
    "INS pin mismatch: %s %d B %d CRLF" % (pk.sha1(payload), len(payload),
                                           payload.count(b"\r\n"))
assert payload.endswith(b"\r\n\r\n"), "payload must end CRLF CRLF"
assert pk.escape_survival(src, payload) == {}, "escape survival failed"
print("\n== 4. payload bytes ==\n%s  %d B  %d CRLF  escape survival OK"
      % (INS_SHA1, INS_LEN, INS_CRLF))


def surv_ok(a, b_):
    assert pk.escape_survival(a, b_) == {}, \
        "escape survival %r" % pk.escape_survival(a, b_)
    return True


must_pass("escape survival accepts the normalization", lambda: surv_ok(src, payload))
must_fire("escape survival rejects an eaten backslash",
          lambda: surv_ok(src, payload.replace(b"\\theta_0", b"theta_0", 1)))
# NOTE: a DOUBLED backslash is NOT a valid control for this guard.  The token
# regex is rb'\\\\[A-Za-z]+', so the bytes \\phi tokenize to \phi -- the same
# multiset -- and the guard is idempotent under doubling.  The substitutions
# below are the live ones.
must_fire("escape survival rejects a substituted command",
          lambda: surv_ok(src, payload.replace(b"\\phi", b"\\psi", 1)))
must_fire("escape survival rejects a dropped command",
          lambda: surv_ok(src, payload.replace(b"\\phi", b"", 1)))


def ins_ok(p):
    assert pk.sha1(p) == INS_SHA1, "sha1 %s" % pk.sha1(p)
    assert len(p) == INS_LEN, "%d B" % len(p)
    assert p.count(b"\r\n") == INS_CRLF, "%d CRLF" % p.count(b"\r\n")
    return True


must_pass("INS pin accepts the payload", lambda: ins_ok(payload))
must_fire("INS pin rejects a one-byte perturbation",
          lambda: ins_ok(payload[:-1] + bytes([payload[-1] ^ 0x01])))

# ------------------------------------------------------------------ 5. kit guards
print("\n== 5. kit guards (check_payload, with its own positive controls) ==")
# ROUND 2: closer_token follows MINOR 7 -- the closer names the paragraph type,
# matching the seven existing closers in the Problem A section (appH L3779,
# L3840, L3883, L3924, L4149, L4363, L4489).
cfg = pk.GuardConfig(closer=b"completion PROGRAMME CONDITIONAL.\r\n\r\n",
                     closer_token=b"operator-side paragraph leaves Problem~A OPEN")
pk.check_payload(payload, cfg)
print("kit check_payload: CLEAN")


def kit_rejects(name, mut):
    """Returns normally (=> must_fire reports DEAD) iff the kit ACCEPTS the
    mutation; raises iff the kit's guard fires on it."""
    def f():
        try:
            pk.check_payload(mut, cfg)
        except Exception as e:
            raise AssertionError("kit fired on the %s mutation: %s" % (name, str(e)[:60]))
    return f


must_fire("kit guard: payload not ending in the closer",
          kit_rejects("closer", payload.replace(b"PROGRAMME CONDITIONAL.", b"END.")))
must_fire("kit guard: an undefined label",
          kit_rejects("label", payload.replace(b"ass:dictionary", b"ass:nope", 1)))
must_fire("kit guard: process language",
          kit_rejects("process", payload.replace(b"This paragraph supplies",
                                                 b"As proposed above we supply", 1)))
must_fire("kit guard: the named-paragraph closer token occurs exactly once",
          kit_rejects("closer-count", payload.replace(
              b"operator-side paragraph leaves Problem~A OPEN",
              b"operator-side paragraph leaves Problem~A OPEN x "
              b"operator-side paragraph leaves Problem~A OPEN", 1)))

# ------------------------------------------------------------------ 6. package guards
print("\n== 6. package-specific guards ==")
PL = payload.replace(b"\r\n", b"\n")


def _norm(b):
    """Collapse every whitespace run to one space, so a guard phrase matches
    regardless of how the payload source wraps the line.  Both sides are
    normalized; the guard is then a statement about the text, not the wrap."""
    return re.sub(rb"\s+", b" ", b)


# REQ: phrases that MUST be present.  Each gets a deletion control in 6a.
REQ = [
    # --- the declared class.  MAJOR 1: the scalar reduction is stated as a
    # --- HYPOTHESIS of this paragraph and described, not pointed at a corpus
    # --- record.  MINOR 1: "Four statements are new." is DELETED (see NEG).
    ("class:constant-theta0", b"constant-\\(\\theta_0\\) Darboux class"),
    ("class:euclidean", b"Euclidean section"),
    ("class:weights-xi", b"weights \\(w\\) and \\(\\xi=1\\)"),
    ("class:degree-at-most-two", b"degree at most two"),
    ("class:scalar-reduction-described",
     b"the reduction of the label-indexed operators recorded above to a single "
     b"scalar field, with that index frozen at a fixed value"),
    ("class:zero-mode", b"Fourier transform vanishes at the origin"),
    # --- S1
    ("s1:moyal-truncation-a",
     b"[a^l,\\phi]_\\star=\\mathrm i\\,\\theta_0^{mn}(\\partial_ma^l)(\\partial_n\\phi)"),
    ("s1:moyal-truncation-y",
     b"[y^l,\\phi]_\\star=\\mathrm i\\,\\theta_0^{ln}\\partial_n\\phi"),
    ("s1:whole-symbol-algebra", b"the second on the whole symbol algebra"),
    ("s1:even-cancel-odd-double", b"even Moyal orders cancel in a"),
    ("s1:fails-at-cubic", b"truncation fails at cubic degree"),
    ("s1:ad-constant-coefficient", b"constant-coefficient first-order operator"),
    ("s1:P0-constant", b"constant-coefficient second-order differential operator"),
    # MINOR 2: "exactly second-order" disambiguated, and the 348 family scoping
    # carried (348 review-r2 L67/L92 accepted the analogous descriptor only
    # because that payload scoped it).
    ("s1:no-higher-order", b"with no higher order appearing over the declared class"),
    ("s1:checked-family-scoping",
     b"on the checked family the coefficients of \\(P_1\\) are affine in \\(y\\) "
     b"and those of \\(P_2\\) at most quadratic in \\(y\\)"),
    # --- S2
    ("s2:Dv-constant-coefficient", b"constant-coefficient second-order operator"),
    ("s2:lemmaA", b"P_1\\phi_t=\\bigl(P_1\\phi+t\\,D_v\\phi\\bigr)_t"),
    ("s2:shift-required", b"must be shifted together with"),
    ("s2:unshifted-false", b"is false whenever"),
    ("s2:triangle-only", b"no inequality beyond the triangle"),
    ("s2:concentration-ineq",
     b"\\|P_1\\phi_t\\|\\ \\ge\\ t\\,\\|D_v\\phi\\|-\\|P_1\\phi\\|"),
    ("s2:unbounded", b"unbounded on \\(L^2\\) whenever"),
    ("s2:derived-not-measured", b"derived rather than measured"),
    # --- S3
    ("s3:composition-not-P1", b"sits on the composition, not on"),
    ("s3:1-over-L-y-independent", b"which is \\(y\\)-independent"),
    ("s3:commutes-with-translation", b"commutes with translation"),
    ("s3:lemmaB", b"T_1\\phi_t=\\bigl(T_1\\phi+t\\,P_0^{-1}D_v\\phi\\bigr)_t"),
    # MINOR 5: the identity is an L^2 identity, with the vanishing-integral step
    # that makes it one.
    ("s3:identity-in-L2", b"the identity holds in \\(L^2\\), not merely formally"),
    ("s3:vanishing-integral",
     b"the integrals of \\(P_1\\phi\\) and of \\(D_v\\phi\\) both vanish"),
    ("s3:square-integrable",
     b"so \\(1/L\\) applied to either is square integrable near \\(k=0\\) in "
     b"four dimensions"),
    # MAJOR 3: the hypothesis carried at the headline, and the affine subclass
    # named as the case where it fails.
    ("s3:zero-mode-subspace-hypothesis",
     b"\\(T_1\\) is unbounded on the zero-mode subspace whenever \\(D_v\\phi\\ne0\\)"),
    ("s3:affine-Dv-vanishes",
     b"on the affine subclass \\(D_v\\) vanishes identically and \\(T_1\\) is "
     b"bounded, as the fourth statement records"),
    ("s3:freezes-denominator", b"freezes the denominator"),
    ("s3:relative-bound-hypothesis", b"grows without bound whenever \\(D_v\\phi\\ne0\\)"),
    ("s3:finite-relative-bound", b"finite relative bound"),
    ("s3:analytic-perturbation", b"analytic perturbation theory about"),
    ("s3:this-decomposition", b"unavailable for this"),
    ("s3:P2-order-t-squared",
     b"P_2\\phi_t=\\bigl(P_2\\phi+t\\,D_v^{(2)}\\phi+\\tfrac{t^{2}}{2}\\,Q_{vv}\\phi\\bigr)_t"),
    # MINOR 3: D_v^(2) and Q_vv DEFINED in the payload, not only in the pack.
    ("s3:Dv2-defined",
     b"where \\(D_v^{(2)}\\) is the operator \\(D_v\\) built from the "
     b"coefficients of \\(P_2\\)"),
    ("s3:Qvv-defined",
     b"\\(Q_{vv}=\\sum_{bn}(\\partial_v^{2}q^{(2)}_{bn})\\,\\partial_b\\partial_n\\)"),
    ("s3:Qvv-phi-nonzero", b"whenever \\(Q_{vv}\\phi\\ne0\\)"),
    ("s3:neumann-fails", b"Neumann criterion fails for every"),
    # MINOR 4 (optional, taken): the sufficient-not-necessary cross-reference,
    # so a failed criterion is not read as a divergence statement.
    ("s3:sufficient-not-necessary",
     b"that criterion being sufficient and not necessary, so its failure is not "
     b"a divergence statement"),
    # --- S4
    ("s4:affine-separates", b"affine subclass separates the two conclusions"),
    ("s4:P1-unbounded-affine", b"degree-two homogeneous multiplier"),
    ("s4:T1-scale-invariant", b"scale-invariant multiplier"),
    # MINOR 6: P_2 is constant-coefficient on the affine subclass, so Q_vv
    # vanishes there and S3's fourth statement does not conflict with S4.
    ("s4:Qvv-vanishes-affine",
     b"\\(P_2\\) is constant-coefficient so \\(Q_{vv}\\) vanishes identically"),
    ("s4:criterion-available", b"is available"),
    ("s4:neither-nor", b"neither follows from nor implies"),
    # MAJOR 2: WHICH ratio growth is meant, and what the five measured
    # points do and do not witness.  The round-2 draft said "carry neither
    # direction of the unboundedness inference", which is ambiguous at
    # exactly the location MAJOR 2 flagged: review-r1.md records that
    # unbounded ratio growth DOES entail unboundedness, and the payload
    # derives that direction two paragraphs earlier at the concentration
    # step.  The subject must therefore be the five POINTS, not the
    # inference.  Round 2 adopts the gatekeeper's recommended wording and
    # keeps the one additive clause the recommendation did not carry; the
    # draft phrasing is BANned below so it cannot return.
    ("s4:five-measured-ratios",
     b"The five measured ratios recorded in the obstruction paragraph above"),
    ("s4:y-dependence-witnessed", b"witness the \\(y\\)-dependence of the"),
    ("s4:not-witnessing-unboundedness",
     b"coefficients without witnessing unboundedness"),
    ("s4:five-points-not-limit", b"five points are not a recorded limit"),
    ("s4:affine-constant-ratio-unbounded",
     b"on the affine subclass the ratio is constant while \\(P_1\\) is unbounded"),
    ("s4:concentration-supplies", b"supplied by the concentration step above"),
    # ROUND-3 (review-r2.md MAJOR 1): the hypothesis M_1 != 0 is carried at BOTH
    # locations inside S4.  "Degree-two homogeneous multiplier implies unbounded"
    # holds only for a NONZERO multiplier, and the declared class includes affine
    # dressings on the subvariety where M_1 = 0, where pi_1 and P_1 vanish
    # identically and are bounded.  The pack's own check G2 already asserts
    # nzM1 > 0, so this aligns the payload with the hypothesis it proves.
    ("s4:separates-on-M1-nonzero-members",
     b"on its members with \\(M_1\\ne0\\)"),
    ("s4:ratio-unbounded-when-M1-nonzero",
     b"is unbounded whenever \\(M_1\\ne0\\)"),
    # --- denials and status
    ("den:ass-not-derived", b"They do not derive"),
    ("den:ass-dictionary-ref", b"Assumption~\\ref{ass:dictionary}"),
    ("den:rhoD-ref", b"Definition~\\ref{def:rhoD}"),
    ("den:K0-inclusion", b"algebraic inclusion generated by"),
    ("den:identification", b"identification sub-problem"),
    ("den:centre", b"not extend the centre"),
    ("den:lorentzian", b"no Lorentzian section is treated"),
    ("den:rules-out-one-route", b"rules out one route"),
    ("den:relaxation-open", b"remains open"),
    ("den:class-restated", b"on that scalar reduction"),
    # MINOR 7: the closer names the paragraph type and restates the ledger
    # verbatim in all three components.
    ("status:operator-side-paragraph",
     b"This operator-side paragraph leaves Problem~A OPEN, CRITICAL PATH for the "
     b"matrix-derived label, and its completion PROGRAMME CONDITIONAL."),
    ("status:programme-conditional", b"completion PROGRAMME CONDITIONAL"),
]

# NEG: phrases that were present in ROUND 1 and are the subject of a review
# finding.  They must now be ABSENT.  Searched on the normalized view so that
# re-wrapping cannot hide a regression.  Each gets an injected control in 6b
# that puts the round-1 wording back and must FIRE.
# (name, regex searched on the whitespace-normalized view, round-1 wording
# to inject).  A regex that must match a literal TeX backslash carries three
# backslashes, so the engine reads an escaped backslash followed by an
# escaped parenthesis; see the docstring of patch_349_r2_neg.py for the
# vacuous-guard defect this repairs.
NEG = [
    ("neg:four-statements-are-new",
     rb"Four statements are new", b"Four statements are new."),
    ("neg:scalar-reduction-used-above",
     rb"scalar reduction of the label index used above",
     b"the scalar reduction of the label index used above"),
    ("neg:scalar-reduction-short",
     rb"on the scalar reduction of the label index",
     b"on the scalar reduction of the label index"),
    ("neg:T1-unbounded-unqualified",
     rb"and \\\(T_1\\\) is unbounded on the zero-mode subspace\. Moreover",
     b"and \(T_1\) is unbounded on the zero-mode subspace. Moreover"),
    ("neg:no-relative-bound-unqualified",
     rb"grows without bound: \\\(P_1\\\) admits no",
     b"grows without bound: \(P_1\) admits no"),
    ("neg:ratio-growth-mislabel",
     rb"the ratio growth recorded above is a \\\(y\\\)-dependence diagnostic rather than",
     b"the ratio growth recorded above is a \(y\)-dependence diagnostic rather than"),
    ("neg:exactly-second-order",
     rb"exactly second-order differential", b"exactly second-order differential"),
    # ROUND-3: review-r2.md MAJOR 1.  The round-2 S4 wording asserted
    # unboundedness over the WHOLE affine subclass.  Both unqualified forms must
    # stay absent.  The regexes are deliberately backslash-free (a literal dot is
    # [.]) so that no escape can install a dead guard while its control passes;
    # mk_gen_349_r3.py tests each against both payload versions before writing.
    ("neg:s4-separates-unqualified",
     rb"conclusions recorded above[.] There",
     b"conclusions recorded above. There"),
    ("neg:s4-ratio-unbounded-unqualified",
     rb"is unbounded[.] The unboundedness",
     b"is unbounded. The unboundedness"),
]

BAN = [
    ("ban:packet", rb"packet"),
    ("ban:pursu", rb"pursu"),
    ("ban:correction-term", rb"correction term"),
    ("ban:new-label", rb"\\label\{"),
    ("ban:cite", rb"\\cite\{"),
    ("ban:ass-derived-claim", rb"[Aa]ssumption~\\ref\{ass:dictionary\} is derived"),
    ("ban:problem-A-solved", rb"Problem~A is (?:solved|closed|complete|derived)"),
    ("ban:process-as-proposed", rb"[Aa]s proposed"),
    ("ban:process-researcher", rb"researcher"),
    ("ban:always", rb"\balways\b"),
    ("ban:never", rb"\bnever\b"),
    ("ban:trivial", rb"\btrivial(?:ly)?\b"),
    ("ban:obvious", rb"\bobvious(?:ly)?\b"),
    ("ban:novel", rb"\bnovel\b"),
    ("ban:remarkable", rb"\bremarkable\b"),
    ("ban:breakthrough", rb"\bbreakthrough\b"),
    ("ban:hardcode-chapter", rb"Chapter~\d"),
    ("ban:348-misstatement-degree-one", rb"a polynomial of degree one in"),
    ("ban:348-misstatement-linear-grow", rb"grow linearly in"),
    # ROUND-2 additions: the round-1 defects must not return in any wording.
    ("ban:label-index-used-above", rb"label index used above"),
    ("ban:diagnostic-mislabel", rb"diagnostic rather than an"),
    # the round-2 DRAFT phrasing, not a round-1 phrase: see the
    # MAJOR-2 comment above the REQ list.
    ("ban:both-directions-ambiguous",
     rb"carry neither direction of the unboundedness inference"),
]

_LIT_BAN = {
    rb"packet": b"packet",
    rb"pursu": b"pursue",
    rb"correction term": b"correction term",
    rb"\\label\{": b"\\label{sec:fake-349}",
    rb"\\cite\{": b"\\cite{Kato1966}",
    rb"[Aa]ssumption~\\ref\{ass:dictionary\} is derived":
        b"Assumption~\\ref{ass:dictionary} is derived",
    rb"Problem~A is (?:solved|closed|complete|derived)": b"Problem~A is solved",
    rb"[Aa]s proposed": b"As proposed above",
    rb"researcher": b"the researcher",
    rb"\balways\b": b"always",
    rb"\bnever\b": b"never",
    rb"\btrivial(?:ly)?\b": b"trivial",
    rb"\bobvious(?:ly)?\b": b"obvious",
    rb"\bnovel\b": b"novel",
    rb"\bremarkable\b": b"remarkable",
    rb"\bbreakthrough\b": b"breakthrough",
    rb"Chapter~\d": b"Chapter~7",
    rb"a polynomial of degree one in": b"a polynomial of degree one in",
    rb"grow linearly in": b"grow linearly in",
    rb"label index used above": b"label index used above",
    rb"diagnostic rather than an": b"diagnostic rather than an",
    rb"carry neither direction of the unboundedness inference":
        b"carry neither direction of the unboundedness inference",
}


def extra_guards(p):
    """Return the list of failing guard names (REQ present, NEG absent, BAN absent)."""
    v = _norm(p)
    bad = []
    for name, sub in REQ:
        if _norm(sub) not in v:
            bad.append(name)
    for name, rx, _lit in NEG:
        if re.search(rx, v, re.IGNORECASE):
            bad.append(name)
    for name, rx in BAN:
        if re.search(rx, v, re.IGNORECASE):
            bad.append(name)
    return bad


bad = extra_guards(payload)
print("extra guards: " + ("CLEAN" if not bad else repr(bad)))
assert not bad, "package guards failed: %r" % bad

# ------------------------------------------------------------------ 6a. REQ teeth
print("\n== 6a. REQ deletion controls (one per guard) ==")
dead_req = []
for name, sub in REQ:
    n = _norm(sub)
    if n not in _norm(PL):
        dead_req.append((name, "normalized substring absent from the payload"))
        print("ECTRL-REQ DEAD  %s  (substring absent)" % name)
        continue
    mut = _norm(PL).replace(n, b"")
    if name in extra_guards(mut):
        NFIRE[0] += 1
        print("ECTRL-REQ FIRED %s" % name)
    else:
        dead_req.append((name, "deletion did not fail the guard"))
        print("ECTRL-REQ DEAD  %s  (deletion did not fail the guard)" % name)
assert not dead_req, "dead REQ deletion control(s): %r" % dead_req
print("REQ deletion controls: %d/%d fired" % (len(REQ), len(REQ)))

# ------------------------------------------------------------------ 6b. NEG/BAN teeth
print("\n== 6b. NEG and BAN injected controls ==")
assert PL.endswith(b"\n\n")
INJ = {}
for name, rx, LIT in NEG:
    INJ[name] = (PL.rstrip(b"\n") + b"\n" + LIT + b"\n\n").replace(b"\n", b"\r\n")
for name, rx in BAN:
    m = re.search(rx, PL, re.IGNORECASE)
    if m is not None:
        # the pattern is already present: duplicate the matched span in place
        INJ[name] = (PL[:m.start()] + m.group(0) + PL[m.start():]).replace(b"\n", b"\r\n")
    else:
        LIT = _LIT_BAN.get(rx)
        assert LIT is not None, "no injection literal for ban guard " + name
        INJ[name] = (PL.rstrip(b"\n") + b"\n" + LIT + b"\n\n").replace(b"\n", b"\r\n")
dead = []
for name in sorted(INJ):
    fired = name in extra_guards(INJ[name])
    if not fired:
        dead.append(name)
    NFIRE[0] += 1
    print("ECTRL-%s %s" % ("FIRED" if fired else "DEAD ", name))
assert not dead, "dead package control(s): %r" % dead
assert set(INJ) == {n for n, _, _ in NEG} | {n for n, _ in BAN}, \
    "INJ does not cover exactly the NEG and ban guards"
print("package guards: %d (%d req + %d neg + %d ban), injected controls fired: %d"
      % (len(REQ) + len(NEG) + len(BAN), len(REQ), len(NEG), len(BAN), len(INJ)))

# ------------------------------------------------------------------ 6c. duplication guard
print("\n== bounded adjacent-duplication guard (varying span) ==")


def adjacent_dup(p, lmin=8, lmax=512):
    n = len(p)
    for i in range(n - 2 * lmin + 1):
        ci = p[i]
        dmax = min(lmax, (n - i) // 2)
        for d in range(lmin, dmax + 1):
            if p[i + d] == ci and p[i:i + d] == p[i + d:i + 2 * d]:
                return (i, d)
    return None


def adjacent_dup_fixed(p, L=8):
    """The WRONG guard: a fixed span misses a doubling of a longer span."""
    n = len(p)
    for i in range(n - 2 * L + 1):
        if p[i:i + L] == p[i + L:i + 2 * L]:
            return (i, L)
    return None


hit = adjacent_dup(payload)
print("clean payload: adjacent doubled substring >= 8 bytes: %s"
      % ("NONE" if hit is None else hit))
assert hit is None, "the live payload contains an adjacent duplication at %r" % (hit,)
assert adjacent_dup_fixed(payload) is None


def doubling(off, ln):
    s = payload[off:off + ln]
    return payload[:off] + s + s + payload[off + ln:]


off = payload.index(b"operator-norm")
for tag, ln in (("33-byte live span", 33), ("length-lmin 8-byte boundary", 8),
                ("512-byte span", min(512, len(payload) - off))):
    corrupt = doubling(off, ln)

    def f(c=corrupt, t=tag):
        w = adjacent_dup(c)
        assert w is not None, "a %s doubling was NOT caught" % t
        raise AssertionError("caught %r" % (w,))
    must_fire("duplication: the %s doubling is caught" % tag, f)

fix = adjacent_dup_fixed(doubling(off, 33))
print("  fixed-length-8 variant on the same 33-byte corruption: %s "
      "(documents why the span length varies)"
      % ("caught" if fix else "MISSED"))
assert fix is None, "the fixed-length-8 control was expected to MISS; corruption shape changed"


def no_false_pos():
    w = adjacent_dup(payload[:64] + payload[64:] + payload[:64])
    assert w is None, "FALSE POSITIVE on a non-adjacent repetition: %r" % (w,)


must_pass("no false positive: a non-adjacent repetition of the head is not flagged",
          no_false_pos)

# ------------------------------------------------------------------ 7. splice
print("\n== 7. splice ==")
POST_SHA1 = "09101be1b23e84a354baa252f0316096b93979b5"
POST_LEN = 1880287
POST_CRLF = 11912
POST_ANCHOR_LINE = 4596
POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST = 4492, 4595
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
assert len(post) == len(pre) + len(payload), \
    "POST %d != PRE %d + INS %d" % (len(post), len(pre), len(payload))
assert post.count(payload) == 1 and post.count(ANCHOR) == 1
assert post[:ANCHOR_OFF] == pre[:ANCHOR_OFF], "PRE prefix moved"
_ia = pre.index(ANCHOR)
alt = pre[:_ia] + payload + ANCHOR + pre[_ia + len(ANCHOR):]
assert alt == post, "slice-recomputed POST differs from splice_before output"
print("POST arithmetic: %d + %d = %d  OK; slice-recomputed POST identical"
      % (len(pre), len(payload), len(post)))
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN \
    and post.count(b"\r\n") == POST_CRLF, "POST pin mismatch"
assert pk.line_of(post, post.index(ANCHOR)) == POST_ANCHOR_LINE, "POST anchor line"
assert pk.line_of(post, post.index(payload)) == POST_PAYLOAD_FIRST, "payload first line"
assert pk.line_of(post, post.index(payload)) + payload.count(b"\n") - 1 \
    == POST_PAYLOAD_LAST, "payload last line"
print("POST pin OK (%s, %d B, %d CRLF); payload at POST lines %d-%d, anchor at POST line %d"
      % (POST_SHA1, POST_LEN, POST_CRLF, POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST,
         POST_ANCHOR_LINE))


def post_ok(p):
    assert pk.sha1(p) == POST_SHA1, "sha1 %s" % pk.sha1(p)
    assert len(p) == POST_LEN, "%d B" % len(p)
    assert p.count(b"\r\n") == POST_CRLF, "%d CRLF" % p.count(b"\r\n")
    return True


must_pass("POST pin accepts the spliced file", lambda: post_ok(post))
must_fire("POST pin rejects a one-byte perturbation",
          lambda: post_ok(post[:-1] + bytes([post[-1] ^ 0x01])))
must_fire("POST pin rejects a truncation", lambda: post_ok(post[:-1]))
must_fire("splice control: payload not ending in CRLF CRLF",
          lambda: pk.splice_before(pre, ANCHOR, payload.rstrip(b"\r\n")))
must_fire("splice control: payload already present in PRE",
          lambda: pk.splice_before(pre + payload, ANCHOR, payload))
must_fire("splice control: anchor absent",
          lambda: pk.splice_before(pre.replace(ANCHOR, b"", 1), ANCHOR, payload))
must_fire("splice control: anchor occurring twice",
          lambda: pk.splice_before(pre + ANCHOR, ANCHOR, payload))

# ------------------------------------------------------------------ 8. round-2 regression
# MINOR 10 discipline: round 3 creates new r3 files and edits NOTHING in place,
# so every round-2 artefact and the LIVE appH must be unchanged bytes.
# (Round-1 artefacts were pinned unchanged by the round-2 generator and are
#  not re-pinned here: round 3 writes only files named *_r3*.)
R2 = [("payload_src_349_r2.tex", "1578b8a6d30bd450ba3282d01826ad19cd082b03", 5933),
      ("payload_src_349_r2.tex.v1.bak", "96f9c49fd9ff186415888394fea9f9413625b3cb", 5959),
      ("make_payload_349_r2.py", "8271a0bccacafe204f6f88cc81811ed7d8b6b7b8", 35284),
      ("verify_349_r2.py", "75d0918d4dffaef5121236b955ed74fe0db9a828", 63031),
      ("make_verify_349_r2.py", "71a212fb0bc283c0d1968dfb4c36ea930015301c", 9410),
      ("groupN_349_r2.py", "28a6268f89730dcbee9556887cdc793e38947af3", 21231),
      ("fix_major2.py", "46f002331631709377329affe791328e7ab5275f", 16166),
      ("patch_349_r2_neg.py", "253239a0729e848b3f5630296740c4028cb1c847", 12313),
      ("diag_349_e5.py", "25689a0ebc871d21b586d17787e3362f55859784", 8865),
      ("proposal-r2.md", "7a70b6d38652ebf34276f3fd8861d7523008fd8d", 76274),
      ("review-r2.md", "6e0030918fed8a802bfd14f8f31ae5b8fa7a6681", 46724),
      ("appH-spliced-349-r2.tex", "a554e2d283fdae93faeba04b584f90852510503b", 1880233)]
print("\n== 8. round-2 artefacts and the LIVE appH unchanged (nothing edited in place) ==")
for fn, sh, ln in R2:
    d = open(os.path.join(HERE, fn), "rb").read()
    assert pk.sha1(d) == sh and len(d) == ln, \
        "round-2 artefact %s MOVED: %s %d B" % (fn, pk.sha1(d), len(d))
    NFIRE[0] += 1
    print("R2-PIN ok  : %-32s %s %d B" % (fn, sh[:12], ln))
appH_now = open(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex"), "rb").read()
assert pk.sha1(appH_now) == PRE_SHA1 and len(appH_now) == PRE_LEN, \
    "LIVE appH MOVED: %s %d B" % (pk.sha1(appH_now), len(appH_now))
NFIRE[0] += 1
print("LIVE appH untouched: %s  %d B  %d CRLF"
      % (pk.sha1(appH_now), len(appH_now), appH_now.count(b"\r\n")))

out = os.path.join(HERE, "appH-spliced-349-r3.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B, sha1 %s)" % (out, len(post), pk.sha1(post)))

print("\ngenerator controls fired : %d" % NFIRE[0])
print("generator controls dead  : %d %s" % (len(DEAD), DEAD if DEAD else ""))
assert not DEAD, "dead generator control(s): %r" % DEAD
print("\nGENERATOR PASS")