#!/usr/bin/env python3
"""The Times of 1924 and the lead in children's blood: makes the table from sources/ and tests every number of the page.
  python3 -IB build/count.py                          writes the table, then tests
  python3 -IB build/count.py --check                  writes nothing; exit 1 when something differs
  python3 -IB build/count.py --check --papers FOLDER  also looks for every quotation and every row in the saved papers (names in sources.tsv)
Python 3, standard library only."""
import csv, html, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT / 'tables/share_by_birth_years.tsv'
def tsv(n): return list(csv.DictReader(open(ROOT / n, encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
def num(s): return float(s.replace(',', ''))
T2 = sorted(tsv('sources/study_table_2_by_birth_years.tsv'), key=lambda r: r['birth_cohort']); T1 = {r['micrograms_per_deciliter']: r for r in tsv('sources/study_table_1_by_lead_level.tsv')}
PAS = tsv('sources/passages.tsv'); SRC = {r['key']: r for r in tsv('sources.tsv')}
def table():
    out = [['born', 'people_alive_in_2015', 'of_them_with_too_much_lead_as_small_children', 'percent_as_the_study_prints_it', 'percent_worked_out_again', 'how_the_study_got_it', 'on_the_card']]
    for r in T2:
        a, b = r['birth_cohort'].split('–')
        out.append([f'{a} to {b}', f"{num(r['total_population']):.0f}", f"{num(r['people_above_5']):.0f}", r['percent_above_5'], f"{100 * num(r['people_above_5']) / num(r['total_population']):.2f}", 'from leaded gasoline use' if int(a) < 1976 else 'from blood tests of a sample', 'a bar' if int(a) < 2001 else 'in the foot'])
    return '\n'.join('\t'.join(r) for r in out) + '\n'
def check(papers):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    ok('the table is what sources/ gives', OUT.read_text(encoding='utf-8') == table(), True)
    ok('birth groups', len(T2), 15)
    ok('shares that agree with people and total', sum(abs(100 * num(r['people_above_5']) / num(r['total_population']) - num(r['percent_above_5'])) < .06 for r in T2), 15)
    ok('people with too much lead, the 15 groups added up', int(sum(num(r['people_above_5']) for r in T2)), 170464536)
    ok('the same in Table 1', T1['≥5']['people'], '170,462,286'); ok('percent of everybody alive in 2015', T1['≥5']['percent_of_population'], '53.5')
    ok('that percent worked out again', f"{100 * num(T1['≥5']['people']) / 318479402:.1f}", '53.5')
    g = [r for r in T2 if 1951 <= int(r['birth_cohort'][:4]) <= 1976]; a, b = (int(sum(num(r[c]) for r in g)) for c in ('people_above_5', 'total_population'))
    ok('born 1951 to 1980: groups, people, percent', (len(g), a, f'{100 * a / b:.1f}'), (6, 119799524, '96.6'))
    if papers:
        flat = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s)))
        raw = {k: (Path(papers) / v['saved_as']).read_text(encoding='utf-8') for k, v in SRC.items()}; text = {k: flat(v) for k, v in raw.items()}
        ok('quotations found in the papers', sum(flat(p['exact_words'].replace('<', '&lt;')) in text[p['source_key']] for p in PAS), len(PAS))
        rows = [[flat(c).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)] for r in re.findall(r'<tr\b.*?</tr>', raw['study'], re.S)]
        ok('rows of Table 2 found in the study', sum(list(r.values()) in rows for r in T2), 15); ok('rows of Table 1 found in the study', sum(list(r.values()) in rows for r in T1.values()), len(T1))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a: OUT.write_text(table(), encoding='utf-8')
    sys.exit(check(a[a.index('--papers') + 1] if '--papers' in a else None))
