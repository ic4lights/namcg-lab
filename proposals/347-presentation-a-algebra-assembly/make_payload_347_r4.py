# make_payload_347_r4.py -- proposal 347-presentation-a-algebra-assembly, round 4
#
# Builds the round-4 payload for chapters/appH-microscopic-proofs.tex.
#
# Round 4 applies review-r3 finding R1 and adds NO new physics, NO new
# assumption and NO new vocabulary.  ONE payload-text change:
#
#   R1 (minor, orchestrator ruling: option (a)).  Payload r3 L84 read
#     "For a cutoff \(\chi\) equal to one on the relabelled region,"
#   and r3 L86-88 displayed  [M_\chi,\mathsf{\Pi}_k]=i\,\partial_k\chi  for the
#   TILTED lift \mathsf{\Pi}_a=-i\mathsf{T}_a with
#   \mathsf{T}_a=\partial_a+(\partial_a\Gamma_\epsilon)\partial_s  (r3 L28).
#   For a chi that depends on the fibre coordinate s the displayed identity is
#   false: the exact defect is
#     [M_\chi,\mathsf{\Pi}_a] = i\,\mathsf{T}_a\chi
#                            = i\,(\partial_a\chi
#                               + (\partial_a\Gamma_\epsilon)(\partial_s\chi)),
#   so the residual against i\,\partial_a\chi is the tilt term
#   i\,(\partial_a\Gamma_\epsilon)(\partial_s\chi).  Review-r3 offered two
#   repairs; the ruling takes option (a), the L84 clause:
#
#     L84 becomes two lines,
#       "For a cutoff \(\chi\), a function of the slice-transverse coordinates only,"
#       "equal to one on the relabelled region,"
#
#   Option (b) -- making L86 name a different, untilted operator -- is REJECTED
#   by the ruling: it would make the displayed operator differ from the one
#   declared at r3 L17/L30, recreating the symbol ambiguity that NEW-1 and
#   review-r2 finding m2 closed.  Option (a) keeps \mathsf{\Pi}_a=-i\mathsf{T}_a
#   as the single declared lifted momentum and uses the payload's OWN defined
#   term: r3 L27 already introduces "the slice-transverse coordinates \(z\)".
#   The clause adds no new symbol and no new vocabulary; the word "fibre", which
#   the payload never uses (0 occurrences in r3 and in r4), is now banned by a
#   guard (ban-fibre).
#
#   Nothing else in the payload changes.  r3 L89 ("the density term cancelling
#   because it is a multiplication") is left byte-identical per the ruling; the
#   tilt term's vanishing is now carried by the L84 clause, and verify_347_r4.py
#   group G3t checks that the clause is exactly what makes the display true.
#
# Because the payload text changes, INS and POST are re-pinned in this script
# (PRE itself is unchanged: proposal 347 is NOT integrated).
#
#   * pins PRE by sha1 and length (1859491 B, sha1 c83805d5..., 11571 CRLF);
#   * runs the payload-kit self-test (every kit guard + injected positive control);
#   * pins the round-3 source, asserts the round-4 source differs from it by
#     EXACTLY ONE hunk of the measured size, checks source hygiene, normalizes to
#     CRLF and checks the backslash-survival multiset (item-144 escape-eating);
#   * runs check_payload with the kit's positive controls (they must all FIRE);
#   * runs the PACKAGE-SPECIFIC guards the kit does not have (47: the round-3 set
#     of 43 unchanged, plus four round-4 guards pinning the R1 clause, banning
#     the r3 unqualified form, pinning the displayed commutator, and banning the
#     new vocabulary word "fibre"), each with its own injected positive control;
#   * splices before the unique two-line "Missing step." anchor, pins INS and
#     POST, and writes the spliced file for the out-of-repo compile certificate.
#
# Run from the repository root:
#   python -I proposals/347-presentation-a-algebra-assembly/make_payload_347_r4.py
import collections
import hashlib
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

HERE = os.path.join(ROOT, "proposals", "347-presentation-a-algebra-assembly")
PRE_SHA1 = "c83805d5152d5c2c58ecc1c6548cef8b57923af5"
PRE_LEN = 1859491
PRE_CRLF = 11571
REL = "chapters/appH-microscopic-proofs.tex"
ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")
ANCHOR_OFF, ANCHOR_LINE = 580010, 4255

