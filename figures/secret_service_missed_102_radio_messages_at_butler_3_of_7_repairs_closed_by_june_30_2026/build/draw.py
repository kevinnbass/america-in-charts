#!/usr/bin/env python3
"""Draws CARD.png from build/passage_cut.png (cut out of PDF page 23 of the inspector general's report) and CARD_2.png from the tables' numbers (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, MISSED, CALLS, TEXTS, CLOSED, OPEN, repairs
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, YELLOW, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#ffe27a', '#bdb7aa'
W, L, R = 3000, 110, 2890
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, lines, z=236):
        y = 75
        while max(s.d.textlength(l, font=font('n', z, 650)) for l, _ in lines) > R - L: z -= 2
        for l, c in lines: s.t(L, y, l, z, c, 650, 'n'); y += int(z * 1.04)
        return y + 70
    def foot(s, y, lines):
        for l in lines: s.t(L, y, l, 72, INK2); y += 92
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W; return i
def card1():
    c = Card(); y = c.title([('Police hunted a man at Butler.', INK), ("Trump's bodyguards were never told.", ACCT)])
    cut = Image.open(f'{ROOT}/build/passage_cut.png').convert('RGB'); k = cut.width / 496   # the cut starts at x 64, y 174 of the page, in points
    def mark(x0, y0, x1, y1):
        box = tuple(round(v * k) for v in (x0 - 64, y0 - 174, x1 - 64, y1 - 174)); p = cut.crop(box); cut.paste(ImageChops.multiply(p, Image.new('RGB', p.size, YELLOW)), box[:2])
    for b in MARKS: mark(*b)
    cut = cut.crop((0, 0, cut.width, round((270.2 - 174) * k))); q = (R - L - 40) / cut.width; cut = cut.resize((R - L - 40, round(cut.height * q)), Image.Resampling.LANCZOS)
    c.d.rectangle([L, y, R, y + cut.height + 50], fill='white', outline='#cfc9bb', width=4); c.i.paste(cut, (L + 20, y + 25)); y += cut.height + 50 + 70
    b = c.t(L - 10, y + 480, str(MISSED), 620, ACCT, 650, 'n', 'ls'); x = b[2] + 90
    for j, (l, col, wt) in enumerate((('radio messages about the', INK, 600), ("search didn't reach the", INK, 600), ('Secret Service.', INK, 600), (f'{("", "", "", "Three", "", "Five")[CALLS]} calls and {("", "", "", "three")[TEXTS]} texts did.', MUTE, 500))): c.t(x, y + 40 + 122 * j, l, 104, col, wt)
    y += 590
    return c.foot(y, ['Messages, not separate warnings: the report counts them and does not sort out repeats.', 'The yellow is ours. Source: Inspector General, Department of Homeland Security,', 'report OIG-26-13 on July 13, 2024, dated June 30, 2026, PDF page 23.'])
MARKS = [(71, 178.5, 530.3, 193), (71, 193.6, 552, 208.1), (71, 208.7, 191.5, 223.2), (327, 223.7, 514.6, 238.2), (71, 238.9, 447, 253.4)]
NAMES = {1: 'A boss reviews every refusal of a drone-detector crew', 2: 'Training on repairing a drone detector', 3: 'Enough technical help for the detectors', 4: 'The room tells the bodyguards about suspicious people',
         5: 'Secret intelligence reaches the agents on site', 6: 'Agents check where the local police stand', 7: 'Plans to block a line of fire get approved'}
def card2():
    c = Card(); y = c.title([('Almost two years after Butler,', INK), (f'{("", "", "", "", "four")[OPEN]} of {("", "", "", "", "", "", "", "seven")[OPEN + CLOSED]} repairs were still open', ACCT)])
    c.t(L, y, 'What the inspectors asked of the Secret Service, June 30, 2026', 88, INK2); y += 165
    for n, s in sorted(repairs(), key=lambda r: (r[1] == 'closed', r[0])):
        o = s == 'open'; c.d.rectangle([L, y, R, y + 3], fill=LINE); c.d.rectangle([L, y + 42, L + 400, y + 172], fill=ACCT if o else PAPER, outline=ACCT if o else GREY, width=6)
        c.t(L + 200, y + 107, s.upper(), 82, '#ffffff' if o else MUTE, 700, 'i', 'mm'); c.t(L + 460, y + 107, NAMES[n], 88, INK if o else INK2, 600 if o else 400, 'i', 'lm'); y += 214
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 55
    return c.foot(y, ['Short versions of the seven recommendations. Open: the Secret Service agreed, and the', 'inspectors still wanted proof. Closed: they accepted the proof.', 'Source: Inspector General, Department of Homeland Security, report OIG-26-13.'])
if __name__ == '__main__':
    for n, f in (('CARD.png', card1), ('CARD_2.png', card2)): i = f(); i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
