b = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
lines = b.split(b'\r\n')
L = lines[2594]
anchor = b'\\paragraph{Which first law is established (conditional; not closure.)}'
print('file line ords 60..70:', [L[i] for i in range(60, min(70, len(L)))])
print('anchor  ords 60..70:', [anchor[i] for i in range(60, min(70, len(anchor)))])
print('file tail  :', L[55:].decode('ascii', 'replace'))
print('anchor tail:', anchor[55:].decode('ascii', 'replace'))
# try the alternative order: period AFTER the closing paren
alt = b'\\paragraph{Which first law is established (conditional; not closure).}'
alt2 = b'\\paragraph{Which first law is established (conditional; not closure).' + b')}'
print('alt == file:', alt2 == L)
# locate the true anchor as the file's line
print('file count of its own line bytes:', b.count(L + b'\r\n'))
off = b.find(L)
print('offset:', off, 'line:', b[:off].count(b'\n') + 1)
