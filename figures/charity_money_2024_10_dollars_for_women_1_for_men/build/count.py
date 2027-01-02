#!/usr/bin/env python3
"""Money and grants with a sex in the name: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
WOMEN, MEN = re.compile(r'\b(women|woman|womens|girls?)\b', re.I), re.compile(r'\b(men|mens|boys?)\b', re.I)
def kind(t): f, m = bool(WOMEN.search(t)), bool(MEN.search(t)); return 'both' if f and m else 'women_or_girls' if f else 'men_or_boys' if m else 'neither'
K = ('women_or_girls', 'men_or_boys', 'both')
GIFTS, YEARLY, ALL = tsv('gifts_2024_with_a_sex_in_the_purpose.tsv'), tsv('gifts_by_year.tsv'), tsv('all_gifts_2024.tsv')
def money(k, no_gates=False): g = [float(r['dollars']) for r in GIFTS if kind(r['words_found']) == k and not (no_gates and r['giver'].upper().startswith('GATES F'))]; return len(g), sum(g)
def paid(y, k, givers='all', p='paid'): return next((int(r['gifts']), float(r['dollars'])) for r in YEARLY if (r['tax_year'], r['words'], r['givers'], r['paid_or_promised']) == (str(y), k, givers, p))
TOTAL = sum(float(r['dollars']) for r in ALL if r['list_on_the_return'] != 'PF-future')
def ratio(y, givers='all'): return paid(y, K[0], givers)[1] / paid(y, K[1], givers)[1]
PROGRAMS = [r for r in tsv('federal_program_names_with_a_sex.tsv')]
NOT_A_SEX = {'15.525'}  # water system of the Rocky Boy's reservation
def programs(k): return [r for r in PROGRAMS if kind(r['name']) == k and r['program_number'] not in NOT_A_SEX]
OFFERS = tsv('ojjdp_grant_offers_2008_2026.tsv')
GIRL, BOY, FATHER = (re.compile(x, re.I) for x in (r'\b(girls?|wom[ae]n|females?)\b', r'\b(boys?|m[ae]n|males?)\b', r'\bfathers?\b'))
def offers(x): return [r for r in OFFERS if x.search(r['title'])]
NIH = tsv('nih_project_titles_with_a_sex_2024_2025.tsv')
def nih(y, k): return sum(r['fiscal_year'] == str(y) and kind(re.sub(r"\b(mens|womens)\b", '', r['title'], flags=re.I)) == k for r in NIH)
COUNTS = [('federal grant programs, names, 2008 to 2026', len(programs(K[0])), len(programs(K[1]))), ('notices of the juvenile justice office, titles, 2008 to 2026', len(offers(GIRL)), len(offers(BOY))), ('NIH projects, titles, fiscal 2025', nih(2025, K[0]), nih(2025, K[1]))]
def tables():
    m = lambda v: f'{v / 1e6:.1f}'
    t = {'1_charity_gifts_2024.tsv': [['purpose_names', 'gifts', 'million_dollars', 'dollars_of_every_1000']] + [[k, n, m(d), f'{1000 * d / TOTAL:.2f}'] for k in K for n, d in [money(k)]] + [['neither', '', m(TOTAL - sum(money(k)[1] for k in K)), f'{1000 * (1 - sum(money(k)[1] for k in K) / TOTAL):.2f}']],
         '2_charity_gifts_by_year.tsv': [['tax_year', 'women_or_girls_million', 'men_or_boys_million', 'women_dollars_per_men_dollar', 'the_same_without_gates', 'note']] + [[y, m(paid(y, K[0])[1]), m(paid(y, K[1])[1]), f'{ratio(y):.1f}', f"{ratio(y, 'without_gates'):.1f}", 'returns still coming in' if y == 2025 else ''] for y in range(2019, 2026)],
         '3_three_government_counts.tsv': [['what', 'women_or_girls', 'men_or_boys']] + [list(c) for c in COUNTS],
         '4_program_names.tsv': [['names', 'program_number', 'name', 'first_file_year', 'last_file_year']] + [[k, *r.values()] for k in K[:2] for r in programs(k)],
         '5_juvenile_justice_offers.tsv': [['names', 'offer_id', 'posted', 'title']] + [[l, *r.values()] for l, x in (('girls', GIRL), ('fathers', FATHER)) for r in offers(x)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('2024, gifts and dollars', [(n, f'{d:.0f}') for n, d in map(money, K)], [(9845, '1314120905'), (1256, '133457224'), (1127, '126420389')])
    ok('2024, the single gifts add up to the yearly table', all(money(k)[0] == paid(2024, k)[0] and abs(money(k)[1] - paid(2024, k)[1]) < 1 for k in K))
    ok('the two numbers on the card', (f'{money(K[0])[1] / 1e9:.1f} billion', f'{money(K[1])[1] / 1e6:.0f} million'), ('1.3 billion', '133 million'))
    ok('women to men, 2019 to 2025', [f'{ratio(y):.1f}' for y in range(2019, 2026)], ['6.7', '10.0', '11.0', '11.9', '14.8', '9.8', '19.5'])
    ok('without the Gates Foundation, 2024', (f"{money(K[0], True)[1] / 1e6:.1f}", f"{money(K[0], True)[1] / money(K[1], True)[1]:.1f}"), ('845.4', '6.3'))
    ok('all gifts of 2024, billion dollars', f'{TOTAL / 1e9:.1f}', '506.7'); ok('of every 1,000 dollars, neither or both', [f'{1000 * (1 - sum(money(k)[1] for k in K) / TOTAL):.1f}'], ['996.9'])
    top = max((r for r in GIFTS if kind(r['words_found']) == K[1]), key=lambda r: float(r['dollars'])); ok('largest gift for men or boys', (top['giver'], top['dollars'], f"{100 * float(top['dollars']) / money(K[1])[1]:.1f}"), ('NATIONAL BOY SCOUTS OF AMERICA FOUNDATION', '28725309', '21.5'))
    by = {}; [by.__setitem__(r['giver'], by.get(r['giver'], 0) + float(r['dollars'])) for r in GIFTS if kind(r['words_found']) == K[0]]; ok('largest giver for women or girls', max(by, key=by.get), 'GATES FOUNDATION')
    ok('with promises for later years, 2024', f"{(paid(2024, K[0])[1] + paid(2024, K[0], p='promised_for_later')[1]) / (paid(2024, K[1])[1] + paid(2024, K[1], p='promised_for_later')[1]):.1f}", '15.0')
    ok('three government counts', [c[1:] for c in COUNTS], [(38, 2), (15, 0), (634, 119)]); ok('both programs for men name domestic violence', all('DOMESTIC' in r['name'] and 'VIOLENCE' in r['name'] for r in programs(K[1])))
    ok('offers of the office, and for fathers', (len(OFFERS), len(offers(FATHER))), (639, 3)); ok('first and last offer', (min(r['posted'] for r in OFFERS), max(r['posted'] for r in OFFERS)), ('2008-04-29', '2026-07-28')); ok('NIH, fiscal 2024', (nih(2024, K[0]), nih(2024, K[1])), (708, 160))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
