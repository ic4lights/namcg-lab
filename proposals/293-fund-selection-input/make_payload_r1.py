#!/usr/bin/env python3
"""Package 293 r1 payload generator (STRUCTURAL - author only).  Run from the repository root:
    python proposals/293-fund-selection-input/make_payload_r1.py
E1 (ch06, definition context before def:rhoD): replace_once of the nonconstant-background sentence.
E2 (appH, sec:status-A): insert one paragraph before Problem A's Missing step, directly after the closer of
    the item-206 paragraph (gauge term of the Gaussian kernel).
Pins both PRE files, runs the payload_kit guards with positive controls, a backslash-survival guard and a
token-count guard (each with a positive control), writes the CRLF payloads and spliced copies into this
folder.  Writes nothing outside this folder.
"""
import hashlib
import os
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/293-fund-selection-input'


def h(b):
    return hashlib.sha1(b).hexdigest()


def load_src(name):
    s = open(os.path.join(HERE, name), 'rb').read()
    assert b'\r' not in s and s.endswith(b'\n') and not s.endswith(b'\n\n'), name
    print('%s sha1 %s %d B' % (name, h(s), len(s)))
    return s


def survival(src, pay, tok):
    diff = pk.escape_survival(src, pay)
    print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
    assert not diff
    ctrl = pay.replace(b'\\' + tok, tok, 1)
    fired = bool(pk.escape_survival(src, ctrl))
    print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
    assert fired


# ---------------- E1: ch06 ----------------
CH06 = 'chapters/ch06-entanglement-equilibrium.tex'
CH06_SHA1, CH06_LEN = '36b2a4de6f2d7bc564d6a0f235b614c683673906', 25740
pre6 = pk.read(CH06, sha1=CH06_SHA1, length=CH06_LEN)
old_src = load_src('old_ch06_r1.tex')
new_src = load_src('payload_src_ch06_r1.tex')
OLD = old_src.replace(b'\n', b'\r\n')
NEW = new_src.replace(b'\n', b'\r\n')
assert pre6.count(OLD) == 1
i6 = pre6.index(OLD)
# context: preceded by the gauge-transformation sentence, followed by the Section~\ref{sec:status-A} pointer
assert pre6[i6 - 48:i6].endswith(b'algebra under the matrix gauge transformations. ')
assert pre6[i6 + len(OLD):].startswith(b'Section~\\ref{sec:status-A} records, under a selection taken as an\r\n')
assert pre6.index(b'\\label{def:rhoD}') > i6
cfg6 = pk.GuardConfig(start=b'On nonconstant\r\n', closer=b'part of\r\nProblem~A.\r\n',
                      closer_token=b'constructing them is part of', cite_keys=set())
pk.check_payload(NEW, cfg6)
survival(new_src, NEW, b'hat')
post6 = pk.replace_once(pre6, OLD, NEW)
assert len(post6) == len(pre6) - len(OLD) + len(NEW)
assert post6 == pre6[:i6] + NEW + pre6[i6 + len(OLD):]
print('E1 ch06 PRE %s %d -> POST %s %d (OLD %d B, NEW %d B, delta %+d)'
      % (h(pre6), len(pre6), h(post6), len(post6), len(OLD), len(NEW), len(NEW) - len(OLD)))
open(os.path.join(HERE, 'ch06-entanglement-equilibrium-spliced-r1.tex'), 'wb').write(post6)
open(os.path.join(HERE, 'payload_ch06_r1.crlf.tex'), 'wb').write(NEW)

# ---------------- E2: appH ----------------
APPH = 'chapters/appH-microscopic-proofs.tex'
APPH_SHA1, APPH_LEN = '475b4842d060c3327152dbbce90be1c8f381b57b', 1648203
preH = pk.read(APPH, sha1=APPH_SHA1, length=APPH_LEN)
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
PREV_CLOSER = (b'regularised kernels, the electric centre or a gauge-invariant subalgebra, derive the dictionary '
               b'assumption, and close nothing in Problem~A.\r\n\r\n')
PREV_HEAD = b'\\paragraph{The gauge term of the Gaussian kernel and the Moyal remainder of the dressed Darboux-tuple cut'
assert preH.count(ANCHOR) == 1 and preH.count(b'\\paragraph{Missing step.}') > 1
iH = preH.index(ANCHOR)
assert preH[iH - len(PREV_CLOSER):iH] == PREV_CLOSER, 'anchor must directly follow the item-206 closer'
j = preH.rfind(PREV_HEAD, 0, iH)
assert j > 0 and preH.find(b'\\paragraph{', j + 1) == iH
assert preH.rfind(b'\\label{sec:status-A}', 0, iH) > 0 and preH.find(b'\\label{sec:status-B}', 0, iH) < 0
secA = preH[preH.rfind(b'\\label{sec:status-A}', 0, iH):iH]
assert secA.count(b'\\paragraph{Dependence of the replica data of the Darboux-tuple cut on the weights') == 1
print('E2 anchor unique (full form); follows the item-206 closer; inside sec:status-A')
srcH = load_src('payload_src_appH_r1.tex')
payH = pk.to_crlf_payload(srcH)
assert payH.endswith(b'\r\n\r\n') and not payH.endswith(b'\r\n\r\n\r\n')
cfgH = pk.GuardConfig(closer=b'derive the dictionary assumption, and close nothing in Problem~A.\r\n\r\n',
                      closer_token=b'close nothing in Problem~A', cite_keys=set())
pk.check_payload(payH, cfgH)
survival(srcH, payH, b'theta_0')
TOKS = (b'\\theta_0', b'\\epsilon', b'\\mathcal J', b'\\mathcal M', b'\\partial', b'\\hat f', b'\\rvert',
        b'\\lvert', b'\\mathrm', b'\\bigl', b'\\bigr', b'\\frac', b'\\phi', b'\\alpha', b'\\beta', b'\\mu', b'\\emph')
for tok in TOKS:
    assert payH.count(tok) == srcH.count(tok) > 0, tok
fired = payH.replace(b'\\rvert', b'\rvert', 1).count(b'\\rvert') != srcH.count(b'\\rvert')
print('token counts src == payload > 0 for %d tokens; CTRL-%s token-count' % (len(TOKS), 'FIRED' if fired else 'DEAD'))
assert fired
postH = pk.splice_before(preH, ANCHOR, payH)
pk.splice_report(preH, payH, postH, ANCHOR)
assert postH == preH.replace(ANCHOR, payH + ANCHOR, 1) and len(postH) == len(preH) + len(payH)
print('E2 appH PRE %s %d -> POST %s %d (INS %s %d B)'
      % (h(preH), len(preH), h(postH), len(postH), h(payH), len(payH)))
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(postH)
open(os.path.join(HERE, 'payload_appH_r1.crlf.tex'), 'wb').write(payH)
print('E1 payload sha1 %s %d B' % (h(NEW), len(NEW)))
print('wrote spliced copies and CRLF payloads')