# round-4 pins, MEASURED by this script's own computation and re-asserted below
R3_SHA1 = "9da332c8a05bc43baab6e3f60902fdf49fcf62e9"
R3_LEN = 6899
SRC_SHA1 = "1a96cd84eb9f8d678723ed63e91c089e0d611698"
SRC_LEN = 6953
INS_SHA1 = "14f93d1bb17fc27790f3c3d3697327b3ba61ef4a"
INS_LEN = 7065
INS_CRLF = 111
POST_SHA1 = "79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3"
POST_LEN = 1866556
POST_CRLF = 11682
POST_ANCHOR_LINE = 4366
POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST = 4255, 4365

DEAD = []
NFIRE = [0]


def must_pass(name, fn):
    fn()
    print("  [BASELINE OK] %s" % name)


def must_fire(name, fn):
    """The generator-level control: fn must raise, else the guard it exercises is dead."""
    try:
        fn()
    except Exception as ex:
        NFIRE[0] += 1
        print("  [CTRL FIRED] %s   (%s: %s)" % (name, type(ex).__name__, str(ex)[:70]))
        return
    DEAD.append(name)
    print("  [CTRL DEAD] %s   -- guard did not fire" % name)


# ------------------------------------------------------------------ 0. kit selftest
print("== kit selftest ==")
pk.selftest()

# ------------------------------------------------------------------ 1. source
SRC = os.path.join(HERE, "payload_src_347_r4.tex")
src = open(SRC, "rb").read()
r3src = open(os.path.join(HERE, "payload_src_347_r3.tex"), "rb").read()
print("\n== source pins and hygiene (payload_src_347_r4.tex) ==")
print("r3 sha1 %s  %d B" % (pk.sha1(r3src), len(r3src)))
print("r4 sha1 %s  %d B  LF %d  CR %d" % (pk.sha1(src), len(src), src.count(b"\n"), src.count(b"\r")))
assert pk.sha1(r3src) == R3_SHA1 and len(r3src) == R3_LEN, "round-3 source pin mismatch"
assert pk.sha1(src) == SRC_SHA1 and len(src) == SRC_LEN, "round-4 source pin mismatch"
print("source pins OK")


def check_src(s):
    assert not s.startswith(b"\xef\xbb\xbf"), "payload source has a BOM"
    assert b"\r" not in s, "payload source must be LF-only before to_crlf_payload"
    assert not any(ln.endswith((b" ", b"\t")) for ln in s.split(b"\n")), \
        "payload source has trailing whitespace"
    assert b"\n\n\n" not in s, "payload source has a double blank line"
    assert all(c < 128 for c in s), "payload source is not ASCII"
    assert s.startswith(b"\\paragraph{"), "payload source does not start with \\paragraph{"
    assert s.rstrip(b"\n").endswith(b"PROGRAMME CONDITIONAL."), \
        "payload source does not end with the status sentence"
    return True


must_pass("check_src accepts the live source", lambda: check_src(src))
must_fire("BOM control", lambda: check_src(b"\xef\xbb\xbf" + src))
must_fire("LF-only control", lambda: check_src(src.replace(b"\n", b"\r\n", 1)))
must_fire("trailing-whitespace control",
          lambda: check_src(src.replace(b"bounded).}\n", b"bounded).} \n", 1)))
must_fire("double-blank control", lambda: check_src(src.replace(b"\n\n", b"\n\n\n", 1)))
must_fire("ASCII control", lambda: check_src(src + "\u00e9".encode("utf-8")))
must_fire("start control", lambda: check_src(b"x" + src))
must_fire("closer control", lambda: check_src(src.replace(b"PROGRAMME CONDITIONAL.", b"OPEN.")))
def src_ok(data):
    """The round-4 source pin, as a checking function so that the must_fire
    convention applies: feeding it mutated bytes must RAISE, i.e. the pin is live."""
    assert pk.sha1(data) == SRC_SHA1, "sha1 %s" % pk.sha1(data)
    assert len(data) == SRC_LEN, "%d B" % len(data)
    return True


