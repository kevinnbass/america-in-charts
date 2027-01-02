#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import G, none
c = Card(['More women never have a child.', '*Not the ones at church.*'], ['American women aged 40 to 59 who never had a child, percent, by how often they go to religious services']); top = c.y + 90; h = 1500; x0, x1 = 330, 2230; X = lambda i: x0 + i * (x1 - x0) / 5; Y = lambda v: top + h - v * h / 25
for v in (0, 5, 10, 15, 20, 25): c.d.rectangle([x0 - 70, Y(v) - 2, x1 + 60, Y(v) + 1], fill=LINE); c.t(x0 - 100, Y(v), str(v), 76, MUTE, 400, 'rm')
for w, col in (('never', INK2), ('weekly', RUST)):
    q = [(X(i), Y(none(g[w]))) for i, g in enumerate(G.values())]; c.d.line(q, fill=col, width=26, joint='curve')
    for a, b in q: c.d.ellipse([a - 30, b - 30, a + 30, b + 30], fill=col)
    a, b = q[-1]; c.t(a + 80, b, f'{none(G["2021-24"][w]):.0f}%', 210, col, 700, 'lm'); c.t(a + 80, b + 125, 'never go' if w == 'never' else 'go every week', 80, col, 600)
for i, n in enumerate(G): c.t(X(i), top + h + 35, n, 72, INK2 if i in (1, 5) else MUTE, 700 if i in (1, 5) else 500, 'ma')
N = [len(g[w]) for g in G.values() for w in ('weekly', 'never')]
c.save(top + h + 180, [f'Women between weekly and never, about half, are left out. {min(N)} to {max(N)} women in each group and decade. Going together is no proof of a cause.', 'Source: General Social Survey, 1972 to 2024, our count. Services of any faith.'])
