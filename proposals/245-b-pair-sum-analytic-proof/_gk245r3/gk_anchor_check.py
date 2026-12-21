b = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
anchor = b'\\paragraph{Which first law is established (conditional; not closure.)}'
print('anchor bytes repr :', repr(anchor))
print('count             :', b.count(anchor))
off = b.find(anchor)
print('offset            :', off)
print('line              :', b[:off].count(b'\n') + 1 if off >= 0 else None)
# character-by-character comparison against the actual line 2595
lines = b.split(b'\r\n')
L = lines[2594]
print('line 2595 repr    :', repr(L))
print('line == anchor    :', L == anchor)
if L != anchor:
    for i, (x, y) in enumerate(zip(L, anchor)):
        if x != y:
            print('first diff at', i, repr(x), repr(y))
            break
    print('len L', len(L), 'len anchor', len(anchor))
# context: lines around the anchor
for k in range(2588, 2600):
    print(k + 1, repr(lines[k][:90]))
