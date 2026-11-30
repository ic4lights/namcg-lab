import sys
s = open(sys.argv[1], 'rb').read()
BS = bytes([92])
print('double-backslash count:', s.count(BS + BS), ' single:', s.count(BS))
i = s.find(b'weight')
print(s[i - 160:i + 140].decode())
