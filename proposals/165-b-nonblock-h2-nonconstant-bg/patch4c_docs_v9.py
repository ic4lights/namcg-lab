# patch4c_docs_v9.py -- repair the truncated P2 sentence in proposal-r1.md (the
# patch4b replacement dropped the trailing 'so "exactly' continuation).
import io
import os

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "proposal-r1.md")
s = io.open(p, encoding="utf-8", newline="\n").read()
a = "(probe P2,\n   \\(t\\)-invariant\" is false"
b = "(probe P2, V10 numeric cross-check), so \"exactly\n   \\(t\\)-invariant\" is false"
assert s.count(a) == 1, "anchor %d" % s.count(a)
s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("PATCH4C APPLIED")
