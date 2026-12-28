"""Package 314 r2 generator.  Run from the repository root:
    python proposals/314-a-one-loop-four-point-positivity/make_payload_r2.py

Round 2 applies the three review-r1.md snippets to the round-1 payload source:
  R3 (F3)  name the preceding paragraph instead of relying on adjacency;
  R1 (F1)  the weighted species trace clause, with the generator label corrected to the explicit
           plane contraction \Sigma_i^{(p,a)} and the exact normalisation 3/2 |Theta p|^4 |a|^4;
           bare \Sigma_i is forbidden because it already denotes the species generator array
           elsewhere in the appendix (guard no-bare-sigma-i); see proposal-r2.md;
  R2 (F2)  the rho clause kept and tightened so it cannot be read as a new property of rho.
The Tier-3 Hermiticity argument stays out of the payload (guard no-hermiticity-argument).
Writes only inside this proposal folder.
"""
import os, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/314-a-one-loop-four-point-positivity'
APPH, BIB = 'chapters/appH-microscopic-proofs.tex', 'bib/namcg.bib'
PIN = ('030cad22f36e441ad83d24351421df3898d5085e', 1777989)
ANCHOR = b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\\ref{sec:ch17-done}:'
CLOSER = b'They do not derive Assumption~\\ref{ass:dictionary}, and this paragraph does not close Problem~A.\r\n\r\n'
PREV_CLOSE = (b'beyond the two-point function at one loop the reconstruction remains an input.\r\n'
              b'They do not derive Assumption~\\ref{ass:dictionary}, and this paragraph does not close Problem~A.\r\n\r\n')

# ---- the three reviewed edits, each old text occurring exactly once in payload_src_r1.tex
EDITS = [
    ('R3', b'the same expressions reproduce the two-point formula of the preceding paragraph',
     b'the same expressions reproduce the two-point formula of the preceding paragraph, '
     b'on the one-loop self-energy with a common proper-time cut-off'),
    ('R1', b'and the weighted trace of the fourth power of the unit generator of the plane of \\(\\Theta p\\) '
     b'and \\(a\\) is \\(\\tfrac32\\), \\(2\\) from the vector less half of \\(1\\) from the spinor, '
     b'the four leg coefficients having a positive product.',
     b'and, writing \\(\\Sigma_i^{(p,a)}=\\sum_{\\mu,I}(\\Theta p)_\\mu a_I\\,\\Sigma_i^{\\mu I}\\) for the '
     b'generator of that plane, carried by all four legs up to sign and coefficient, the weighted species '
     b'trace \\(\\sum_iw_i\\operatorname{tr}((\\Sigma_i^{(p,a)})^4)\\) of its fourth power is '
     b'\\(\\tfrac32\\,|\\Theta p|^4|a|^4\\), \\(2\\) from the vector less half of \\(1\\) from the spinor, '
     b'and the four leg coefficients have a positive product, so each ordered trace is a positive multiple '
     b'of \\(\\int\\sin^4(p\\cdot\\Theta k/2)\\).'),
    ('R2', b'while \\(\\varrho\\) carries it, as it carries \\(V\\), to the same functional with '
     b'\\(\\theta_1\\) reversed; \\(\\Gamma^{(4)}\\) is not invariant under \\(\\varrho\\) (numerical witness '
     b'with momenta in both planes, stable under refinement).',
     b'while \\(\\varrho\\) carries it, as the paragraph on a reflection of the Gaussian fluctuation measure '
     b'carries \\(V\\), to the same functional with \\(\\theta_1\\) reversed; \\(\\Gamma^{(4)}\\) is not '
     b'invariant under \\(\\varrho\\) either (numerical witness with momenta in both planes, stable under '
     b'refinement), which records the same non-invariance for the one-loop term and not a new property of '
     b'\\(\\varrho\\).'),
]

# ---- provenance: the round-2 source must be the round-1 source with exactly EDITS applied
def g_prov(r1, r2):
    out = r1
    for _, old, new in EDITS:
        if out.count(old) != 1:
            return False
        out = out.replace(old, new, 1)
    return out == r2

