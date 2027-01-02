#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import AGE, K3, NAT
c = Card(['She grew up in Israel.', '*Her older sister didn\'t.*'], ['Sisters who came from the Soviet Union as girls. What changes by 35 for the one who was ten years younger when they came']); y = c.y + 60
for n, v, l, s in (('Chance of three or more children', K3[0], f'+{100 * K3[0]:.0f} points', True), ('Chance of a husband born in Israel', NAT[0], f'+{100 * NAT[0]:.0f} points', False)):
    c.t(L, y, n, 104, RUST if s else INK, 700); y += 165; w = v / NAT[0] * 1750; c.d.rectangle([L, y, L + w, y + 230], fill=RUST if s else GREY); c.t(L + w + 40, y + 115, l, 180, RUST if s else INK2, 700, 'lm'); y += 320
c.t(L, y, f'And she had her first child {AGE[0]:.1f} years later.', 104, INK, 700); y += 200; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 60
c.t(L, y, 'Children per woman at the time they left, about', 90, INK2, 600); y += 150
y = c.bars(y, [('Soviet Union', 2, '2', False), ('Israel', 3, '3', False)], h=190, gap=45, size=100, big=160, unit=600)
c.save(y + 10, ['Girls who came in 1990 and 1991, aged 7 to 17, and still lived in Israel at 35. Range of the estimate: 5 to 14 points for three or more children, 29 to 37 for the husband. A draft.', 'Source: Arellano-Bover, Mizrahi and San, June 4, 2025, table A2 and pages 3 and 7.'])
