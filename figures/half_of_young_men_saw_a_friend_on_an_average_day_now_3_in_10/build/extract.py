#!/usr/bin/env python3
"""Makes sources/diaries_15_to_24.tsv from the public copy of all diaries (two files, addresses and checksums in sources.tsv).
  python3 build/extract.py DATA_JS DIARY_FILE           writes the table
  python3 build/extract.py DATA_JS DIARY_FILE --check   builds it again and compares
One line a diary, ages 15 to 24. Time at work (codes 0501) is left out, as in the Bureau's variables for time alone and with friends.
"friend" is the copy's group "Friends or neighbors": codes 54 (friends) and 56 (neighbors, acquaintances)."""
import array, gzip, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def build(js, diaries):
    with open(js, encoding='utf-8') as f: d = json.loads(re.search(r'=\s*(\{.*\})\s*;?\s*$', f.read(), re.S).group(1))
    with gzip.open(diaries) as f: b = f.read()
    c = {}
    for s in d['layout']:
        a = array.array(s['type']); a.frombytes(b[s['offset']:s['offset'] + s['length'] * a.itemsize]); c[s['name']] = a
    work = [x['code'].startswith('0501') for x in d['codes']]; game = [x['code'] == '120307' for x in d['codes']]
    school = ['high school', 'college', 'not in school', 'not asked']; out = ['year\tsex\tage\tschool\tweight\tfriend_min\talone_min\talone_at_home_min\tgames_min\tgames_with_friend_min']
    first = d['firstYear'] if max(c['year']) < 1000 else 0; e = 0
    for i, k in enumerate(c['episodeCount']):
        if c['f_age'][i] == 0:
            fr = al = ho = ga = gf = tot = 0
            for j in range(e, e + k):
                t, w, x = c['duration'][j], c['who'][j], c['code'][j]; tot += t
                if game[x]: ga += t
                if work[x]: continue
                if w & 16:
                    fr += t
                    if game[x]: gf += t
                if w & 1:
                    al += t
                    if c['where'][j] == 1: ho += t
            assert tot == 1440, ('a diary without 24 hours', i)
            out.append('\t'.join(map(str, [c['year'][i] + first, ('men', 'women')[c['f_sex'][i]], ('15 to 19', '20 to 24')[c['f_age5'][i]], school[c['f_enrolled'][i]], f"{c['weight'][i]:.9g}", fr, al, ho, ga, gf])))
        e += k
    return '\n'.join(out) + '\n'
if __name__ == '__main__':
    t = build(sys.argv[1], sys.argv[2]); p = f'{ROOT}/sources/diaries_15_to_24.tsv'
    if '--check' in sys.argv:
        with open(p, encoding='utf-8') as f: same = f.read() == t
        print('the same' if same else 'DIFFERENT'); sys.exit(not same)
    with open(p, 'w', encoding='utf-8') as f: f.write(t)
