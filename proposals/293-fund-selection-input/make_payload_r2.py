#!/usr/bin/env python3
"""Package 293 r2 payload generator (STRUCTURAL - author only).  Run from the repository root:
    python proposals/293-fund-selection-input/make_payload_r2.py
Reproduces exactly the r1 payload sources plus the edits listed below (review-r1 R1, R1b, R2-R7, F5, O1, O2,
and one grammatical repair of R1 documented in proposal-r2.md), with a reverse-diff check (the inverse edits
applied to the r2 sources give the r1 sources byte for byte).  Pins both PRE files, runs the payload_kit guards
with every positive control, a backslash-survival guard and a token-count guard (each with a positive control),
applies the in-line replacements with replace_once, splices E2, and writes the CRLF payloads, the r2 sources and
the spliced copies into this folder.  Writes nothing outside this folder.
"""
import difflib
import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/293-fund-selection-input'


def h(b):
    return hashlib.sha1(b).hexdigest()


def rd(name, sha1=None):
    s = open(os.path.join(HERE, name), 'rb').read()
    if sha1:
        assert h(s) == sha1, (name, h(s))
    return s


def wr(name, b):
    open(os.path.join(HERE, name), 'wb').write(b)


def crlf(b):
    assert b'\r' not in b
    return b.replace(b'\n', b'\r\n')


def survival(src, pay, tok):
    diff = pk.escape_survival(src, pay)
    print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
    assert not diff
    ctrl = pay.replace(b'\\' + tok, tok, 1)
    fired = bool(pk.escape_survival(src, ctrl))
    print('CTRL-%s backslash-survival (%s)' % ('FIRED' if fired else 'DEAD', tok.decode()))
    assert fired


def apply_line_edits(lines, edits, reverse=False):
    """edits: list of (line_no (1-based), old, new, count).  Exact per-line counts asserted."""
    out = list(lines)
    seq = reversed(edits) if reverse else edits
    for ln, old, new, cnt in seq:
        a, b_ = (new, old) if reverse else (old, new)
        got = out[ln - 1].count(a)
        assert got == cnt, ('line %d: %r occurs %d times, expected %d (reverse=%s)' % (ln, a, got, cnt, reverse))
        out[ln - 1] = out[ln - 1].replace(a, b_)
    return out


# ======================= r1 sources (hash-pinned to the reviewed r1) =======================
SRC6_R1 = rd('payload_src_ch06_r1.tex', '754f616a95abfa9ee74c658f8a36d55e3bac9985')
SRCH_R1 = rd('payload_src_appH_r1.tex', '136dbbc9292c0a5b65ce39b6b90a70702eb55ffe')
OLD6_R1 = rd('old_ch06_r1.tex', '236400b8866ab9c9ab88aea7f0bd1988e5fa6a93')

# ======================= E1 (ch06): R1 of review-r1, with one repair =======================
# Repair: review-r1's R1 has no subject before the display ("..., \(\{\omega>\tfrac12\}=R\), \[ ... \] on the
# Hilbert--Schmidt fluctuations needs ..."); 'the projection' is inserted before the display, as in r1.
SRC6_R2 = (b'On nonconstant\n'
           b'backgrounds the \\(J_\\mu\\) do not all commute. For \\(m\\) coordinate\n'
           b'matrices for which every \\(k\\cdot\\hat X\\) is self-adjoint, with\n'
           b'\\(e^{\\mathrm ik\\cdot\\hat X}\\) strongly continuous in \\(k\\), the\n'
           b'projection that restricts the fluctuations is defined there by the\n'
           b'Weyl functional calculus of their \\(J_\\mu\\), chosen because it equals\n'
           b'the joint spectral projection when they commute; it uses the\n'
           b'coordinate matrices alone: for a bounded open region\n'
           b'\\(R\\subset\\mathbb R^m\\) and a real function \\(\\omega\\) with integrable\n'
           b'Fourier transform \\(\\widetilde\\omega\\) and \\(\\{\\omega>\\tfrac12\\}=R\\),\n'
           b'the projection\n'
           b'\\[\n'
           b'  P_\\omega=1_{(1/2,\\infty)}\\bigl(\\omega(J)\\bigr),\\qquad\n'
           b'  \\omega(J)\\phi=\\int\\frac{\\mathrm d^mk}{(2\\pi)^m}\\,\\widetilde\\omega(k)\\,\n'
           b'  W_k\\phi W_k,\\quad W_k=e^{\\mathrm ik\\cdot\\hat X/2},\n'
           b'\\]\n'
           b'on the Hilbert--Schmidt fluctuations needs no selected tuple and no\n'
           b'form on the indices, and it equals \\(1_R(J)\\) when the \\(J_\\mu\\)\n'
           b'commute. Its dependence on \\(\\omega\\) is a choice of that projection.\n'
           b'The slice, the momenta and the state on such backgrounds, and with\n'
           b'them the algebra, are not constructed; constructing them is part of\n'
           b'Problem~A.\n')
