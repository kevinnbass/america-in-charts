#!/usr/bin/env python3
"""Days from the first training day of Grok 5 to its beta. count.py writes tables/, --check counts again and reads card and page."""
import csv, datetime, json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = {r['what']: r['value'] for r in csv.DictReader(open(f'{R}/sources/facts.tsv', encoding='utf-8'), delimiter='\t')}
d = datetime.date.fromisoformat; a = d(V['training began']); run = int(V['length of the run']); days = (d(V['beta'])-a).days; end = a+datetime.timedelta(run)
T = f'step\tday\tdays after the start\ntraining begins\t{a}\t0\nrun over, by its length\t{end}\t{run}\nbeta\t{V["beta"]}\t{days}\n'; t = f'{R}/tables/1_days.tsv'; want = [run, days]
NEED = (f'{days} days', f'{run} days', f'December {end.day}', '220,000')
if '--check' not in sys.argv: open(t, 'w', encoding='utf-8').write(T); sys.exit()
c = json.load(open(f'{R}/build/card.json', encoding='utf-8')); page = open(f'{R}/README.md', encoding='utf-8').read(); bad = []
def ok(w, g, x=True): print('OK ' if g == x else 'BAD', w, g); g == x or bad.append(w)
ok('table', open(t, encoding='utf-8').read() == T); ok('bars', [r['value'] for r in c['bars']['rows']], want)
for w in NEED: ok('page: '+w, w in page)
print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
