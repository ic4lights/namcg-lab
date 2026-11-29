import re,sys
sys.stdout.reconfigure(encoding='utf-8')
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
t=re.sub(r'-\n','',t); t=re.sub(r'\s+',' ',t)
P=[('NEW s1','SO(4), U(1) it is 1, 10, 15 respectively'),('OLD s1','U(1) it is 4, 10, 15'),
('NEW s2','are not used here (they are recorded as pointwise identities, with the continuation not fixed, in Section L.4), so'),('OLD s2','are not evaluated, so'),
('NEW s3','On backgrounds whose infinitesimal holonomy algebra is so(3, 1) at every point the six'),('OLD s3','On backgrounds of full holonomy'),
('NEW s4','On a supplied background whose infinitesimal holonomy algebra is so(3, 1) at every point the configuration'),('OLD s4','supplied background of full holonomy'),
('NEW s5','differs from 2 only at second order in n - 1 for any scale of the coupling'),('OLD s5','has no term of first order in n - 1 for any scale'),
('NEW s6','along the curve P2 = -2( k k2'),('OLD s6','along the curve P2 = j'),
('NEW s7','trace hyperplane i di = 1:'),('OLD s7','trace hyperplane i di = :'),
('NEW s8','with respect to (d1, d2) is -2(2 - 1)'),('OLD s8','with respect to (d1, d2) is (2 - 1)'),
('NEW s9','|u1j |2 is a linear form'),('NEW s9b','G11/ = j (j / )|u1j'),('OLD s9','G11/ = j j |u1j')]
for k,p in P: print(k, t.count(p), repr(p))
