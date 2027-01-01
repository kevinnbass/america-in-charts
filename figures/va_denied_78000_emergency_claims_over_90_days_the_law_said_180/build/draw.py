#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, CLAIMS, MILLION, OLD, NEW, TOOK
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 40
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, marks, size, x0, x1=R):
        """the passage word for word, the key words on yellow"""
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0
        for m in re.finditer('[^ \u2014]+|\u2014', text):
            w = m.group(); gap = sp if text[m.start() - 1:m.start()] == ' ' else 0; hot = next((i for i, (a, b) in enumerate(spans) if a <= m.start() < b), None); n = s.d.textlength(w, font=f if hot is None else g)
            if x + gap + n > x1: lines.append([]); x = x0; gap = 0
            lines[-1].append((x + gap, w, n, hot)); x += gap + n
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot is not None: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] == hot else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=f if hot is None else g, fill=INK)
            y += int(size * 1.3)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        h = y + 40; assert h <= 1.25 * W, h; s.i = s.i.crop((0, 0, W, h))
    def save(s, n): s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card():
    c = Card(); y = c.head("Veterans' emergency care outside the VA, 2022 to 2025", ["The VA denied veterans' emergency", 'bills over an outdated deadline'])
    c.t(L, y + 20, 'About', 104, INK2, 600); b = c.t(L - 12, y + 75, f'{CLAIMS:,}', 500, ACCT, 700); x = b[2] + 90
    c.t(x, y + 165, 'claims denied,', 104, INK2, 600); c.t(x, y + 300, 'more than', 104, INK2, 600); c.t(x, y + 415, f'${MILLION} million', 150, INK, 700); c.t(x, y + 585, 'billed', 104, INK2, 600); y += 800
    top = y; c.t(L + 75, y, "The VA's inspector general, July 17, 2026, page 2:", 84, INK2); y += 125
    y = c.marked(y, '"' + words(9) + '"', ['about 78,000 claims', f'denied for failing to meet the {OLD}-day time limit', f'to {NEW} days'], 124, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 25], fill=ACC)
    c.foot(y + 35, ["Counted by the VA's health care arm, the VHA. Claims from hospitals and others,", 'not from veterans themselves. Some may have missed 180 days, too.', 'In June 2026 the VA said that it was reviewing them.', 'Source: VA Office of Inspector General, 26-01111-117.']); c.save('CARD.png')
def card_2():
    c = Card(); y = c.head('Emergency bills from hospitals, in days', [f'The VA took {TOOK:,} days to', 'start using a new deadline']) + 60
    for n, col, tx, l in ((OLD, GREY, INK, "The VA's limit for a hospital to send the bill"), (NEW, INK2, INK, 'The limit that Congress set in December 2022'), (TOOK, ACC, ACCT, 'Until the VA started using the 180 days')):
        c.t(L, y, l, 104, INK2, 600); y += 155; x = L + (R - L) * n / TOOK; c.d.rectangle([L, y, x, y + 300], fill=col)
        if n == TOOK: c.t(x - 60, y + 150, f'{n:,} days', 230, PAPER, 700, 'rm')
        else: c.t(x + 50, y + 150, f'{n} days', 230, tx, 700, 'lm')
        y += 400
    c.foot(y + 20, ['December 29, 2022, to October 1, 2025. From then on staff could use either limit.', "On May 7, 2026, the VA's own rule still said 90 days. The 90 days ran from discharge", 'or a later event, the 180 days from the last treatment.', 'Sources: VA Office of Inspector General, 26-01111-117; Public Law 117-328.']); c.save('CARD_2.png')
card(); card_2()
