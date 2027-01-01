#!/usr/bin/env python3
"""Recalled food still on the shelf: makes the tables and the bars of CARD_2 from the FDA's own sentences in sources/passages.tsv.
  python3 build/count.py                          writes the tables, then tests
  python3 build/count.py --check                  writes nothing; exit 1 when a digit has changed
  python3 build/count.py --check --papers FOLDER  also looks up every sentence in the pages that you saved yourself (names in sources.tsv)
Python 3, standard library only."""
import csv, html, json, os, re, sys
from datetime import date, datetime
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def tsv(n): return list(csv.DictReader(read(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources.tsv')}; PAS = {r['id']: r for r in tsv('sources/passages.tsv')}
def w(i): return PAS[i]['exact_words']
def days_in(s): return [datetime.strptime(x, '%B %d, %Y').date() for x in re.findall(r'(?:October|November|December) \d{1,2}, 20\d\d', s)]
def window(s):
    """from November 12 to November 20, 2025: the year stands at least once"""
    a, b, y = re.search(r'from (\w+ \d+)(?:, 20\d\d,)? to (\w+ \d+), (20\d\d)', s).groups()
    return [datetime.strptime(f'{x}, {y}', '%B %d, %Y').date() for x in (a, b)]
def chains():
    out = []
    for k, n in (('target', 'Target'), ('walmart', 'Walmart'), ('kroger', 'Kroger'), ('albertsons', 'Albertsons')):
        first, full = days_in(w(k + '_first'))[0], days_in(w(k + '_full'))[0]; a, b = window(w(k + '_shelf'))
        out.append([n, 'ByHeart baby formula', first, full, a, b, (b - first).days, (b - full).days, re.search(r'across (\d+) states', w(k + '_shelf'))[1], k])
    d, e = days_in(w('dt_written'))[0], days_in(w('dt_last'))[0]
    return out + [['Dollar Tree', 'WanaBana apple cinnamon pouches', d, d, 'not given', e, (e - d).days, (e - d).days, 'not given', 'dollartree']]
def num(i, pat): return re.search(pat, w(i))[1]
def numbers():
    """what, value, id of the sentence"""
    sale = days_in(w('target_sale')); full = days_in(w('target_full'))[0]; sold = days_in(w('target_sold')); k = {c[0]: c for c in chains()}
    return [
        ['Checks at stores after the formula recall, over', num('checks', r'over ([\d,]+) checks'), 'checks'],
        ['Places where the recalled formula was still for sale, over', num('checks', r'over (\d+) retail'), 'checks'],
        ['States with such places', num('checks', r'across (\d+) states'), 'checks'],
        ['Days from the full recall to the sale sign at a Target in Arkansas', (sale[0] - full).days, 'target_sale'],
        ['Discount on that sign, dollars', num('target_sale', r'\$([\d.]+)'), 'target_sale'],
        ['Days from the full recall to the sale of a can at a Target in New Hampshire, as an FDA investigator was told', (sold[1] - full).days, 'target_sold'],
        ['Days from the block on the cans to the day the investigator was told', (sold[0] - days_in(w('target_block'))[1]).days, 'target_sold'],
        ['Babies ill in the outbreak', num('cases', r'Illnesses: (\d+)'), 'cases'],
        ['Confirmed cases', num('cases', r'Confirmed cases: (\d+)'), 'cases'],
        ['Probable cases', num('cases', r'Probable cases: (\d+)'), 'cases'],
        ['Babies in hospital', num('cases', r'Hospitalizations: (\d+)'), 'cases'],
        ['Deaths', num('cases', r'Deaths: (\d+)'), 'cases'],
        ["ByHeart's share of baby formula sold in the United States, percent, about", num('one_percent', r'(\d+)%'), 'one_percent'],
        ['Days from the notice to Dollar Tree to the last day pouches were found there', k['Dollar Tree'][7], 'dt_last'],
        ["Days from that notice to the first check by Dollar Tree's outside auditor", num('dt_auditor', r', (\d+) days'), 'dt_auditor']]
def table1():
    h = ['chain', 'food', 'first_notice', 'notice_of_the_full_recall', 'first_day_of_the_finding', 'last_day_found_on_a_shelf', 'days_from_first_notice', 'days_from_full_notice', 'states', 'source']
    return '\n'.join('\t'.join(map(str, r)) for r in [h] + [c[:9] + [SRC[c[9]]['address']] for c in sorted(chains(), key=lambda c: -c[7])]) + '\n'
def table2():
    return '\n'.join('\t'.join(map(str, r)) for r in [['what', 'value', 'sentence', 'source']] + [n + [SRC[PAS[n[2]]['source_key']]['address']] for n in numbers()]) + '\n'
TABLES = {'tables/1_days_on_the_shelf.tsv': table1, 'tables/2_the_other_numbers.tsv': table2}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\xa0': ' '})).split())
def squeeze(s): return re.sub(r'\s', '', plain(s))
def check(folder):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got} wanted {want}'); got == want or bad.append(what)
    for n, f in TABLES.items(): ok(n, read(n) == f(), True)
    want = {'Dollar Tree': 51, 'Walmart': 15, 'Target': 9, 'Kroger': 8, 'Albertsons': 8}; got = {c[0]: c[7] for c in chains()}
    ok('days from the full notice', got, want); ok('states', [c[8] for c in chains()], ['20', '21', '10', '11', 'not given'])
    ok('the other numbers', [str(n[1]) for n in numbers()], ['4,000', '175', '36', '9', '2.00', '5', '9', '48', '28', '20', '48', '0', '1', '51', '45'])
    ok('confirmed and probable make all', 28 + 20, int(num('cases', r'Illnesses: (\d+)')))
    c1, c2 = json.loads(read('build/card.json')), json.loads(read('build/card_2.json'))
    ok('number on CARD', c1['number']['big'], f"{numbers()[3][1]} days")
    for p in c1['passage']: ok('passage on CARD', p['text'].replace('==', '').strip('. ') in w('target_sale'), True)
    ok('bars on CARD_2', {r['name'].split(',')[0]: r['value'] for r in c2['bars']['rows']}, want); ok('labels on CARD_2', all(r['label'] == f"{r['value']} days" for r in c2['bars']['rows']), True)
    page = read('README.md')
    for c in chains(): ok(f'README, line of {c[0]}', f"| {c[0]} | {c[7]} | {c[6]} | {c[8]} |" in page, True)
    for n in numbers(): ok(f'README: {n[0]}', f'| {n[0]} | {n[1]} |' in page, True)
    for q in re.findall(r'^> (.+)$', page, re.M): ok('README, quotation: ' + q[:50], any(q.strip('. ') in p['exact_words'] for p in PAS.values()), True)
    if folder:
        for i, p in PAS.items():
            with open(os.path.join(folder, SRC[p['source_key']]['saved_as']), encoding='utf-8', errors='replace') as f: t = squeeze(html.unescape(re.sub(r'<[^>]+>', ' ', f.read())))
            ok(f'{i} stands in the paper', squeeze(p['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, f in TABLES.items():
            with open(f'{ROOT}/{n}', 'w', encoding='utf-8') as o: o.write(f())
    sys.exit(check(a[a.index('--papers') + 1] if '--papers' in a else None))
