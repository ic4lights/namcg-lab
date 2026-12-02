# fix_hash_regex_r1.py -- repair the ban-hash-form regex line (heredoc had eaten a backslash).
import io
p = r'C:\Users\redgi\Projects\namcg-lab@gpu\proposals\156-a-full-reality-class-selection\make_payload_r1.py'
bs = chr(92)
q = chr(39)
src = io.open(p, 'r', newline='').read()
old = "    ('ban-hash-form', rb" + q + 'W' + bs + 's*' + bs + '?#' + q + '),'
new = "    ('ban-hash-form', rb" + q + 'W' + bs + 's*' + bs + bs + '?#' + q + '),'
assert src.count(old) == 1, 'old regex line not found once'
assert src.count(new) == 0, 'new line already present'
io.open(p, 'w', newline='').write(src.replace(old, new, 1))
print('FIXED: regex is now W s* opt-backslash #')
