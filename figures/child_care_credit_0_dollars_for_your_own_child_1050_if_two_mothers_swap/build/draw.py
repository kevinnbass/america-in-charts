#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from PIL import Image, ImageChops

from count import HAVE, WANT, credit
c = Card(['Keep your baby: $0.', f'*Swap babies: ${credit(100000, 3000):,}.*'], ['Two mothers next door, each married, each family with $100,000. The most that each could claim as child care tax credit in 2026']); y = c.y + 50
y = c.bars(y, [('Each keeps her own', 0, '$0', False), ('They swap and pay', credit(100000, 3000), f'${credit(100000, 3000):,}', True)], h=215, gap=45, size=104, big=170) + 40
c.t(L, y, 'The rule, in the words of the tax office', 92, INK, 700); y += 135
p = Image.open(f'{ROOT}/sources/irs_publication_503_page_2.png').convert('RGB'); k = (R - L - 80) / p.width; p = p.resize((int(p.width * k), int(p.height * k)), 3)
a = int(p.height * .50); mark = Image.new('RGB', p.size, 'white'); mark.paste(Image.new('RGB', (p.width, p.height - a - 6), '#ffdf9e'), (0, a)); p = ImageChops.multiply(p, mark)
c.d.rectangle([L, y, R, y + p.height + 50], fill='white', outline=LINE, width=4); c.i.paste(p, (L + 40, y + 25)); y += p.height + 110
c.t(L, y, 'Married mothers with a child under five, 2025', 92, INK, 700); y += 145
y = c.bars(y, [('want a full-time job', WANT, f'{WANT}%', True), ('have one', HAVE, f'{HAVE}%', False)], h=160, gap=35, size=96, big=140)
c.save(y + 5, ['35 percent of up to $3,000 paid for one child; the pay for the care is taxed.', 'Sources: 26 U.S.C. 21; IRS Publication 503 for 2025, page 2; Institute for Family Studies, November 2025.'])
