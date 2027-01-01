#!/usr/bin/env python3
"""Draws CARD.png (the passage of the law) and CARD_2.png (one square for each cash forfeiture). Python 3 and Pillow."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, cash
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import passage_card as pc

def card1():
    d = json.loads(Path(ROOT, 'build', 'card.json').read_text(encoding='utf-8'))
    bad = pc.rules(d); assert not bad, bad
    im, _ = pc.Card(pc.curl(d)).draw(Path(ROOT, 'build')); assert im.height <= 1.25 * im.width; im.save(f'{ROOT}/CARD.png', optimize=True); print(im.size)

def card2():
    rows = cash(2025); none = sum(r['conviction'] == '0' for r in rows); yes = len(rows) - none
    old = cash(2024); none24 = sum(r['conviction'] == '0' for r in old)
    W, L, R = 3000, 110, 2890; im = Image.new('RGB', (W, 3700), pc.PAPER); g = ImageDraw.Draw(im)
    def t(x, y, s, n, c=pc.INK, w=520, serif=False, a='ls'):
        f = pc.font(n, w, serif); g.text((x, y), s, font=f, fill=c, anchor=a); b = g.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= 60 and b[2] <= W - 60, s
    t(L, 250, f'Cash taken, no conviction on', 196, w=650, serif=True); t(L, 454, f'record: {none} of {len(rows)} times', 196, pc.RUST, 650, True)
    t(L, 570, 'Minnesota, 2025. Each square is one cash forfeiture that was to be shared out.', 70, pc.SEC)
    cols = 25; step = (R - L) / cols; s = step - 18; y0 = 680
    for i in range(len(rows)):
        x, y = L + (i % cols) * step, y0 + (i // cols) * step; g.rectangle([x, y, x + s, y + s], fill=pc.RUST if i < none else pc.GRAY)
    y = y0 + -(-len(rows) // cols) * step + 250
    t(L, y, str(none), 250, pc.RUST, 650, True); t(L + 500, y - 75, 'the record shows', 78, pc.RUST, 620); t(L + 500, y + 15, 'no conviction', 78, pc.RUST, 620)
    t(1560, y, str(yes), 250, pc.SEC, 650, True); t(2070, y - 75, 'the record shows', 78, pc.SEC, 620); t(2070, y + 15, 'a conviction', 78, pc.SEC, 620)
    y += 150
    for l in (f'No conviction on record is not proof of innocence, and one can still come later. 2024: {none24} of {len(old)}.',
              'Forfeitures under state law, as the agencies reported them. One case can have several records.',
              'Source: Minnesota Office of the State Auditor, data of December 1, 2026. Our count.'): t(L, y, l, 52, pc.SEC, 500); y += 70
    im = im.crop((0, 0, W, y + 20)); assert im.height <= 1.25 * W, im.size; im.save(f'{ROOT}/CARD_2.png', optimize=True); print(im.size)
card1(); card2()
