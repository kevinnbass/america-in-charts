#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import C, F, M, N, W as O
c = Card(['10 employers called the mother.', '*21 called the other woman.*'], ['Made-up applicants with equally good r\u00e9sum\u00e9s: how many employers called them back']); y = c.y + 70; x0 = 1330; u = (R - 260 - x0) / 21
for h, two in ((f'Two women, the same {C[M][1]} jobs', ((M, 'Mother', True), (O, 'No children', False))), (f'Two men, the same {C[F][1]} jobs', ((F, 'Father', False), (N, 'No children', False)))):
    c.t(L, y, h, 104, INK, 700); y = c.bars(y + 185, [(n, C[k][0], str(C[k][0]), s) for k, n, s in two], h=260, gap=60, size=120, big=190, x0=x0 - 400, unit=(R - 330 - x0 + 400) / 21) + 80
c.save(y - 30, ['The parents were officers of a parent-teacher association and moving to town with their family; the others were officers of a college alumni association. Ads for marketing and business jobs in a big city in the Northeast. The gap between the men could be chance.', 'Source: Correll, Benard and Paik, American Journal of Sociology, March 2007, table 6.'])