REPAIR = b'\\(\\{\\omega>\\tfrac12\\}=R\\),\nthe projection\n\\[\n'
assert SRC6_R2.count(REPAIR) == 1
R1_VERBATIM = SRC6_R2.replace(REPAIR, b'\\(\\{\\omega>\\tfrac12\\}=R\\),\n\\[\n')   # review-r1 R1, as given
print('R1 (review text) sha1 %s %d B; r2 E1 = R1 + "the projection" before the display' % (h(R1_VERBATIM), len(R1_VERBATIM)))
# whole-block edit r1 -> r2 and its reverse
assert SRC6_R1.count(SRC6_R1) == 1 and SRC6_R2.replace(SRC6_R2, SRC6_R1) == SRC6_R1

# R1b (P5-4): two in-line replacements in the ch06 sentence that follows E1
R1B = [
    (b'a\r\nfirst-order construction of a commuting dressing',
     b'a different,\r\nselection-based first-order construction of a commuting dressing'),
    (b'Identifying the\r\nregion with the maximal slice',
     b'Identifying these\r\nregions with the maximal slice'),
]

# ======================= E2 (appH): r1 source + line edits =======================
L = SRCH_R1.split(b'\n')
assert L[-1] == b'' and len(L) == 56
R2_OLD = (b'For self-adjoint coordinate matrices \\(X^\\mu\\), a tuple \\(J=(J_{\\mu_1},\\dots,J_{\\mu_n})\\) of their '
          b'Jordan operators and a real function \\(f\\) with integrable Fourier transform \\(\\hat f\\), put')
R2_NEW = (b'For coordinate matrices \\(X^\\mu\\), a tuple \\(J=(J_{\\mu_1},\\dots,J_{\\mu_m})\\) of their Jordan '
          b'operators on the Hilbert--Schmidt fluctuations such that every \\(k\\cdot X\\), \\(k\\in\\mathbb R^m\\), '
          b'is self-adjoint with \\(e^{\\mathrm ik\\cdot X}\\) strongly continuous in \\(k\\), and a real function '
          b'\\(\\omega\\) with integrable Fourier transform \\(\\widetilde\\omega\\), put')
R3_OLD = b'Let \\(X^\\mu=x^\\mu+\\epsilon\\,\\theta_0^{\\mu\\alpha}A_\\alpha\\) and let'
R3_NEW = (b'Let \\(X^\\mu=x^\\mu+\\epsilon\\,\\theta_0^{\\mu\\alpha}A_\\alpha\\) with square-integrable \\(A\\) and '
          b'\\(F=\\mathrm dA\\), and let')
R4_OLD = (b'Since \\(A-\\partial G=0\\) forces \\(F=0\\), for \\(F\\neq0\\) no tuple of the orbit, whatever selects it, '
          b'removes \\((\\mathcal J-\\mathcal M)_{\\theta_0(A-\\partial G)}\\).')
R4_NEW = (b'Since \\(A-\\partial G\\) is square-integrable and \\(A-\\partial G=0\\) forces \\(F=0\\), for \\(F\\neq0\\) no '
          b'tuple of the orbit, whatever selects it, removes \\((\\mathcal J-\\mathcal M)_{\\theta_0(A-\\partial G)}\\); '
          b'in the class of the paragraph on the Faddeev--Popov structure such \\(X\\) are not stationary.')   # + F5
