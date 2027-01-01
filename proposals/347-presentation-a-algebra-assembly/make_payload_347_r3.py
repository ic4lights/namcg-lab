# make_payload_347_r3.py -- proposal 347-presentation-a-algebra-assembly, round 3
#
# Builds the round-3 payload for chapters/appH-microscopic-proofs.tex.
#
# Round 3 applies the review-r2 corrections and adds NO new physics and NO new
# assumption.  Two payload-text changes, both wording-level:
#
#   NEW-1 (major, orchestrator decision (i)): payload_src_347_r2.tex L44-51
#     identified the symmetrisation shift with the conjugated lift,
#     "the symmetrisation shift -(i/2) d_beta log rho, which is
#     \mathsf{\Pi}_beta = rho^{-1/2}(-i d_beta) rho^{1/2}".  That is false:
#     S = rho^{-1/2}(-i d)rho^{1/2} = (plain lift) + (shift), and the shift
#     alone is a multiplication operator whose formal adjoint for the bilinear
#     pairing is ITSELF, not minus itself.  The pack's own G10a proves the
#     negation.  The replacement names the object as the rho^{1/2}-conjugated
#     lift, states it as the plain lift plus the symmetrisation shift, attaches
#     the skew property to it, and records that the plain lift alone leaves the
#     residual i d_beta log rho.  The undeclared, colliding symbol
#     \mathsf{\Pi}_\beta is DROPPED (decision (i)), so the four-symbol
#     declaration at L14-17 stays intact and the m2 residual collision closes.
#
#   Decision (ii): the opening denial is qualified "as an operator algebra",
#     aligning it with the closing denial at L101-102 and removing the residual
#     reading friction with appH L3560-3562 that ruling 7 of review-r2 named.
#     Wording only.
#
# Because the payload text changes, PRE/INS/POST are re-pinned in this script
# (PRE itself is unchanged: proposal 347 is NOT integrated).
#
#   * pins PRE by sha1 and length (1859491 B, sha1 c83805d5..., 11571 CRLF);
#   * runs the payload-kit self-test (every kit guard + injected positive control);
#   * loads payload_src_347_r3.tex, checks source hygiene, normalizes to CRLF and
#     checks the backslash-survival multiset (item-144 escape-eating guard);
#   * runs check_payload with the kit's positive controls (they must all FIRE);
#   * runs the PACKAGE-SPECIFIC guards the kit does not have (m2 symbol rename,
#     NEW-1 identification and dropped symbol, decision-(ii) qualification,
#     B1/B2/B3 wording, M1 density qualifier, m5 pairing wording, no E_J, no
#     \label), each with its own injected positive control that must fire;
#   * splices before the unique two-line "Missing step." anchor and writes the
#     spliced file for the out-of-repo compile certificate.
#
# Run from the repository root:
#   python -I proposals/347-presentation-a-algebra-assembly/make_payload_347_r3.py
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

# ------------------------------------------------------------------ 1. source hygiene
SRC = os.path.join(HERE, "payload_src_347_r3.tex")
src = open(SRC, "rb").read()
print("\n== generator source-hygiene selftest (payload_src_347_r3.tex) ==")
print("src sha1 %s  %d B" % (pk.sha1(src), len(src)))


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

# ------------------------------------------------------------------ 5. kit guards
cfg = pk.GuardConfig(
    start=b"\\paragraph{",
    closer=b"PROGRAMME CONDITIONAL.\r\n\r\n",
    closer_token=b"paragraph leaves Problem~A OPEN",
    ascii_only=True,
    max_inline=90,
    # counts measured on payload_src_347_r3.tex (sha1 9da332c8...) and pinned so
    # that any later edit that drops or duplicates one of the four new m2 symbols
    # fails here rather than at the integrator.  round 3: \mathsf{\Pi} drops from
    # 7 to 6 because the undeclared, colliding \mathsf{\Pi}_\beta of NEW-1 is
    # dropped (orchestrator decision (i)); every other count is unchanged from
    # round 2.
    token_counts={rb"\mathsf{T}": 4, rb"\mathsf{\Pi}": 6, rb"M_\chi": 2,
                  rb"def:rhoD": 2, rb"ass:dictionary": 1,
                  rb"PROGRAMME CONDITIONAL": 1},
)
print("\n== payload guards + kit positive controls ==")
pk.check_payload(payload, cfg)

# The kit injects a token-count positive control for ONE pinned token only
# (next(iter(cfg.token_counts))).  The pin that CHANGES in round 3 is the one
# whose count moved under NEW-1 / decision (i), so it gets its own
# generator-level control.  Backslashes are built with bytes([92]) so that this
# script carries no fragile escape sequences of its own.
BS = bytes([92])


