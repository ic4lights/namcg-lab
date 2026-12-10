# -*- coding: utf-8 -*-
"""Round-2 payload edit: payload_src_r1.tex -> payload_src_r2.tex.

Fold the gatekeeper's round-1 findings into a NEW source file; the r1 source and
every r1 artifact are left byte-untouched.

  M1  delete line 3 (the "form \eta drops out" sentence)  [review M1, required]
  m1  "the datum \(S\)" -> "the ordering datum \(S\)"      [review m1, x2: L2, L31]
  m3  introduce the coefficients as real                   [review m3, L29]
  m4  "the inverse of this commutator matrix is"
      -> "the inverse of the coefficient matrix of this commutator map is"
                                                            [review m4, L39]

All edits are string replacements with asserted occurrence counts; the script
fails loudly if any anchor is not found exactly the expected number of times.
Line endings are LF in the source (the generator converts to CRLF).
"""
import hashlib, sys

SRC = 'proposals/183-a-rank4-k0-noncentral-theta/payload_src_r1.tex'
DST = 'proposals/183-a-rank4-k0-noncentral-theta/payload_src_r2.tex'

src = open(SRC, 'rb').read()
assert hashlib.sha1(src).hexdigest() == '7c12e8339004f23ff4a60eb3a3840c2c74fd0449', 'r1 source pin moved'
assert len(src) == 9024, 'r1 source length moved'
assert b'\r\n' not in src, 'r1 source must be LF'

def rep(data, old, new, n):
    c = data.count(old)
    assert c == n, 'anchor %r occurs %d times, expected %d' % (old[:50], c, n)
    return data.replace(old, new)

# ---- M1: delete line 3 (the eta sentence), including its trailing newline ----
m1_line = (rb'The formula for \(K_0\) in the free/Poisson lemma contracts \(\Theta^{-1}\)'
           rb' with two matrices, so the form \(\eta\) drops out of it.' + b'\n')
src = rep(src, m1_line, b'', 1)

# ---- m1: name the ordering datum (two occurrences: the "Keep the ..." list and the order-weight sentence) ----
src = rep(src, rb'the datum \(S\)', rb'the ordering datum \(S\)', 2)

# ---- m3: introduce the coefficients of H = c_k X_k as real ----
src = rep(src,
          rb'and on \(H=\mathsf c_kX_k\) the printed order alone gives',
          rb'and on \(H=\mathsf c_kX_k\) with real coefficients \(\mathsf c_k\) the printed order alone gives',
          1)

# ---- m4: the inverse is of the coefficient (bivector) matrix, not of i*Theta x 1 ----
src = rep(src,
          rb'the inverse of this commutator matrix is',
          rb'the inverse of the coefficient matrix of this commutator map is',
          1)

# ---- M1 regression: eta and "drops out" must now be absent ----
assert src.count(rb'\eta') == 0, 'eta still present after M1 deletion'
assert src.count(rb'drops out') == 0, '"drops out" still present after M1 deletion'
# m1/m3/m4 landed
assert src.count(rb'the ordering datum \(S\)') == 2, 'm1 not applied twice'
assert src.count(rb'with real coefficients \(\mathsf c_k\)') == 1, 'm3 not applied'
assert src.count(rb'the inverse of the coefficient matrix of this commutator map is') == 1, 'm4 not applied'
# required-token spine from r1 must survive the edits (checked again by make183_r2.py)
assert src.count(rb'the printed order alone gives \(\tfrac{\mathrm i}{2}H-\ell\mathsf c_0\)') == 1, 'm3 edit broke the printed-order token'

open(DST, 'wb').write(src)
print('EDIT183_R2 OK')
print('  src sha1', hashlib.sha1(open(SRC,'rb').read()).hexdigest(), len(open(SRC,'rb').read()), 'B')
print('  dst sha1', hashlib.sha1(src).hexdigest(), len(src), 'B')
print('  dst lines', src.count(b'\n'), 'bare-LF', src.count(b'\n') - src.count(b'\r\n'))