must_pass("source pin accepts the live r4 source", lambda: src_ok(src))
must_fire("source pin rejects a one-byte perturbation", lambda: src_ok(src + b"x"))
must_fire("source pin rejects a truncation", lambda: src_ok(src[:-1]))
# The stray-CR hazard review-r3 flagged in the gatekeeper's working copy: a
# payload source carrying one CR is 1 B high and its derived INS/POST hashes are
# 1 B high.  The LF-only control above and the sha1 pins here both catch it.
must_fire("stray-CR control: one CR in the source is caught",
          lambda: check_src(src.replace(b"coordinates only,\n", b"coordinates only,\r\n", 1)))

# the single-hunk claim is asserted, not assumed
R1_OLD = b"For a cutoff \\(\\chi\\) equal to one on the relabelled region,\n"
R1_NEW = (b"For a cutoff \\(\\chi\\), a function of the slice-transverse "
          b"coordinates only,\nequal to one on the relabelled region,\n")
R1_REWRAP = (b"For a cutoff \\(\\chi\\), a function of the slice-transverse "
             b"coordinates only, equal to one on the relabelled region,\n")
HUNK_DELTA = len(R1_NEW) - len(R1_OLD)
assert HUNK_DELTA == 54, "measured hunk delta %d (expected +54 B)" % HUNK_DELTA
print("R1 hunk: r3 L84 (%d B) -> r4 L84-85 (%d B), delta %+d B, %+d line"
      % (len(R1_OLD), len(R1_NEW), HUNK_DELTA, R1_NEW.count(b"\n") - R1_OLD.count(b"\n")))


def single_hunk_of(s):
    """A candidate source must be the round-3 source with EXACTLY ONE replacement,
    of the measured size and line count.  Anything else -- an extra edit, a rewrap
    that puts the clause back on one line, a dropped clause -- fails here rather
    than at the integrator."""
    assert r3src.count(R1_OLD) == 1, "the r3 L84 line does not occur exactly once"
    assert s == r3src.replace(R1_OLD, R1_NEW, 1), \
        "the candidate is not the r3 source plus exactly the one R1 hunk"
    assert len(s) - len(r3src) == HUNK_DELTA, \
        "size delta %d (expected %+d)" % (len(s) - len(r3src), HUNK_DELTA)
    assert s.count(b"\n") - r3src.count(b"\n") == 1, "the hunk must add exactly one line"
    return True


must_pass("the r4 source differs from the r3 source by exactly one hunk (+54 B, +1 line)",
          lambda: single_hunk_of(src))
must_fire("single-hunk control: an extra byte anywhere is caught",
          lambda: single_hunk_of(src + b"x"))
must_fire("single-hunk control: rewrapping the clause onto one line is caught",
          lambda: single_hunk_of(src.replace(R1_NEW, R1_REWRAP, 1)))
must_fire("single-hunk control: dropping the clause is caught",
          lambda: single_hunk_of(src.replace(R1_NEW, R1_OLD, 1)))

# ------------------------------------------------------------------ 2. PRE pin
print("\n== PRE pin ==")
pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(b"\r\n") == PRE_CRLF, "CRLF count %d" % pre.count(b"\r\n")
assert not pre.startswith(b"\xef\xbb\xbf"), "PRE has a BOM"
print("PRE sha1 %s  %d B  %d CRLF  -- pin OK" % (pk.sha1(pre), len(pre), pre.count(b"\r\n")))


def pin_ok(data):
    assert pk.sha1(data) == PRE_SHA1, "sha1 %s" % pk.sha1(data)
    assert len(data) == PRE_LEN, "%d B" % len(data)
    return True


must_pass("pin accepts the live tree", lambda: pin_ok(pre))
must_fire("pin rejects a one-byte perturbation",
          lambda: pin_ok(pre[:-1] + bytes([pre[-1] ^ 0x01])))
must_fire("pin rejects a truncation", lambda: pin_ok(pre[:-1]))
must_fire("pin rejects a one-byte extension", lambda: pin_ok(pre + b"x"))

# ------------------------------------------------------------------ 3. anchor
print("\n== anchor ==")


