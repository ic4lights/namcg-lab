# make_payload_347_r2.py -- proposal 347-presentation-a-algebra-assembly, round 2
#
# Builds the round-2 payload for chapters/appH-microscopic-proofs.tex (route (b):
# the paragraph is retitled and its first sentences rewritten to what it actually
# delivers; B1 narrows the Boolean-algebra claim to a homomorphism; B2 separates
# the defect from the boundary transport; M1/M2 and m1/m2/m5/m8 are applied).
#
#   * pins PRE by sha1 and length (proposal 347 is NOT integrated, so PRE is the
#     same tree the round-1 pack pinned: 1859491 B, sha1 c83805d5..., 11571 CRLF);
#   * runs the payload-kit self-test (every kit guard + injected positive control);
#   * loads payload_src_347_r2.tex, checks source hygiene, normalizes to CRLF and
#     checks the backslash-survival multiset (item-144 escape-eating guard);
#   * runs check_payload with the kit's positive controls (they must all FIRE);
#   * runs the PACKAGE-SPECIFIC guards the kit does not have (m2 symbol rename,
#     B1/B2/B3 wording, M1 density qualifier, m5 pairing wording, no E_J, no
#     \label), each with its own injected positive control that must fire;
#   * splices before the unique two-line "Missing step." anchor and writes the
#     spliced file for the out-of-repo compile certificate.
#
# Run from the repository root:
#   python -I proposals/347-presentation-a-algebra-assembly/make_payload_347_r2.py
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
SRC = os.path.join(HERE, "payload_src_347_r2.tex")
src = open(SRC, "rb").read()
print("\n== generator source-hygiene selftest (payload_src_347_r2.tex) ==")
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
    # counts measured on payload_src_347_r2.tex (sha1 01dc4cfb...) and pinned so
    # that any later edit that drops or duplicates one of the four new m2 symbols
    # fails here rather than at the integrator.
    token_counts={rb"\mathsf{T}": 4, rb"\mathsf{\Pi}": 7, rb"M_\chi": 2,
                  rb"def:rhoD": 2, rb"ass:dictionary": 1,
                  rb"PROGRAMME CONDITIONAL": 1},
)
print("\n== payload guards + kit positive controls ==")
pk.check_payload(payload, cfg)

# ------------------------------------------------------------------ 6. package guards
# Guards the kit does not have, specific to the round-2 corrections.  Each has an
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
    ("req-not-established", rb"is not established here", "req"),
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
    # symmetry (the bilinear pairing makes it skew; see verify_347_r2.py G10).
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

out = os.path.join(HERE, "appH-spliced-347-r2.tex")
open(out, "wb").write(post)
print("\nwrote %s (%d B, sha1 %s)" % (out, len(post), pk.sha1(post)))

print("\ngenerator controls fired : %d" % NFIRE[0])
print("generator controls dead  : %d %s" % (len(DEAD), DEAD if DEAD else ""))
assert not DEAD, "dead generator control(s): %r" % DEAD
print("GENERATE OK")