# -*- coding: utf-8 -*-
r"""Item 179 r2 wording edit.  Run from the repo root:
    python proposals/179-a-rank4-k0-charge-structural/edit179_r2.py
Reads payload_src_r1.tex (pinned, never modified), applies the gatekeeper's R1/R2 and R3 snippets VERBATIM and the
optional m4 regularity wording, each exactly once, with stale-text controls, and writes payload_src_r2.tex.
All literals are raw strings (backslash survival)."""
import hashlib, os

D = 'proposals/179-a-rank4-k0-charge-structural'
R1_SHA1, R1_LEN = '27865790d3efa52cfcf23bd7617f41287f084941', 10896
src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == R1_SHA1 and len(src) == R1_LEN, 'r1 source pin mismatch'
print('r1 source pin OK: sha1 %s %d B' % (R1_SHA1, R1_LEN))
s = src.decode('ascii')
nl = '\r\n' if '\r\n' in s else '\n'
print('r1 source EOL: %s' % ('CRLF' if nl == '\r\n' else 'LF'))

# (R3) gatekeeper snippet, verbatim
R3_OLD = r"""The cone is needed: a support point at \((\varsigma,\upsilon)=(1/2,10)\) is moved to \(\varsigma<0\) by \(b=-\mathrm i/5\)."""
R3_NEW = r"""Without the cone the inclusion fails: a support point at \((\varsigma,\upsilon)=(1/2,10)\) is moved to \(\varsigma<0\) by \(b=-\mathrm i/5\)."""

# (R1, R2) gatekeeper snippet, verbatim (two lines)
R12_OLD = (r"""With the normalization of Equation~\eqref{eq:appB-BW}, where a modular Hamiltonian is \(2\pi\) times the boost charge, an identification of \(K_0\) in this sector must therefore show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\) for such an \(\mathcal M\)."""
           + nl +
           r"""If \(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\), this is equivalent to the one-particle identity""")
R12_NEW = (r"""With the normalization of Equation~\eqref{eq:appB-BW} at \(\kappa=1\), where a modular Hamiltonian is \(2\pi\) times the boost charge, an identification of \(K_0\) with a modular Hamiltonian in this sector must show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\) for a von Neumann algebra \(\mathcal M\) with \(\Psi_{\mathrm F}\) cyclic and separating; the classification constrains this only when \(\mathcal M\) satisfies the regularity hypothesis."""
           + nl +
           r"""For such a regular \(\mathcal M\), if \(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\), the identification is equivalent to the one-particle identity""")

# (m4, optional) explicit regularity; \(N\) is the matrix size in sec:status-A, so the neighbourhood is \(\mathcal O_{\mathcal M}\)
M4_OLD = r"""satisfies the same regularity, and has"""
M4_NEW = (r"""is regular, in that \(\Psi_{\mathrm F}\) is cyclic for"""
          + nl + r"""\[""" + nl +
          r"""\bigcap_{g\in\mathcal O_{\mathcal M}}\Gamma_{\mathrm F}(\pi(g))\,\mathcal M\,\Gamma_{\mathrm F}(\pi(g))^*"""
          + nl + r"""\]""" + nl +
          r"""for some identity neighbourhood \(\mathcal O_{\mathcal M}\) of \(G_-\), and has""")

EDITS = (('R3', R3_OLD, R3_NEW), ('R1R2', R12_OLD, R12_NEW), ('m4', M4_OLD, M4_NEW))
for name, old, new in EDITS:
    assert s.count(old) == 1, '%s: old text occurs %d times' % (name, s.count(old))
    assert s.count(new) == 0, '%s: new text already present' % name
    s = s.replace(old, new, 1)
    assert s.count(old) == 0 and s.count(new) == 1, name + ' not applied exactly once'
    print('%s applied exactly once (old %d B -> new %d B)' % (name, len(old), len(new)))

# stale-text controls: no r1 wording survives
STALE = (r'The cone is needed', r'for such an \(\mathcal M\).', r'must therefore show',
         r'this is equivalent to the one-particle identity', r'satisfies the same regularity',
         r'Equation~\eqref{eq:appB-BW}, where')
left = [t for t in STALE if t in s]
print('stale-text (%d): ' % len(STALE) + ('CLEAN' if not left else repr(left)))
assert not left
r1 = src.decode('ascii')
assert all(t in r1 for t in STALE), 'stale control dead: a stale token is absent from r1'
print('CTRL-FIRED stale-text (all %d stale tokens present in r1 source)' % len(STALE))

out = s.encode('ascii')
assert out.count(b'\\') == src.count(b'\\') + sum(n.count('\\') - o.count('\\') for _, o, n in EDITS)
print('backslash count: r1 %d -> r2 %d (delta %+d matches edits)' % (src.count(b'\\'), out.count(b'\\'),
      out.count(b'\\') - src.count(b'\\')))
open(os.path.join(D, 'payload_src_r2.tex'), 'wb').write(out)
print('payload_src_r2.tex: sha1 %s %d B' % (hashlib.sha1(out).hexdigest(), len(out)))