def anchor_ok(p):
    assert p.count(ANCHOR) == 1, "anchor occurs %d times" % p.count(ANCHOR)
    i = p.index(ANCHOR)
    assert p[i - 4:i] == b"\r\n\r\n", "anchor not preceded by a CRLF blank line"
    assert i == ANCHOR_OFF, "anchor offset %d (expected %d)" % (i, ANCHOR_OFF)
    assert pk.line_of(p, i) == ANCHOR_LINE, "anchor line %d" % pk.line_of(p, i)
    return True


must_pass("anchor unique, blank-preceded, at the pinned offset and line",
          lambda: anchor_ok(pre))
must_fire("anchor-uniqueness control",
          lambda: anchor_ok(pre.replace(ANCHOR, ANCHOR + ANCHOR, 1)))
must_fire("blank-before control", lambda: anchor_ok(pre.replace(ANCHOR, b"x" + ANCHOR, 1)))
must_fire("anchor-absent control", lambda: anchor_ok(pre.replace(ANCHOR, b"", 1)))
must_fire("anchor-offset control", lambda: anchor_ok(b"\r\n" + pre))

# ------------------------------------------------------------------ 4. payload bytes
print("\n== payload ==")
payload = pk.to_crlf_payload(src)
print("INS sha1 %s  %d B  CRLF=%d" % (pk.sha1(payload), len(payload), payload.count(b"\r\n")))
assert pk.sha1(payload) == INS_SHA1 and len(payload) == INS_LEN \
    and payload.count(b"\r\n") == INS_CRLF, "INS pin mismatch"
print("INS pin OK (sha1, length and CRLF count as measured above)")

diff = pk.escape_survival(src, payload)
assert diff == {}, "escape survival: %r" % diff
print("escape-survival: OK (backslash multiset identical)")


def surv_ok(a, b_):
    assert pk.escape_survival(a, b_) == {}, "escape survival %r" % pk.escape_survival(a, b_)
    return True


must_pass("escape-survival on the real pair", lambda: surv_ok(src, payload))
must_fire("escape-survival control: an eaten backslash in \\rho",
          lambda: surv_ok(src, payload.replace(rb"\rho", rb"rho", 1)))
must_fire("escape-survival control: \\epsilon -> e",
          lambda: surv_ok(src, payload.replace(rb"\epsilon", rb"e", 1)))

# The R1 hunk introduces no backslash command, so the r3 and r4 backslash-command
# multisets must be EQUAL.  That is an independent check that the repair is
# wording-only and not a formula edit.
r3pay = pk.to_crlf_payload(r3src)
BS_RX = rb"\\[A-Za-z]+"


def bsmultiset(a, b_):
    ca = collections.Counter(re.findall(BS_RX, a))
    cb = collections.Counter(re.findall(BS_RX, b_))
    return ca, cb


def no_new_backslash_cmd():
    assert pk.escape_survival(src, payload) == {}, \
        "escape survival %r" % (pk.escape_survival(src, payload),)
    ca, cb = bsmultiset(r3pay, payload)
    assert ca == cb, "backslash multiset moved: %r" % (
        {k: (ca[k], cb[k]) for k in set(ca) | set(cb) if ca[k] != cb[k]},)
    return True


def multiset_fires():
    """Teeth: deleting one \\chi from the payload must move the multiset, so the
    control above is not vacuously satisfied."""
    ca, cb = bsmultiset(r3pay, payload.replace(rb"\chi", rb"x", 1))
    assert ca == cb, "the multiset control is LIVE: it caught the deleted \\chi"
    return True


must_pass("the R1 hunk adds no backslash command (r3 and r4 multisets equal)",
          no_new_backslash_cmd)
must_fire("backslash-multiset control: deleting a \\chi is caught", multiset_fires)

