# -*- coding: utf-8 -*-
r"""Item 183 r2 - M3 factor-i normalization correction (author-domain, review-r1 M2/M3).

This is the SMALLEST correction for the pre-existing merged text, NOT a defect of the proposal.
It implements review-r1 option (ii): keep the L26 display K_0 = (1/2) Theta^{-1} tr(X[X,H_quad])
and re-anchor the prose so that the REAL charge is read as -i K_0 (the Weyl symbol of the printed
K_0 at constant Theta is (i/2) x.dh = i x a real symmetric operator, so K_0 is i times a real
operator; the real boost/diamond charge is -i K_0).  No new physics, no new assumptions, no label
is touched.  Option (i) (one token at L26) was NOT chosen because it would falsify the payload's
normalization statements (payload L34-36, L47 and the derived spread/Euler/test-(d) lines), which
are the critical-path deliverable; option (ii) leaves them accurate.

Re-anchors (all verified unique in the current appH by check_anchors_r2.py):
  review-named (the three false CLAIMS):
    A  L28   "is taken here to have Weyl symbol equal to ..."      -> -iK_0 taken to have the symbol
    H  L1307 "identification of \(K_0\) ... 2\pi K_0=-\ln\Delta"    -> -iK_0, 2\pi(-iK_0)=-\ln\Delta
    I  L1310 display "K_0=\mathrm d\Gamma_F(k)"                     -> -iK_0=\mathrm d\Gamma_F(k)
  consistency extension (question/conditional reading K_0's symbol as the real charge; NOT named by
  review-r1, flagged in proposal-r2 "Decisions Taken"):
    D  L45   "Which of these charges the Weyl symbol of \(K_0\) equals"
    E  L67   "if the semi-classical symbol of \(K_0\) were shown to"
    F  L1308 "if \(K_0\) is \(\mathrm d\Gamma_F\) of an operator"

Writes appH-m3corr-r2.tex (M3 correction on the raw appH) and appH-combined-r2.tex (M3 correction on
top of the r2 main-payload splice).  Does NOT modify chapters/ or any tracked file.  All bytes raw.
Run from the repo root:  python proposals/183-a-rank4-k0-noncentral-theta/m3corr_r2.py
"""
import sys, os, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/183-a-rank4-k0-noncentral-theta'
PRE_SHA1, PRE_LEN = 'd2f8e11c5bde3947db6eb7f5df677ac6d6f67834', 1124738

# (name, old, new).  old is verified to occur exactly once by pk.replace_once.
REANCHORS = [
    ('A_L28',
     rb'is taken here to have Weyl symbol equal to the classical boost/diamond',
     rb'is taken here, and \(-\mathrm iK_0\) is taken to have Weyl symbol equal to the classical boost/diamond'),
    ('D_L45',
     rb'Which of these charges the Weyl symbol of \(K_0\) equals',
     rb'Which of these charges the Weyl symbol of \(-\mathrm iK_0\) equals'),
    ('E_L67',
     rb'if the semi-classical symbol of \(K_0\) were shown to',
     rb'if the semi-classical symbol of \(-\mathrm iK_0\) were shown to'),
    ('H_L1307',
     rb'an identification of \(K_0\) with a modular Hamiltonian in this sector must show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\)',
     rb'an identification of \(-\mathrm iK_0\) with a modular Hamiltonian in this sector must show that \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\)'),
    ('F_L1308',
     rb'if \(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\)',
     rb'if \(-\mathrm iK_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\)'),
    ('I_L1310',
     rb'K_0=\mathrm d\Gamma_{\mathrm F}(k),\qquad k=-\frac1\ell\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)',
     rb'-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k),\qquad k=-\frac1\ell\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)'),
]

def apply_m3(data, tag):
    n = 0
    for name, old, new in REANCHORS:
        assert data.count(old) == 1, '%s: anchor %s occurs %d times in %s' % (tag, name, data.count(old), tag)
        data = pk.replace_once(data, old, new)
        n += 1
        print('  %s %s applied' % (tag, name))
    assert n == len(REANCHORS)
    # regression: the L26 display is untouched under option (ii)
    assert data.count(rb'K_0=\frac12\Theta^{-1\mu\nu}\operatorname{tr}\bigl(\hat X_\mu[\hat X_\nu,H_{\mathrm{quad}}]\bigr)') == 1
    # no bare "\(\eta\)" reintroduced; the correction adds only -iK_0 re-anchors
    return data

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE pin OK: sha1 %s %d B' % (PRE_SHA1, PRE_LEN))

m3 = apply_m3(pre, 'm3corr')
open(os.path.join(D, 'appH-m3corr-r2.tex'), 'wb').write(m3)
print('appH-m3corr-r2.tex sha1 %s %d B (delta %+d B vs PRE)' %
      (hashlib.sha1(m3).hexdigest(), len(m3), len(m3) - len(pre)))

# combined: r2 main-payload splice, then the M3 re-anchors (they sit before the L1396 anchor and do not overlap it)
spliced = open(os.path.join(D, 'appH-spliced-r2.tex'), 'rb').read()
assert hashlib.sha1(spliced).hexdigest() == '4b04526fc0c02d794c15d3df78cbd80b656c1dd0', 'r2 spliced pin moved'
comb = apply_m3(spliced, 'combined')
open(os.path.join(D, 'appH-combined-r2.tex'), 'wb').write(comb)
print('appH-combined-r2.tex sha1 %s %d B (delta %+d B vs spliced)' %
      (hashlib.sha1(comb).hexdigest(), len(comb), len(comb) - len(spliced)))
print('M3CORR_R2 DONE')