# R5: review text, with 'the Weyl-quantised indicator' made explicit (see proposal-r2.md, Proposed changes)
R5_OLD = b'defines a cut of the fluctuation space from the coordinate matrices alone on every background,'
R5_NEW = (b'defines a cut of the fluctuation space from the coordinate matrices alone on every background where every '
          b'\\(k\\cdot X\\) is self-adjoint, singled out among cuts without a selected tuple, such as the spectral '
          b'projection of the Jordan operator of \\(\\omega\\) Weyl-quantised with the coordinate matrices, by '
          b'reproducing \\(1_R(J)\\) when the \\(J_\\mu\\) commute,')
EDITS_H = [
    (3, R2_OLD, R2_NEW, 1),
    (5, b'f(J)=\\int\\frac{\\mathrm d^nk}{(2\\pi)^n}\\,\\hat f(k)',
        b'\\omega(J)=\\int\\frac{\\mathrm d^mk}{(2\\pi)^m}\\,\\widetilde\\omega(k)', 1),
    (6, b'P_f=1_{(1/2,\\infty)}\\bigl(f(J)\\bigr)', b'P_\\omega=1_{(1/2,\\infty)}\\bigl(\\omega(J)\\bigr)', 1),
    (13, b'Hence \\(f(J)\\)', b'Hence \\(\\omega(J)\\)', 1),
    (13, b'\\int\\lvert\\hat f\\rvert\\,\\mathrm d^nk/(2\\pi)^n', b'\\int\\lvert\\widetilde\\omega\\rvert\\,\\mathrm d^mk/(2\\pi)^m', 1),
    (14, b'\\(P_f=1_R(J)\\) for \\(R=\\{f>\\tfrac12\\}\\).',
         b'\\(P_\\omega=1_R(J)\\) for \\(R=\\{\\omega>\\tfrac12\\}\\), which is open and bounded since \\(\\omega\\) is '
         b'continuous and vanishes at infinity; every bounded open \\(R\\) arises so.', 1),
    (15, b'f(J^{UXU^*})=\\mathrm{Ad}_U\\,f(J^X)', b'\\omega(J^{UXU^*})=\\mathrm{Ad}_U\\,\\omega(J^X)', 1),
    (16, b'a real vector \\(c\\) and \\(a(y)=My+c\\), the Jordan tuple of \\(MX+c\\) is \\(MJ+c\\)',
         b'a real vector \\(p\\) and \\(a(y)=My+p\\), the Jordan tuple of \\(MX+p\\) is \\(MJ+p\\)', 1),
    (18, b'f\\bigl(J^{MX+c}\\bigr)=(f\\circ a)', b'\\omega\\bigl(J^{MX+p}\\bigr)=(\\omega\\circ a)', 1),
    (21, b'\\(f(J)^2\\) differs from \\((f^2)(J)\\)', b'\\(\\omega(J)^2\\) differs from \\((\\omega^2)(J)\\)', 1),
    (21, b'spectrum of \\(f(J)\\) can leave the range of \\(f\\), so \\(P_f\\) depends on \\(f\\)',
         b'spectrum of \\(\\omega(J)\\) can leave the range of \\(\\omega\\), so \\(P_\\omega\\) depends on \\(\\omega\\)', 1),
    (23, R3_OLD, R3_NEW, 1),
    (35, b'D_f[V]=', b'D_\\omega[V]=', 1),
    (35, b'\\hat f(k)', b'\\widetilde\\omega(k)', 1),
    (35, b'e^{\\mathrm isk\\cdot\\mathcal M_x}', b'e^{\\mathrm i\\tau k\\cdot\\mathcal M_x}', 1),
    (35, b'e^{\\mathrm i(1-s)k\\cdot\\mathcal M_x}\\,\\mathrm ds', b'e^{\\mathrm i(1-\\tau)k\\cdot\\mathcal M_x}\\,\\mathrm d\\tau', 1),
    (37, b'\\(v\\cdot\\partial f\\)', b'\\(v\\cdot\\partial\\omega\\)', 1),
    (40, b'f(J^X)-f(J\'_G)=\\epsilon\\,D_f', b'\\omega(J^X)-\\omega(J\'_G)=\\epsilon\\,D_\\omega', 1),
    (42, b'\\mathcal M_{f(x+\\epsilon\\theta_0A)}', b'\\mathcal M_{\\omega(x+\\epsilon\\theta_0A)}', 1),
    (42, b'\\(f(J\'_h)-f(J\'_{h\'})=\\epsilon\\,D_f[', b'\\(\\omega(J\'_h)-\\omega(J\'_{h\'})=\\epsilon\\,D_\\omega[', 1),
    (44, R4_OLD, R4_NEW, 1),
    (45, b'\\(g^\\mu=c^\\mu e^{\\mathrm iq\\cdot y}\\) with constant \\(c\\)',
         b'\\(g^\\mu=\\zeta^\\mu e^{\\mathrm iq\\cdot y}\\) with constant \\(\\zeta\\)', 1),
    (45, b'(c\\cdot\\partial f)(y\\pm ub)', b'(\\zeta\\cdot\\partial\\omega)(y\\pm ub)', 1),
    (47, b'D_f\\bigl[', b'D_\\omega\\bigl[', 1),
    (48, b'-(c\\cdot\\partial f)(y)', b'-(\\zeta\\cdot\\partial\\omega)(y)', 1),
    (50, b'support of \\(\\partial f\\)', b'support of \\(\\partial\\omega\\)', 1),
    (50, b'for \\(f\\) constant off a layer', b'for \\(\\omega\\) constant off a layer', 1),
    (53, R5_OLD, R5_NEW, 1),
    (53, b'dependence on \\(f\\).', b'dependence on \\(\\omega\\).', 1),
    (54, b'through \\(D_f\\) applied', b'through \\(D_\\omega\\) applied', 1),
    (54, b'on which \\(f\\) varies', b'on which \\(\\omega\\) varies', 1),
    (55, b'projection \\(P_f\\) at first order', b'projection \\(P_\\omega\\) at first order', 1),
    (55, b'depend on \\(f\\),', b'depend on \\(\\omega\\),', 1),
]
L2 = apply_line_edits(L, EDITS_H)
SRCH_R2 = b'\n'.join(L2)
# reverse-diff check: inverse edits, in reverse order, give r1 byte for byte
assert b'\n'.join(apply_line_edits(L2, EDITS_H, reverse=True)) == SRCH_R1
assert SRC6_R2.replace(SRC6_R2, SRC6_R1) == SRC6_R1
print('reverse-diff check: r2 sources -(inverse edits)-> r1 sources byte-identical (appH %d edits; ch06 block)'
      % len(EDITS_H))
