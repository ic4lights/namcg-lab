"""Package 315 r2 generator.  Run from the repository root:

    python -I proposals/315-a-tree-four-leg-reflected-form/make_payload_r2.py

Reads chapters/appH-microscopic-proofs.tex against its pinned bytes, splices payload_src_r2.tex in
immediately before the unique Problem-A "Missing step." paragraph, and writes only inside this proposal
folder.  Guards: the payload_kit hygiene guards with their injected positive controls, a backslash
survival check, an exactly-once anchor with its preceding-paragraph provenance, the 17 Status /
Priority / Completion lines byte-identical PRE to POST, CRLF and no-new-label, the r1 -> r2 wording
controls (the corrected disconnected-accounting clause present, the r1 cancellation clause and the
false <V>_G = 0 reading absent, the three-partition reading absent, "(exact)" off the coupling), the
symbol guard for the renamed response functional D_c, and scope guards (no sign statement, no
closure, no time-zero restriction claimed) each with a control that fires.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/315-a-tree-four-leg-reflected-form'
APPH = 'chapters/appH-microscopic-proofs.tex'
PIN = ('de01b9aa30a04c9910d97ea5278af3b7749d3a50', 1784406)
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:')
# the paragraph the new one follows: item 225 (package 314 r2, integrated), whose closer is the
# standard two-sentence Problem-A closer
PREV_CLOSE = (b'beyond the two-point function the reconstruction remains an input.\r\n'
              b'They do not derive Assumption~\\ref{ass:dictionary}, and this paragraph does not '
              b'close Problem~A.\r\n\r\n')
CLOSER = (b'They do not derive Assumption~\\ref{ass:dictionary}, and this paragraph does not close '
          b'Problem~A.\r\n\r\n')

# ---- PRE pin, anchor uniqueness and provenance
pre = pk.read(APPH, sha1=PIN[0], length=PIN[1])
print('PRE   %s sha1 %s %d B' % (APPH, pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1, 'anchor occurs %d times' % pre.count(ANCHOR)
i = pre.find(ANCHOR)
assert pre[:i].endswith(PREV_CLOSE), 'anchor not preceded by the item-225 closer'
j = pre.rfind(b'\\paragraph{', 0, i)
assert pre[j:].startswith(b'\\paragraph{The one-loop quartic term of the transverse '
                          b'fluctuations at the constant block'), pre[j:j + 120]
print('anchor count 1, PRE line %d, preceded by the item-225 paragraph (PRE line %d)'
      % (pk.line_of(pre, i), pk.line_of(pre, j)))

# ---- payload source, CRLF conversion, kit guards and their positive controls
psrc = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert b'\r' not in psrc, 'payload_src_r2.tex must be LF; to_crlf_payload converts'
payload = pk.to_crlf_payload(psrc)
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'this paragraph does not close Problem~A')
pk.check_payload(payload, cfg)
diff = pk.escape_survival(psrc, payload)
assert not diff, diff
print('escape survival: OK (%d backslash commands)' % len(re.findall(rb'\\[A-Za-z]+', payload)))

# ---- canonical splice, POST recomputed by slicing
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)

# ---- extra guards, each with a control that fires
STATUS_RX = rb'(?m)^.*(?:Status:|Priority:|Completion:).*$'


def g_status(a, b):
    return re.findall(STATUS_RX, a) == re.findall(STATUS_RX, b)


def g_crlf(b):
    return re.search(rb'(?<!\r)\n', b) is None and re.search(rb'\r(?!\n)', b) is None


def g_nolabel(b):
    return b.count(b'\\label{') == 0


def g_one_closer(b):
    return b.count(b'this paragraph does not close Problem~A') == 1


def g_accounting(a, pay, b):
    return len(b) == len(a) + len(pay)


def g_slice(a, pay, b, at):
    return b[:at] + b[at + len(pay):] == a and b[at:at + len(pay)] == pay


def g_symbol(b):
    """The response functional is D_c everywhere: no bare D, and D_c used at every site."""
    if re.search(rb'(?<![A-Za-z\\])D(?![A-Za-z_{])', b):
        return False
    return b.count(b'D_c') >= 4


def g_wording(b):
    """r1 -> r2 corrections.  FORBID carries the r1 phrasings and the false <V>_G = 0 reading;
    REQUIRE the corrected clauses."""
    if any(re.search(rx, b) for _, rx in FORBID):
        return False
    return all(b.count(x) == 1 for x in REQUIRE)


# the payload must not name symbols that already denote something else in the appendix, and must not
# claim a sign, a time-zero restriction, a closure or a positivity result
FORBID = [(rb'no-sign-claim', rb'(?i)\bis nonnegative\b|\bis positive\b|\bnonnegativity\b'),
          (rb'no-time-zero-claim', rb'time-zero fields of the half-space[^.]{0,40}\b(positiv|nonnegat)'),
          (rb'no-decides', rb'(?i)\bdecides\b|\bis decided\b'),
          (rb'no-closure', rb'(?<!not )\bclose[sd]? Problem'),
          (rb'no-unused-M-N', rb'\b[MN]_x\('),
          (rb'no-bare-approximation', rb'(?i)\bapproximately\b'),
          # --- r1 -> r2 wording controls (review-r1 Findings 1, 2, 4, 5)
          (rb'no-bare-D', rb'(?<![A-Za-z\\])D(?![A-Za-z_{])'),
          (rb'no-three-partitions', rb'three complementary pairings'),
          (rb'no-r1-cancellation-clause', rb'which cancels'),
          (rb'no-Vmean-zero', rb'\\langle V\\rangle_G=0'),
          (rb'no-exact-on-A', rb'W\(x\)\^2\\\) \(exact\)')]
REQUIRE = [b'exact reduction; not closure',
           b'the Gaussian covariance is component diagonal',
           b'this is an identity and not an approximation (exact)',
           b'carries no irreducible four-leg term',
           b'the only one in which all four legs of \\(V\\) reach external legs',
           b'again an identity (exact)',
           b'its genuine four-leg content sits in the mixed sector',
           b'do not determine the sign of either response',
           b'do not restrict the four legs to the time-zero fields of the half-space',
           # --- r2 corrections
           b'the inner sum over the six choices of the pair',
           b'D_c:=\\langle V\\,O\\rangle_G-\\langle V\\rangle_G\\langle O\\rangle_G',
           b'Every connected surviving term is a product of exactly two propagators',
           b'the second term of \\(D_c\\) is exactly its removal',
           b'the two that pair a \\(u\\) leg with a \\(v\\) leg vanish',
           b'which is not zero, so the subtraction is what makes \\(D_c\\) the connected response',
           b'the value and the sign of \\(A\\) depend on the normalisation chosen for the vertex',
           b'the class decomposition checked by exact enumeration']


def g_scope(b):
    if any(re.search(rx, b) for _, rx in FORBID):
        return False
    return all(b.count(x) == 1 for x in REQUIRE)


ok = dict(status=g_status(pre, post), crlf=g_crlf(post), nolabel=g_nolabel(payload),
          closer=g_one_closer(payload), accounting=g_accounting(pre, payload, post),
          slice=g_slice(pre, payload, post, i), scope=g_scope(payload), symbol=g_symbol(payload))
print('GUARD ' + ' '.join('%s=%s' % kv for kv in ok.items()))
assert all(ok.values())

sl = re.findall(STATUS_RX, post)
assert not g_status(pre, post.replace(sl[0], sl[0] + b' X', 1)); print('CTRL-FIRED status-line')
assert not g_crlf(post.replace(b'\r\n', b'\n', 1)); print('CTRL-FIRED bare-lf')
assert not g_nolabel(payload + b'\\label{x}'); print('CTRL-FIRED new-label')
assert not g_one_closer(payload + payload); print('CTRL-FIRED single-closer')
assert not g_accounting(pre, payload + b'x', post); print('CTRL-FIRED byte-accounting')
assert not g_slice(pre, payload, post + b'x', i); print('CTRL-FIRED slice')
assert not g_symbol(payload + b' and \\(D\\) is the response '); print('CTRL-FIRED bare-D')
assert not g_symbol(payload.replace(b'D_c', b'D_c', 1)[:40] + b'\\(K\\)'); print('CTRL-FIRED symbol-count')
CTRL_TEXT = {rb'no-sign-claim': b' The response is nonnegative. ',
             rb'no-time-zero-claim': b' The form on the time-zero fields of the half-space is positive. ',
             rb'no-decides': b' This decides the four-point form. ',
             rb'no-closure': b' This closes Problem~A. ',
             rb'no-unused-M-N': b' The kernel \\(M_x(f,g)\\) is used. ',
             rb'no-bare-approximation': b' The identity holds approximately. ',
             rb'no-bare-D': b' With \\(D\\) the response. ',
             rb'no-three-partitions': b' the three complementary pairings of the legs ',
             rb'no-r1-cancellation-clause': b' The class contributing \\(\\langle V\\rangle_G\\langle O\\rangle_G\\), which cancels. ',
             rb'no-Vmean-zero': b' Since \\(\\langle V\\rangle_G=0\\), nothing is removed. ',
             rb'no-exact-on-A': b' so that \\(V=A\\sum_xW(x)^2\\) (exact). '}
for nm, rx in FORBID:
    assert not g_scope(payload + CTRL_TEXT[nm]), 'control for %s did not fire' % nm.decode()
    print('CTRL-FIRED ' + nm.decode())
for x in REQUIRE:
    assert not g_scope(payload.replace(x, x + b' ' + x, 1)), 'REQUIRE control failed %r' % x[:30]
print('CTRL-FIRED require-count (%d strings, a duplicated occurrence breaks the guard)' % len(REQUIRE))
for x in REQUIRE:
    assert not g_scope(payload.replace(x, b'REQX', 1)), 'REQUIRE removal failed %r' % x[:30]
print('CTRL-FIRED require-presence (%d strings, removal breaks the guard)' % len(REQUIRE))
print('status lines byte-identical PRE to POST: %d' % len(sl))
assert len(sl) == 17, 'expected 17 Status/Priority/Completion lines, got %d' % len(sl)

# ---- every \ref target must be a label defined in the manuscript
labels = pk.chapter_labels()
refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', payload)))
for lab in refs:
    assert lab in labels, lab
print('refs resolved: %s' % [r.decode() for r in refs])
cites = sorted(set(x.decode() for x in re.findall(rb'\\cite(?:\[[^\]]*\])?\{([^}]*)\}', payload)))
print('cites: %s (none expected; the identities are derived here)' % cites)
assert cites == []

out = os.path.join(HERE, 'appH-spliced-r2.tex')
open(out, 'wb').write(post)
print('INS   sha1 %s %d B CRLF=%d' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('POST  %s sha1 %s %d B -> %s' % (APPH, pk.sha1(post), len(post), out))
print('GENERATOR OK')