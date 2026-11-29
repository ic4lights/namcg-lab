#!/usr/bin/env python3
"""Mechanical bibliographic-record check for BibTeX entries (Crossref for DOIs, arXiv API for eprints).

Compares each entry's title, author family names and year against the registry record and prints one verdict
line per key:
    VERIFIED            every identifier present resolved, and title/authors/year agree
    MISMATCH <fields>   a record was found but disagrees (fields listed); read both records
    NOT-FOUND <id>      an identifier did not resolve
    NO-IDENTIFIER       no doi/eprint: "not independently verified" unless checked by hand
    NETWORK-ERROR       registry unreachable: treat as not independently verified
Only the DOI / arXiv identifier is sent to the registries; no manuscript text and no personal data.

This verifies that a record EXISTS and MATCHES the entry. It does not verify that the work supports the claim
attributed to it - that stays a reading task for the gatekeeper (CLAUDE.md rule 6/7).

Usage:
    python scripts/citecheck.py bib/namcg.bib KEY [KEY ...]     -- check named keys
    python scripts/citecheck.py proposals/NNN-x/bib-insert-r1.bib -- check every entry in a file
    python scripts/citecheck.py --selftest                        -- offline parser/comparison tests
Exit code: 0 if every checked entry is VERIFIED, 1 otherwise.
"""
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = 'namcg-citecheck/1.0 (bibliographic record check)'
ATOM = '{http://www.w3.org/2005/Atom}'


# ---------------------------------------------------------------- BibTeX parsing

def _value(s, i):
    """Parse a field value starting at s[i] ({...}, "...", or bare token). Returns (value, next index)."""
    while s[i].isspace():
        i += 1
    if s[i] == '{':
        depth, j = 0, i
        while True:
            if s[j] == '{': depth += 1
            elif s[j] == '}':
                depth -= 1
                if depth == 0:
                    return s[i + 1:j], j + 1
            j += 1
    if s[i] == '"':
        j = i + 1
        depth = 0
        while not (s[j] == '"' and depth == 0):
            depth += (s[j] == '{') - (s[j] == '}')
            j += 1
        return s[i + 1:j], j + 1
    m = re.match(r'[^,}\s]+', s[i:])
    return m.group(0), i + m.end()


def parse_bib(text):
    entries = {}
    for m in re.finditer(r'@(\w+)\s*\{\s*([^,\s]+)\s*,', text):
        if m.group(1).lower() in ('comment', 'string', 'preamble'):
            continue
        key, i, fields = m.group(2), m.end(), {}
        while True:
            fm = re.compile(r'\s*([A-Za-z][\w-]*)\s*=').match(text, i)
            if not fm:
                break
            val, i = _value(text, fm.end())
            fields[fm.group(1).lower()] = val
            cm = re.compile(r'\s*,').match(text, i)
            if not cm:
                break
            i = cm.end()
        fields['_type'] = m.group(1).lower()
        entries[key] = fields
    return entries


# ---------------------------------------------------------------- normalisation

LATEX_ACCENT = re.compile(r'\\[\'"`^~=.uvHckrb]\s*\{?\s*([A-Za-z])\s*\}?')


def fold(s):
    s = LATEX_ACCENT.sub(r'\1', s)
    s = re.sub(r'\\(ss)\b', 'ss', s)
    s = re.sub(r'\\[A-Za-z]+', ' ', s)
    s = s.replace('{', '').replace('}', '').replace('\\&', ' and ').replace('&', ' and ')
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return s.lower()


def title_words(t):
    return set(w for w in re.findall(r'[a-z0-9]+', fold(t)) if len(w) > 1 or w.isdigit())


def title_score(a, b):
    A, B = title_words(a), title_words(b)
    return len(A & B) / max(1, len(A | B))


def bib_families(author_field):
    fams = []
    for a in re.split(r'\s+and\s+', author_field.strip()):
        a = a.strip().strip('{}')
        if not a or a.lower() == 'others':
            continue
        fam = a.split(',')[0] if ',' in a else a.split()[-1]
        fams.append(re.sub(r'[^a-z]', '', fold(fam)))
    return [f for f in fams if f]


def compare(entry, rec):
    """rec: {'title': str, 'families': [str], 'year': str|None}. Returns list of mismatching fields."""
    bad = []
    if 'title' in entry and title_score(entry['title'], rec['title']) < 0.8:
        bad.append('title(%.2f)' % title_score(entry['title'], rec['title']))
    if 'author' in entry and rec['families']:
        mine = bib_families(entry['author'])
        theirs = set(re.sub(r'[^a-z]', '', fold(f)) for f in rec['families'])
        # compound surnames: registries sometimes split "Ben Arous" as given "... Ben", family "Arous"
        same = lambda f, t: f == t or (min(len(f), len(t)) >= 3 and (f.endswith(t) or t.endswith(f)))
        missing = [f for f in mine if not any(same(f, t) for t in theirs)]
        if missing or (len(theirs) <= 12 and len(mine) != len(theirs)):
            bad.append('author(%s)' % ','.join(missing or ['count %d vs %d' % (len(mine), len(theirs))]))
    if rec.get('year') and 'year' in entry and entry['year'].strip() != rec['year']:
        bad.append('year(%s vs %s)' % (entry['year'].strip(), rec['year']))
    return bad


# ---------------------------------------------------------------- registries

