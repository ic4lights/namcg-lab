# -*- coding: utf-8 -*-
"""Byte-surgery r1 -> r2 payload source (item 196, round 2).

Reads payload_src_r1.tex (LF source of record, never modified), applies the four
gatekeeper-directed replacements, and writes payload_src_r2.tex.  Every anchor is
asserted to occur exactly once before replacement.  EVERY literal backslash below
is written doubled (\\) inside byte literals: single-backslash literals would hit
the valid-escape traps (\\r in \\rvert -> CR, \\a in \\arg -> bell, \\v in \\varphi
-> VT; the item-144 lesson).  No .replace() on backslashes is used at all.

Replacements:
  R-1 (L10 display): the character's radial exponent s -> alpha, matching the
      recorded lifted family (appH L1651: (|1+q|/|q|)^{i alpha} e^{i n arg((1+q)/q)}).
  F-1 (L12): "every non-lifted member breaks" -> "every member that is not
      almost-everywhere lifted breaks" (a.e.-class reading, gatekeeper snippet).
  F-3 (L13): "is then a continuous homomorphism of C*, hence a character, and
      phi is lifted" -> "then obeys the homomorphism equation off that locus, and
      the circle and radial factors are each forced to be a character, so phi is
      lifted" (gatekeeper snippet).
  R-2 (L16 closer): restore "of Definition~\\ref{def:rhoD}" /
      "of Definition~\\ref{def:Uent}" clauses (labels verified in chapter_labels).

All other bytes are preserved exactly; the file stays LF with no trailing newline
(same convention as r1: 16 lines, 15 LF).
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))

src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
sha_before = hashlib.sha1(src).hexdigest()
print('r1 SRC sha1 %s  %d B' % (sha_before, len(src)))

lines = src.split(b'\n')
assert len(lines) == 16, 'r1 must have 16 lines, got %d' % len(lines)
assert not src.endswith(b'\n') and src.count(b'\n') == 15, 'r1 line structure changed'
assert b'\r' not in src

def rep(data, old, new, tag):
    n = data.count(old)
    assert n == 1, 'anchor %s occurs %d times (must be exactly once)' % (tag, n)
    return data.replace(old, new, 1)

# ---- R-1: L10 character display, s -> alpha --------------------------------
old10 = (b'\\psi(\\mathsf r)=\\lvert\\mathsf r\\rvert^{\\mathrm is}e^{\\mathrm in\\arg\\mathsf r},'
         b'\\qquad \\mathrm s\\in\\mathbb R,\\quad \\mathrm n\\in\\mathbb Z,')
new10 = (b'\\psi(\\mathsf r)=\\lvert\\mathsf r\\rvert^{\\mathrm i\\alpha}e^{\\mathrm in\\arg\\mathsf r},'
         b'\\qquad \\alpha\\in\\mathbb R,\\quad \\mathrm n\\in\\mathbb Z,')
assert old10 in lines[9], 'R-1 anchor not on line 10'
out = rep(src, old10, new10, 'R-1 L10 display')

# ---- F-1: L12 equivalence clause -------------------------------------------
old12 = b'the statement that every non-lifted member breaks the cubic term'
new12 = b'the statement that every member that is not almost-everywhere lifted breaks the cubic term'
assert old12 in lines[11], 'F-1 anchor not on line 12'
out = rep(out, old12, new12, 'F-1 L12 equivalence')

# ---- F-3: L13 transported-psi clause ---------------------------------------
old13 = (b'the transported \\(\\psi\\) is then a continuous homomorphism of '
         b'\\(\\mathbb C^{*}\\), hence a character, and \\(\\varphi\\) is lifted')
new13 = (b'the transported \\(\\psi\\) then obeys the homomorphism equation off that locus,'
         b' and the circle and radial factors are each forced to be a character,'
         b' so \\(\\varphi\\) is lifted')
assert old13 in lines[12], 'F-3 anchor not on line 13'
out = rep(out, old13, new13, 'F-3 L13 transported-psi')

# ---- R-2: L16 closer, restore the Definition refs --------------------------
old16 = (b'identify \\(-\\mathrm iK_0\\) with \\(H_D\\) or '
         b'\\(\\mathrm d\\Gamma_{\\mathrm F}(k)\\) with \\(U_{\\mathrm{ent}}\\)')
new16 = (b'identify \\(-\\mathrm iK_0\\) with \\(H_D\\) of Definition~\\ref{def:rhoD} or '
         b'\\(\\mathrm d\\Gamma_{\\mathrm F}(k)\\) with \\(U_{\\mathrm{ent}}\\) of Definition~\\ref{def:Uent}')
assert old16 in lines[15], 'R-2 anchor not on line 16'
out = rep(out, old16, new16, 'R-2 L16 closer refs')

# ---- sanity: pure LF, line count preserved, no trailing newline ------------
assert b'\r' not in out, 'CR introduced'
assert out.count(b'\n') == src.count(b'\n') == 15, 'line count changed'
assert not out.endswith(b'\n'), 'trailing newline convention changed'
assert out.count(b'\n\n') == 0, 'blank line introduced'

dst = os.path.join(HERE, 'payload_src_r2.tex')
with open(dst, 'wb') as fh:
    fh.write(out)
got = open(dst, 'rb').read()
assert got == out
print('r2 SRC sha1 %s  %d B  (delta %+d B)'
      % (hashlib.sha1(got).hexdigest(), len(got), len(got) - len(src)))
print('lines: %d (LF split +1)  CRLF: %d' % (got.count(b'\n') + 1, got.count(b'\r\n')))

# per-line diff record: which lines changed
l2 = got.split(b'\n')
assert len(l2) == 16
for i in range(16):
    mark = 'CHANGED' if l2[i] != lines[i] else 'same   '
    print('  line %2d %s  (%+d B)' % (i + 1, mark, len(l2[i]) - len(lines[i])))
print('r1 source untouched:',
      hashlib.sha1(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()).hexdigest() == sha_before)