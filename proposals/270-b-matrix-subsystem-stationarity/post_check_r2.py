"""Independent POST recomputation for r2 (no payload_kit): own LF->CRLF conversion of payload_src_r2.tex, own
anchor search and slice, compared with appH-spliced-r2.tex.  Run from the repository root."""
import hashlib
D = 'proposals/270-b-matrix-subsystem-stationarity/'
pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
print('PRE sha1', hashlib.sha1(pre).hexdigest(), len(pre))
src = open(D + 'payload_src_r2.tex', 'rb').read()
pay = src.replace(b'\n', b'\r\n') + b'\r\n'
a = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
assert pre.count(a) == 1
k = pre.find(a)
post = pre[:k] + pay + pre[k:]
sp = open(D + 'appH-spliced-r2.tex', 'rb').read()
print('payload sha1', hashlib.sha1(pay).hexdigest(), len(pay), 'equal to payload_r2_crlf.tex:',
      pay == open(D + 'payload_r2_crlf.tex', 'rb').read())
print('POST sha1', hashlib.sha1(post).hexdigest(), len(post), 'equal to appH-spliced-r2.tex:', post == sp)
print('anchor line in POST', post[:post.find(a)].count(b'\n') + 1)
