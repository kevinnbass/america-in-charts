"""python3 -IB proof/check_v2_v3.py [PAPERS]   counts every number of CARD__v2 again from the UN's own file, and the numbers of LIMITS.md that belong to it.
With PAPERS, a folder with the UN's two PDFs (names and addresses in sources.tsv), it also holds the quotations against them (needs pdftotext). Standard library only."""
import csv, gzip, json, re, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; bad = 0
def ok(what, is_, want):
    global bad; good = is_ == want; bad += not good; print('ok  ' if good else 'BAD ', what, '|', is_)
U = [r for r in csv.DictReader(gzip.open(H / 'source/WPP2024_Demographic_Indicators_Medium.csv.gz', 'rt', encoding='utf-8-sig')) if r['Time'] == '2023' and r['LocTypeName'] == 'Country/Area']
U.sort(key=lambda r: -float(r['TPopulation1July'])); P = lambda r: round(float(r['TPopulation1July']) * 1000); B = lambda r: float(r['TFR'])
T = list(csv.DictReader(open(H / 'tables/3_people_and_births_2023.tsv', encoding='utf-8'), delimiter='\t')); low = [r for r in U if B(r) < 2.1]; top = {r['Location'] for r in low[:10]}
ok('table: the same places, births and people as in the UN file', all((a['country_or_area'], float(a['births_per_woman_as_filed']), a['births_per_woman'], int(a['people']), a['under_2.1'], a['on_the_chart']) == (r['Location'], B(r), f'{B(r):.2f}', P(r), 'yes' if B(r) < 2.1 else 'no', 'no' if B(r) >= 2.1 else 'named' if r['Location'] in top else 'other') for a, r in zip(T, U, strict=True)), True)
ALL, LOW = sum(map(P, U)), sum(map(P, low)); M = lambda n: f'{n / 1e6:,.0f}'
ok('places, and places under 2.1', (len(U), len(low)), (237, 130))
ok('people, billion', (f'{LOW / 1e9:.1f}', f'{ALL / 1e9:.1f}'), ('5.4', '8.1'))
ok('the bars', [(r['Location'].split(' (')[0], f'{B(r):.2f}', M(P(r))) for r in low[:10]], [('India', '1.98', '1,438'), ('China', '1.00', '1,423'), ('United States of America', '1.62', '343'), ('Brazil', '1.62', '211'), ('Russian Federation', '1.45', '145'), ('Mexico', '1.91', '130'), ('Japan', '1.21', '124'), ('Philippines', '1.92', '115'), ('Viet Nam', '1.91', '100'), ('Iran', '1.70', '91')])
ok('the other 120, million', (len(low) - 10, M(LOW - sum(map(P, low[:10])))), (120, '1,322'))
ok('the three most populous of all', [r['Location'] for r in U[:3]], [r['Location'] for r in low[:3]])
ok('those three, billion', f'{sum(map(P, U[:3])) / 1e9:.1f}', '3.2')
D = {r['Location']: r for r in U}; I = P(D['India'])
ok('India above the line: share of all people', f'{100 * (LOW - I) / ALL:.0f}%', '49%')
ok('just above the line', [(n, f'{B(D[n]):.2f}', B(D[n]) < 2.1) for n in ('Indonesia', 'Bangladesh')], [('Indonesia', '2.13', False), ('Bangladesh', '2.16', False)])
ok('rows of their own, all under 2.1', [B(D[n]) < 2.1 for n in ('China, Hong Kong SAR', 'China, Macao SAR', 'China, Taiwan Province of China')], [True] * 3)
ok('India and the United States grew in 2023, China did not', [float(D[n]['PopChange']) > 0 for n in ('India', 'United States of America', 'China')], [True, True, False])
g = lambda f: {z['countryiso3code']: z['value'] for z in json.load(gzip.open(H / 'source' / f, 'rt', encoding='utf-8'))[1] if z['date'] == '2023'}
k = {z['id'] for z in json.load(gzip.open(H / 'source/wb_countries.json.gz', 'rt', encoding='utf-8'))[1] if z['region']['value'] != 'Aggregates'}
p, t = g('wb_SP.POP.TOTL.json.gz'), g('wb_SP.DYN.TFRT.IN.json.gz'); w = sorted((i for i in k if p.get(i)), key=lambda i: -p[i])[:3]
ok('World Bank: the same first three, all under 2.1; the United States, million', (w, all(t[i] < 2.1 for i in w), M(p['USA'])), (['IND', 'CHN', 'USA'], True, '337'))
ok('control: with a planted United States of 2.5 the three must fail', all(B(r) < 2.1 for r in [{**r, 'TFR': '2.5'} if r['Location'] == 'United States of America' else r for r in U[:3]]), False)
if len(sys.argv) > 1:
    N = lambda s: re.sub(r'\s+', ' ', s)
    txt = lambda f: N(subprocess.run(['pdftotext', '-raw', str(Path(sys.argv[1]) / f), '-'], capture_output=True, text=True).stdout)
    page, key = txt('WPP2024_Summary-of-Results__pdf_page_35.pdf'), txt('WPP2024_Key-Messages.pdf'); J = json.loads((H / 'source/un_page_21_marked_words.json').read_text(encoding='utf-8'))
    ok('the passage stands on the UN page', J['passage'].replace(' ', '') in page.replace(' ', ''), True)      # the PDF's text layer lacks a space here and there
    ok('the marked sentence', ' '.join(x[0] for x in J['words']) in page, True)
    ok('the UN on 2.1', 'below 2.1 births per woman, the level required for a population to maintain a constant size in the long run without migration' in key, True)
    ok('control: a changed sentence must fail', 'Today, three quarters of the global population' in page, False)
print('check_v2_v3: PASS' if not bad else f'check_v2_v3: FAIL, {bad} BAD'); sys.exit(1 if bad else 0)
