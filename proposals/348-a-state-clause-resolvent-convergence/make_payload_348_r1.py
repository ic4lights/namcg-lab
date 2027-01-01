# make_payload_348_r1.py -- proposal 348-a-state-clause-resolvent-convergence, round 1
#
# Builds the round-1 payload for chapters/appH-microscopic-proofs.tex: the state
# clause of route (b) sub-problem 1, resolved WITHIN the affine dressing subclass
# of the constant-theta_0 Darboux class (exact Fourier reduction, positivity by
# congruence, recursion = exact Taylor coefficients, convergence criterion with
# witnesses) and bounded beyond it (structural obstruction, named relaxation
# recorded not pursued).
#
# The payload splices BEFORE the unique two-line "Missing step." anchor, i.e.
# between the 347 slice-generators paragraph and the Missing step paragraph.
#
#   * pins PRE by sha1, length and CRLF count (1866556 B, sha1 79bc5d0c...,
#     11682 CRLF -- the POST of integrated package 347);
#   * runs the payload-kit self-test (every kit guard + injected positive control);
#   * pins the round-1 source (7404 B, sha1 d8c357db...), checks source hygiene
#     with one injected positive control per guard, normalizes to CRLF and checks
#     the backslash-survival multiset (item-144 escape-eating);
#   * runs check_payload with the kit's positive controls (they must all FIRE);
#   * runs the PACKAGE-SPECIFIC guards the kit does not have (68: 54 req pinning
#     the load-bearing claims and measured numbers, 14 ban pinning the denials,
#     the vocabulary fixes and the overclaim classes), each ban with its own
#     injected positive control and each req with a removal control;
#   * splices before the anchor, pins INS and POST, and writes the spliced file
#     for the out-of-repo compile certificate.
#
# Run from the repository root:
#   python -I proposals/348-a-state-clause-resolvent-convergence/make_payload_348_r1.py
import collections
import hashlib
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

HERE = os.path.join(ROOT, "proposals", "348-a-state-clause-resolvent-convergence")
PRE_SHA1 = "79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3"
PRE_LEN = 1866556
PRE_CRLF = 11682
REL = "chapters/appH-microscopic-proofs.tex"
ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")
ANCHOR_OFF, ANCHOR_LINE = 587075, 4366

# round-1 pins, MEASURED by this script's own computation and re-asserted below
SRC_SHA1 = "d8c357db89762bd914bad1627cf89f2ca8dfe608"
SRC_LEN = 7404
INS_SHA1 = "957e4fdd9fd00b8ec6deee9a1d6f7462da7fac51"
INS_LEN = 7529
INS_CRLF = 124
POST_SHA1 = "632aa5075acacb038b68befe5a62d179c8cd2775"
POST_LEN = 1874085
POST_CRLF = 11806
POST_ANCHOR_LINE = 4490
POST_PAYLOAD_FIRST, POST_PAYLOAD_LAST = 4366, 4489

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
SRC = os.path.join(HERE, "payload_src_348_r1.tex")
src = open(SRC, "rb").read()
print("\n== source pins and hygiene (payload_src_348_r1.tex) ==")
print("src sha1 %s  %d B  LF %d  CR %d" % (pk.sha1(src), len(src), src.count(b"\n"), src.count(b"\r")))
assert pk.sha1(src) == SRC_SHA1 and len(src) == SRC_LEN, "round-1 source pin mismatch"
print("source pin OK")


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
must_fire("trailing-whitespace control", lambda: check_src(src.replace(b"\n", b" \n", 1)))
must_fire("double-blank control", lambda: check_src(src.replace(b"\n\n", b"\n\n\n", 1)))
must_fire("ASCII control", lambda: check_src(src + "\u00e9".encode("utf-8")))
must_fire("start control", lambda: check_src(b"x" + src))
must_fire("closer control", lambda: check_src(src.replace(b"PROGRAMME CONDITIONAL.", b"OPEN.")))


def src_ok(data):
    """The round-1 source pin as a checking function, so the must_fire convention
    applies: feeding it mutated bytes must RAISE, i.e. the pin is live."""
    assert pk.sha1(data) == SRC_SHA1, "sha1 %s" % pk.sha1(data)
    assert len(data) == SRC_LEN, "%d B" % len(data)
    return True


