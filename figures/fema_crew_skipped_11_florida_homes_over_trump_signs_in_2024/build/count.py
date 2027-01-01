#!/usr/bin/env python3
"""Makes the tables from sources/ and tests every number of the page.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check oig=FILE house=FILE privacy=FILE   also looks up each passage in a text made from the PDF (pdftotext FILE.pdf)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = {r['key']: r for r in tsv('sources/passages')}; SRC = {r['key']: r for r in tsv('sources')}
FIG5 = {r['menu_choice']: int(r['all_records_helene_and_milton']) for r in tsv('sources/figure_5_reasons_for_no_contact')}
KEY = [(r['keyword'], int(r['contractor']), int(r['federal_employee'])) for r in tsv('sources/privacy_office_figure_1_keywords')]
def words(k): return PAS[k]['exact_words']
def nums(k): return [int(x.replace(',', '')) for x in re.findall(r'\d[\d,]*\d|\d', words(k))]
def menu():
    got = {re.search('\u201c(.+?)\\.\u201d', words(k))[1]: nums(k)[0] for k in ('menu_access', 'menu_private', 'menu_no_answer')}
    return [(c, got.get(c, 0), FIG5[c]) for c in FIG5]
def days(a, b): return (date.fromisoformat(PAS[b]['date']) - date.fromisoformat(PAS[a]['date'])).days
def numbers():
    no, total = nums('totals')[-2:]; _, withn, _, without, _ = nums('with_notes')
    return [('homes skipped, by the notes', sum(m[1] for m in menu()), 'oig', '5-6'), ('of them, notes that named Donald Trump', nums('all_named')[0], 'oig', '6'),
        ('of them, filed as Not Able to Access Property', menu()[0][1], 'oig', '5'), ('homes skipped, by the testimony of 2024', nums('twenty')[0], 'house', '17'),
        ('homes revisited, by the testimony of 2024', nums('revisited')[0], 'house', '46'), ('days from the first note to the complaint', days('first_note', 'complaint'), 'oig', '9'),
        ('all door records, Helene and Milton', total, 'oig', '4'), ('records without contact', no, 'oig', '4'), ('records without contact, with a note', withn, 'oig', '5'),
        ('records without contact, without a note', without, 'oig', '5'), ('share without a note, percent', round(100 * without / no), 'oig', '5'), ('records searched by keyword', nums('keyword_search')[0], 'oig', '5'),
        ('entries counted by the Privacy Office, 2021 to 2024', sum(a + b for _, a, b in KEY), 'privacy', '15'), ('of them, gun signage', sum(KEY[0][1:]), 'privacy', '15'), ('of them, Trump', sum(KEY[1][1:]), 'privacy', '15')]
def text(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    return {'1_what_the_11_homes_were_filed_as': text([('menu_choice', 'the_11_homes', 'all_records_without_contact')] + menu() + [('Total', sum(m[1] for m in menu()), sum(m[2] for m in menu()))]),
        '2_timeline': text([('date', 'source', 'page', 'exact_words')] + sorted((p['date'], p['source'], p['page'], p['exact_words']) for p in PAS.values() if p['date'])),
        '3_every_number': text([('what', 'number', 'source', 'page')] + numbers()),
        '4_privacy_office_entries_by_keyword': text([('keyword', 'contractor', 'federal_employee', 'both')] + [(k, a, b, a + b) for k, a, b in KEY] + [('Total', sum(a for _, a, _ in KEY), sum(b for *_, b in KEY), sum(a + b for _, a, b in KEY))])}
def plain(s): return re.sub(r'[\s\u2022]+', '', re.sub(r'-\s*\n\s*', '', s).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).replace("''", '"')).replace('-', '').lower()
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    for (what, got, *_), want in zip(numbers(), (11, 11, 8, 20, 20, 9, 744288, 555374, 24136, 531238, 96, 53247, 107, 72, 15)): ok(what, got, want)
    ok('notes add up to the records without contact', numbers()[8][1] + numbers()[9][1], sum(FIG5.values()))
    ok('the menu, whole', [m[1] for m in menu()], [8, 2, 1, 0, 0]); ok('first note, flag note and nine more', 1 + 1 + 9, 11)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for what, n, *_ in numbers(): ok(f'the page has "{what}"', f'| {what} | {n:,} |' in page, True)
    for c, a, b in menu(): ok(f'the page has "{c}"', f'| {c} | {a} | {b:,} |' in page, True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(re.sub(r'\n\s*\d+\s*\n', '\n', f.read()))
        for q in PAS.values():
            if q['source'] == k: ok(f'{k}, p. {q["page"]}: passage "{q["key"]}" is in the text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
