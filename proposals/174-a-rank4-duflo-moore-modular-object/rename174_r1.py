p='payload_src_r1.tex'
s=open(p,'rb').read()
reps=[(rb"\|F\|_{L^2(G_\pi)}=\|\pi(F)\,\mathcal C^{-1}\|_{\mathrm{HS}}\) for \(F\) continuous with compact support on \(G_\pi\), where \(\pi(F)=\int F(g)\,\pi(g)\,\mathrm dg\)",
       rb"\|\Xi\|_{L^2(G_\pi)}=\|\pi(\Xi)\,\mathcal C^{-1}\|_{\mathrm{HS}}\) for \(\Xi\) continuous with compact support on \(G_\pi\), where \(\pi(\Xi)=\int\Xi(g)\,\pi(g)\,\mathrm dg\)"),
      (rb"forces \(\varrho=e^\lambda h_{\mathrm P}\)", rb"forces \(\varrho=c\,h_{\mathrm P}\) with \(c>0\)"),
      (rb"Let \(J\) be complex conjugation", rb"Let \(J_{\mathcal L}\) be complex conjugation"),
      (rb"and modular conjugation \(J\),", rb"and modular conjugation \(J_{\mathcal L}\),"),
      (rb"gives \(J\Delta_{\mathcal L}^{1/2}\psi=\psi\)", rb"gives \(J_{\mathcal L}\Delta_{\mathcal L}^{1/2}\psi=\psi\)"),
      (rb"The operator \(J\Delta_{\mathcal L}^{1/2}\) is a closed antilinear involution, since \(JX_0J=-X_0\)", rb"The operator \(J_{\mathcal L}\Delta_{\mathcal L}^{1/2}\) is a closed antilinear involution, since \(J_{\mathcal L}X_0J_{\mathcal L}=-X_0\)"),
      (rb"f(\beta,\zeta_2/\zeta_1)\,e^{\mathrm i\beta\zeta_1}\,\mathrm d\beta", rb"f(\varsigma,\zeta_2/\zeta_1)\,e^{\mathrm i\varsigma\zeta_1}\,\mathrm d\varsigma")]
for a,b in reps:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'wb').write(s)
print('ok')