# ------------------------------------------------------------------ 5. kit guards
cfg = pk.GuardConfig(
    start=b"\\paragraph{",
    closer=b"PROGRAMME CONDITIONAL.\r\n\r\n",
    closer_token=b"paragraph leaves Problem~A OPEN",
    ascii_only=True,
    max_inline=90,
    # counts measured on payload_src_347_r4.tex (sha1 1a96cd84...) and pinned so
    # that any later edit that drops or duplicates one of the four new m2 symbols
    # fails here rather than at the integrator.  Round 4 changes NO count: the R1
    # clause is wording only, so every pin below is identical to round 3, and
    # tokpins_match_r3 below recomputes all six on the round-3 source.
    token_counts={rb"\mathsf{T}": 4, rb"\mathsf{\Pi}": 6, rb"M_\chi": 2,
                  rb"def:rhoD": 2, rb"ass:dictionary": 1,
                  rb"PROGRAMME CONDITIONAL": 1},
)
print("\n== payload guards + kit positive controls ==")
pk.check_payload(payload, cfg)

# The kit injects a token-count positive control for ONE pinned token only
# (next(iter(cfg.token_counts))).  Round 4 moves no count, so the generator-level
# control below is a LIVENESS test on the token the R1 clause qualifies,
# \mathsf{\Pi}: the declared lifted momentum whose commutator the clause licenses.
# Backslashes are built with bytes([92]) so that this script carries no fragile
# escape sequences of its own.
BS = bytes([92])


def pivotal_token_pin():
    tok = BS + b"mathsf{" + BS + b"Pi}"
    assert tok in cfg.token_counts, "the pivotal token is not among the pins"
    assert cfg.token_counts[tok] == 6, "the pivotal token pin moved: %d" % cfg.token_counts[tok]
    return tok


def tokpin_fires():
    """Teeth on the pivotal pin.  must_fire convention: fn RAISES when the guard
    it exercises is LIVE.  Inject one extra occurrence; a live pin reports a
    token-count failure, the assertion below fails, and the control FIRES.  A dead
    pin lets the mutation through and is reported DEAD."""
    tok = pivotal_token_pin()
    mut = pk._inject(payload, b" " + BS + b"(" + tok + BS + b")" + b" ")
    name = "token-count:" + tok.decode("latin-1")
    hit = name in pk.guards(mut, cfg)
    # the assertion FAILS exactly when the pin is live (hit is True), which is
    # the FIRED outcome under the must_fire convention.
    assert not hit, "the pivotal token-count pin is LIVE: it caught the extra occurrence"
    return True


def tokpins_match_source():
    """Independent recomputation of every pinned count on the SOURCE bytes rather
    than on the CRLF payload, so that escape-eating between the two (the
    item-144 failure mode) cannot hide behind a stale pin."""
    for tok, n in cfg.token_counts.items():
        got = len(re.findall(re.escape(tok) + b"(?![A-Za-z])", src))
        assert got == n, "pin %r says %d, the source has %d" % (tok, n, got)
    return True


def tokpins_match_r3():
    """Round 4 moves no token count: every pin must equal its round-3 value when
    recomputed on the round-3 source.  A pin that silently drifted with the hunk
    fails here."""
    for tok, n in cfg.token_counts.items():
        got = len(re.findall(re.escape(tok) + b"(?![A-Za-z])", r3src))
        assert got == n, "pin %r says %d, the r3 source has %d" % (tok, n, got)
    return True


must_fire("token-count pin is live for the pivotal token mathsf-Pi", tokpin_fires)
must_pass("every token-count pin matches an independent count of the source",
          tokpins_match_source)
must_pass("every token-count pin is unchanged from round 3", tokpins_match_r3)

# ------------------------------------------------------------------ 6. package guards
# Guards the kit does not have, specific to the corrections of each round.  Each
# has an injected positive control that must fire (CLAUDE.md: a package guard the
# kit lacks lives in the proposal's own script with its own positive control).
# The round-4 patterns are built from plain literals and wrapped in re.escape, so
# that no parenthesis or backslash in the payload text can be read as a
# metacharacter (the item-144 escape-eating failure mode, applied to the guards).
R1_CLAUSE = (b"For a cutoff \\(\\chi\\), a function of the slice-transverse "
             b"coordinates only,\r\nequal to one on the relabelled region,")
