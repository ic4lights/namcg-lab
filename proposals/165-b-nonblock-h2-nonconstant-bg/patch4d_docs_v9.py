# patch4d_docs_v9.py -- drop the stray "\)" inside the P2 inline math on
# proposal-r1.md line 143 (documentation cosmetic; payload unaffected).
import io
import os

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "proposal-r1.md")
s = io.open(p, encoding="utf-8", newline="\n").read()
a = "t^4Q(0)^4)\\)]"
b = "t^4Q(0)^4)]"
assert s.count(a) == 1, "anchor %d" % s.count(a)
s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("PATCH4D APPLIED")
