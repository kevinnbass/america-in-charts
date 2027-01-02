#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

from count import A, B, K
c = Card(["Korea's babies are back.", '*The big families* aren\'t.'], ['South Korea, births a year, 2025 against 2023']); y = c.y + 60; x0 = 1380; u = (R - 640 - x0) / 20332
for n, k in (('First babies', 'first'), ('Second babies', 'second'), ('Third and later', 'third_or_higher')):
    v = B[k] - A[k]; col = RUST if v < 0 else GREY; c.t(L, y + 85, n, 110, RUST if v < 0 else INK, 700, 'lm'); a, b = sorted((x0, x0 + v * u)); c.d.rectangle([a, y, max(b, a + 8), y + 170], fill=col); c.t(max(b, x0) + 35, y + 85, f'{v:+,}'.replace('-', '\u2212'), 150, RUST if v < 0 else INK2, 700, 'lm'); y += 220
c.d.rectangle([x0 - 2, y - 680, x0 + 2, y - 20], fill=MUTE); y += 60
c.t(L, y, 'Every year since 1981: third babies and later ones', 80, INK, 700); y += 160; h = 900; w = (R - L) / 45; top = max(v['third_or_higher'] for v in K.values())
for yr, v in sorted(K.items()):
    x = L + (yr - 1981) * w; t = v['third_or_higher'] / top * h; c.d.rectangle([x + 5, y + h - t, x + w - 5, y + h], fill=RUST)
    if yr in (1981, 1990, 2000, 2010, 2025): c.t(x + w / 2, y + h + 25, str(yr), 66, MUTE, 500, 'ma' if yr not in (1981, 2025) else 'la' if yr == 1981 else 'ra')
c.t(L + w + 20, y - 5, f'{K[1981]["third_or_higher"] / 1000:.0f},000: one baby in four', 84, RUST, 700); c.t(R, y + h - 330, f'{B["third_or_higher"] / 1000:.0f},000: one in 16', 84, RUST, 700, 'ra')
c.save(y + h + 140, ['All births went from 230,028 in 2023 to 254,341 in 2025.', 'Source: South Korea, Ministry of Data and Statistics, births by order of birth, 2026.'])
