#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import HAR, I, S, SEC, SW
c = Card(['Ruled by clerics,', '*and below Sweden.*'], ['Children per woman']); y = c.y + 55
y = c.bars(y, [('Iran', I[-1], f'{I[-1]:.2f}', True), ('Sweden', SW, f'{SW:.2f}', False), ('Israel, secular Jews', SEC, f'{SEC:.2f}', False), ('Israel, ultra-Orthodox', HAR, f'{HAR:.1f}', False)], h=215, gap=50, size=100, big=160) + 50
c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 60; c.t(L, y, '"Religion must be separated from the state"', 96, INK, 700); y += 135; c.t(L, y, 'Iranians who agree, by their own government\'s survey', 80, INK2, 500); y += 150
y = c.bars(y, [('2015', S[2015], f'{S[2015]:.0f}%', False), ('2023', S[2023], f'{S[2023]:.0f}%', True)], h=215, gap=50, size=100, big=160)
c.save(y + 10, ['Iran: the year to March 2026, by its government. Sweden: 2025. Israel: 2022 to 2024; the survey there has the ultra-Orthodox at 6.75, the administrative records at 6.04.', 'Sources: Nour News, Nov. 24, 2026; Statistics Sweden; Israel Democracy Institute; Arab Gulf States Institute, Feb. 26, 2024.'])
