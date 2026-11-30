"""Build, guard and splice the item-142 r3 payload (run from repo root).
python proposals/142-a-map-smatrix-rank4-condensate/mk_payload_142_r3.py
Writes only inside the proposal folder: payload-r3.tex (CRLF) and appH-spliced-r3.tex."""
import sys, re
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/142-a-map-smatrix-rank4-condensate/'
PRE_SHA1, PRE_LEN = '1347f17952b6606d387c38a0a94a903e03775eba', 939360
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
payload = pk.to_crlf_payload(open(D + 'payload_src_r3.tex', 'rb').read())
labels = pk.chapter_labels()
keys = pk.bib_keys(open('bib/namcg.bib', 'rb').read())
closer = b'This paragraph therefore does not derive the dictionary assumption and does not close Problem~A.\r\n\r\n'
cfg = pk.GuardConfig(closer=closer, closer_token=b'does not close Problem~A.', labels=labels, cite_keys=keys)
pk.check_payload(payload, cfg)
# extra guard (own positive control): no status/priority/completion words in payload
rx = rb'(?i)\b(Status:|Priority:|Completion:|CRITICAL PATH|PROGRAMME CONDITIONAL)'
assert not re.search(rx, payload), 'status-surface'
assert re.search(rx, payload + b'Status: OPEN'), 'status-surface control silent'
print('CTRL-status-surface FIRED')
ANCHOR = b'\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated'
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
# 108 paragraph must immediately precede the payload (blank-line join)
i = post.index(payload)
prev_par = post.rfind(b'\paragraph{', 0, i)
assert post[prev_par:prev_par + 60].startswith(b'\paragraph{Scalarity dichotomy and noncentral condensate'), 'wrong predecessor'
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload):].startswith(ANCHOR)
print('join OK: predecessor = Scalarity dichotomy paragraph; successor = Missing step')
open(D + 'payload-r3.tex', 'wb').write(payload)
open(D + 'appH-spliced-r3.tex', 'wb').write(post)
