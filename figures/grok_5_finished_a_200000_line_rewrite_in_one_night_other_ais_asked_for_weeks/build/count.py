#!/usr/bin/env python3
"""One job, two times. count.py writes tables/, --check counts again and reads card and page."""
import csv, json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = {r['what']: int(r['value']) for r in csv.DictReader(open(f'{R}/sources/facts.tsv', encoding='utf-8'), delimiter='\t')}
lo = V['days done by the others']+V['more days asked, at least']; hi = V['days done by the others']+V['more days asked, at most']
T = f'who\tdays at least\tdays at most\nother AI agents\t{lo}\t{hi}\nGrok 5\t1\t1\n'; t = f'{R}/tables/1_days.tsv'; want = [lo, V['nights of Grok 5']]
NEED = (f'{lo} to {hi} days', '1 night', f"{V['lines']:,} lines")
if '--check' not in sys.argv: open(t, 'w', encoding='utf-8').write(T); sys.exit()
c = json.load(open(f'{R}/build/card.json', encoding='utf-8')); page = open(f'{R}/README.md', encoding='utf-8').read(); bad = []
def ok(w, g, x=True): print('OK ' if g == x else 'BAD', w, g); g == x or bad.append(w)
ok('table', open(t, encoding='utf-8').read() == T); ok('bars', [r['value'] for r in c['bars']['rows']], want)
for w in NEED: ok('page: '+w, w in page)
print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
