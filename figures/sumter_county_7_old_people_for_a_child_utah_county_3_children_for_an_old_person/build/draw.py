#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow): both counties by age, one scale."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from count import AGES, NAMES, SUM, UT, n
c = Card(['America has *two futures*,', 'and both are here'], ['Everybody in two counties by age, percent of all people, July 2025']); y = c.y + 50
P = lambda r, k: 100 * n(r, k) / n(r, 'people'); top = max(P(r, k) for r in (SUM, UT) for k in AGES); mid = 1500; half = 1080; u = half / top; h = 88
for x, a, nm, sub, col in ((mid - 190, 'ra', 'Sumter County, Florida', f'half of them are over {SUM["median_age"][:2]}', ACC), (mid + 190, 'la', 'Utah County, Utah', f'half of them are under {round(float(UT["median_age"]))}', RUST)): c.t(x, y, nm, 100, col, 700, a); c.t(x, y + 128, sub, 78, INK2, 500, a)
y += 270
for nm, k in reversed(list(zip(NAMES, AGES))):
    a, b = P(SUM, k), P(UT, k); hot = lambda i: (i >= 13) ; i = NAMES.index(nm)
    c.t(mid, y + h / 2, '85+' if i == 17 else '0-4' if i == 0 else nm, 62, INK2, 600, 'mm')
    c.d.rectangle([mid - 190 - a * u, y + 5, mid - 190, y + h - 5], fill=ACC if i >= 13 else '#ecc9b8'); c.d.rectangle([mid + 190, y + 5, mid + 190 + b * u, y + h - 5], fill=RUST if i <= 3 else '#d3a795')
    if a == max(P(SUM, q) for q in AGES) or i == 0: c.t(mid - 190 - a * u - 22, y + h / 2, f'{a:.0f}%', 76, ACC, 700, 'rm')
    if b == max(P(UT, q) for q in AGES) or i == 0: c.t(mid + 190 + b * u + 22, y + h / 2, f'{b:.0f}%', 76, RUST, 700, 'lm')
    y += h
y += 50
c.t(mid - 190, y, 'More than 7 old people', 100, ACC, 700, 'ra'); c.t(mid - 190, y + 120, 'for every child', 74, INK2, 500, 'ra'); c.t(mid + 190, y, 'More than 3 children', 100, RUST, 700); c.t(mid + 190, y + 120, 'for every old person', 74, INK2, 500)
c.save(y + 270, ['Children: under 18. Old: aged 65 and older. Sumter County is a place where people move to retire.', 'Source: U.S. Census Bureau, county estimates by age, 2026.'])
