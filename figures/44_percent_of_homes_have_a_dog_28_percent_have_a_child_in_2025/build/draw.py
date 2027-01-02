#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import P, child, dog
c = Card(['America picked *the dog*'], ['Of every 100 American homes, 2025']); y = c.y + 70
def grid(x, name, n, col):
    s, g = 105, 18
    for i in range(100): a, b = x + (i % 10) * (s + g), y + 420 + (i // 10) * (s + g); c.d.rounded_rectangle([a, b, a + s, b + s], 18, fill=col if i < n else '#e9e4d8')
    c.t(x, y - 30, str(n), 330, col, 650, 'la', 'n'); c.t(x + c.w(str(n), 330, 650, 'n') + 40, y + 130, name, 120, INK, 700)
grid(L, 'have a dog', round(dog(2025)[0]), RUST); grid(1620, 'have a child', round(child(2025)), GREY)
c.save(y + 420 + 1230 + 50, ['Child: anybody under 18 in the home. Many homes have both, or neither. Dogs: ' + f'{len(P[2025]):,}' + ' homes asked.', 'Sources: General Social Survey, follow-up of 2025; U.S. Census Bureau, American Community Survey 2025.'])
