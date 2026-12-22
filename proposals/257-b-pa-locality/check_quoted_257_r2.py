"""Item 257 quote-check (round 2): every number / closed form quoted in payload_r2_crlf.tex is found in a saved
script output of this folder. Positive control: a perturbed quote must be reported missing.
Run from the proposal folder:  python check_quoted_257.py
"""
import os
here = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(here, f), encoding='utf-8').read()
pay = open(os.path.join(here, 'payload_r2_crlf.tex'), 'rb').read().decode('ascii')
outs = {f: rd(f) for f in ('verify_identities.out', 'fem_cone.out', 'fem_convergence.out', 'fem_sweep.out')}
# (quote in payload, evidence string, file)
Q = [
    ('-0.0108', 'Bessel prediction C_gamma(2) = -0.01080', 'fem_cone.out'),
    ('gives about \\(-0.01\\) at \\(n=2\\)', 'PASS T2 s=0.032: h->0 linear extrapolation -0.00978', 'fem_convergence.out'),
    ('gives about \\(-0.01\\) at \\(n=2\\)', 'PASS T2 s=0.008: h->0 linear extrapolation -0.00786', 'fem_convergence.out'),
    ('of the corresponding Bessel problem', 'Bessel prediction C_gamma(2) = -0.01080', 'fem_cone.out'),
    ('-0.0108', 'vs target -0.01080', 'fem_convergence.out'),
    ('-\\tfrac18', 'h->0 linear extrapolation -0.12498 vs target -0.12500', 'fem_convergence.out'),
    ('n=2,3', 'n=3 smooth asymmetric difference is O(s)', 'fem_sweep.out'),
    ('2\\varepsilon\\,\\theta_1F_{12}(\\theta_1^2-\\theta_2^2)', "C3b' equals 2*theta1*F12*(theta1^2-theta2^2): PASS", 'verify_identities.out'),
    ('2\\varepsilon(\\theta_1^2-\\theta_2^2)', 'C3d rescaling: delta(eta-mag) = 2(theta1^2-theta2^2): PASS', 'verify_identities.out'),
    ('(2\\pi)^2\\rho', 'G-volume per matrix state = sqrt(G) * (2 pi)^2 / rho = (2 pi)^2 rho', 'verify_identities.out'),
    ('E=\\tfrac12\\nabla_G^2\\sigma+\\tfrac14', 'C1b 2D  e^{s/2} D e^{-s/2} = -Lap_G + E: PASS', 'verify_identities.out'),
    ('\\omega=\\tfrac12\\mathrm d\\sigma', 'C1c 2D  d omega = 0: PASS', 'verify_identities.out'),
    ('linear in its strength', 'PASS kink term linear in kappa and ~ sqrt(s)', 'fem_sweep.out'),
    ('remainder of order \\(s^{1/2}\\)', 'PASS TOOTH T1 kink: d/sqrt(s) roughly constant and nonzero', 'fem_cone.out'),
]
def run(Q, pay):
    bad = []
    for q, ev, f in Q:
        if q not in pay: bad.append(('not in payload', q))
        if ev not in outs[f]: bad.append(('no evidence', ev, f))
    return bad
bad = run(Q, pay)
for q, ev, f in Q:
    print('OK ' if (q in pay and ev in outs[f]) else 'BAD', repr(q), '<-', f)
ctrl = run([('-0.0109', 'Bessel prediction C_gamma(2) = -0.01090', 'fem_cone.out')], pay)
print('CTRL-' + ('FIRED' if len(ctrl) == 2 else 'DEAD'), 'perturbed quote reported missing')
print('ALL', 'PASS' if not bad and len(ctrl) == 2 else 'FAIL')
