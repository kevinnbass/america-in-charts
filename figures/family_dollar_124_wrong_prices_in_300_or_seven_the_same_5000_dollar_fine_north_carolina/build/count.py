#!/usr/bin/env python3
"""Counts the tables of this page (Python 3, nothing else needed).

Reads the files in sources/ and writes the tables.
--check counts again and stops if one character of a table differs."""
import collections, csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAINS = ('Family Dollar', 'Dollar General', 'other')
WORDS = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10)

def read(name):
    with open(f'{ROOT}/sources/{name}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))

def dollars(words): return [int(re.sub(r'\D', '', x)) for x in re.findall(r'\$(\d{1,3}(?:, ?\d{3})*)', words)]

def lots(words):
    """Every 'N overcharges on/in a M-item lot' of an entry."""
    for n, m in re.findall(r'(\w+) overcharges? (?:on|in) (?:an? )?(\d+)-item', words):
        if n.isdigit() or n.lower() in WORDS: yield (int(n) if n.isdigit() else WORDS[n.lower()]), int(m)

def count():
    E, F, H = read('entries.tsv'), read('fines.tsv'), read('reports.tsv')
    chain = {e['store']: e['chain'] for e in E}; town = {e['store']: e['town'] for e in E}
    # every dollar sum that the state names stands in fines.tsv, in its order, counted or with the reason why not
    for e in E:
        mine = [int(f['dollars']) for f in F if (f['report'], f['entry']) == (e['report'], e['entry'])]
        assert mine == dollars(e['words_of_the_state']), (e['report'], e['entry'])
        assert all(f['store'] == e['store'] for f in F if (f['report'], f['entry']) == (e['report'], e['entry']))
    reports = [['report', 'quarter', 'stores_in_the_title', 'entries', 'Family Dollar', 'Dollar General', 'other']]
    for h in H:
        c = collections.Counter(e['chain'] for e in E if e['report'] == h['report']); assert sum(c.values()) == int(h['stores_in_the_title']), h
        reports.append([h['report'], h['quarter'], h['stores_in_the_title'], str(sum(c.values()))] + [str(c[x]) for x in CHAINS])
    reports.append(['all twelve', '', str(sum(int(h['stores_in_the_title']) for h in H)), str(len(E))] + [str(sum(e['chain'] == x for e in E)) for x in CHAINS])
    paid = collections.Counter(); owed = collections.Counter()
    for f in F:
        if f['counted'] == 'yes': paid[f['store']] += int(f['dollars'])
        if f['counted'] == 'owed': owed[f['store']] += int(f['dollars'])
    by = [['chain', 'entries', 'different_stores', 'fines_named_dollars', 'owed_beside_dollars']]
    for name, group in [(c, (c,)) for c in CHAINS] + [('Family Dollar and Dollar General', CHAINS[:2]), ('all', CHAINS)]:
        S = [s for s in chain if chain[s] in group]
        by.append([name, str(sum(e['chain'] in group for e in E)), str(len(S)), str(sum(paid[s] for s in S)), str(sum(owed[s] for s in S))])
    stores = [['company', 'town', 'store', 'entries', 'fines_named_dollars', 'owed_beside_dollars']]
    for s in sorted(chain, key=lambda s: (-paid[s], s)): stores.append([s.split('|')[0], town[s], s, str(sum(e['store'] == s for e in E)), str(paid[s]), str(owed[s])])
    five = [['company', 'town', 'inspection', 'overcharges', 'items', 'rate_percent', 'fine_dollars', 'report']]
    for r in read('inspections_fined_5000.tsv'):
        e = [e for e in E if (e['report'], e['store']) == (r['report'], r['store'])]; assert len(e) == 1 and r['words_in_the_entry'] in e[0]['words_of_the_state'], r
        if r['overcharges'].isdigit(): assert abs(int(r['overcharges']) / int(r['items']) * 100 - float(r['rate_percent'])) < .01, r
        assert 5000 in dollars(e[0]['words_of_the_state']) or 10000 in dollars(e[0]['words_of_the_state'])
        five.append([r['store'].split('|')[0], town[r['store']], r['inspection'], r['overcharges'], r['items'], r['rate_percent'], '5000', r['report']])
    top = {}
    for e in E:
        for n, m in lots(e['words_of_the_state']):
            if m >= 200: top.setdefault((e['store'], n, m), e['report'])
    high = [['company', 'town', 'overcharges', 'items', 'rate_percent', 'first_report']]
    for (s, n, m), d in sorted(top.items(), key=lambda x: (-x[0][1] / x[0][2], x[0][0]))[:10]: high.append([s.split('|')[0], town[s], str(n), str(m), f'{n / m * 100:.2f}', d])
    worst = max(float(x) for e in E for x in re.findall(r'(\d+(?:\.\d+)?)%', e['words_of_the_state'])); assert worst == 41.33 and high[1][2] == '124'
    suit = [list(r.values()) for r in read('lawsuit_by_state.tsv')]
    return {'1_fines_of_5000_dollars.tsv': five, '2_reports.tsv': reports, '3_chains.tsv': by, '4_fines_by_store.tsv': stores, '5_ten_highest_rates.tsv': high,
            '6_lawsuit_by_state.tsv': [['state', 'period', 'what_the_lawsuit_says', 'paragraph', 'page']] + suit}

if __name__ == '__main__':
    bad = 0
    for name, rows in count().items():
        text = ''.join('\t'.join(r) + '\n' for r in rows); path = f'{ROOT}/tables/{name}'
        if '--check' in sys.argv:
            same = open(path, encoding='utf-8').read() == text; bad += not same; print('ok  ' if same else 'DIFFERS', name)
        else: open(path, 'w', encoding='utf-8').write(text); print('written', name)
    sys.exit(1 if bad else 0)