R1_OLD_LINE = b"For a cutoff \\(\\chi\\) equal to one on the relabelled region,"
COMMUTATOR = b"[M_\\chi,\\mathsf{\\Pi}_k]=i\\,\\partial_k\\chi"
for _lit in (R1_CLAUSE, R1_OLD_LINE, COMMUTATOR):
    assert _lit in payload or _lit == R1_OLD_LINE, "round-4 literal not found in the payload"
assert R1_CLAUSE in payload and COMMUTATOR in payload and R1_OLD_LINE not in payload

EXTRA = [
    # ---- round 4: the R1 clause (option (a)) -------------------------------
    # the clause is pinned STRUCTURALLY: it must sit on its own line, immediately
    # before the unchanged tail, so that a rewrap separating the two cannot leave
    # the guard satisfied.
    ("req-r1-two-line-clause", re.escape(R1_CLAUSE), "req"),
    # the r3 unqualified single-line form must be gone.
    ("ban-unqualified-cutoff", re.escape(R1_OLD_LINE), "ban"),
    # the displayed relation is UNCHANGED: i d_k chi.  The clause is what licenses
    # it, so the guard pins both halves of the repair at once.
    ("req-commutator-display", re.escape(COMMUTATOR), "req"),
    # option (a) adds no new vocabulary: the payload's own term is
    # "slice-transverse" (r3 L27).  The word "fibre", which the payload never
    # uses, may not be introduced by the clause.
    ("ban-fibre", rb"(?i)\bfibre\b", "ban"),
    # ---- round 3 (unchanged) ----------------------------------------------
    # m2: the four new symbols, renamed away from the so(4,2) generators T_a /
    # T^a (appH L9197, L10072, L10327) and the kernel momenta \Pi_a (L10253).
    ("req-mathsf-T", rb"\\mathsf\{T\}_a", "req"),
    ("req-mathsf-Pi", rb"\\mathsf\{\\Pi\}_a", "req"),
    ("req-Mchi", rb"M_\\chi", "req"),
    ("req-symshift", rb"symmetrisation shift", "req"),
    ("ban-bare-T_a", rb"(?<![\\A-Za-z])T_a(?![A-Za-z])", "ban"),
    ("ban-bare-Pi_a", rb"\\Pi_a", "ban"),
    # NEW-1 / orchestrator decision (i): the undeclared, colliding fifth symbol
    # \mathsf{\Pi}_\beta must not appear.  The declaration at L15-18 names exactly
    # four new symbols, so a fifth under the same glyph is an m2-class collision.
    ("ban-Pi-beta", rb"\\mathsf\{\\Pi\}_\\beta", "ban"),
    # NEW-1: the momentum-side object is named as the conjugated lift, stated as
    # the plain lift PLUS the shift, and the skew property ("minus itself") is
    # attached to it.  The r2 false identification is banned.
    ("req-conjugated-lift", rb"conjugated lift", "req"),
    ("req-plain-plus-shift", rb"plus the symmetrisation shift", "req"),
    ("req-minus-itself", rb"is minus itself", "req"),
    ("req-alone-leaves", rb"alone leaves", "req"),
    ("ban-shift-identified", rb"the same function is the symmetrisation shift", "ban"),
    # the dispatch forbids a self-adjointness / Hermitian-ness claim for the
    # conjugated lift; only the skew property of the bilinear pairing is claimed.
    ("ban-selfadj-claim", rb"(?i)\b(?:is|are)\s+(?:self-adjoint|hermitian)\b", "ban"),
    # decision (ii): the opening denial is qualified "as an operator algebra",
    # matching the closing denial.
    ("req-op-algebra-qual", rb"as an operator algebra", "req"),
    # decision (ii) pinned precisely on the OPENING denial, not only on the
    # closing one: "as an operator algebra" occurs twice (L6 and L103), so the
    # bare phrase alone would not distinguish the two.
    ("req-opening-qual", rb"of Definition~\\ref\{def:rhoD\} as an operator algebra", "req"),
    # B1: homomorphism, not isomorphism; injectivity stated as not established.
    ("req-homomorphism", rb"homomorphism of Boolean algebras", "req"),
    ("ban-isomorphism", rb"isomorphism of Boolean algebras", "ban"),
    ("req-injective-cond", rb"It is injective, and therefore an", "req"),
    ("req-finite-support", rb"carried by a finite set", "req"),
    # B2: the defect is NOT the transport.
    ("req-not-transport", rb"the defect is not the transport", "req"),
    ("ban-exactly-transport", rb"exactly the boundary transport", "ban"),
    ("req-two-data", rb"normal datum differs from that of the recorded transport", "req"),
    # B3 route (b): no algebra claim in the title, explicit non-construction.
    ("ban-algebra-title", rb"\\paragraph\{[^}]*algebra", "ban"),
    ("req-does-not-construct", rb"It does not construct the", "req"),
    # round 3: decision (ii) rewrapped L5-9, so in the opening denial "is" and
    # "not established here" are now separated by a line break.  The pattern is
    # widened to \s+ (a strict superset of the round-2 pattern, which matched
    # only the B1 clause); both occurrences are legitimate.
    ("req-not-established", rb"is\s+not\s+established\s+here", "req"),
    ("req-reduced-state", rb"reduced state", "req"),
    # M1: centre scoped to a bulk-term identity against the graph density.
    ("req-gauss-law", rb"Gauss-law", "req"),
    ("req-density-sensitive", rb"density-sensitive", "req"),
    ("req-against-graph-density", rb"bulk-term identity against the graph density", "req"),
    ("ban-centre-exact", rb"The centre clause is exact", "ban"),
    # m1: the four named items are matched to the four statements.
    ("req-four-statements", rb"four statements", "req"),
    ("req-slice-momenta-together", rb"the slice and the momenta together", "req"),
    # M2: no further star product enters the cut relations.
    ("req-no-star-product", rb"no further star", "req"),
    ("req-carried-by-sigma", rb"carried by \\\(\\sigma_\\epsilon\\\)", "req"),
    # m5: the pairing is named and the property is the formal adjoint, not
    # symmetry (the bilinear pairing makes it skew; see verify_347_r4.py G10).
    ("req-bilinear", rb"bilinear pairing", "req"),
    ("req-formal-adjoint", rb"formal adjoint", "req"),
    ("ban-symmetric", rb"(?i)\bsymmetric\b", "ban"),
    # m8: the inclusion is the corpus's K_0 / [\hat X, \Phi], not "the cut with
    # the momenta"; and the r1-only symbol E_J must not survive.
    ("req-K0", rb"K_0", "req"),
    ("req-hatX-Phi", rb"\\hat X,\\Phi", "req"),
    ("ban-EJ", rb"E_J", "ban"),
    ("ban-bare-inclusion", rb"the inclusion generated by the cut", "ban"),
    # status and labels
    ("req-status", rb"PROGRAMME CONDITIONAL\.", "req"),
    ("ban-label", rb"\\label\{", "ban"),
]
INJ = {
    "ban-unqualified-cutoff":
        b" For a cutoff \\(\\chi\\) equal to one on the relabelled region, ",
    "ban-fibre": b" the fibre coordinate ",
    "ban-bare-T_a": b" \\(T_a\\) ",
    "ban-bare-Pi_a": b" \\(\\Pi_a\\) ",
    "ban-Pi-beta": rb" \(\mathsf{\Pi}_\beta\) ",
    "ban-shift-identified": b" the same function is the symmetrisation shift ",
    "ban-selfadj-claim": b" is self-adjoint ",
    "ban-isomorphism": b" isomorphism of Boolean algebras ",
    "ban-exactly-transport": b" exactly the boundary transport ",
    "ban-algebra-title": b" \\paragraph{The algebra here} ",
    "ban-centre-exact": b" The centre clause is exact ",
    "ban-symmetric": b" symmetric ",
    "ban-EJ": b" \\(E_J\\) ",
    "ban-bare-inclusion": b" the inclusion generated by the cut ",
    "ban-label": b" \\label{kit-347-extra} ",
}


