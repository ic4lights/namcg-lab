# One-off fixer for payload_src_r1.tex (raw strings; heredocs eat backslashes). Run from the repo root.
# Splits the two displays that were 2.09pt and 3.28pt too wide in the first certificate run.
p = 'proposals/176-a-rank4-dm-second-quantization/payload_src_r1.tex'
s = open(p, 'rb').read().decode('utf-8')
old1 = r"""\ln\Delta_{\mathcal M_1}=\tfrac{2\pi}{\ell}\,\mathrm d\Gamma_{\mathrm F}(X_0-X_2),\qquad
\tfrac{1}{2\pi}\bigl(\ln\Delta_{\mathcal M_1}-\ln\Delta_{\mathcal M_0}\bigr)=\hat P,
\]
and \(J_{\mathcal M_1}J_{\mathcal M_0}=\Gamma_{\mathrm F}(\mathcal U_2)\)."""
new1 = r"""\ln\Delta_{\mathcal M_1}=\tfrac{2\pi}{\ell}\,\mathrm d\Gamma_{\mathrm F}(X_0-X_2),
\]
so that
\[
\tfrac{1}{2\pi}\bigl(\ln\Delta_{\mathcal M_1}-\ln\Delta_{\mathcal M_0}\bigr)=\hat P,
\]
and \(J_{\mathcal M_1}J_{\mathcal M_0}=\Gamma_{\mathrm F}(\mathcal U_2)\)."""
old2 = r"""\ln\Delta_{\mathcal L_{(0,1)}}=\frac{2\pi}{\ell}\Bigl(X_0-X_2^{-1}X_0\,(X_0-\mathrm i\ell)\Bigr),\qquad
\mathcal S_{\mathcal L_{(0,1)}}(g_f)=2\pi^2\!\int_{\mathbb R}\mathrm d\upsilon\int_0^1\varsigma(1-\varsigma)\,(\partial_\varsigma f)^2\,\mathrm d\varsigma .
\]"""
new2 = r"""\ln\Delta_{\mathcal L_{(0,1)}}=\frac{2\pi}{\ell}\Bigl(X_0-X_2^{-1}X_0\,(X_0-\mathrm i\ell)\Bigr),
\]
and for \(f\) real and supported in \((0,1)\times\mathbb R\)
\[
\mathcal S_{\mathcal L_{(0,1)}}(g_f)=2\pi^2\!\int_{\mathbb R}\mathrm d\upsilon\int_0^1\varsigma(1-\varsigma)\,(\partial_\varsigma f)^2\,\mathrm d\varsigma .
\]"""
nl = '\r\n' if '\r\n' in s else '\n'
for o, n in ((old1, new1), (old2, new2)):
    o, n = o.replace('\n', nl), n.replace('\n', nl)
    assert s.count(o) == 1, o[:40]
    s = s.replace(o, n)
open(p, 'wb').write(s.encode('utf-8'))
print('split two displays')
