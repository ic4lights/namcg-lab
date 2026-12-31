# One-shot byte-patch: add the patch_proposal_a16 build step to the file-pins
# table of proposal-r1.md so every script in the folder is accounted for.
# Asserted to occur EXACTLY ONCE.
# Run:  python -I -B proposals/328-a-induced-density-symmetry-from-corpus/patch_add_pin_328_r1.py
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "proposal-r1.md")

with io.open(TARGET, "r", encoding="utf-8", newline="") as f:
    src = f.read()

old = "| `patch_add_a16_328_r1.py` | 1,868 | `69073ccfd0411f43` | one-shot build step, already applied |\n"
new = ("| `patch_add_a16_328_r1.py` | 1,868 | `69073ccfd0411f43` | one-shot build step, already applied |\n"
       "| `patch_proposal_a16_328_r1.py` | 6,425 | `95bc55bf90b7ae54` | one-shot build step for this proposal's A16 propagation, already applied |\n")

if "patch_proposal_a16_328_r1.py` | 6,425" in src:
    print("PATCH-FAIL: pin row already present (one-shot)")
    sys.exit(1)
n = src.count(old)
if n != 1:
    print("PATCH-FAIL: anchor occurs %d times (expect 1)" % n)
    sys.exit(1)
src = src.replace(old, new)

with io.open(TARGET, "w", encoding="utf-8", newline="") as f:
    f.write(src)
print("PATCH-OK: patch_proposal_a16 pin row added")
print("WRITE    %s updated" % TARGET)