def extra_guards(p):
    bad = []
    for name, rx, kind in EXTRA:
        hit = re.search(rx, p) is not None
        if kind == "req" and not hit:
            bad.append(name)
        if kind == "ban" and hit:
            bad.append(name)
    return bad


def extra_controls(p):
    out = {}
    for name, rx, kind in EXTRA:
        if kind == "req":
            # remove EVERY occurrence: a pattern that occurs twice would leave the
            # guard satisfied after a single deletion, which reads as a dead control
            out[name] = re.sub(rx, b"", p) if re.search(rx, p) else p + b" "
        else:
            assert name in INJ, "no injection literal for ban guard " + name
            out[name] = pk._inject(p, INJ[name])
    return out


print("\n== package-specific guards + injected controls ==")
bad = extra_guards(payload)
print("extra guards: " + ("CLEAN" if not bad else repr(bad)))
assert not bad, "package guards failed: %r" % bad
dead = []
ctr = extra_controls(payload)
for name in sorted(ctr):
    fired = name in extra_guards(ctr[name])
    print("ECTRL-%s %s" % ("FIRED" if fired else "DEAD", name))
    if not fired:
        dead.append(name)
assert not dead, "dead package control(s): %r" % dead
NFIRE[0] += len(ctr)
print("package guards: %d, injected controls fired: %d" % (len(EXTRA), len(ctr)))
assert len(EXTRA) == 47, "expected 47 package guards, got %d" % len(EXTRA)
bans = [n for n, rx, k in EXTRA if k == "ban"]
assert sorted(bans) == sorted(INJ), "INJ does not cover exactly the ban guards"
assert len(bans) == 15, "expected 15 ban guards (13 round-3 + 2 round-4), got %d" % len(bans)

