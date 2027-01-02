#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import BA, NO, had, mean, want
c = Card(['She wanted *2.3 children*.', 'She had 1.7.'], ['American women aged 45 and older, children on average']); y = c.y + 50
for n, g, strong in (('With a college degree', BA, True), ('Without a college degree', NO, False)):
    c.t(L, y, n, 110, INK, 700); y += 175; u = 1620 / 2.5
    for l, f, full in (('would have liked', want, False), ('had', had, True)):
        v = mean(g, f); x0 = 1030; c.t(x0 - 45, y + 105, l, 92, INK2, 600, 'rm'); col = (RUST if strong else GREY) if full else None; c.d.rectangle([x0, y, x0 + v * u, y + 210], fill=col, outline=RUST if strong else GREY, width=12); c.t(x0 + v * u + 35, y + 105, f'{v:.1f}', 160, RUST if strong else INK2, 700, 'lm'); y += 250
    y += 70
c.save(y - 10, [f'{len(BA)} and {len(NO)} women, asked after the years of having children. Of those with a degree, 44 percent had fewer than they wanted. Why wasn\'t asked.', 'Source: General Social Survey 2024 and its follow-up of 2025, our count.'])