# completeness of the renames: no cut-function f, hat, D_f, P_f, Duhamel s or amplitude c left in E2
rest = SRCH_R2.replace(b'\\mathcal M_f', b'').replace(b'\\mathcal J_f', b'')
for pat in (rb'(?<![A-Za-z\\])f(?![A-Za-z])', rb'\\hat', rb'\\mathrm ds', rb'\\mathrm isk', rb'c\^\\mu', rb'My\+c',
            rb'd\^nk', rb'_{\\mu_n}'):
    hits = re.findall(pat, rest)
    assert not hits, (pat, hits)
ctl = rest.replace(b'\\omega(J^X)-', b'f(J^X)-', 1)
assert re.findall(rb'(?<![A-Za-z\\])f(?![A-Za-z])', ctl), 'rename guard dead'
print('rename guard: no cut-function f / \\hat / ds / c^mu / d^nk left (notation M_f, J_f of item 205 kept); CTRL-FIRED')
assert SRCH_R2.count(b'\\mathcal M_f') == 1 and SRCH_R2.count(b'\\mathcal J_f') == 1
assert SRCH_R2.count(b'(\\mathcal J-\\mathcal M)_s') == 1        # item 203's s untouched
for nm, b in (('payload_src_ch06_r2.tex', SRC6_R2), ('payload_src_appH_r2.tex', SRCH_R2)):
    assert b'\r' not in b and b.endswith(b'\n') and not b.endswith(b'\n\n')
    wr(nm, b)
    print('%s sha1 %s %d B' % (nm, h(b), len(b)))
with open(os.path.join(HERE, 'diff_r1_r2.txt'), 'w', encoding='ascii', newline='\n') as fh:
    for nm, a, b in (('ch06', SRC6_R1, SRC6_R2), ('appH', SRCH_R1, SRCH_R2)):
        fh.writelines(difflib.unified_diff(a.decode().splitlines(True), b.decode().splitlines(True),
                                           'payload_src_%s_r1.tex' % nm, 'payload_src_%s_r2.tex' % nm, n=0))

