#!/usr/bin/env python3
"""The size of two games. count.py writes tables/, --check counts again from sources/ and reads the page."""
import csv, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n): return list(csv.DictReader(open(f'{R}/sources/{n}', encoding='utf-8'), delimiter='\t'))
V = {r['what']: int(r['bytes']) for r in rows('sizes.tsv')}; F = {r['file']: int(r['bytes']) for r in rows('files_of_the_game.tsv')}
T = f"what\tvalue\nbytes of the game of Grok 5\t{V['grok_5_game']}\nbytes that Call of Duty asks for\t{V['call_of_duty']}\ntimes\t{round(V['call_of_duty']/V['grok_5_game'], -3):.0f}\n"
if '--check' not in sys.argv: open(f'{R}/tables/1_sizes.tsv', 'w', encoding='utf-8').write(T); sys.exit()
bad = []; page = open(f'{R}/README.md', encoding='utf-8').read()
def ok(w, g, x=True): print('OK ' if g == x else 'BAD', w, g); g == x or bad.append(w)
ok('sum of the files', sum(F.values()), V['grok_5_game']); ok('under 1 MB', V['grok_5_game'] < 1e6); ok('fits on a floppy disk of 1,474,560 bytes', V['grok_5_game'] < 1474560); ok('table', open(f'{R}/tables/1_sizes.tsv', encoding='utf-8').read() == T)
for w in ('870,336', '115 GB', '132,000', *(f'{v:,}' for v in F.values())): ok('page: '+w, w in page)
print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
