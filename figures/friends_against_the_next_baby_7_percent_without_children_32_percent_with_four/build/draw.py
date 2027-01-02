#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import F
c = Card(['The first baby gets a party.', 'The fifth *gets a talking-to*.'], ['"My friends would tell me not to have more babies", if they had a baby now: percent of the people who have']); y = c.y + 60
say = {'none': 'no children', '1': 'one child', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6 or more': 'six or more'}
y = c.bars(y, [(say[k], v, f'{v}%', k == '4') for k, v in F.items()], h=210, gap=55, size=100, big=150)
c.save(y + 30, ['Online panel in America, Britain, Ireland, Israel, Egypt, Japan, Korea, China and other places, 2026: 9,915 people aged 18 to 50, not a random sample. Asked what would happen if they had a baby.', 'Source: Institute for Family Studies and Wheatley Institute, "Baby Nudges", October 2026, page 20.'])
