# Fill the round-2 certificate placeholder and the make_payload_r2 script record in proposal-r2.md.
# Run from repo root: python -I proposals/149-a-rank4-statelevel-egorov-bridge/fill_proposal_r2.py
import io, os
d = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(d, 'proposal-r2.md')
s = io.open(p, 'r', encoding='utf-8', newline='').read()

def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, ('MISS', old[:60], s.count(old))
    s = s.replace(old, new)

rep('<<CERT-R2>>',
    'Round-2 live run b057n0glb (exit 0): 477 pages / 3472031 bytes; bibtex warnings 0; '
    'throwaway `git diff --check` rc=0 with the injected trailing-space control FIRED; scratch trees '
    'removed. The round-2 generator run re-verified PRE = current working-tree appH '
    '(`d342a745b1e42e695d76efa70a7d30d6b8c7ec2e` / 979674 B) by its hash+length assert.')

rep('2. `make_payload.py` (`aca3eecd1814711e8fda8b3387dff2fd8ad3bfeb`) - guards + splice + byte pins. Re-run:',
    '2. `make_payload_r2.py` (`c8e4c9e78a30d16aa93967715a1555d93c794fa7`; the accepted `make_payload.py` '
    '(`aca3eecd1814711e8fda8b3387dff2fd8ad3bfeb`) with only the source/output filenames changed) - guards '
    '+ splice + byte pins. Re-run:')

io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('FILL-OK', len(s))
