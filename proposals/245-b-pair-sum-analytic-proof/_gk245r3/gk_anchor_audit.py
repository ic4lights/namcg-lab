import hashlib
appH = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
lines = appH.split(b'\r\n')
real = lines[2594]
print('appH L2595 tail ords:', [real[i] for i in range(64, len(real))])
print('appH L2595 repr      :', real[-12:])
print()
files = ['proposal-r1.md', 'proposal-r2.md', 'proposal-r3.md', 'review-r1.md',
         'review-r2.md', 'JOURNAL.md', '_r3_part1.md', '_r3_part3.md']
needle = b'Which first law is established (conditional; not closure'
for f in files:
    b = open('proposals/245-b-pair-sum-analytic-proof/' + f, 'rb').read()
    start = 0
    n = 0
    while True:
        i = b.find(needle, start)
        if i < 0:
            break
        n += 1
        tail = b[i + len(needle):i + len(needle) + 6]
        # also capture the full paragraph string for equality test
        j = b.rfind(b'\\paragraph{', 0, i)
        full = b[j:i + len(needle) + 6] if j >= 0 else None
        eq = (full == real) if full is not None else None
        print('%-16s occ%d tail ords %s  full==appH L2595: %s' % (f, n, list(tail), eq))
        start = i + 1
    if n == 0:
        print('%-16s NO OCCURRENCES' % f)
