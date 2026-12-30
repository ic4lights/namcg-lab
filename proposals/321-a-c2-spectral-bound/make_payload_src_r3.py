# -*- coding: utf-8 -*-
"""Build payload_src_r3.tex from payload_src_r2.tex by asserted, exactly-once
replacements, so that no unrelated byte of the round-2 payload can drift.

Each replacement is applied with replace_once semantics and the byte accounting is
printed.  The r2 source is left byte-identical (control target).

Run from the repository root:
    python -I proposals/321-a-c2-spectral-bound/make_payload_src_r3.py
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'payload_src_r2.tex')
DST = os.path.join(HERE, 'payload_src_r3.tex')

# ---------------------------------------------------------------------------
# (tag, old, new).  Each `old` must occur exactly once in the r2 source.
# ---------------------------------------------------------------------------

# m-a: match the pack's own separation rule.  explore_321r2.m_of uses
# max(1, round(b*n)), so the r2 payload's floor(bn) described a different family.
E_MA_OLD = r"""at separation \(m=\max(1,\lfloor bn\rfloor)\)"""
E_MA_NEW = r"""at separation \(m=\max(1,\operatorname{round}(bn))\)"""

# M-B: delta_s is a width in LATTICE SITES; the physical width is delta_s/n.
# Aligns verbatim with appH L3149 ("The width \delta_s is measured in lattice
# sites, so a fixed \delta_s has physical width \delta_s/n -> 0 under refinement,
# and \delta_s proportional to n is the fixed-physical-width family").
# H2 additionally states the gluing and range conditions S(0)=0, S(1)=1,
# 0<=S<=1 and monotonicity of the step.  These are not new restrictions: the
# round-2 chain already used ||h||_inf <= 1 (needs 0<=S<=1), the boundary terms
# of the Abel summation vanish only if the collar glues (needs S(0)=0, S(1)=1),
# and TV(chi) <= 1 needs monotonicity.  All five steps in the pack satisfy them.
E_MB_OLD = r"""Let the physical collar width be \(\delta_s=cn\) with \(c\in(0,1)\) fixed, and let the cut have compact support with a step \(S\) that is twice continuously differentiable on the closed interval \([0,1]\), so that \(M_1=\sup|S'|\) and \(M_2=\sup|S''|\) are finite by compactness, and suppose"""
E_MB_NEW = r"""Let the collar width in lattice sites be \(\delta_s=cn\) with \(c\in(0,1)\) fixed, so that the physical width \(\delta_s/n=c\) is fixed under refinement, and let the cut have compact support with a monotone step \(S\) satisfying \(S(0)=0\), \(S(1)=1\) and \(0\le S\le1\) that is twice continuously differentiable on the closed interval \([0,1]\), so that \(M_1=\sup|S'|\) and \(M_2=\sup|S''|\) are finite by compactness, and suppose"""

# M-C (repair (a): carry the collar-end boundary term) + m-b (state the TV bound
# instead of asserting the value 2).  The round-2 fourth bound ||D^2h||_1 <=
# 2 M_2 / delta_s is false: M_2 controls only the bulk of the second difference,
# not the collar-end jumps of D chi.  For the linear step S(t)=t, a C^inf member
# of the stated class with M_2 = 0, the measured value is ||D^2h||_1 = 4/delta_s.
# The repair is ||D^2h||_1 <= 2(M_2 + 8 M_1)/delta_s, giving K = 40 M_1 + 4 M_2
# in place of 8 M_1 + 4 M_2.
E_MC_OLD = r"""and with the four bounds below this is \(\|D^2g\|_1\le(8M_1+4M_2)/\delta_s=:K/\delta_s\), using \(\|h\|_\infty\le1\), \(\|Dh\|_1\le2\,\mathrm{TV}(\chi)=2\), \(\|Dh\|_\infty\le2M_1/\delta_s\) and \(\|D^2h\|_1\le2M_2/\delta_s\). Since"""
E_MC_NEW = r"""and with the four bounds below this is \(\|D^2g\|_1\le K/\delta_s\) with \(K=40M_1+4M_2\), using \(\|h\|_\infty\le1\), \(\|Dh\|_1\le2\,\mathrm{TV}(\chi)\le2\) for a cut with \(\chi[y]\in[0,1]\), \(\|Dh\|_\infty\le2M_1/\delta_s\) and \(\|D^2h\|_1\le2(M_2+8M_1)/\delta_s\). The fourth of these carries the collar-end term that \(M_2\) alone does not see: \(M_2\) bounds the bulk of the second difference of \(\chi\), while at each collar end \(D\chi\) jumps by at most \(M_1/\delta_s\) and at most four lattice sites have a three-point stencil straddling a collar end, which contributes \(8M_1/\delta_s\) in total. Since"""

# M-A: the reflection fold replaces the ARGUMENT, not the box size.
E_MA2_OLD = r"""for every \(q\in[1,2n-1]\) with \(n\) replaced by \(r(q)\)."""
E_MA2_NEW = r"""for every \(q\in[1,2n-1]\) with \(q\) replaced by \(r(q)\)."""

# m-c: name the divergent sums.  The round-2 sentence cited the convergent
# SECOND-order Psi_p = sum pi H_p/p^3 as though it were the object produced by
# one integration by parts.  One integration by parts gives |G(q)| = O(n/q) even
# for the compact family (the boundary terms vanish under H1 but the first Abel
# term does not), so the constant the one-difference envelope produces in the
# assembly is infinite on BOTH diagonals: sum_p H_p/p on the p-diagonal (the sum
# bound_321 carried explicit partial sums for) and sum_q T_q/q^2 on the
# q-diagonal, with T_q growing like q log q.  Review-r2 snippet 8 names only the
# q-diagonal; the p-diagonal clause is added here so that the sentence is
# complete rather than merely different.
E_MC2_OLD = r"""One integration by parts is provably insufficient for this argument: it produces the envelope \(|G(q)|\lesssim1/q\), and \(\sum_p\pi H_p/p^3\) converges while the corresponding \(1/q^2\)-weighted sum over the reflected range does not absorb the \(T_q\) growth, so the second-order Abel step and the vanishing of the lattice-end data are both needed."""
E_MC2_NEW = r"""One integration by parts is provably insufficient for this argument: the first Abel term survives as \(O(n/q)\), and the constant the resulting envelope produces is infinite, \(\sum_p H_p/p\) on the \(p\)-diagonal and \(\sum_q T_q/q^2\) on the \(q\)-diagonal with \(T_q\) growing like \(q\log q\), so the second-order Abel step and the vanishing of the lattice-end data are both needed."""

# m-e: one clause separating the compactly supported family from the smooth
# profile of the preceding paragraph, for which no bound is derived there.
E_ME_OLD = r"""The result above is a bound on \(C_2\) uniform in the refinement,"""
E_ME_NEW = r"""The bound is a statement about the compactly supported family defined above; it does not apply to the smooth profile of the preceding paragraph, whose ramp attains its endpoint values only in the limit. The result above is a bound on \(C_2\) uniform in the refinement,"""

EDITS = [
    ('m-a', E_MA_OLD, E_MA_NEW),
    ('M-B', E_MB_OLD, E_MB_NEW),
    ('M-C/m-b', E_MC_OLD, E_MC_NEW),
    ('M-A', E_MA2_OLD, E_MA2_NEW),
    ('m-c', E_MC2_OLD, E_MC2_NEW),
    ('m-e', E_ME_OLD, E_ME_NEW),
]


def main():
    src = open(SRC, 'rb').read()
    print('SRC   payload_src_r2.tex  sha256 %s  %d B'
          % (hashlib.sha256(src).hexdigest()[:16], len(src)))
    out = src
    for tag, old, new in EDITS:
        ob, nb = old.encode('ascii'), new.encode('ascii')
        n = out.count(ob)
        assert n == 1, '%s: anchor occurs %d times (need exactly 1)' % (tag, n)
        i = out.index(ob)
        out = out[:i] + nb + out[i + len(ob):]
        print('  %-8s at byte %-6d  %+5d B  (%d B -> %d B)'
              % (tag, i, len(nb) - len(ob), len(ob), len(nb)))
    assert out != src
    assert b'\r' not in out, 'source must stay LF'
    assert all(c < 128 for c in out), 'source must stay ASCII'
    assert not out.startswith(b'\xef\xbb\xbf'), 'no BOM'
    open(DST, 'wb').write(out)
    print('WROTE payload_src_r3.tex  sha256 %s  %d B  (LF, ASCII, no BOM)'
          % (hashlib.sha256(out).hexdigest()[:16], len(out)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())