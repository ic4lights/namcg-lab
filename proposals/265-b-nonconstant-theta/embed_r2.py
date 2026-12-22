import sys
F = sys.argv[1]
t = open(F + '/proposal-r2.template.md', encoding='utf-8').read()
p = open(F + '/payload_src_r2.tex', encoding='ascii').read().rstrip('\n')
b = open(F + '/bib_payload_r1.bib', encoding='ascii').read().rstrip('\n')
assert t.count('@@PAYLOAD@@') == 1 and t.count('@@BIB@@') == 1
out = t.replace('@@PAYLOAD@@', p).replace('@@BIB@@', b)
open(F + '/proposal-r2.md', 'w', encoding='utf-8', newline='\n').write(out)
import re
blk = re.search(r'```latex\n(.*?)\n```', out, re.S).group(1)
pay = open(F + '/payload_r2_crlf.tex', 'rb').read().decode('ascii').replace('\r\n', '\n')
print('latex block == payload minus final blank line:', blk + '\n\n' == pay)