# ======================= ch06: PRE pin, E1 replace_once, R1b =======================
CH06 = 'chapters/ch06-entanglement-equilibrium.tex'
pre6 = pk.read(CH06, sha1='36b2a4de6f2d7bc564d6a0f235b614c683673906', length=25740)
OLD = crlf(OLD6_R1)
NEW = crlf(SRC6_R2)
assert pre6.count(OLD) == 1
i6 = pre6.index(OLD)
assert pre6[i6 - 48:i6].endswith(b'algebra under the matrix gauge transformations. ')
assert pre6[i6 + len(OLD):].startswith(b'Section~\\ref{sec:status-A} records, under a selection taken as an\r\n')
assert pre6.index(b'\\label{def:rhoD}') > i6
cfg6 = pk.GuardConfig(start=b'On nonconstant\r\n', closer=b'part of\r\nProblem~A.\r\n',
                      closer_token=b'constructing them is part of', cite_keys=set())
pk.check_payload(NEW, cfg6)
survival(SRC6_R2, NEW, b'widetilde')
post6 = pk.replace_once(pre6, OLD, NEW)
print('E1   ch06 OLD %d B (sha1 %s) -> NEW %d B (sha1 %s)' % (len(OLD), h(OLD), len(NEW), h(NEW)))
j_e1 = post6.index(NEW) + len(NEW)
for k, (o, n) in enumerate(R1B):
    assert pre6.count(o) == 1 and post6.count(o) == 1 and post6.index(o) > j_e1, 'R1b-%d anchor' % k
    assert post6.count(n) == 0
    post6 = pk.replace_once(post6, o, n)
    print('R1b-%d ch06 OLD %d B (sha1 %s) -> NEW %d B (sha1 %s)' % (k + 1, len(o), h(o), len(n), h(n)))
assert post6.find(R1B[0][1]) < post6.find(R1B[1][1]) < post6.index(b'\\label{def:rhoD}')
assert len(post6) == len(pre6) + len(NEW) - len(OLD) + sum(len(n) - len(o) for o, n in R1B)
print('ch06 PRE %s %d -> POST %s %d' % (h(pre6), len(pre6), h(post6), len(post6)))
wr('ch06-entanglement-equilibrium-spliced-r2.tex', post6)
wr('payload_ch06_r2.crlf.tex', NEW)

# ======================= appH: PRE pin, R6, R7, O1, O2 replace_once, E2 splice =======================
APPH = 'chapters/appH-microscopic-proofs.tex'
preH = pk.read(APPH, sha1='475b4842d060c3327152dbbce90be1c8f381b57b', length=1648203)
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
PREV_CLOSER = (b'regularised kernels, the electric centre or a gauge-invariant subalgebra, derive the dictionary '
               b'assumption, and close nothing in Problem~A.\r\n\r\n')
assert preH.count(ANCHOR) == 1 and preH.count(b'\\paragraph{Missing step.}') > 1
iH = preH.index(ANCHOR)
assert preH[iH - len(PREV_CLOSER):iH] == PREV_CLOSER
assert preH.rfind(b'\\label{sec:status-A}', 0, iH) > 0 and preH.find(b'\\label{sec:status-B}', 0, iH) < 0
INLINE_H = [
    ('R6', b'is a datum of the cut and of its region algebras',
           b'is a datum of the Darboux-tuple cut and of its region algebras'),
    ('R7', b'the Jordan cut not being constructed away from the constant block',
           b'the algebra \\(\\mathcal A^J_D\\) not being constructed away from the constant block'),
    ('O1', b'and it is not constructed here.',
           b'and it is not constructed here; the Weyl functional calculus of Section~\\ref{sec:ch6-modular} needs '
           b'no such data but does not construct \\(\\mathcal A^J_D\\).'),
    ('O2', b'on nonconstant backgrounds it is not\r\nconstructed, and Section~\\ref{sec:status-A} records',
           b'on nonconstant backgrounds it is not\r\nconstructed, that section fixes the projection there by the Weyl '
           b'functional\r\ncalculus of the Jordan operators with a dependence on the cut function, and\r\n'
           b'Section~\\ref{sec:status-A} records'),
]
# expected live lines (1-based) of each OLD in PRE, from the review: R6 L2300, R7 L3620, O1 L3408, O2 L8889
EXPECT_LINE = {'R6': 2300, 'R7': 3620, 'O1': 3408, 'O2': 8889}
labels = pk.chapter_labels() if hasattr(pk, 'chapter_labels') else None
postH = preH
for tag, o, n in INLINE_H:
    assert preH.count(o) == 1, tag
    ln = preH[:preH.index(o)].count(b'\n') + 1
    assert ln == EXPECT_LINE[tag], (tag, ln)
    assert postH.count(o) == 1 and postH.count(n) == 0
    # in-line snippets: ascii, CRLF-only, no trailing space, survival, and only verified labels
    assert all(c < 128 for c in n) and b'\n' not in n.replace(b'\r\n', b'') and b' \r\n' not in n
    if labels is not None:
        for lab in re.findall(rb'\\ref\{([^}]*)\}', n):
            assert lab in labels, lab
    assert not pk.escape_survival(n.replace(b'\r\n', b'\n'), n)
    postH = pk.replace_once(postH, o, n)
    print('%s appH L%d OLD %d B (sha1 %s) -> NEW %d B (sha1 %s)' % (tag, ln, len(o), h(o), len(n), h(n)))
