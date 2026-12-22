import re
src = open('payload_src_r2.tex','rb').read().decode('ascii')
old = r"""for the
block with offsets \(1+c_r\) and \(1+c_s\),"""
assert src.count(old)==1
src = src.replace(old, r"""for a
block with offsets \(c_r\) and \(c_s\),""")
CLOSER = 'Problem~B remains open and PROGRAMME CONDITIONAL.'
assert src.count(CLOSER) == 1
src = src.replace(CLOSER, CLOSER.replace(' ', '\x00'))
def tokens(text):
    # split on spaces outside \( ... \)
    toks=[]; cur=''; depth=0; i=0
    while i < len(text):
        if text.startswith(r'\(', i): depth+=1; cur+=r'\('; i+=2; continue
        if text.startswith(r'\)', i): depth-=1; cur+=r'\)'; i+=2; continue
        c=text[i]
        if c==' ' and depth==0:
            if cur: toks.append(cur)
            cur=''
        else: cur+=c
        i+=1
    if cur: toks.append(cur)
    return toks
lines = src.split('\n'); head = lines[0]; body = lines[1:]
out=[]; buf=[]
def flush():
    global buf
    if not buf: return
    cur=''
    for w in tokens(' '.join(buf)):
        if not cur: cur=w
        elif len(cur)+1+len(w) <= 116: cur+=' '+w
        else: out.append(cur); cur=w
    if cur: out.append(cur)
    buf=[]
indisp=False
for l in body:
    if l.startswith(r'\['): flush(); indisp=True; out.append(l); continue
    if indisp:
        out.append(l)
        if l.startswith(r'\]'): indisp=False
        continue
    if l=='': flush(); out.append(l); continue
    buf.append(l)
flush()
res=head+'\n'+'\n'.join(out)
res=res.replace('\x00',' ')
src=src.replace('\x00',' ')
bad=[(k,l) for k,l in enumerate(res.split('\n')) if l.count(r'\(')!=l.count(r'\)')]
assert not bad, bad
# content-preserving: whitespace-normalised equality with the input
assert ' '.join(src.split())==' '.join(res.split())
open('payload_src_r2.tex','wb').write(res.encode('ascii'))
print('maxlen', max(len(l) for l in res.split('\n')[1:]), 'ends LF:', res.endswith('\n\n'))