must_pass("source pin accepts the live source", lambda: src_ok(src))
must_fire("source pin rejects a one-byte perturbation", lambda: src_ok(src + b"x"))
must_fire("source pin rejects a truncation", lambda: src_ok(src[:-1]))
# The stray-CR hazard: a payload source carrying one CR is 1 B high and its
# derived INS/POST hashes are 1 B high.  The LF-only control and the sha1 pins
# both catch it.
must_fire("stray-CR control: one CR in the source is caught",
          lambda: check_src(src.replace(b"\nThis paragraph advances",
                                        b"\r\nThis paragraph advances", 1)))

# vocabulary discipline pinned at the source level too (the EXTRA ban guards
# re-check these on the payload): no "packet", no "pursu*", no "correction term".
def vocab_ok(data):
    assert b"packet" not in data, "banned vocabulary: packet"
    assert b"pursu" not in data.lower(), "banned vocabulary: pursu*"
    assert b"correction term" not in data, "banned vocabulary: correction term"
    return True


must_pass("source carries no banned vocabulary", lambda: vocab_ok(src))
must_fire("vocabulary control: an injected 'packet' is caught",
          lambda: vocab_ok(src + b" the packet "))
must_fire("vocabulary control: an injected 'pursued' is caught",
          lambda: vocab_ok(src + b" not pursued "))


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
# The single-line form "\paragraph{Missing step.}" occurs 9 times in PRE; only
# the two-line anchor is unique.  Pinned so a future edit cannot silently
# narrow the anchor to the single line.
def single_line_ambiguous():
    first = ANCHOR.split(b"\r\n", 1)[0]
    n = pre.count(first)
    assert n > 1, "single-line form occurs %d times (expected >1)" % n
    return True


must_pass("the single-line form is ambiguous (the two-line anchor is required)",
          single_line_ambiguous)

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
must_fire("escape-survival control: an eaten backslash in \\epsilon",
          lambda: surv_ok(src, payload.replace(rb"\epsilon", rb"e", 1)))
must_fire("escape-survival control: \\theta_0 -> theta_0",
          lambda: surv_ok(src, payload.replace(rb"\theta_0", rb"theta_0", 1)))

# ------------------------------------------------------------------ 5. kit guards
cfg = pk.GuardConfig(
    start=b"\\paragraph{",
    closer=b"PROGRAMME CONDITIONAL.\r\n\r\n",
    closer_token=b"paragraph leaves Problem~A OPEN",
    ascii_only=True,
    max_inline=90,
    # counts measured on payload_src_348_r1.tex (sha1 d8c357db...) with the
    # kit's own counting regex (token + (?![A-Za-z])) and pinned so that any
    # later edit that drops or duplicates one of the new symbols, the three
    # referenced labels or the status phrase fails here rather than at the
    # integrator.
    token_counts={rb"\Pi_X": 7, rb"M_\epsilon": 8, rb"B_\epsilon": 5,
                  rb"K_w": 2, rb"L(k)": 1,
                  rb"def:rhoD": 1, rb"ass:dictionary": 1, rb"sec:status-A": 1,
                  rb"\theta_0": 19, rb"\epsilon": 42,
                  rb"PROGRAMME CONDITIONAL": 1, rb"CRITICAL PATH": 1},
)
print("\n== payload guards + kit positive controls ==")
pk.check_payload(payload, cfg)

# The kit injects a token-count positive control for ONE pinned token only
# (next(iter(cfg.token_counts))).  The generator-level control below is a LIVENESS
# test on the pivotal new symbol \Pi_X: the multiplier symbol whose positivity
# and reciprocal carry the whole state clause.  Backslashes are built with
# bytes([92]) so that this script carries no fragile escape sequences.
BS = bytes([92])


def pivotal_token_pin():
    tok = BS + b"Pi_X"
    assert tok in cfg.token_counts, "the pivotal token is not among the pins"
    assert cfg.token_counts[tok] == 7, "the pivotal token pin moved: %d" % cfg.token_counts[tok]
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


must_fire("token-count pin is live for the pivotal token Pi_X", tokpin_fires)
must_pass("every token-count pin matches an independent count of the source",
          tokpins_match_source)

