# Patcher for gen_payload_132_r2.py: fixes three backslash-escaping bugs
# (regexes missing a doubled backslash; C3 control string where backslash-r
# was parsed as a carriage return). Written with chr(92) so no literal
# backslash survives any shell layer. Each replacement asserts count==1.
import io

BS = chr(92)
P = "gen_payload_132_r2.py"
s = io.open(P, encoding="utf-8", newline="").read()

pairs = [
    ('r"' + BS + '(?:eq|v|)ref' + BS + '{([^}]+)' + BS + '}"',
     'r"' + BS * 2 + '(?:eq|v|)ref' + BS + '{([^}]+)' + BS + '}"'),
    ('r"' + BS + 'label' + BS + '{([^}]+)' + BS + '}"',
     'r"' + BS * 2 + 'label' + BS + '{([^}]+)' + BS + '}"'),
    ('"' + BS + 'ref{eq:nope132}"',
     'r"' + BS + 'ref{eq:nope132}"'),
]
for old, new in pairs:
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)
io.open(P, "w", encoding="utf-8", newline="").write(s)
print("patched 3 sites")
