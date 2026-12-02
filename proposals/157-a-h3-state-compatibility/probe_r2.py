import hashlib
p = r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\157-a-h3-state-compatibility\proposal-r1.md"
data = open(p, 'rb').read()
print('sha1', hashlib.sha1(data).hexdigest(), 'size', len(data))
for lit in [br'\rho(-k', br'a_-(-k', br'even under', br'k\mapsto-k', br'\overline{a_+(k,-\sigma)}']:
    idx = []
    j = data.find(lit)
    while j != -1:
        idx.append(j)
        j = data.find(lit, j + 1)
    print(lit, 'count', len(idx), 'at', idx[:10])
i = data.find(br'\rho(-k')
print('window:')
print(repr(data[i - 130:i + 300]))
