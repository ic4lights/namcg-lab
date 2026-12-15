import sys
p = sys.argv[1]
B = chr(92)
s = open(p, 'rb').read().decode('ascii')


def m(t):
    return t.replace('@', B)


reps = [
    (m("The scaling property and gauge covariance give, for @(t>0@), @(T@bigl(@delta_t(VYV^*)@bigr)=@delta_t@bigl(W@,T(Y)@,W^*@bigr)@), that is @(@mathsf n(t@gamma_V+V@mathsf fV^*)=t@gamma'_W+W@,@mathsf n(@mathsf f)@,W^*@) with @(@gamma'_W=WXW^*-X@), and comparing two values of @(t@),"),
     m("For @(t>0@), gauge covariance applied to @(@delta_{1/t}(Y)@) followed by @(@delta_t@) gives, by the scaling property and since @(@delta_t(V@delta_{1/t}(Y)V^*)=X+t@gamma_V+V@mathsf fV^*@), the relation @(@mathsf n(t@gamma_V+V@mathsf fV^*)=t@gamma'_W+W@,@mathsf n(@mathsf f)@,W^*@) with @(@gamma'_W=WXW^*-X@), and comparing two values of @(t@),")),
    (m("so @(@sigma(c,0)=0@) and @(@sigma(0,c)=Rc@), and then @(@sigma(x,c)=Rc@) for all @(x@)."),
     m("so @(@sigma(c,0)=0@) and @(@sigma(0,c)=Rc@), and then the truncations of a general fluctuation give @(@sigma(x,c)=Rc@) for all @(x@).")),
    (m("treat gauge covariance through automorphisms of @(@mathcal U_0@) that are not implemented by a unitary or antiunitary,"),
     m("treat gauge covariance through automorphisms of @(@mathcal U_0@) that are not implemented by a unitary or antiunitary or through homomorphisms of @(@mathcal U_0@) that are not onto,")),
]
for a, b in reps:
    assert s.count(a) == 1, (a[:70], s.count(a))
    s = s.replace(a, b)
assert '@' not in s
open(p, 'wb').write(s.encode('ascii'))
print('bytes', len(s), 'lines', s.count('\n'))
