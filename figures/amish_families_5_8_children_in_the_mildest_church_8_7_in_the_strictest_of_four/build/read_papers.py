#!/usr/bin/env python3
"""Reads the numbers again out of the four papers themselves and compares them with sources/.
  python3 build/read_papers.py TROYER_2022.pdf DONNERMEYER_TROYER_2026.pdf SHETLER_ANDERSON_2025.pdf DONNERMEYER_2025.pdf
Needs pdftotext. Addresses and checksums: sources.tsv. Exit 1 on a difference."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import churches, farm, y1988, model, tsv
a, b, c, d = (subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True, check=True).stdout for p in sys.argv[1:5])
bad = 0
def ok(what, got, want):
    global bad; bad += got != want; print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
num = lambda s: float(s.replace(',', ''))
for n, label in (('New Order', 'New Order'), ('Old Order', 'Mainline Old Order'), ('Dan church', 'Dan Church'), ('Hostetler', 'Hostetler'), ('Swartzentruber', 'Swartzentruber')):
    m = re.search(rf'^ *{label} +(\d+\.\d\d) +\d+\.\d\d +([\d,]+) *$', a, re.M); ok('Troyer, table 1, ' + n, (num(m[1]), int(num(m[2]))), churches()[n][:2])
for n, label in (('farm', 'Farming families'), ('no farm', 'Nonfarming families')):
    m = re.search(rf'^ *{label} +(\d\.\d\d) +([\d,]+) +\d', a, re.M); ok('Troyer, table 2, ' + n, (num(m[1]), int(num(m[2]))), farm()[n])
m = re.search(r'Agriculture\*\* +(\d+) +[\d.]+ +(\d+) +[\d.]+ +(\d+)', b[b.index('Occupations of Male Household Heads'):]); t = re.search(r'^ *Total +(\d+) +100\.00 +([\d,]+) +100\.01\*+ +(\d+)', b, re.M)
ok('men who farm', {k: (int(m[i]), int(num(t[i]))) for k, i in (('Dan church', 1), ('Old Order', 2), ('New Order', 3))}, {r['church']: (int(r['farm']), int(r['with_an_occupation'])) for r in reversed(tsv('men_who_farm_directory_of_2025.tsv'))})
m = re.search(r'HH strictness +(.*)', c)[1].split(); ok('strictness, model 5', float(m[8]), model()['stricter church, ratio of births'])
m = re.search(r'Farming occupation +(1\..*)', c)[1].split(); ok('farming, model 5', float(m[8]), model()['farming, ratio of births'])
ok('households', int(num(re.search(r'number of live births \(n = ([\d,]+)\)', c)[1])), int(model()['households']))
s = ' '.join(d.split()); m = re.search(r'Dan Amish averaged (\d\.\d) children per family, followed by (\d\.\d) children for Old Order families, and (\d\.\d) children', s); ok('directory of 1988', [float(m[i]) for i in (3, 2, 1)], list(y1988().values()))
for w, t in (('do not allow rearview mirrors', b), ('Some New Order communities allow tractors', b), ('but not for households in the Dan church districts', b), ('women 45 years and over', a)): ok('the words "' + w + '"', w in ' '.join(t.split()), True)
print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(bool(bad))
