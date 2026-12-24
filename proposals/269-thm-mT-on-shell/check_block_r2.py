"""Item 269 r2: assert the P1 latex fence in proposal-r2.md is byte-equal to payload_prop_r2.tex.

Usage (repo root): python proposals/269-thm-mT-on-shell/check_block_r2.py
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(HERE, 'proposal-r2.md'), 'rb').read().decode('utf-8')
pay = open(os.path.join(HERE, 'payload_prop_r2.tex'), 'rb').read().decode('ascii')
blocks = [b.split('```', 1)[0] for b in md.split('```latex\n')[1:]]
hits = [b for b in blocks if '\\label{prop:mT-onshell}' in b]
assert len(hits) == 1
print('proposal-r2 P1 block == payload_prop_r2.tex:', hits[0] == pay)
drift = pay.replace('meets the conditions', 'meet the conditions', 1)
print('CTRL-FIRED drift detected' if hits[0] != drift else 'CTRL-DEAD drift')
assert hits[0] == pay