def changed_token_pin():
    """The pinned token whose count moved in round 3: dropping the undeclared,
    colliding fifth symbol (decision (i)) takes mathsf-Pi from 7 to 6."""
    tok = BS + b"mathsf{" + BS + b"Pi}"
    assert tok in cfg.token_counts, "the changed token is not among the pins"
    return tok


def tokpin_fires():
    """Teeth on the changed pin.  must_fire convention: fn RAISES when the guard
    it exercises is LIVE.  Inject one extra occurrence of the changed token; a
    live pin reports a token-count failure, the assertion below fails, and the
    control FIRES.  A dead pin lets the mutation through and is reported DEAD."""
    tok = changed_token_pin()
    mut = pk._inject(payload, b" " + BS + b"(" + tok + BS + b")" + b" ")
    name = "token-count:" + tok.decode("latin-1")
    hit = name in pk.guards(mut, cfg)
    # the assertion FAILS exactly when the pin is live (hit is True), which is
    # the FIRED outcome under the must_fire convention; the message below is the
    # text printed on that path, so it must say LIVE, not DEAD.
    assert not hit, "the changed token-count pin is LIVE: it caught the extra occurrence"
    return True


def tokpins_match_source():
    """Independent recomputation of every pinned count on the SOURCE bytes rather
    than on the CRLF payload, so that escape-eating between the two (the
    item-144 failure mode) cannot hide behind a stale pin."""
    for tok, n in cfg.token_counts.items():
        got = len(re.findall(re.escape(tok) + b"(?![A-Za-z])", src))
        assert got == n, "pin %r says %d, the source has %d" % (tok, n, got)
    return True


must_fire("token-count pin is live for the round-3 changed token", tokpin_fires)
must_pass("every token-count pin matches an independent count of the source",
          tokpins_match_source)

# ------------------------------------------------------------------ 6. package guards
# Guards the kit does not have, specific to the round-3 corrections.  Each has an
# injected positive control that must fire (CLAUDE.md: a package guard the kit
# lacks lives in the proposal's own script with its own positive control).
EXTRA = [
    # m2: the four new symbols, renamed away from the so(4,2) generators T_a /
    # T^a (appH L9197, L10072, L10327) and the kernel momenta \Pi_a (L10253).
    ("req-mathsf-T", rb"\\mathsf\{T\}_a", "req"),
    ("req-mathsf-Pi", rb"\\mathsf\{\\Pi\}_a", "req"),
    ("req-Mchi", rb"M_\\chi", "req"),
    ("req-symshift", rb"symmetrisation shift", "req"),
    ("ban-bare-T_a", rb"(?<![\\A-Za-z])T_a(?![A-Za-z])", "ban"),
    ("ban-bare-Pi_a", rb"\\Pi_a", "ban"),
    # NEW-1 / orchestrator decision (i): the undeclared, colliding fifth symbol
    # \mathsf{\Pi}_\beta must not appear.  The declaration at L14-17 names exactly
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
    # closing one: "as an operator algebra" occurs twice (L6 and L102), so the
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
    # symmetry (the bilinear pairing makes it skew; see verify_347_r3.py G10).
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

# ------------------------------------------------------------------ 7. splice
print("\n== splice ==")
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
assert len(post) == len(pre) + len(payload), \
    "POST %d != PRE %d + INS %d" % (len(post), len(pre), len(payload))
assert post.count(payload) == 1 and post.count(ANCHOR) == 1
assert post[:ANCHOR_OFF] == pre[:ANCHOR_OFF], "PRE prefix moved"
print("POST arithmetic: %d + %d = %d  OK" % (len(pre), len(payload), len(post)))


def splice_bad(p, pl):
    return pk.splice_before(p, ANCHOR, pl)


must_fire("splice control: payload not ending in CRLF CRLF",
          lambda: splice_bad(pre, payload.rstrip(b"\r\n")))
must_fire("splice control: payload already present in PRE",
          lambda: splice_bad(pre + payload, payload))
must_fire("splice control: anchor absent",
          lambda: splice_bad(pre.replace(ANCHOR, b"", 1), payload))

out = os.path.join(HERE, "appH-spliced-347-r3.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B, sha1 %s)" % (out, len(post), pk.sha1(post)))

print("\ngenerator controls fired : %d" % NFIRE[0])
print("generator controls dead  : %d %s" % (len(DEAD), DEAD if DEAD else ""))
assert not DEAD, "dead generator control(s): %r" % DEAD
print("GENERATE OK")