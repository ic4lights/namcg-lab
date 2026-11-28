# Patcher for run_cert_132_r2.py: the Overfull \hbox pattern had a single
# backslash ("bad escape \h"); double it. chr(92) construction, count==1
# assertion; prints nothing on success.
import io

BS = chr(92)
P = "run_cert_132_r2.py"
s = io.open(P, encoding="utf-8", newline="").read()
old = 'r"Overfull ' + BS + 'hbox'
new = 'r"Overfull ' + BS * 2 + 'hbox'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(P, "w", encoding="utf-8", newline="").write(s)
print("patched hbox pattern")
