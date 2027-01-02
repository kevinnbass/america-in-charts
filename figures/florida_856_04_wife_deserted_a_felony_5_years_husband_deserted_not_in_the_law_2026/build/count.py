#!/usr/bin/env python3
"""Makes the three tables out of sources/passages.tsv (Python 3 alone).
  python3 build/count.py                 writes tables/*.tsv
  python3 build/count.py --check         makes them again, compares them with the files and the page; exit 1 on any difference
  python3 build/count.py --check KEY=FILE ...   also looks the passage KEY up in a text that you saved yourself"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(p):
    with open(f'{ROOT}/{p}', encoding='utf-8') as f: return f.read()
P = {r['key']: r for r in csv.DictReader(read('sources/passages.tsv').splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE)}
W = lambda k: P[k]['words']
LAW = W('fl_who'); MAN, MOTHER = LAW.split(', or any mother,')
YEARS = int(re.search(r'not exceeding (\d+) years', W('fl_prison')).group(1))
CH = [int(a) if a else 1900 + int(b) for a, b in re.findall(r'ch\. \d+, (\d{4})|ch\. (\d\d)-\d+', W('fl_history'))]
def in_law(part, words): return 'yes' if words in part else 'no'
def tables():
    t1 = [['who', 'in_the_law', 'words'],
          ['A husband who deserts his wife', in_law(MAN, 'Any man who shall in this state desert his wife'), 'Any man who shall in this state desert his wife'],
          ['A wife who deserts her husband', in_law(LAW, 'her husband'), ''],
          ['A father who deserts his children', in_law(MAN, 'wife and children, or either of them'), 'desert his wife and children, or either of them'],
          ['A mother who deserts her children', in_law(LAW, 'any mother, who shall desert her child or children'), 'any mother, who shall desert her child or children']]
    t2 = [['number', 'value', 'passage'], ['Most years in prison', str(YEARS), 'fl_prison'], ['Highest fine', re.match(r'\$\d+,\d+', W('fl_fine')).group(0), 'fl_fine'],
          ['Year the law was passed', str(CH[0]), 'fl_history'], ['Later laws that changed it', str(len(CH) - 1), 'fl_history'], ['Year of the last change', str(CH[-1]), 'fl_history'],
          ['Years from the judge\'s warning to the statutes of 2026', str(2026 - 1985), 'fl_1985, fl_who']]
    t3 = [['year', 'court', 'law', 'what_it_said'],
          ['1979', 'Florida Supreme Court, 5 to 2', 'Florida 856.04', W('fl_1979').split(' as to')[0]], ['1985', 'One judge of a Florida appeals court', 'Florida 856.04', 'this' + W('fl_1985').split(', this')[1]],
          ['1990', 'Florida appeals court, 3 to 0', 'Florida 856.04', W('fl_1990').split('therefore ')[1]], ['1997', 'Kentucky Supreme Court', 'Kentucky 404.040', W('ky_1997').replace('Accordingly, ', '')],
          ['2019', 'U.S. appeals court', 'Kentucky 404.040', W('ky_2019_sign')]]
    return {n: '\n'.join('\t'.join(r) for r in t) + '\n' for n, t in (('1_who_is_in_floridas_law.tsv', t1), ('2_every_number.tsv', t2), ('3_what_the_courts_said.tsv', t3))}
def check(files):
    bad = []
    def ok(what, v): print('OK ' if v else 'BAD', what); v or bad.append(what)
    page = read('README.md')
    for n, x in tables().items():
        ok('table ' + n, read('tables/' + n) == x)
        for r in x.splitlines()[1:]: c = r.split('\t'); ok('on the page: ' + c[0] + ' ' + c[1], f'| {c[0]} | {c[1]} |' in page)
    ok('the years of the law', CH == [1897, 1913, 1959, 1961, 1965, 1971, 1975]); ok('5 years', YEARS == 5)
    ok('only the male charge names a wife', 'his wife' in W('pb_male') and 'husband' not in W('pb_female') and 'spouse' not in W('pb_female'))
    ok('the fair law covers a spouse', 'he or she' in W('fl_spouse') and 'a child or a spouse' in W('fl_spouse')); ok('Kentucky names the husband alone', W('ky_law').startswith('The husband shall') and 'The wife shall' not in W('ky_law'))
    flat = lambda s: re.sub(r'\s+', '', s).replace('’', "'")
    for a in files:
        k, f = a.split('=', 1)
        with open(f, encoding='utf-8', errors='replace') as g: t = g.read()
        ok(f'{k} stands word for word in the saved text', flat(W(k)) in flat(t))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check(sys.argv[sys.argv.index('--check') + 1:]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
