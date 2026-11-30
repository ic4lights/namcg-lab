p = 'proposals/145-a-rank4-trace-closedness-local-moyal/payload_src_r1.tex'
s = open(p, 'rb').read()
reps = [
    (rb"Each \(x_k\) is a homogeneous quadratic polynomial in \((\zeta,p)\), so \(x(y_*+v)=x_*+Dx(y_*)\,v+x(v)\) exactly, and",
     rb"The symbols \(x_0,x_1\) are homogeneous quadratic and \(x_2,x_3\) linear in \((\zeta,p)\), so \(x(y_*+v)=x_*+Dx(y_*)\,v+x^{(2)}(v)\) exactly, with \(x^{(2)}\) the quadratic part of \(x\), and"),
    (rb"N_k=W\bigl(x_k(y-y_*)\bigr),", rb"N_k=W\bigl(x^{(2)}_k(y-y_*)\bigr),"),
    (rb"with \(\theta_k\) homogeneous quadratic in \(u-x_*\).",
     rb"with \(\theta_0,\theta_1\) homogeneous quadratic in \(u-x_*\) and \(\theta_2=\theta_3=0\)."),
]
for o, n in reps:
    assert s.count(o) == 1, o[:60]
    s = s.replace(o, n)
open(p, 'wb').write(s)
print('src fixed')
