# Byte-patch for verify_328_r1.py: add corpus pin A16 (the word "basis" is absent
# from the entire Darboux-lift region L3556-3700, though the corpus uses it
# elsewhere). Asserted to occur EXACTLY ONCE before inserting.
# Run:  python -I -B proposals/328-a-induced-density-symmetry-from-corpus/patch_add_a16_328_r1.py
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "verify_328_r1.py")

with io.open(TARGET, "r", encoding="utf-8", newline="") as f:
    src = f.read()

anchor = (
    '    check("A15", n327 == 1, "ledger \'## 327-...\' heading count = %d (expect 1)" % n327)\n'
)
insert = (
    '\n'
    '    # A16: the word "basis" is absent from the ENTIRE Darboux-lift region\n'
    '    #     (L3556-3700), although the corpus uses it elsewhere (eigenbases etc.).\n'
    '    #     This pins the (L-2) absence: the lift construction records no basis\n'
    '    #     under any name in this region.\n'
    '    lift = lines[3555:3700]          # 1-indexed L3556..L3700, same window as A7\n'
    '    nb_lift = sum(1 for ln in lift if "basis" in ln.lower())\n'
    '    nb_all = sum(1 for ln in lines if "basis" in ln.lower())\n'
    '    check("A16", nb_lift == 0 and nb_all > 0,\n'
    '          "\'basis\' in Darboux-lift region L3556-3700 = %d (expect 0); in appH overall = %d "\n'
    '          "(>0: the region is specifically basis-free)" % (nb_lift, nb_all))\n'
)

n = src.count(anchor)
if n != 1:
    print("PATCH-FAIL A16: anchor occurs %d times (expect 1)" % n)
    sys.exit(1)
if "check(\"A16\"" in src:
    print("PATCH-FAIL A16: A16 already present (one-shot)")
    sys.exit(1)

src = src.replace(anchor, anchor + insert)

with io.open(TARGET, "w", encoding="utf-8", newline="") as f:
    f.write(src)
print("PATCH-OK   A16: inserted after A15 (exactly once)")
print("WRITE    %s updated" % TARGET)