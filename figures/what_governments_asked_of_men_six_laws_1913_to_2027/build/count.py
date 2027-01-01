#!/usr/bin/env python3
"""What governments asked of men: makes tables/*.tsv from sources/passages.tsv and tests the numbers of the page.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check treaty=FILE fee=FILE ...   also looks up each passage in a copy that you saved yourself (PDF as text)
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = {int(r['id']): r for r in tsv('sources/passages')}
def words(n): return PAS[n]['exact_words']
# what the state wanted, where, year, who (a piece of passage n), number of that passage, way out, still the law on January 1, 2027
LAWS = [('Labor for a public purpose, up to 60 days a year', 'The treaty against forced labor', '1930', 'Only adult able-bodied males', 2, 'Meant for a transition only', 'No: a protocol of 2014 deletes the line between the countries that joined it'),
        ('Six days of roadwork a year, without pay', 'Florida', '1913, upheld 1916', 'Every able-bodied male person', 8, '$3 or a substitute', 'The opinion is of 1916; the later history of the Florida law is not in it'),
        ('75 marks for the fire brigade', 'Tettnang, Germany', '1982', 'All the male residents', 14, 'Ages 18 to 50; men unfit for health reasons and members of the fire brigade were exempt', 'The human rights court ruled against the fee in 1994'),
        ('A permission before more than three months abroad', 'Germany', '2026', 'Männliche Personen', 19, 'Waived for all men since April 17, 2026', 'The section stands; the waiver stands, too'),
        ('His name on the draft list', 'United States', '2026', 'every male citizen', 22, 'Foreigners on a temporary visa and a few others, such as cadets at West Point, are left out', 'Yes, since December 18, 2026'),
        ('Seven or nine months of military service', 'Austria', '2027', 'Alle österreichischen Staatsbürger männlichen Geschlechtes', 25, 'Nine months of civilian service', 'Yes, since January 1, 2027')]
SPARED = ('A whipping of up to 24 strokes', 'Malaysia', '2026', '(a) females', 32, 'Spared: women, men sentenced to death, most men over 50', 'Yes')
NUMBERS = [('share of the able-bodied men of a place, at most, at one time', '25 percent', 3, '25 per cent'), ('days a year under the treaty, at most', '60', 4, 'sixty days'), ('countries that had ratified by May 2016', '178', 6, '178'),
           ('days of roadwork a year in Florida', '6', 9, 'six days'), ('hours a day, at least', '10', 9, 'ten hours'), ('price of staying home', '$3', 10, '$3'), ('days in jail, at most', '30', 11, 'thirty days'),
           ('fee for the fire brigade, marks', '75', 13, '75 German marks'), ('women allowed in the fire brigades since', '1978', 17, '1978'), ('age from which the German rule holds', '17', 19, '17. Lebensjahres'),
           ('ages on the American list', '18 to 25', 22, 'between the ages of eighteen and twenty-six'), ('months of basic service in Austria', '6', 26, 'sechs Monate'), ('months added for some', '1', 27, 'einen Monat'), ('months added for the rest', '3', 28, 'drei Monate'),
           ('days of exercises', '60', 29, '60 Tagen'), ('months of civilian service', '9', 31, 'neun Monate'), ('strokes, at most', '24', 33, '24')]
def tables():
    a = [['what_the_state_wanted', 'where', 'year', 'who_in_the_laws_words', 'way_out', 'still_the_law_on_january_1_2027', 'source', 'address']]
    for w, p, y, who, n, out, now in LAWS + [SPARED]: assert who in words(n), who; a.append([w, p, y, who if n != 32 else 'spared: ' + who, out, now, PAS[n]['place'], SRC[PAS[n]['source']]['address']])
    b = [['number', 'value', 'exact_words', 'source', 'place']]
    for what, v, n, piece in NUMBERS: assert piece in words(n), piece; b.append([what, v, words(n), SRC[PAS[n]['source']]['what'], PAS[n]['place']])
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in {'1_what_the_state_wanted.tsv': a, '2_every_number_and_its_words.tsv': b}.items()}
def plain(s): return re.sub(r'\s+', '', re.sub(r'-\s*\n\s*', '', s)).replace('\u2019', "'")
def saved(p):
    with open(p, encoding='utf-8', errors='replace') as f: s = f.read()
    return plain(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', s))) if p.endswith(('.html', '.htm')) else s)
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the page', [l for l in tables_on_page() if l not in page], [])
    ok('the values', [v for _, v, _, _ in NUMBERS], ['25 percent', '60', '178', '6', '10', '$3', '30', '75', '1978', '17', '18 to 25', '6', '1', '3', '60', '9', '24'])
    ok('months in Austria, two ways', [6 + 1, 6 + 3], [7, 9]); ok('years from the bill to the judgment', 1994 - 1982, 12); ok('passages', len(PAS), 36)
    for k, p in files:
        t = saved(p)
        for n, q in PAS.items():
            if q['source'] == k: ok(f'{k}: passage {n} is in the saved copy', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def tables_on_page(): return [f'| {w} | {p} | {y} | ' + (f'"{who}"' if PAS[n]['language'] == 'English' else f'"{who}" ({ {19: "male persons", 25: "all Austrian citizens of the male sex"}[n] })') + f' | {out} |' for w, p, y, who, n, out, _ in LAWS]
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
