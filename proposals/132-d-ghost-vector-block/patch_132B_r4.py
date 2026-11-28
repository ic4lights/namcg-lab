import io

P = "ghost_frame_match_132B.py"
s = io.open(P, "r").read()

# (1) restore the missing principal-part term [D_e, f^c D_c] = e_e(f^c) D_c
old = """            if k[0] == 'D':
                c = k[1]
                if tflag:"""
new = """            if k[0] == 'D':
                c = k[1]
                addterms(out, {k: D(e, v)})
                if tflag:"""
assert s.count(old) == 1, "principal anchor"
s = s.replace(old, new)

# (2) B1 diagnostic when neither sign matches: print one sample row
old2 = """            else:
                rec("B1.%s.sR=%d.swap=%d" % (ftag, sR, swap),
                    "RE=+RicL: %s ; RE=-RicL: %s" % (okp, okm))"""
new2 = """            else:
                rec("B1.%s.sR=%d.swap=%d" % (ftag, sR, swap),
                    "RE=+RicL: %s ; RE=-RicL: %s" % (okp, okm))
                if not (okp or okm) and ftag == "FRW":
                    for a2 in range(n):
                        if any(F['RicL'][(a2, x)] != 0
                               for x in range(n)):
                            rec("B1.diag.%s.row%d" % (ftag, a2),
                                "RE=%s RicL=%s" % (
                                    [REP[a2][x] for x in range(n)],
                                    [sp.simplify(F['RicL'][(a2, x)])
                                     for x in range(n)]))
                            break"""
assert s.count(old2) == 1, "B1 anchor"
s = s.replace(old2, new2)

io.open(P, "w", newline="\n").write(s)
print("patched OK")
