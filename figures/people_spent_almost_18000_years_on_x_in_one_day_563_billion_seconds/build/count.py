#!/usr/bin/env python3
"""563 billion seconds a day in years, and the day's number of the year before. count.py writes tables/, --check counts again and reads card and page."""
import csv, json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = {r['what']: float(r['value']) for r in csv.DictReader(open(f'{R}/sources/post.tsv', encoding='utf-8'), delimiter='\t')}
s, up = V['seconds_a_day_billion_2026'], V['up_percent_from_2025']; years = s*1e9/86400/365.25; before = s/(1+up/100); hours = s*1e9/3600/1e6
T = f'what\tvalue\nbillion seconds a day, 2026\t{s:.0f}\nbillion seconds a day, 2025, worked out\t{before:.0f}\nyears in a day\t{years:,.0f}\nmillion hours in a day\t{hours:.0f}\n'
if '--check' not in sys.argv: open(f'{R}/tables/1_seconds_and_years.tsv', 'w', encoding='utf-8').write(T); sys.exit()
c = json.load(open(f'{R}/build/card.json', encoding='utf-8')); page = open(f'{R}/README.md', encoding='utf-8').read(); bad = []
def ok(w, g, x=True): print('OK ' if g == x else 'BAD', w, g); g == x or bad.append(w)
ok('table', open(f'{R}/tables/1_seconds_and_years.tsv', encoding='utf-8').read() == T); ok('bars', [r['value'] for r in c['bars']['rows']], [round(before), round(s)]); ok('almost 18,000', 17500 < years < 18000)
for w in (f'{years:,.0f}', f'{before:.0f} billion', f'{s:.0f} billion', f'{hours:.0f} million'): ok('page: '+w, w in page)
print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
