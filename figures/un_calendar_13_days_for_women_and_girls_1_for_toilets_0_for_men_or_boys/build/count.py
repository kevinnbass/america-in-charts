#!/usr/bin/env python3
"""Counts the UN's calendar of international days, the States' bodies for women, and the words on the UN's toilet day page (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONTHS = 'January February March April May June July August September October November December'.split()
WOMEN = re.compile(r'\b(women|woman|girls?|females?|widows?|mothers|wives)\b', re.I)     # "Mother Earth" and "Mother Language" have no plural
MEN = re.compile(r'\b(men|man|boys?|males?|widowers?|fathers?|husbands?)\b', re.I)
TOILET = 'World Toilet Day'
ALSO = [('International Day to End Obstetric Fistula', 'an injury of childbirth, only women have it; the name does not say women'),
        ('International Day for the Elimination of Sexual Violence in Conflict', 'its victims are women and men; the name says neither'),
        ('World Breastfeeding Week, 1-7 August [WHO]', 'a week, not a day; the name does not say women'),
        ('International Equal Pay Day', "about women's pay; the name does not say women"),
        ('International Day for the Elimination of Child, Early and Forced Marriage', 'mostly girls, boys too; the name says neither'), ('International Mother Language Day', 'about languages; nobody is honored as a mother'), ('International Mother Earth Day', 'about the planet; nobody is honored as a mother')]
NEAR = [('Global Day of Parents', 'for fathers and mothers together'), ('International Day of Families', 'for everybody in the family'),
        ("World Children's Day", 'for boys and girls together'), ('International Youth Day', 'for young men and young women together'),
        ('International Day of Human Fraternity', 'the word comes from brotherhood; the day is for all people'),
        ('Nelson Mandela International Day', 'honors one man, not men'), ('World Duchenne Awareness Day', 'a disease that strikes mostly boys; the name does not say boys'),
        ('Day of the Seafarer [IMO]', 'a job done mostly by men; the name says neither')]
def read(f):
    with open(f'{ROOT}/{f}', encoding='utf-8', newline='') as h: return list(csv.DictReader(h, delimiter='\t'))
LIST = read('sources/un_list_of_international_days.tsv')
def kind(n):
    w, m = bool(WOMEN.search(n)), bool(MEN.search(n)); assert not (w and m), n
    return 'women or girls' if w else 'men, boys or fathers' if m else 'toilets' if n == TOILET else 'week' if re.search(r'\bWeek\b', n) else 'other day'
def entries(): return [(int(r['month']), int(r['day']), r['name_on_the_list'], r['resolution_as_printed'], kind(r['name_on_the_list'])) for r in LIST]
def counts():
    k = [e[4] for e in entries()]; return {x: k.count(x) for x in ('women or girls', 'toilets', 'men, boys or fathers', 'other day', 'week')}
def states(): return [(r['state'], r['body_for_women_january_2023']) for r in read('sources/brookings_appendix_womens_commissions.tsv')]
def have(): return [s for s, b in states() if b and s != 'District of Columbia']
def words():
    t = ' '.join(r['words_on_the_page'] for r in read('sources/toilet_day_page_lines_with_women_girls_men_boys.tsv')).lower()
    return {w: len(re.findall(rf'\b{w}\b', t)) for w in ('women', 'girls', 'men', 'boys')}
def tables():
    E, c, n = entries(), counts(), [r['name_on_the_list'] for r in LIST]
    for x, _ in ALSO + NEAR: assert n.count(x) == 1, x
    T = {'1_days_for_women_and_girls.tsv': [['date', 'name_on_the_list', 'resolution_as_printed']] + [[f'{MONTHS[m - 1]} {d}', a, u] for m, d, a, u, k in E if k == 'women or girls'],
         '2_the_whole_list_sorted.tsv': [['date', 'name_on_the_list', 'counted_as']] + [[f'{MONTHS[m - 1]} {d}', a, k] for m, d, a, u, k in E],
         '3_the_count.tsv': [['counted_as', 'entries']] + [[k, v] for k, v in c.items()] + [['whole list', len(E)]],
         '4_names_that_could_be_argued.tsv': [['name_on_the_list', 'side', 'why_it_is_not_counted']] + [[a, 'women and girls', b] for a, b in ALSO] + [[a, 'men and boys', b] for a, b in NEAR],
         '5_states_with_a_body_for_women_january_2023.tsv': [['state', 'body_for_women']] + [[s, b or 'none listed'] for s, b in states()],
         '6_words_on_the_toilet_day_page.tsv': [['word', 'times']] + [[k, v] for k, v in words().items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {MONTHS[m - 1]} {d} | {a} |' for m, d, a, u, k in entries() if k == 'women or girls']
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if len(str(got)) < 120 else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('the thirteen rows on the page', [l for l in page.splitlines() if re.match(r'\| (%s) \d' % '|'.join(MONTHS), l)] == page_rows())
    c = counts(); ok('the count', c, {'women or girls': 13, 'toilets': 1, 'men, boys or fathers': 0, 'other day': 224, 'week': 11})
    ok('the parts make the whole list', sum(c.values()), len(LIST)); ok('the whole list', len(LIST), 249)
    ok('the count on the page', all(f'| {a} | {b} |' in page for a, b in (('Women or girls', c['women or girls']), ('Toilets', c['toilets']), ('Men, boys or fathers', c['men, boys or fathers']), ('Other days', c['other day']), ('Weeks', c['week']), ('Whole list', len(LIST)))))
    on = [(a, k) for m, d, a, u, k in entries() if (m, d) == (11, 19)]; ok('on November 19', on, [(TOILET, 'toilets')])
    s = states(); ok('States with a body for women', len(have()), 38); ok('and with Washington, D.C.', sum(bool(b) for _, b in s), 39); ok('with and without make 51', sum(bool(b) for _, b in s) + sum(not b for _, b in s), 51); ok('States without', len([1 for a, b in s if not b]), 12)
    ok('words on the toilet day page', words(), {'women': 14, 'girls': 12, 'men': 1, 'boys': 0})
    ok('words on the page here', all(x in page for x in ('women or girls 26 times, men once and boys not at all', '38 of the 50 States')))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    print(counts(), len(LIST), len(have()), words())
