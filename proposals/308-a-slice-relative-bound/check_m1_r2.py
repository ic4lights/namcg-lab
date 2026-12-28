"""308 r2, review m1: the first-order divergence coefficient is against delta=(tau_q - T)^(-3/2), T^2=lambda^2-|q|^2.
Check delta/(omega_q - lambda) -> omega_q/tau_q as lambda -> omega_q (so against (omega_q-lambda)^(-3/2) the
coefficient carries the extra factor (omega_q/tau_q)^(-3/2) = (tau_q/omega_q)^(3/2)); teeth: the r1 wording
(ratio 1) is rejected whenever |q| != 0."""
from mpmath import mp, mpf, sqrt
mp.dps = 30
ok = True
for (tau, q) in [(mpf('0.5'), mpf('0.25')), (mpf('1.0'), mpf('0.5')), (mpf('0.8'), mpf('1.3')), (mpf('1.2'), mpf('0'))]:
    om = sqrt(tau**2 + q**2)
    for eta in (mpf('1e-6'), mpf('1e-9')):
        lam = om - eta
        T = sqrt(lam**2 - q**2)
        r = (tau - T) / (om - lam)
        pred = om / tau
        good = abs(r / pred - 1) < 10 * eta
        ok &= good
        r1_wording_ok = abs(r - 1) < 10 * eta
        print('tau=%s q=%s eta=%s  delta/(om-lam)=%s  om/tau=%s  %s  r1-wording(ratio 1) %s' % (
            tau, q, mp.nstr(eta, 2), mp.nstr(r, 12), mp.nstr(pred, 12), 'PASS' if good else 'FAIL',
            'accepted' if r1_wording_ok else 'REJECTED'))
print('ALL PASS' if ok else 'FAIL')