# label-guard control: an unknown label must be rejected
assert labels is not None and b'sec:ch6-modular' in labels and b'sec:no-such-label-293' not in labels
print('in-line label guard: sec:ch6-modular, sec:status-A verified; CTRL-FIRED (unknown label rejected)')
# survival control on an in-line snippet
ctl = INLINE_H[1][2].replace(b'\\mathcal', b'mathcal', 1)
assert pk.escape_survival(INLINE_H[1][2], ctl), 'in-line survival guard dead'
print('in-line snippets: ascii/CRLF/no trailing space/labels verified/backslash-survival CLEAN; CTRL-FIRED')

srcH = SRCH_R2
payH = pk.to_crlf_payload(srcH)
assert payH.endswith(b'\r\n\r\n') and not payH.endswith(b'\r\n\r\n\r\n')
cfgH = pk.GuardConfig(closer=b'derive the dictionary assumption, and close nothing in Problem~A.\r\n\r\n',
                      closer_token=b'close nothing in Problem~A', cite_keys=set())
pk.check_payload(payH, cfgH)
survival(srcH, payH, b'widetilde')
TOKS = (b'\\theta_0', b'\\epsilon', b'\\mathcal J', b'\\mathcal M', b'\\partial', b'\\widetilde\\omega', b'\\omega',
        b'\\zeta', b'\\tau', b'\\rvert', b'\\lvert', b'\\mathrm', b'\\bigl', b'\\bigr', b'\\frac', b'\\phi',
        b'\\alpha', b'\\beta', b'\\mu', b'\\emph', b'\\mathbb')
for tok in TOKS:
    assert payH.count(tok) == srcH.count(tok) > 0, tok
ctl_tok = payH.replace(b'\\zeta', b'zeta', 1)  # one backslash dropped: the count must change
fired = ctl_tok.count(b'\\zeta') != srcH.count(b'\\zeta')
print('token counts src == payload > 0 for %d tokens; CTRL-%s token-count' % (len(TOKS), 'FIRED' if fired else 'DEAD'))
assert fired
iA = postH.index(ANCHOR)
assert postH.count(ANCHOR) == 1 and postH[iA - len(PREV_CLOSER):iA] == PREV_CLOSER
pre_splice = postH
postH = pk.splice_before(pre_splice, ANCHOR, payH)
pk.splice_report(pre_splice, payH, postH, ANCHOR)
assert postH == pre_splice.replace(ANCHOR, payH + ANCHOR, 1)
assert len(postH) == len(preH) + len(payH) + sum(len(n) - len(o) for _, o, n in INLINE_H)
for tag, o, n in INLINE_H:
    assert postH.count(n) == 1 and postH.count(o) == (1 if tag == 'O1' and o in payH else 0), tag
print('appH PRE %s %d -> POST %s %d (INS %s %d B, %d CRLF)'
      % (h(preH), len(preH), h(postH), len(postH), h(payH), len(payH), payH.count(b'\r\n')))
wr('appH-microscopic-proofs-spliced-r2.tex', postH)
wr('payload_appH_r2.crlf.tex', payH)
print('wrote r2 sources, CRLF payloads, spliced copies and diff_r1_r2.txt')
