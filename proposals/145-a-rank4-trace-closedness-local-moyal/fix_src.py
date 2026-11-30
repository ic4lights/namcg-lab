p = 'proposals/145-a-rank4-trace-closedness-local-moyal/payload_src_r1.tex'
s = open(p, 'rb').read()
reps = [
    (b'and the Weyl pairs of the two preceding paragraphs,',
     b'and the Weyl pairs of the paragraphs on the rank-\\(4\\) stationary point and on its Weyl pairs,'),
    (b'whose bivector has unit Pfaffian,', b'whose bivector has Pfaffian of modulus one,'),
    (b'the quadratic-symbol requirement of the preceding paragraph remains',
     b'the quadratic-symbol requirement of the paragraph on Weyl pairs remains'),
]
for o, n in reps:
    assert s.count(o) == 1, o
    s = s.replace(o, n)
open(p, 'wb').write(s)
print('src fixed')
