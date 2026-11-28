import io

P = "ghost_frame_match_132B.py"
s = io.open(P, "r").read()

# move lowpair definition before the B2 loop: remove from B4 location,
# insert right after symcheck (before frames marker)
old = '''def lowpair(F, sT, sR, swap, tflag=0):
    d, low, lowp = defect(F, sT, sR, swap, quad=True, tflag=tflag)
    return low, lowp


# B4: geometric reading'''
assert s.count(old) == 1, "rm lowpair"
s = s.replace(old, "# B4: geometric reading")

old2 = "# ---------------- frames ----------------"
new2 = '''def lowpair(F, sT, sR, swap, tflag=0):
    d, low, lowp = defect(F, sT, sR, swap, quad=True, tflag=tflag)
    return low, lowp


# ---------------- frames ----------------'''
assert s.count(old2) == 1, "add lowpair"
s = s.replace(old2, new2)

# drop stray dd2
old3 = """    dd2 = defect(F, -1, 1, 0, quad=False)
    rec("B4.geometric-reading"""
assert s.count(old3) == 1, "dd2"
s = s.replace(old3, '    rec("B4.geometric-reading')

io.open(P, "w", newline="\n").write(s)
print("patched OK")