# ------------------------------------------------------------------ 6. package guards
# Guards the kit does not have, specific to this package's claims.  Literal req
# patterns are wrapped in re.escape (the 347-r4 convention); patterns that span
# a source line break are true regexes with \s+.  Every ban has an injected
# positive control (INJ covers exactly the ban guards); every req has a
# removal control built by extra_controls.
def L(s):
    return re.escape(s)


EXTRA = [
    # ---- the class and its boundary --------------------------------------
    ("req-title-class", L(b"The state clause in the affine dressing subclass"), "req"),
    ("req-class-equivalence", L(b"equivalently the gradient matrix"), "req"),
    ("req-converse-fails", L(b"but the converse fails"), "req"),
    ("req-four-new", L(b"Four objects are new here"), "req"),
    # ---- the exact reduction ---------------------------------------------
    ("req-reduction", L(b"The reduction is exact"), "req"),
    ("req-M-expansion", L(rb"M_\epsilon=K_w+\epsilon\,M_1+\epsilon^2M_2"), "req"),
    ("req-M1", L(rb"M_1=\theta_0^{T}\bigl(Da^{T}w+w\,Da\bigr)\theta_0"), "req"),
    ("req-M2", L(rb"M_2=(Da\,\theta_0)^{T}w\,(Da\,\theta_0)"), "req"),
    ("req-p1-match", L(rb"2(\theta_0k)^{T}w\,Da\,\theta_0k"), "req"),
    ("req-p2-match", L(rb"(Da\,\theta_0k)^{T}w\,(Da\,\theta_0k)"), "req"),
    ("req-cterm", L(b"vanishes identically"), "req"),
    ("req-aa-id", L(rb"[a^l,a^k]_\star=\mathrm i\theta_0^{mn}\partial_ma^l\partial_na^k"), "req"),
    ("req-taylor", L(b"exact Taylor coefficients"), "req"),
    ("req-not-asymptotic", L(b"exact, not asymptotic"), "req"),
    # ---- positivity -------------------------------------------------------
    ("req-congruence", L(rb"x^{T}M_\epsilon x=(B_\epsilon x)^{T}w(B_\epsilon x)"), "req"),
    ("req-det", L(rb"\det(\mathbf 1+\epsilon\,Da)\ne0"), "req"),
    ("req-no-smallness", L(b"no smallness of"), "req"),
    ("req-selfadj", L(b"self-adjoint Fourier multiplier"), "req"),
    ("req-zeromode", L(b"The zero mode is excluded"), "req"),
    ("req-outside-stands", L(b"outside it the recorded non-claims"), "req"),
    # ---- convergence criterion and witnesses ------------------------------
    ("req-criterion", L(rb"\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)"), "req"),
    ("req-scale", L(b"scale invariant"), "req"),
    ("req-sharp", rb"The sharp criterion is the nearest\s+root", "req"),
    ("req-suff-not-nec", rb"sufficient, not\s+necessary", "req"),
    ("req-shift", L(rb"Da=tS_4"), "req"),
    ("req-rstar", L(rb"r^*=1/t"), "req"),
    ("req-num1", L(rb"0.1236<1"), "req"),
    ("req-num2", L(rb"1.89\ge1"), "req"),
    ("req-rstar-gt", L(rb"r^*=1/0.7>1"), "req"),
    ("req-singular", L(rb"(1-\epsilon)^2"), "req"),
    ("req-qn", L(rb"q_n=n+1"), "req"),
    ("req-detvanish", L(rb"\det(\mathbf 1+\epsilon\,Da)=1-\epsilon"), "req"),
    # ---- beyond the subclass ----------------------------------------------
    ("req-beyond", L(b"fails structurally"), "req"),
    ("req-degree-one", L(b"polynomial of degree one in"), "req"),
    ("req-extends-quadratic", L(b"extends to quadratic"), "req"),
    ("req-n3", rb"term\s+surviving", "req"),
    ("req-symbol-degree", L(b"exactly of degree one in"), "req"),
    ("req-composition", L(rb"\sigma_{P_1}/L"), "req"),
    ("req-ratios", L(rb"\|P_1\phi_n\|/\|\phi_n\|"), "req"),
    ("req-nums", L(rb"16.8\) to \(65.9"), "req"),
    ("req-affine-num", L(rb"2.83"), "req"),
    ("req-unbounded", rb"unbounded on\s+\\\(L\^2\\\)", "req"),
    ("req-neumann", L(b"operator-norm Neumann criterion"), "req"),
    ("req-relaxation", L(b"bounded-geometry hypothesis"), "req"),
    ("req-left-open", L(b"left open"), "req"),
    # ---- denials and status ------------------------------------------------
    ("req-denial-state", L(b"reduced state or the modular Hamiltonian"), "req"),
    ("req-denial-algebra", L(b"operator algebra on the matrix Hilbert-Schmidt"), "req"),
    ("req-denial-inclusion", L(rb"generated by \(K_0\) or by"), "req"),
    ("req-denial-id", L(b"identification sub-problem"), "req"),
    ("req-denial-centre", rb"centre beyond\s+first order", "req"),
    ("req-denial-dressing", rb"not reproduced or excluded\s+here", "req"),
    ("req-denial-lor", rb"no Lorentzian\s+section is treated", "req"),
    ("req-denial-dict", L(b"is not derived"), "req"),
    ("req-status", L(b"PROGRAMME CONDITIONAL."), "req"),
    # ---- bans: labels, process words, closure, overclaim classes -----------
    ("ban-label", rb"\\label\{", "ban"),
    ("ban-process", rb"(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal|as proposed|this package|round)\b", "ban"),
    ("ban-closure", rb"(?i)Problems?~?\s*[A-Z][0-9A-Za-z-]*\b[^.]{0,40}\b(is|are)\s+(now\s+)?(closed|solved|derived|complete)\b", "ban"),
    ("ban-calderon", rb"(?i)\bCalder", "ban"),
    ("ban-sobolev", rb"(?i)\bSobolev\b", "ban"),
    ("ban-rayleigh", rb"(?i)\bRayleigh\b", "ban"),
    ("ban-spectral-radius", rb"(?i)\bspectral radius\b", "ban"),
    ("ban-fundamental-metric", rb"(?i)\bfundamental metric\b", "ban"),
    ("ban-dictionary-derived", rb"Assumption~\\ref\{ass:dictionary\} is derived\b", "ban"),
    ("ban-milestone", rb"(?i)\bmilestone\b", "ban"),
    ("ban-reduced-state-claim", rb"(?i)\b(?:we|this paragraph) (?:supply|obtain|derive) the reduced state\b", "ban"),
    # ---- bans: vocabulary fixes measured against appH precedent -----------
    ("ban-packet", rb"(?i)\bpackets?\b", "ban"),
    ("ban-pursued", rb"(?i)\bpursu", "ban"),
    ("ban-correction-term", rb"correction term", "ban"),
]
INJ = {
    "ban-label": b" \\label{kit-348-extra} ",
    "ban-process": b" the researcher ",
    "ban-closure": b" Problem A is now closed ",
    "ban-calderon": b" Calderon-Vaillancourt ",
    "ban-sobolev": b" Sobolev ",
    "ban-rayleigh": b" Rayleigh ",
    "ban-spectral-radius": b" the spectral radius ",
    "ban-fundamental-metric": b" a fundamental metric ",
    "ban-dictionary-derived": b" Assumption~\\ref{ass:dictionary} is derived ",
    "ban-milestone": b" this is a milestone ",
    "ban-reduced-state-claim": b" we supply the reduced state ",
    "ban-packet": b" the packet ",
    "ban-pursued": b" not pursued ",
    "ban-correction-term": b" a correction term ",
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
assert len(EXTRA) == 68, "expected 68 package guards, got %d" % len(EXTRA)
bans = [n for n, rx, k in EXTRA if k == "ban"]
assert sorted(bans) == sorted(INJ), "INJ does not cover exactly the ban guards"
assert len(bans) == 14, "expected 14 ban guards, got %d" % len(bans)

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

out = os.path.join(HERE, "appH-spliced-348-r1.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B, sha1 %s)" % (out, len(post), pk.sha1(post)))

print("\ngenerator controls fired : %d" % NFIRE[0])
print("generator controls dead  : %d %s" % (len(DEAD), DEAD if DEAD else ""))
assert not DEAD, "dead generator control(s): %r" % DEAD
print("GENERATE OK")