r1src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
psrc = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert g_prov(r1src, psrc), 'payload_src_r2.tex is not payload_src_r1.tex + EDITS'
print('provenance: payload_src_r2 = payload_src_r1 + %s (%d B -> %d B)'
      % ([n for n, _, _ in EDITS], len(r1src), len(psrc)))

# ---- PRE pin, bib, anchor context
pre = pk.read(APPH, sha1=PIN[0], length=PIN[1])
bib = open(BIB, 'rb').read()
print('PRE   %s sha1 %s %d B' % (APPH, pk.sha1(pre), len(pre)))
assert b'@article{IKKT1997,' in bib
print('bib   sha1 %s %d B (unchanged; IKKT1997 present)' % (pk.sha1(bib), len(bib)))
keys = pk.bib_keys(bib)
assert pre.count(ANCHOR) == 1
i = pre.find(ANCHOR)
assert pre[:i].endswith(PREV_CLOSE), 'anchor not preceded by the item-224 closer'
j = pre.rfind(b'\\paragraph{', 0, i)
assert pre[j:].startswith(b'\\paragraph{The one-loop self-energy at the constant block with a common proper-time cut-off'), pre[j:j + 120]
print('anchor: count 1, PRE line %d, preceded by item-224 paragraph (PRE line %d)' % (pk.line_of(pre, i), pk.line_of(pre, j)))
# R3 names that paragraph: the name used must occur in the paragraph it names
named = b'on the one-loop self-energy with a common proper-time cut-off'
assert pre[j:].startswith(b'\\paragraph{The one-loop self-energy at the constant block with a common proper-time cut-off')
print('R3 target: item-224 paragraph title present at PRE line %d' % pk.line_of(pre, j))

payload = pk.to_crlf_payload(psrc)
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'this paragraph does not close Problem~A', cite_keys=keys)
pk.check_payload(payload, cfg)
diff = pk.escape_survival(psrc, payload)
assert not diff, diff
print('escape survival: OK (%d backslash commands)' % len(re.findall(rb'\\[A-Za-z]+', payload)))

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)

STATUS_RX = rb'(?m)^.*(?:Status:|Priority:|Completion:).*$'
def g_status(a, b): return re.findall(STATUS_RX, a) == re.findall(STATUS_RX, b)
def g_crlf(b): return re.search(rb'(?<!\r)\n', b) is None and re.search(rb'\r(?!\n)', b) is None
def g_noeps(b):
    # item 220 uses \epsilon as its coupling and item 223 uses s for the spinor size: the sign vector is \chi
    return re.search(rb'\\epsilon', b) is None and re.search(rb'\\varepsilon', b) is None
def g_labels(b): return re.findall(rb'\\label\{', b) == []
def g_one_closer(b): return b.count(b'this paragraph does not close Problem~A') == 1
# scope guards: no positivity of the measure, no decided rotation form, no closure
FORBID = [(rb'scope-rotation', rb'rotation form[^.]*is nonnegative'),
          (rb'scope-measure', rb'measure is reflection positive'),
          (rb'scope-postype', rb'positive-type'),
          (rb'scope-closure', rb'(?<!not )\bclose[sd]? Problem')]
# round-2 guards: the Tier-3 Hermiticity argument stays out; the paragraph makes no reflection-positivity
# statement at all, so no such word may appear; and the three reviewed wordings are present exactly once
# while the three round-1 wordings they replace are gone.
FORBID += [(rb'no-hermiticity-argument', rb'(?i)hermitian|sesquilinear'),
           (rb'no-reflection-positivity-claim', rb'(?i)reflection\s+positive'),
           (rb'no-fails-claim', rb'(?i)\bfails?\b'),
           # bare \Sigma_i already denotes the species generator array elsewhere in the appendix
           # (appH: \sum_i w_i tr(\Sigma_i...), "Because \Sigma_i acts on the species index only");
           # the plane generator must carry its index pair, so \Sigma_i must always be followed by ^
           (rb'no-bare-sigma-i', rb'\\Sigma_i(?!\^)')]
REQUIRE = [b'not computed here', b'decided by the tree terms', b'(numerical, values on these families only)',
           b'Hence \\(\\Gamma^{(4)}<0\\) on every such wave',
           b'the weighted species trace \\(\\sum_iw_i\\operatorname{tr}((\\Sigma_i^{(p,a)})^4)\\)',
           b'carried by all four legs up to sign and coefficient',
           b'on the one-loop self-energy with a common proper-time cut-off',
           b'not a new property of']
