"""Item 259 - first-order Richardson extrapolation (error linear in the mesh size h = 1/NR) of the FEM kink
coefficients from fem_kink_259.out (NR=44) and fem_kink_259_nr56.out (NR=56); compared with the moment predictions.
Control: extrapolating with an assumed h^2 error must move the values away (FIRED if worse)."""
import re
def read(f):
    d = {}
    for line in open(f):
        m_ = re.match(r'(ISO|BYY|DIF): first-order coefficient of k s\^\(1/2\): \[([^\]]*)\]\s+prediction (\S+)', line)
        if m_: d[m_.group(1)] = ([float(v) for v in m_.group(2).split()], float(m_.group(3)))
    return d
a, b = read('fem_kink_259.out'), read('fem_kink_259_nr56.out')
h1, h2 = 1/44, 1/56
ok = True; worse = True
for c in ('ISO', 'BYY'):
    v1, p = a[c]; v2, _ = b[c]
    ext = [(y*h1 - x*h2)/(h1 - h2) for x, y in zip(v1, v2)]
    ext2 = [(y*h1**2 - x*h2**2)/(h1**2 - h2**2) for x, y in zip(v1, v2)]
    rel = [abs(e - p)/abs(p) for e in ext]; rel2 = [abs(e - p)/abs(p) for e in ext2]
    print(f"{c}: NR44 {v1}  NR56 {v2}  linear-extrapolated {[round(e,4) for e in ext]}  prediction {p}  max rel dev {max(rel[1:]):.3f}")
    ok &= max(rel[1:]) < 0.03
    worse &= max(rel2[1:]) > max(rel[1:])
print("PASS extrapolated within 3% at s >= 0.008" if ok else "FAIL")
print("CTRL h^2-extrapolation farther from prediction:", "FIRED" if worse else "DEAD")
