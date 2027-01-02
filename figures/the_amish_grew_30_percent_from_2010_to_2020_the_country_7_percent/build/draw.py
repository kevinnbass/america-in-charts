#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import A, U, double, grow
c = Card(['The future of America', 'may ride *in a buggy*'], ['How many more people in 2020 than in 2010']); y = c.y + 80
y = c.bars(y, [('The Amish', grow(A), f'+{grow(A):.0f}%', True), ('All of America', grow(U), f'+{grow(U):.0f}%', False)], h=380, gap=90, size=110, big=260); y += 50
c.t(L, y, 'At that pace, twice as many people', 96, INK, 700); y += 165
for x, v, n, col in ((L, double(A), 'the Amish', RUST), (1500, double(U), 'all of America', INK2)): c.t(x, y, f'in {v:.0f} years', 190, col, 650, 'la', 'n'); c.t(x, y + 230, n, 92, INK2, 600)
c.save(y + 420, [f'The Amish were {A[1]:,} people in 2020, about one American in 1,000. A pace is not a forecast.', 'Sources: U.S. Religion Census 2020; Donnermeyer, Anderson and Cooksey 2013 for 2010; U.S. Census Bureau.'])
