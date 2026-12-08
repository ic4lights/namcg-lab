r"""Patch make183.py: domain token after edit183_r1.py; tokens for the new sentences; pin the source."""
import hashlib
P = 'proposals/183-a-rank4-k0-noncentral-theta/make183.py'
s = open(P, 'rb').read()
print('make183.py before: sha1', hashlib.sha1(s).hexdigest())
R = [
    (rb"       rb'with the domain of \(\mathcal C\)'," + b'\n',
     rb"       rb'and the common domain of its entries is the domain of \(\mathcal C\)'," + b'\n' +
     rb"       rb'a continuous vector with \(\psi(0)\neq0\) is not in it'," + b'\n' +
     rb"       rb'\(\Theta^{-1}_{kl}[X_k,[X_l,H]]=\tfrac12\Theta^{-1}_{kl}[[X_k,X_l],H]=0\)'," + b'\n' +
     rb"       rb'so \(K_0[\ln h_{\mathrm P}]=\mathrm i\) for every order'," + b'\n' +
     rb"       rb'Within the reversal-symmetric orders the order is thus a labelled input'," + b'\n' +
     rb"       rb'At constant \(\Theta\), \(-\mathrm iK_0=H_{\mathrm{quad}}\) for homogeneous quadratic \(h\)'," + b'\n'),
    (rb"SRC_SHA1 = None  # pinned after the first clean run, see below",
     rb"SRC_SHA1 = '7c12e8339004f23ff4a60eb3a3840c2c74fd0449'  # produced by edit183_r1.py from draft 1 (613d8f9f...)"),
    (rb"(b'They do not derive', b'They derive'),",
     rb"(b'They do not derive', b'They derive'), (rb'K_0[\ln h_{\mathrm P}]=\mathrm i', rb'K_0[\ln h_{\mathrm P}]=2\mathrm i'),"),
]
for a, b in R:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
open(P, 'wb').write(s)
print('make183.py after: sha1', hashlib.sha1(s).hexdigest())
