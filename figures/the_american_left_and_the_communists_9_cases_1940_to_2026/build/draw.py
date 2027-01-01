#!/usr/bin/env python3
"""Draws CARD.png from sources/events.tsv and CARD_2.png from the passage of the election rules (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, read
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= R + 20 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y + 50
    def wrap(s, x, y, txt, size, col=INK, wt=400):
        f = font('i', size, wt); line = ''
        for w in txt.split(' '):
            if line and s.d.textlength(line + ' ' + w, font=f) > R - x: s.t(x, y, line, size, col, wt); y += int(size * 1.24); line = w
            else: line = (line + ' ' + w).strip()
        s.t(x, y, line, size, col, wt); return y + int(size * 1.24)
    def foot(s, y, lines, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        y = s.wrap(L, y, ' '.join(lines), 66, MUTE)
        i = s.i.crop((0, 0, W, y + 36)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title(75, ['The American left threw out', 'its own Communists'], 250) + 15
    for e in [e for e in read('events.tsv') if e['on_the_card']]:
        c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        c.t(L, y - 8, e['year'], 176, ACCT, 700); c.t(L + 520, y, e['who'], 116, INK, 700); y = c.wrap(L + 520, y + 146, e['on_the_card'], 100, INK2) + 34
    c.foot(y, ['Six cases, not a survey. The ACLU dropped its rule in 1967. 1948 is a rule on paper.', 'King also said: "We must love communists." 2026: groups with allegiance to another', "government. Sources: each group's papers; Canadian Bar Review, 1952; Senate Document 89, 1951."], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ["Auto workers' rules of 2026", 'put Communists beside Nazis'], 250) + 10
    y = c.wrap(L, y, 'Who can\'t be one of the top officers of the United Auto Workers, in the election rules of May 22, 2026, page 16:', 96, INK2) + 60
    p = Image.open(f'{ROOT}/sources/election_rules_2026_page_16_passage.png').convert('RGB'); m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
    for b in BOXES: d.rectangle(b, fill=MARK)
    p = ImageChops.multiply(p, m); k = (R - L) / p.width; p = p.resize((R - L, round(p.height * k)), Image.LANCZOS); c.i.paste(p, (L, y)); c.d.rectangle([L, y, R, y + p.height], outline='#bdb7aa', width=4); y += p.height + 70
    c.t(L, y, '1941', 260, ACCT, 700); c.wrap(L + 760, y + 20, "Year in which the union's convention barred Communists, Fascists and Nazis from office", 104, INK); y += 450
    c.foot(y, ["The union's court-appointed monitor wrote the rules. They cite the union's constitution.", "The ban is on holding office, not on joining. The year 1941 is from People's World, 2026.", 'Source: Office of the Monitor, Official Rules, 2026 International Officer Election.'], 'CARD_2.png')
BOXES = [(28, 222, 1288, 304)]  # the words marked on the passage, in its own pixels
card1(); card2()
