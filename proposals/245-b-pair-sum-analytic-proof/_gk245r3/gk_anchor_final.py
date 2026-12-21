import hashlib
appH = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
real = appH.split(b'\r\n')[2594]
print('appH L2595 =', repr(real))
print('count in file:', appH.count(real), ' offset:', appH.find(real),
      ' line:', appH[:appH.find(real)].count(b'\n') + 1)

# Extract the anchor exactly as proposal-r3.md L336 quotes it: inside the markdown code span.
p3 = open('proposals/245-b-pair-sum-analytic-proof/proposal-r3.md', 'rb').read()
lines3 = p3.split(b'\n')
q = lines3[335]  # L336, 0-based 335
print('proposal-r3 L336 =', repr(q))
i = q.find(b'\\paragraph{')
j = q.find(b'}', q.find(b'closure)')) + 1
quoted = q[i:j + 1]
print('quoted anchor    =', repr(quoted))
print('quoted == appH line:', quoted == real)
print('count of quoted anchor in appH:', appH.count(quoted))
# also the L118 quote
q2 = lines3[117]
i2 = q2.find(b'\\paragraph{')
j2 = q2.find(b'}', q2.find(b'closure)')) + 1
print('L118 quoted == appH line:', q2[i2:j2 + 1] == real)
