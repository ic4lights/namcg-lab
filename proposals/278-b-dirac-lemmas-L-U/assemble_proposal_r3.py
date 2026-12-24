"""Builds proposal-r3.md from proposal-r2.md (sha1 pinned) by exact, once-only replacements; asserts the Edit-3
latex fence in r3 equals payload_src_r3.tex byte for byte. Run from the repository root."""
import hashlib, re
D = 'proposals/278-b-dirac-lemmas-L-U/'
r2 = open(D + 'proposal-r2.md', 'rb').read().decode('utf-8')
assert hashlib.sha1(r2.encode('utf-8')).hexdigest() == '53949ffa5af9799cb04c85e4623ce21439b26f2f'
src2 = open(D + 'payload_src_r2.tex', encoding='utf-8').read()
src3 = open(D + 'payload_src_r3.tex', encoding='utf-8').read()
EX = open(D + 'r3_sections.txt', encoding='utf-8').read()
sec = dict(re.findall(r'@@@ (\w+)\n(.*?)(?=\n@@@ |\Z)', EX, re.S))

def rep(t, old, new):
    assert t.count(old) == 1, old[:60]
    return t.replace(old, new, 1)

t = r2
t = rep(t, '# Proposal 278-b-dirac-lemmas-L-U, round 2\n', '# Proposal 278-b-dirac-lemmas-L-U, round 3\n')
t = rep(t, '## Result\n\n', '## Result\n\n' + sec['RESULT'] + '\n\n')
t = rep(t, '## Source reading\n\nDigest plus targeted reads.\n', '## Source reading\n\nDigest plus targeted reads.\n' + sec['SOURCE'] + '\n')
# payload fence: the r2 source (without trailing LF) is embedded in the Edit-3 block
assert src2.endswith('\n') and src3.endswith('\n')
t = rep(t, '```latex\n' + src2 + '```\n', '```latex\n' + src3 + '```\n')
t = rep(t, 'The text is `payload_src_r2.tex` (LF; CRLF payload `payload_r2_crlf.tex`,\n8,829 B, 108 CRLF).',
        'The text is `payload_src_r3.tex` (LF; CRLF payload `payload_r3_crlf.tex`,\n8,860 B, 108 CRLF).\n' + sec['EDIT3'])
t = rep(t, 'In POST the anchor is at L4279.', 'In POST (r3) the anchor is at L4279.')
i = t.index('## Verification scripts\n'); j = t.index('## Decisions Taken\n')
t = t[:i] + sec['VERIF'] + '\n\n' + t[j:]
t = rep(t, '## Decisions Taken\n\n', '## Decisions Taken\n\n' + sec['DEC'] + '\n\n')
i = t.index('## Remaining open step\n'); j = t.index('## Special instructions for the gatekeeper\n')
t = t[:i] + sec['REMAIN'] + '\n\n' + sec['SPECIAL'] + '\n'
m = re.search(r'```latex\n(\\paragraph\{The trace-norm estimates.*?)```\n', t, re.S)
assert m and m.group(1) == src3
assert m.group(1).count('The first variation at \\(\\tau=0\\)') == 0 and m.group(1).count('For \\(T_n\\) the derivative in') == 1
open(D + 'proposal-r3.md', 'wb').write(t.encode('utf-8'))
print('proposal-r3.md', hashlib.sha1(t.encode('utf-8')).hexdigest(), len(t.encode('utf-8')),
      '| Edit-3 fence == payload_src_r3.tex; r2 wording absent; NEW once')
