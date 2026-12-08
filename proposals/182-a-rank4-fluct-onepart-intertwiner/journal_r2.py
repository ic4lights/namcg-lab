# r2 helper: append the r2 entry to JOURNAL.md exactly once (LF, ASCII asserted).
p = 'proposals/182-a-rank4-fluct-onepart-intertwiner/JOURNAL.md'
s = open(p, 'rb').read()
assert b'## r2 (' not in s and s.endswith(b'\n')
add = (
    b'\n## r2 (2026-12-06)\n'
    b'- Read review-r1 in full (ACCEPT WITH REQUIRED REVISIONS; finding 1 major, 2-6 minor). Pins re-hashed: appH 933c6dcb (1,110,647 B), bib 998b517f (42,597 B), HEAD d61f8db. Match.\n'
    b'- Collision scan for rename candidates: mathsf D/e/V and mathrm{fl} unused in all of appH; mathsf K used 21x outside sec:status-A (kinetic tensor); italic V is the derived plane at appH L221 (8 uses in sec:status-A) -> the snippet V renamed to mathsf V.\n'
    b'- edit182_r2.py (Write tool, raw literals) derives payload_src_r2.tex from the untouched r1 source: renames with pinned counts, F5, F3, F4, F6 pointer, both corrected snippets; stale controls clean; EDIT182 R2 DONE; src 63101aca (14,018 B).\n'
    b'- make182_r2.py patched twice before its first good run (fix_make182_r2a.py: bare-V regex, back-reference window; fix_make182_r2b.py: line-wrapped derived-plane anchor). Hashes 3a44042f -> 3eaa1fb0 -> 1d856780.\n'
    b'- MAKE182 R2 DONE: INS b93dccf25c72d07639bbc61cf2dd8dfa1ef46be7 (14,091 B, CRLF 73); POST d2f8e11c5bde3947db6eb7f5df677ac6d6f67834 (1,124,738 B); bib unchanged.\n'
    b'- payload_kit selftest: SELFTEST PASS (23). cert182-r2.out: CERT PASS on the current tree, 515 pp, 0 undefined, 0 overfull > 2pt, both probes 1.\n'
    b'- s182_sym/s182_num not re-run (renames do not touch them); PASS count corrected to 24 PASS + ALL PASS.\n'
    b'- A bash heredoc ate a backslash in a throwaway journal helper (SyntaxError, nothing written); replaced by this Write-tool script.\n'
    b'- proposal-r2.md written (with Changes from r1). Status: submitted r2.\n'
)
assert all(c < 128 for c in add) and b'\r' not in add and b'\\' not in add
open(p, 'wb').write(s + add)
print('journal r2 entry appended once')
