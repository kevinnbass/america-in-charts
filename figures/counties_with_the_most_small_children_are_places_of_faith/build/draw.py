#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from count import BIG, FIVE, M, USA, part, share
c = Card(['Follow the babies in America,', 'and you find *people of faith*'], ['Children under five, percent of all people, July 2025. The top five of the 294 counties with at least 250,000 people.']); y = c.y + 70
B = {r['fips']: r for r in BIG}; short = {'New York': 'N.Y.', 'Utah': 'Utah', 'Texas': 'Texas', 'New Jersey': 'N.J.'}
SAY = {'36087': '60,000 Orthodox Jews', '49049': 'Mormons, 8 in 10 people', '48479': 'Catholics, 6 in 10 people', '34029': '50,000 Orthodox Jews', '48215': 'Catholics, almost half'}
x0 = 1330; u = (R - 260 - x0) / share(B['36087'])
for f, g in FIVE:
    r = B[f]; nm = r['county'] if r['state'] == 'Utah' else r['county'].replace(' County', ''); c.t(L, y + 30, nm, 120, INK, 700); c.t(L + c.w(nm, 120, 700) + 30, y + 60, '' if r['state'] == 'Utah' else short[r['state']], 88, INK2, 500); c.t(L, y + 175, SAY[f], 78, INK2, 500) if c.w(SAY[f], 74, 500) < 1150 else None
    if c.w(SAY[f], 74, 500) >= 1150:
        for i, l in enumerate(c.wrap([SAY[f]], 74, 500, 1150)): c.t(L, y + 165 + 88 * i, l, 74, INK2, 500)
    c.d.rectangle([x0, y + 10, x0 + share(r) * u, y + 270], fill=RUST); c.t(x0 + share(r) * u + 35, y + 140, f'{share(r):.1f}', 150, RUST, 700, 'lm'); y += 345
y += 10
for n, v in (('The whole country', USA), ('San Francisco', share(B['06075'])), ('Boulder County, Colorado', share(B['08013']))): c.t(L, y + 60, n, 84, INK2, 600, 'lm'); c.d.rectangle([x0, y, x0 + v * u, y + 120], fill=GREY); c.t(x0 + v * u + 30, y + 60, f'{v:.1f}', 100, INK2, 700, 'lm'); y += 155
c.save(y + 40, ['Members of 2020, with their children. In Rockland and Ocean there are more Catholics than Orthodox Jews.', 'Sources: U.S. Census Bureau, county estimates by age, 2026; U.S. Religion Census 2020. Our ranking.'])
