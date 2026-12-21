appH = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
real = appH.split(b'\r\n')[2594]
p3 = open('proposals/245-b-pair-sum-analytic-proof/proposal-r3.md', 'rb').read()
lines3 = p3.split(b'\n')
for ln in (335, 117):  # proposal-r3.md L336 and L118
    q = lines3[ln]
    i = q.find(b'\\paragraph{')
    j = q.find(b'}', q.find(b'closure)'))   # index of the closing brace itself
    quoted = q[i:j + 1]
    print('L%d quoted == appH L2595: %s   repr tail %s' % (ln + 1, quoted == real, quoted[-8:]))
    print('   count of quoted anchor in appH:', appH.count(quoted))
