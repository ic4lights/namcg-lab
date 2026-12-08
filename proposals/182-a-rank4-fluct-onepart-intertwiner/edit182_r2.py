# -*- coding: utf-8 -*-
r"""Item 182 r2: derive payload_src_r2.tex from payload_src_r1.tex (r1 file is read only, never edited).
Run from the repo root:
    python proposals/182-a-rank4-fluct-onepart-intertwiner/edit182_r2.py
Every edit is a byte replacement with a pinned occurrence count (asserted before), followed by stale-text
controls (old text absent, new text present the expected number of times).  All literals are raw bytes."""
import os, re, hashlib

D = 'proposals/182-a-rank4-fluct-onepart-intertwiner'
SRC1_SHA1, SRC1_LEN = '5ba11d4968d711df6214e1e94f0a55f4384bb997', 12520
src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == SRC1_SHA1 and len(src) == SRC1_LEN and b'\r' not in src
print('payload_src_r1.tex: sha1 %s %d B (LF source)' % (hashlib.sha1(src).hexdigest(), len(src)))

def rep(s, old, new, n, tag):
    c = s.count(old)
    assert c == n, '%s: expected %d occurrence(s), found %d' % (tag, n, c)
    out = s.replace(old, new)
    BS[0] += n * (new.count(b'\\') - old.count(b'\\'))
    assert out.count(old) == (new.count(old) * n if old in new else 0), tag + ': stale text survives'
    print('EDIT %-28s applied %d time(s)' % (tag, n))
    return out

BS = [0]
s = src
# ---- Finding 2: renames (global, pinned counts)
s = rep(s, rb'\mathsf K', rb'\mathsf D', 9, 'F2 K->D')
s = rep(s, rb'\mathfrak h_{\mathrm P}', rb'\mathfrak h_{\mathrm{fl}}', 12, 'F2 h_P->h_fl')
s = rep(s, rb'\mathcal L_{\mathrm P}', rb'\mathcal L_{\mathrm{fl}}', 5, 'F2 L_P->L_fl')
s = rep(s, rb'\otimes h', rb'\otimes\mathsf e', 14, 'F2 otimes h')
s = rep(s, rb'\bar h(', rb'\bar{\mathsf e}(', 1, 'F2 bar h')
s = rep(s, rb'\,h(\mathsf q)', rb'\,\mathsf e(\mathsf q)', 1, 'F2 h(q)')
s = rep(s, rb'with \(h\) a unit', rb'with \(\mathsf e\) a unit', 1, 'F2 unit h')
s = rep(s, rb'\psi\,h_\upsilon)', rb'\psi\,\mathsf e_\upsilon)', 1, 'F2 psi h_ups')
s = rep(s, rb'\upsilon\mapsto h_\upsilon', rb'\upsilon\mapsto\mathsf e_\upsilon', 1, 'F2 field h_ups')
s = rep(s, rb'For real \(h\)', rb'For real \(\mathsf e\)', 1, 'F2 real h')
s = rep(s, rb'or select \(h\) or', rb'or select \(\mathsf e\), \(\mathsf e_\upsilon\) or', 1, 'F2 select h')
bare = [m.start() for m in re.finditer(rb'(?<![A-Za-z\\])h(?![A-Za-z])', s)
        if not s.startswith(rb'h_{\mathrm P}', m.start()) and not s[:m.start()].endswith(rb'\mathfrak ')]
assert bare == [], 'bare h survives at %r' % bare
assert s.count(rb'h_{\mathrm P}') == 5
print('no bare h left; the density h_{\\mathrm P} of the item-174 paragraph kept (5 uses)')
ctl = s.replace(rb'\otimes\mathsf e)', rb'\otimes h)', 1)
assert [m.start() for m in re.finditer(rb'(?<![A-Za-z\\])h(?![A-Za-z])', ctl)
        if not ctl.startswith(rb'h_{\mathrm P}', m.start()) and not ctl[:m.start()].endswith(rb'\mathfrak ')], 'bare-h control dead'
print('CTRL-FIRED bare-h check (one \\otimes h restored)')

# ---- Finding 5 (L11)
s = rep(s, rb'which vanishes at this point because \(w_0=w_1\); for',
        rb'which vanishes at this point because the point is stationary (\(w_0=w_1\)); for', 1, 'F5 stationary')

# ---- Finding 3 (L31)
OLD31 = (rb'The transformations of the matrices that preserve the action and fix the background act on the '
         rb'fluctuations by \(\mathsf a_k\mapsto R_k{}^lU\mathsf a_lU^*\), where \(U\) is unitary or antiunitary, '
         rb'\(R\) is a constant matrix with \(R^{\mathsf T}\operatorname{diag}(w)R=\operatorname{diag}(w)\), and '
         rb'\(UX_kU^*=R_k{}^lX_l+c_k\) with constants \(c_k\).')
