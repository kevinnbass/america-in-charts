#!/usr/bin/env python3
"""Takes the Saturday diaries of people aged 15 to 34 out of the public copy of the survey (Python 3 alone).
  python3 build/extract.py DATA_JS DIARY_FILE           writes sources/saturday_15_to_34.tsv
  python3 build/extract.py DATA_JS DIARY_FILE --check   builds it again and compares; exit 1 on any difference
A diary runs from 4 a.m. to 4 a.m. Each row is one person; the columns h18 to h24 say where the person was at 6 p.m. to midnight and with whom, in two letters (see state())."""
import array, gzip, hashlib, json, os, re, sys
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sources', 'saturday_15_to_34.tsv')
SHA = '0c2dc37f1abf48589a083e14b61225d4921ced3ad1e95635818273fd4847744e'
PLACE = {1: 'H', 2: 'W', 3: 'O', 4: 'B'}   # at home, at work, in someone else's home, in a bar or restaurant
def build(js, binary):
    with open(js, encoding='utf-8') as f: d = json.loads(re.search(r'=\s*(\{.*\})\s*;?\s*$', f.read(), re.S).group(1))
    with open(binary, 'rb') as f: raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == SHA, 'another diary file'
    b = gzip.decompress(raw); c = {}
    for s in d['layout']:
        a = array.array(s['type']); a.frombytes(b[s['offset']:s['offset'] + s['length'] * a.itemsize]); c[s['name']] = a
    opt = {f['column']: f['options'] for f in d['personFilters'] if 'column' in f}; code = [x['code'] for x in d['codes']]; label = [x['label'] for x in d['codes']]
    assert opt['f_weekday'][5] == 'Saturday' and opt['f_sex'] == ['Men', 'Women']
    def state(j):
        """S asleep; or place (H W O B, T on the way, E elsewhere, N not recorded) and company (a alone, f a friend or neighbor was there, o others, n not asked)"""
        if code[c['code'][j]] in ('010101', '010199'): return 'S'
        w = c['where'][j]; p = PLACE.get(w, 'N' if w == 0 else 'T' if w >= 10 else 'E'); k = c['who'][j]
        return p + ('a' if k & 1 else 'f' if k & 16 else 'o' if k else 'n')
    rows = [['year', 'sex', 'age', 'lives_alone', 'partner_at_home', 'weight'] + [f'h{h}' for h in range(18, 25)] + ['doing_at_9_pm', 'only_at_home_6_to_12', 'friend_6_to_12']]; e = 0
    for i, n in enumerate(c['episodeCount']):
        if c['f_weekday'][i] == 5 and c['f_age5'][i] <= 3:
            m = 240; ep = []
            for j in range(e, e + n): ep.append((m, m + c['duration'][j], j)); m += c['duration'][j]
            assert m == 1680
            at = lambda t: next(j for a, z, j in ep if a <= t < z); eve = [j for a, z, j in ep if a < 1440 and z > 1080]
            rows.append([c['year'][i] + d['firstYear'], opt['f_sex'][c['f_sex'][i]].lower(), opt['f_age5'][c['f_age5'][i]].replace('\u2013', '-'), int(c['f_household'][i] == 0), int(c['f_partner'][i] < 2), f"{c['weight'][i]:.9g}"]
                        + [state(at(60 * h)) for h in range(18, 25)] + [label[c['code'][at(1260)]], int(all(c['where'][j] in (0, 1) for j in eve)), int(any(c['who'][j] & 16 for j in eve))])
        e += n
    return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
if __name__ == '__main__':
    t = build(sys.argv[1], sys.argv[2])
    if '--check' in sys.argv:
        with open(OUT, encoding='utf-8') as f: same = f.read() == t
        print('the table is the same' if same else 'DIFFERENT'); sys.exit(not same)
    with open(OUT, 'w', encoding='utf-8') as f: f.write(t)
