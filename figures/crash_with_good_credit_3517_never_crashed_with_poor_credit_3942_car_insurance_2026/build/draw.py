#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CLEAN, CRASH, POOR, ST
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#b9b3a6'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=4600): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def bar(s, y, head, n, most, hot, sign=''):
        s.t(L, y, head, 112, ACCT if hot else INK, 750 if hot else 650); y += 150
        w = (R - L) * n / most; s.d.rectangle([L, y, L + w, y + 250], fill=ACC if hot else PALE)
        s.t(L + 45, y + 127, f'{sign}${n:,}', 150, '#ffffff' if hot else INK, 750, 'lm'); return y + 330
    def foot(s, y, lines, name):
        s.rule(y); y += 32
        for l in lines: s.t(L, y, l, 62, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 30)); print(name, i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(); y = c.title(75, ['You can crash and still pay', 'less than somebody', 'who never did'], 250) + 50
    c.t(L, y, 'Typical yearly price of car insurance, full coverage, for a 35-year-old', 88, INK2); y += 190
    for head, n, hot in (('Clean record, good credit', CLEAN, 0), ('Just crashed, good credit', CRASH, 0), ('NEVER CRASHED, poor credit', POOR, 1)): y = c.bar(y, head, n, POOR, hot)
    c.foot(y + 15, ["Middle prices out of insurers' sample rates, 2023 Toyota Camry. The crash is the driver's own fault,", 'with $10,000 in property damage and nobody hurt. Prices differ by company and state.', 'California, Hawaii and Massachusetts do not allow prices based on credit.', 'Source: NerdWallet, December 2026 analysis.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['Poor credit costs more', 'than a crash'], 270) + 50
    c.t(L, y, f'What each adds to a yearly car insurance price of ${CLEAN:,}, age 35', 88, INK2); y += 190
    for head, n, hot in (('A crash that was your fault', CRASH - CLEAN, 0), ('Poor credit, with a clean record', POOR - CLEAN, 1)): y = c.bar(y, head, n, POOR - CLEAN, hot, '+')
    y += 10; c.rule(y); y += 55
    c.t(L, y, "Three states don't allow it:", 88, INK2); y += 130
    names = [r['state'] for r in ST[1:]]; c.t(L, y, f'{names[0]}, {names[1]}, {names[2]}', 150, INK, 650, k='n'); y += 240
    c.foot(y, ["Middle prices out of insurers' sample rates, 2023 Toyota Camry. The crash did $10,000 in property", 'damage and hurt nobody. Full coverage. Insurers say people with poor credit file more claims,', 'and the state of Texas found the same in 2004.', 'Sources: NerdWallet, December 2026 analysis; Texas Department of Insurance, 2004.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
