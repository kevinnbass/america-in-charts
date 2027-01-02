#!/usr/bin/env python3
"""Writes the tables from sources/. --check makes them again and stops on any change, also in README.md.
texts=FOLDER looks up every passage in pages that you saved yourself as plain text (Python 3 alone)."""
import csv, glob, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda n: list(csv.DictReader(open(f'{ROOT}/sources/{n}', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
P = {r['key']: r for r in rd('passages.tsv')}; S = rd('states.tsv')
w = lambda k: P[k]['words']
def num(k, pat): return float(re.search(pat, w(k)).group(1).replace(',', ''))
need = lambda r: int(r['last_age_with_a_seat'].rstrip('+')) >= 7
def facts():
    f = dict(saved=int(num('saved', r'of (\d+) children')), born=int(num('saved', r'births by ([\d,]+)')), since=int(num('saved', r'total by ([\d,]+)')), drop=num('chance', r'of (\.\d+)'), base=num('base', r'is ([\d.]+)$'), deaths=int(num('deaths', r'were (\d+)')), births=int(w('births')))
    f['money'] = sum(int(x.replace(',', '')) for x in re.findall(r'\$([\d,]+)', w('money'))); v = [int(x) for x in re.findall(r'\d+', w('vote'))]
    assert v[0] + v[4] + v[8] == v[12] and v[1] + v[5] + v[9] == v[13]; f['yes'], f['no'] = v[12], v[13]
    assert len(S) == 51; f['states'] = sum(need(r) for r in S if r['code'] != 'DC'); f['dc'] = [need(r) for r in S if r['code'] == 'DC'][0]
    return f
def tables():
    f = facts(); J, I = 'Nickerson and Solomon, 2024, abstract', 'Institute for Family Studies, 2020'
    return {'1_the_estimate.tsv': [('what', 'number', 'who says it'), ('children saved from death in car crashes by the laws, 2017', str(f['saved']), J), ('fewer births because of the laws, 2017', f'{f["born"]:,}', J), ('fewer births because of the laws since 1980', f'{f["since"]:,}', J), ('fewer births for each child saved, 2017', str(round(f['born'] / f['saved'])), 'our division of the first two'), ('all births in the United States, 2017', f'{f["births"]:,}', 'Centers for Disease Control and Prevention'), ('the fewer births as a share of all births, 2017', f'{100 * f["born"] / f["births"]:.1f} percent', 'our division'), ('children of 8 and younger who died in car crashes, 2017', str(f['deaths']), I), ('chance of a birth in a year, woman of 18 to 35 with two children', f'{f["base"]:.2f} percent', 'the 2020 version, in Reason'), ('how much lower if both children must ride in seats', f'{f["drop"]:.2f} percentage points', J)],
        '2_a_seven_year_old_by_state.tsv': [('state', 'a child of 7, 4 feet tall, 50 pounds', 'the rule in short')] + [(r['state'], 'seat or booster' if need(r) else 'seat belt is enough', r['rule_in_short']) for r in S],
        '3_what_congress_did_in_2005.tsv': [('what', 'number', 'where'), ('offered to States with booster seat laws, budget years 2006 to 2009', f'${f["money"]:,}', 'Public Law 109-59, section 2001(a)(10)'), ('House votes for the law', str(f['yes']), 'Roll Call 453, July 29, 2005'), ('House votes against', str(f['no']), 'Roll Call 453, July 29, 2005')],
        '4_what_the_papers_say.tsv': [('source', 'day', 'place', 'words')] + [(r['source'], r['day'], r['place'], r['words']) for r in P.values()]}
def text(rows): return ''.join('\t'.join(r) + '\n' for r in rows)
if __name__ == '__main__':
    bad = 0; T = tables(); f = facts()
    for n, rows in T.items():
        p = f'{ROOT}/tables/{n}'
        if '--check' in sys.argv: ok = open(p, encoding='utf-8').read() == text(rows); bad |= not ok; print('ok  ' if ok else 'DIFF', n)
        else: open(p, 'w', encoding='utf-8').write(text(rows)); print('wrote', n)
    if '--check' in sys.argv:
        R = open(f'{ROOT}/README.md', encoding='utf-8').read(); no = ', '.join(r['state'] for r in S if not need(r))
        for s in [f'| {r[0]} | {r[1]} |' for k in ('1_the_estimate.tsv', '3_what_congress_did_in_2005.tsv') for r in T[k][1:]] + [no, f'In {f["states"]} States and Washington, D.C.,', w('saved'), w('where')]:
            if s not in R: bad = 1; print('DIFF README:', s)
    for a in sys.argv[1:]:
        if a.startswith('texts='):
            norm = lambda s: re.sub(r'\W+', ' ', s).strip().lower(); B = [norm(open(g, encoding='utf-8', errors='replace').read()) for g in sorted(glob.glob(a[6:] + '/*.txt'))]
            for k in P:
                if k in ('births',): print('data row ', k); continue
                hit = any(norm(w(k)) in b for b in B); bad |= not hit; print('found' if hit else 'MISSING', k)
    if len(sys.argv) > 1: print('SOMETHING CHANGED' if bad else 'ALL OK')
    sys.exit(bad)
