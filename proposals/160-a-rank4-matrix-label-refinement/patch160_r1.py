# patch160_r1.py -- split the 57-byte commutator inline so max_inline=53 holds.
# All backslashes built with chr(92): immune to heredoc/string escape eating.
import re
p = 'proposals/160-a-rank4-matrix-label-refinement/payload_src_r1.tex'
BS = chr(92); NL = chr(10)
inline = (BS + '([G_{n,j,' + BS + 'lambda},' + BS + 'mathrm e^{' + BS + 'mathrm i'
          + BS + 'alpha' + BS + 'hat' + BS + 'tau}]' + BS + 'ne0' + BS + ')')
old = NL + inline + ','
new = (' the' + NL + 'commutator ' + BS + '([G_{n,j,' + BS + 'lambda},' + BS + 'mathrm e^{'
       + BS + 'mathrm i' + BS + 'alpha' + BS + 'hat' + BS + 'tau}]' + BS + ') is' + NL + 'nonzero,')
s = open(p, 'r', newline='').read()
assert s.count(old) == 1, ('old count', s.count(old))
s2 = s.replace(old, new)
open(p, 'w', newline='').write(s2)
t = open(p, 'r', newline='').read()
bodies = re.findall(re.escape(BS + '(') + '(.*?)' + re.escape(BS + ')'), t, re.S)
longest = max(bodies, key=len)
over = [b for b in bodies if len(b) > 53]
# line-local \( \) balance
badlines = [ln for ln in t.split(NL) if ln.count(BS + '(') != ln.count(BS + ')')]
print('PASS bodies=%d longest=%d over53=%d badlines=%d' % (len(bodies), len(longest), len(over), len(badlines)))
print('longest:', longest)
i = t.index('relabelling')
print(repr(t[i:i + 210]))
