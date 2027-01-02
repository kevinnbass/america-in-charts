#!/usr/bin/env python3
"""The weapons list of 1993 and encryption: makes the two tables from sources/ and tests every number of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages')
def words(key, about): return next(p['exact_words'] for p in PAS if p['source_key'] == key and p['about'].startswith(about))
def one(pattern, text): return float(re.search(pattern, text).group(1).replace(',', ''))
def numbers():
    g = words('green', 'how many'); ms = one(r'or ([\d,]+) ms', words('blaze', 'how long'))
    return [['what', 'number', 'unit', 'source_key'],
            ['longest prison sentence for a willful breach, 1985 to 2010', {'ten': '10'}[re.search('“(ten)”', words('law', 'prison since')).group(1)], 'years', 'law'],
            ['longest prison sentence since 2010', str(int(one(r'“(\d+) years”', words('law', 'prison until')))), 'years', 'law'],
            ['lines of code in each of the two parts that lock and unlock a message', str(int(one(r'just (\d+) lines', words('bern_ask', 'size')))), 'lines', 'bern_ask'],
            ['lines of code on the T-shirt', str(int(one(r'export (\d) lines', words('shirt', 'the shirt')))), 'lines', 'shirt'],
            ['length of the criminal investigation of Zimmermann', {'three': '3'}[re.search('For (three) years', words('prz', 'the investigation')).group(1)], 'years', 'prz'],
            ['time to get around the government access in the test', str(round(ms / 60000)), 'minutes', 'blaze'],
            ['time to break 40-bit encryption, free for export, 1997', {'three and a half': '3.5'}[re.search('only (three and a half) hours', words('berkeley', 'the break')).group(1)], 'hours', 'berkeley'],
            ['secure websites that still took the weak encryption, March 2015', f"{one(r'([0-9.]+)%', g):.1f}", 'percent', 'green'],
            ['secure websites scanned', str(int(one(r'the (\d+) million', g))), 'million', 'green'],
            ['those websites', f"{one(r'([0-9.]+)%', g) * one(r'the ([0-9]+) million', g) / 100:.1f}", 'million, product', 'green'],
            ['years from the change of 2000 to the finding of 2015', str(int(SRC['green']['day_of_the_paper'][:4]) - int(SRC['rule2000']['day_of_the_paper'][:4])), 'years', 'rule2000, green']]
def tables():
    a = [['day', 'who', 'about', 'exact_words', 'source', 'address']] + sorted([SRC[p['source_key']]['day_of_the_paper'], p['who'], p['about'], p['exact_words'], SRC[p['source_key']]['what_it_is'], SRC[p['source_key']]['address']] for p in PAS)
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in {'1_who_wrote_what': a, '2_numbers': numbers()}.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, v in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok('table ' + k, f.read() == v, True)
    ok('the numbers of the post', [r[1] for r in numbers()[1:]], ['10', '20', '15', '3', '3', '42', '3.5', '36.7', '14', '5.1', '15'])
    ok('more than a third', float(numbers()[8][1]) > 100 / 3, True)
    for key, about, w in [('bern_answer', 'the answer', 'defense article'), ('bern_call', 'the public', 'could be considered a violation of the Arms Export Control Act'), ('bern_court', 'code', 'source code is speech'), ('karn', 'the book', 'not subject to the jurisdiction'), ('karn', 'the disk', 'defense article'), ('berkeley', 'the message', 'This is why you should use a longer key.'), ('cisa24', 'the advice', 'Use only end-to-end encrypted communications.'), ('cisa25', 'the advice', 'Only use end-to-end encrypted communications.'), ('ai_rule', 'open', 'for now')]:
        ok(f'{key}: {w[:40]}', w in words(key, about), True)
    ok('Louis Freeh', words('freeh', 'the fear'), 'Uncrackable encryption will allow drug lords, spies, terrorists and even violent gangs to communicate about their crimes and their conspiracies with impunity.')
    for key, day in [('ecr', '1993-07-22'), ('bern_ask', '1992-06-30'), ('bern_answer', '1992-08-20'), ('s266', '1991-01-24'), ('clipper', '1993-04-16'), ('freeh', '1997-07-09'), ('rule2000', '2000-01-14'), ('cisa24', '2024-12-18'), ('ai_rule', '2025-01-15'), ('ai_end', '2025-05-13')]: ok('day of ' + key, SRC[key]['day_of_the_paper'], day)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for k, v in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(v)
    sys.exit(check())
