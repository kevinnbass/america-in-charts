#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, KINDS, BY_KIND, of
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    g = [('Jensen Huang', 'Nvidia chief, out and back', 'October 28 to November 27, 2026', 'Huang'), ('Sam Bankman-Fried', 'FTX crypto collapse', 'November 8 to December 8, 2022', 'Bankman-Fried'), ('Sam Altman', 'OpenAI chief, fired and back', 'November 16 to December 16, 2023', 'Altman')]
    c = Card(3750); y = c.head('The New York Times, 31 days each', ['Jensen Huang made 80 headlines.', 'Sam Bankman-Fried made 23.'], ["Times headlines with the man's own name, in the 31 days", 'from the day before the first report']) + 90
    for l, what, when, b in g:
        n = len(of(b)); e = b == 'Huang'; z = c.t(L, y, l, 112, INK, 700); c.t(z[2] + 40, y + 20, what, 84, INK2); y += 155
        x = L + n / 80 * (R - L); c.d.rectangle([L, y, x, y + 270], fill=ACCT if e else GREY)
        c.t(x - 50 if e else x + 45, y + 135, str(n), 250, PAPER if e else INK, 700, 'rm' if e else 'lm'); c.t(L, y + 300, when, 84, INK2); y += 530
    c.foot(y, ["Without videos, live pages and the Spanish edition.", "With headlines that name only the company or ChatGPT, it's 135, 52 and 50.", "The stories are not alike: Huang's had a suspected spy, a resignation and a return.", 'The count says nothing about other newspapers.', "Source: The New York Times's own day pages, read in saved copies, January 1, 2027."]); c.save('CARD.png')
def card2():
    say = {'leather jacket, TV comedians, plaque': "Leather jacket, TV comedians, plaque at Denny's", 'a spy or spying': 'A spy or spying', 'wife, daughter, therapy': 'Family, therapy', 'his return, or Trump': 'His return, or Trump', 'his leaving': 'His leaving', 'everything else': 'Everything else'}
    c = Card(3750); y = c.head("Jensen Huang's 80 headlines in The New York Times", ['Six headlines on spying. Six on', 'a jacket, comedians and a plaque.'], ['Sorted by the words in the headline alone,', 'October 28 to November 27, 2026']) + 70
    for k in ('his return, or Trump', 'his leaving', 'everything else', 'a spy or spying', 'leather jacket, TV comedians, plaque', 'wife, daughter, therapy'):
        n = BY_KIND[k]; e = k in ('a spy or spying', 'leather jacket, TV comedians, plaque'); c.t(L, y, say[k], 92, INK if e else INK2, 700 if e else 500); y += 122
        x = L + n / 25 * (R - L - 260); c.d.rectangle([L, y, x, y + 140], fill=ACCT if e else GREY); c.t(x + 35, y + 70, str(n), 150, ACCT if e else INK, 700, 'lm'); y += 205
    c.foot(y + 15, ['Each headline counts once. A headline without the word "spy" can belong to the spy', 'story, too. Without videos, live pages and the Spanish edition.', "Source: The New York Times's own day pages, read in saved copies, January 1, 2027."]); c.save('CARD_2.png')
card1(); card2()