ABSENT = [b'the weighted trace of the fourth power', b'as it carries \\(V\\),',
          b'the two-point formula of the preceding paragraph).\r\n',
          b'the unit generator \\(\\Sigma_i\\) of the plane',
          b'\\operatorname{tr}(\\Sigma_i\\Sigma_i\\Sigma_i\\Sigma_i)']
def g_scope(b):
    if any(re.search(rx, b) for _, rx in FORBID):
        return False
    if not all(b.count(x) == 1 for x in REQUIRE):
        return False
    return not any(x in b for x in ABSENT)

ok = dict(status=g_status(pre, post), crlf=g_crlf(post), noeps=g_noeps(payload), nolabel=g_labels(payload),
          closer=g_one_closer(payload), scope=g_scope(payload), accounting=len(post) == len(pre) + len(payload),
          slice=post[:i] + post[i + len(payload):] == pre and post[i:i + len(payload)] == payload)
print('GUARD ' + ' '.join('%s=%s' % kv for kv in ok.items()))
assert all(ok.values())
sl = re.findall(STATUS_RX, post)
assert not g_status(pre, post.replace(sl[0], sl[0] + b' X', 1)); print('CTRL-FIRED status-line')
assert not g_crlf(post.replace(b'\r\n', b'\n', 1)); print('CTRL-FIRED bare-lf')
assert not g_noeps(payload + b'\\(\\epsilon\\)'); print('CTRL-FIRED epsilon-notation')
assert not g_labels(payload + b'\\label{x}'); print('CTRL-FIRED new-label')
assert not g_one_closer(payload + payload); print('CTRL-FIRED single-closer')
for nm, rx in FORBID:
    # positive control: inject a plain instance of the forbidden phrase
    plain = {rb'no-hermiticity-argument': b' A positive sesquilinear form is Hermitian. ',
             rb'no-reflection-positivity-claim': b' The covariance is reflection positive. ',
             rb'no-fails-claim': b' This fails. ',
             rb'scope-rotation': b' The rotation form is nonnegative. ',
             rb'scope-measure': b' the measure is reflection positive. ',
             rb'scope-postype': b' positive-type ',
             rb'scope-closure': b' This closes Problem~A. ',
             rb'no-bare-sigma-i': b' The operator \\(\\Sigma_i\\) acts on the species index. '}[nm]
    assert not g_scope(payload + plain), 'control for %s did not fire' % nm.decode()
    print('CTRL-FIRED ' + nm.decode())
for x in REQUIRE:
    assert not g_scope(payload.replace(x, x + b' ' + x, 1)), 'control for REQUIRE %r did not fire' % x[:30]
print('CTRL-FIRED require-count (8 strings, duplicated occurrence breaks the guard)')
for x in ABSENT:
    assert not g_scope(payload.replace(b'not computed here', x.rstrip(b'\r\n'), 1)), 'control for ABSENT %r did not fire' % x[:30]
print('CTRL-FIRED absent-wording (reintroduction breaks the guard)')
assert not g_prov(r1src, psrc + b' drift'); print('CTRL-FIRED provenance-drift')
assert not g_prov(r1src, r1src); print('CTRL-FIRED provenance-noop')
print('status lines unchanged: %d' % len(sl))

labels = pk.chapter_labels()
refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', payload)))
for lab in refs:
    assert lab in labels, lab
print('refs resolved: %s' % [r.decode() for r in refs])
cites = sorted(set(x.decode() for x in re.findall(rb'\\cite(?:\[[^\]]*\])?\{([^}]*)\}', payload)))
print('cites: %s' % cites)
# the paragraph named by R3 must be the paragraph the insertion follows
assert b'\\paragraph{The one-loop self-energy at the constant block with a common proper-time cut-off' in pre[j:]
open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb').write(post)
print('INS   sha1 %s %d B CRLF=%d' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('POST  %s sha1 %s %d B -> %s/appH-spliced-r2.tex' % (APPH, pk.sha1(post), len(post), HERE))
print('GENERATOR OK')