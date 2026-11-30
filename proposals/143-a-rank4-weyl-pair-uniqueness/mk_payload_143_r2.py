"""Build, guard and splice the item-143 r2 payload (run from repo root).
python proposals/143-a-rank4-weyl-pair-uniqueness/mk_payload_143_r2.py
Two edits to chapters/appH-microscopic-proofs.tex (written only to the proposal folder):
  (1) insert payload-r2.tex immediately before the Missing step of sec:status-A;
  (2) replace exactly once the item-142 uniqueness clause (review-r1 F1).
Writes only inside the proposal folder: payload-r2.tex (CRLF) and appH-spliced-r2.tex."""
import sys, re
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/143-a-rank4-weyl-pair-uniqueness/'
PRE_SHA1, PRE_LEN = '3322fef563f10700472eb1b744383a8a743b02b5', 946040
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
payload = pk.to_crlf_payload(open(D + 'payload_src_r2.tex', 'rb').read())
labels = pk.chapter_labels()
keys = pk.bib_keys(open('bib/namcg.bib', 'rb').read())
closer = b'These two paragraphs therefore do not derive the dictionary assumption and do not close Problem~A.\r\n\r\n'
cfg = pk.GuardConfig(closer=closer, closer_token=b'do not close Problem~A.', labels=labels, cite_keys=keys)
pk.check_payload(payload, cfg)
# extra guard (own positive control): no status/priority/completion words in payload
rx = rb'(?i)\b(Status:|Priority:|Completion:|CRITICAL PATH|PROGRAMME CONDITIONAL)'
assert not re.search(rx, payload), 'status-surface'
assert re.search(rx, payload + b'Status: OPEN'), 'status-surface control silent'
print('CTRL-status-surface FIRED')
# edit (1): insert before the Missing step
ANCHOR = rb'\paragraph{Missing step.}' + b'\r\n' + b'An error-controlled identification of the algebraic inclusion generated'
mid = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, mid, ANCHOR)
# the item-142 paragraph must immediately precede the payload (blank-line join)
i = mid.index(payload)
prev_par = mid.rfind(rb'\paragraph{', 0, i)
assert mid[prev_par:prev_par + 60].startswith(rb'\paragraph{A noncentral rank-\(4\) stationary point'), 'wrong predecessor'
assert mid[i - 4:i] == b'\r\n\r\n' and mid[i + len(payload):].startswith(ANCHOR)
print('join OK: predecessor = item-142 rank-4 stationary point paragraph; successor = Missing step')
# edit (2): item-142 clause, exactly once (review-r1 F1)
OLD = rb'constructed from the matrices; whether the constant-\(\Theta\) pair in which the \(\hat X_k\) are quadratic Weyl symbols is unique is not shown.'
NEW = rb'constructed from the matrices; the constant-\(\Theta\) pairs in which the \(\hat X_k\) are quadratic Weyl symbols are classified in the next paragraph.'
assert pre.count(OLD) == 1 and mid.count(OLD) == 1, 'F1 old clause not exactly once'
assert (mid + OLD).count(OLD) == 2, 'F1 count control silent'
print('CTRL-F1-count FIRED')
post = pk.replace_once(mid, OLD, NEW)
assert post.count(NEW) == 1 and OLD not in post
assert post.index(NEW) < post.index(payload), 'F1 clause must sit in the 142 paragraph, before the payload'
assert len(post) == len(pre) + len(payload) + len(NEW) - len(OLD)
j = mid.index(OLD)
assert post == mid[:j] + NEW + mid[j + len(OLD):], 'POST slice recomputation'
print('F1 replace: OLD %d B -> NEW %d B, delta %+d B, at PRE line %d' % (len(OLD), len(NEW), len(NEW) - len(OLD), pk.line_of(pre, pre.index(OLD))))
print('MID   sha1 %s  %d B' % (pk.sha1(mid), len(mid)))
print('POST  sha1 %s  %d B (insert + replace)' % (pk.sha1(post), len(post)))
open(D + 'payload-r2.tex', 'wb').write(payload)
open(D + 'appH-spliced-r2.tex', 'wb').write(post)