def _get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def crossref(doi):
    try:
        msg = json.loads(_get('https://api.crossref.org/works/' + urllib.parse.quote(doi, safe='/()._;-')))['message']
    except urllib.error.HTTPError as e:
        return None if e.code == 404 else 'ERR'
    except Exception:
        return 'ERR'
    year = None
    for k in ('published-print', 'issued', 'published-online'):
        dp = (msg.get(k) or {}).get('date-parts') or [[None]]
        if dp[0] and dp[0][0]:
            year = str(dp[0][0]); break
    return {'title': ' '.join(msg.get('title') or ['']), 'families': [a.get('family', '') for a in msg.get('author', [])],
            'year': year, 'container': ' '.join(msg.get('container-title') or [''])}


def arxiv(eid):
    eid = re.sub(r'^arxiv:', '', eid.strip(), flags=re.I)
    try:
        root = ET.fromstring(_get('http://export.arxiv.org/api/query?id_list=' + urllib.parse.quote(eid, safe='/.')))
    except Exception:
        return 'ERR'
    e = root.find(ATOM + 'entry')
    if e is None or e.find(ATOM + 'title') is None or (e.findtext(ATOM + 'id') or '').endswith('api/errors'):
        return None
    names = [a.findtext(ATOM + 'name') or '' for a in e.findall(ATOM + 'author')]
    return {'title': ' '.join((e.findtext(ATOM + 'title') or '').split()),
            'families': [n.split()[-1] for n in names if n.split()],
            'year': None,  # arXiv submission year may legitimately differ from the journal year
            'arxiv_year': (e.findtext(ATOM + 'published') or '')[:4]}


def check(key, entry):
    ids = []
    if entry.get('doi'):
        ids.append(('doi', entry['doi'].strip()))
    ep = entry.get('eprint') or ''
    if not ep and re.search(r'arxiv', entry.get('journal', '') + entry.get('note', ''), re.I):
        m = re.search(r'(\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})', entry.get('journal', '') + ' ' + entry.get('note', ''))
        ep = m.group(1) if m else ''
    if ep:
        ids.append(('arxiv', ep.strip()))
    if not ids:
        return 'NO-IDENTIFIER', 'not independently verified'
    notes, bad, net = [], [], False
    for kind, ident in ids:
        rec = crossref(ident) if kind == 'doi' else arxiv(ident)
        time.sleep(1.0 if kind == 'arxiv' else 0.2)
        if rec == 'ERR':
            net = True; notes.append('%s %s unreachable' % (kind, ident)); continue
        if rec is None:
            return 'NOT-FOUND', '%s %s' % (kind, ident)
        r = dict(rec)
        if kind == 'arxiv' and not entry.get('doi') and entry.get('year'):
            r['year'] = rec['arxiv_year']  # eprint-only entry: year should be the arXiv year
        m = compare(entry, r)
        bad += ['%s:%s' % (kind, x) for x in m]
        notes.append('%s ok' % kind if not m else '%s record title: %s' % (kind, rec['title'][:80]))
    if bad:
        return 'MISMATCH', ' '.join(bad) + ' | ' + '; '.join(notes)
    if net:
        return 'NETWORK-ERROR', '; '.join(notes)
    return 'VERIFIED', '; '.join(notes)


# ---------------------------------------------------------------- self-test (offline)

def selftest():
    t = ('@article{GomisMehen2000,\n  author  = {Gomis, Jaume and Mehen, Thomas},\n'
         '  title   = {Space-Time Noncommutative Field Theories and {U}nitarity},\n  year = 2000,\n'
         '  doi     = {10.1016/S0550-3213(00)00525-3},\n  eprint  = "hep-th/0005129"\n}\n'
         '@misc{X, author = {M{\\"u}ller, A. and others}, title = {On \\emph{things}}}\n')
    e = parse_bib(t)
    assert set(e) == {'GomisMehen2000', 'X'}, e
    g = e['GomisMehen2000']
    assert g['eprint'] == 'hep-th/0005129' and g['year'] == '2000' and g['doi'].startswith('10.1016')
    assert bib_families(g['author']) == ['gomis', 'mehen']
    assert bib_families(e['X']['author']) == ['muller']
    good = {'title': 'Space-time noncommutative field theories and unitarity', 'families': ['Gomis', 'Mehen'], 'year': '2000'}
    assert compare(g, good) == []
    assert any(x.startswith('year') for x in compare(g, dict(good, year='2001')))
    assert any(x.startswith('author') for x in compare(g, dict(good, families=['Gomis', 'Smith'])))
    assert any(x.startswith('title') for x in compare(g, dict(good, title='Unitarity of the S-matrix in string theory')))
    assert check('Y', {'title': 'x'})[0] == 'NO-IDENTIFIER'
    print('SELFTEST PASS (parser, folding, title/author/year comparison and their failure controls)')


def main(argv):
    if len(argv) < 2 or argv[1] in ('-h', '--help'):
        print(__doc__); return 0
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
    if argv[1] == '--selftest':
        selftest(); return 0
    entries = parse_bib(open(argv[1], encoding='utf-8').read())
    keys = argv[2:] or list(entries)
    allok = True
    for k in keys:
        if k not in entries:
            print('%-28s ABSENT from %s' % (k, argv[1])); allok = False; continue
        verdict, detail = check(k, entries[k])
        allok = allok and verdict == 'VERIFIED'
        print('%-28s %-14s %s' % (k, verdict, detail))
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
