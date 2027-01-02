#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import EARLY, LATE, PEW, four
c = Card(['Even the Mormons are giving up', 'on *the big family*'], ['Mormon women aged 40 to 59 who go to church every week: how many had four or more children']); y = c.y + 70; f = [round(four(g)) for g in (EARLY, LATE)]
y = c.bars(y, [('Surveys 1972-1998', f[0], f'{f[0]}%', False), ('Surveys 2000-2022', f[1], f'{f[1]}%', True)], h=330, gap=80, size=92, big=230); y += 60
c.t(L, y, 'All adults aged 30 and older in 2023-24, four or more children', 80, INK, 700); y += 150; x0 = L + c.w('Surveys 1972-1998', 92, 600) + 45; u = (R - x0 - c.w(f'{f[0]}%', 230, 700) - 40) / f[0]
y = c.bars(y, [('Mormons', int(PEW['Latter-day Saint (Mormon)']['four_or_more']), '35%', True), ('All Americans', int(PEW['All U.S. adults']['four_or_more']), '13%', False)], h=150, gap=45, size=92, big=130, x0=x0, unit=u)
c.save(y + 40, [f'Small groups: {len(EARLY)} and {len(LATE)} women. The drop is beyond chance.', 'Sources: General Social Survey, our count; Pew Research Center, December 11, 2026 (men and women).'])