NEW31 = (rb'Among the transformations \(X_k\mapsto R_k{}^lUX_lU^*+c_k\) of the matrices, with \(U\) unitary or '
         rb'antiunitary, \(R\) a constant matrix with \(R^{\mathsf T}\operatorname{diag}(w)R=\operatorname{diag}(w)\) '
         rb'and constants \(c_k\), those that preserve the action and fix the background act on the fluctuations by '
         rb'\(\mathsf a_k\mapsto R_k{}^lU\mathsf a_lU^*\).')
s = rep(s, OLD31, NEW31, 1, 'F3 among')

# ---- Finding 4 (L34)
OLD34 = (rb'If \(R\) is the identity, a unitary \(U\) commutes with \(X_2\) and \(X_3\), which span the derived '
         rb'algebra, so it is multiplication')
NEW34 = (rb'If \(R\) is the identity, \(U\) is unitary, since an antiunitary \(U\) reverses the sign of the '
         rb'brackets, and the brackets force \(c_2=c_3=0\), because \(X_2\) and \(X_3\), which span the derived '
         rb'algebra, are combinations of commutators of the \(X_k\), which constant shifts leave unchanged.' + b'\n' +
         rb'Then \(U\) commutes with \(X_2\) and \(X_3\), so it is multiplication')
s = rep(s, OLD34, NEW34, 1, 'F4 c2=c3=0')

# ---- Finding 6 (pointer to the H versus End(H) remarks), after L28
A28 = rb'and the action of \(G_\pi\) by conjugation is \(\pi\otimes1\).' + b'\n'
INS28 = (rb'This refines, up to the multiplicity \(\mathfrak K\), the remarks of the preceding paragraphs that a '
         rb'fluctuation one-particle space would be built from operators on \(\mathcal H\) rather than from '
         rb'\(\mathcal H\) itself.' + b'\n')
s = rep(s, A28, A28 + INS28, 1, 'F6 End(H) pointer')

# ---- Finding 1, snippet 1 (after L49), renamed: h->\mathsf e, V->\mathsf V (V is the derived plane at the
#      rotation-cut paragraphs of sec:status-A)
A49 = (rb'which acts on \(\mathfrak h_{\mathrm{fl}}\) as \(\pi\otimes1\), unitarily and with trivial kernel.' + b'\n')
SNIP1 = (rb'The same holds for \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) for every unitary \(\mathsf V\) of '
         rb'\(\mathfrak K\) that commutes with \(\mathsf e\mapsto\bar{\mathsf e}(-1-\cdot)\), such as multiplication '
         rb'by \(e^{\mathrm is\operatorname{Im}\mathsf q}\); these leave \(S_2\) invariant but are not of the class '
         rb'above, and their positive complex structures give other one-particle spaces with the properties stated '
         rb'here, so \(\mathsf j_{\mathrm P}\) is selected only by requiring a symmetry of the action that fixes the '
         rb'background.' + b'\n')
s = rep(s, A49, A49 + SNIP1, 1, 'F1 snippet 1')

# ---- Finding 1, snippet 2 (after the L66 sentence)
A66 = rb'a spatial coordinate for the time index on \(E_2\) or \(E_3\).' + b'\n'
SNIP2 = (rb'The symplectic form of the Weyl operators is the imaginary part of the inner product of '
         rb'\(\mathfrak h_{\mathrm{fl}}\), fixed by the trace form and \(\mathsf j_{\mathrm P}\), not by \(S_2\), and '
         rb'\(S_2\) is not the Hamiltonian \(H_{\mathrm{quad}}\) of the preceding paragraph.' + b'\n')
s = rep(s, A66, A66 + SNIP2, 1, 'F1 snippet 2')

# ---- stale-text controls
STALE = [rb'\mathsf K', rb'\mathfrak h_{\mathrm P}', rb'\mathcal L_{\mathrm P}', rb'The transformations of the matrices',
         rb'because \(w_0=w_1\);', rb'a unitary \(U\) commutes', rb'\otimes h', rb'h_\upsilon']
left = [t.decode() for t in STALE if t in s]
assert not left, left
print('stale-text controls: none of %d r1 strings survive' % len(STALE))
for t in (NEW31, NEW34, INS28, SNIP1, SNIP2):
    assert s.count(t) == 1
print('each new block present exactly once')
assert b'\r' not in s and not re.search(rb'[\x00-\x08\x0b\x0c\x0e-\x1f]', s)
assert s.count(b'\\') == src.count(b'\\') + BS[0], 'backslash accounting mismatch'
print('no control bytes; backslashes r1 %d -> r2 %d' % (src.count(b'\\'), s.count(b'\\')))
open(os.path.join(D, 'payload_src_r2.tex'), 'wb').write(s)
print('payload_src_r2.tex: sha1 %s %d B, %d lines' % (hashlib.sha1(s).hexdigest(), len(s), s.count(b'\n')))
print('EDIT182 R2 DONE')