# ------------------------------------------------------------------ 7. splice
print("\n== splice ==")
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
assert len(post) == len(pre) + len(payload), \
    "POST %d != PRE %d + INS %d" % (len(post), len(pre), len(payload))
assert post.count(payload) == 1 and post.count(ANCHOR) == 1
assert post[:ANCHOR_OFF] == pre[:ANCHOR_OFF], "PRE prefix moved"
print("POST arithmetic: %d + %d = %d  OK" % (len(pre), len(payload), len(post)))
assert pk.sha1(post) == POST_SHA1 and len(post) == POST_LEN \
    and post.count(b"\r\n") == POST_CRLF, "POST pin mismatch"
assert pk.line_of(post, post.index(ANCHOR)) == POST_ANCHOR_LINE, "POST anchor line"
assert pk.line_of(pre, pre.index(ANCHOR)) == POST_PAYLOAD_FIRST, "payload first POST line"
assert pk.line_of(pre, pre.index(ANCHOR)) + payload.count(b"\n") - 1 == POST_PAYLOAD_LAST, \
    "payload last POST line"
print("POST pin OK (sha1 %s, %d B, %d CRLF); payload at POST lines %d-%d, anchor at POST line %d"
      % (POST_SHA1, POST_LEN, POST_CRLF, POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST, POST_ANCHOR_LINE))


def post_ok(p):
    assert pk.sha1(p) == POST_SHA1, "sha1 %s" % pk.sha1(p)
    assert len(p) == POST_LEN, "%d B" % len(p)
    assert p.count(b"\r\n") == POST_CRLF, "%d CRLF" % p.count(b"\r\n")
    return True


must_pass("POST pin accepts the spliced file", lambda: post_ok(post))
must_fire("POST pin rejects a one-byte perturbation",
          lambda: post_ok(post[:-1] + bytes([post[-1] ^ 0x01])))
must_fire("POST pin rejects a truncation", lambda: post_ok(post[:-1]))


def splice_bad(p, pl):
    return pk.splice_before(p, ANCHOR, pl)


must_fire("splice control: payload not ending in CRLF CRLF",
          lambda: splice_bad(pre, payload.rstrip(b"\r\n")))
must_fire("splice control: payload already present in PRE",
          lambda: splice_bad(pre + payload, payload))
must_fire("splice control: anchor absent",
          lambda: splice_bad(pre.replace(ANCHOR, b"", 1), payload))

out = os.path.join(HERE, "appH-spliced-347-r4.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B, sha1 %s)" % (out, len(post), pk.sha1(post)))

print("\ngenerator controls fired : %d" % NFIRE[0])
print("generator controls dead  : %d %s" % (len(DEAD), DEAD if DEAD else ""))
assert not DEAD, "dead generator control(s): %r" % DEAD
print("GENERATE OK")