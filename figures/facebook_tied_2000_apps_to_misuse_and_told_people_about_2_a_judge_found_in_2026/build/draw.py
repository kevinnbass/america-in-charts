#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow). The marks on CARD.png are counted again in the finished picture."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, APPS, TOLD, words
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#c9c3b6', '#ffe173'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def quote(s, y, text, marks, size, x0=L + 75):
        """text set word for word; the words of each phrase in marks stand on yellow"""
        hot = [False] * len(text)
        for m in marks:
            a = text.index(m); hot[a:a + len(m)] = [True] * len(m)
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); top = y; lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            h = hot[p + (w[0] == '"')]; p += len(w) + 1; n = s.d.textlength(w, font=g if h else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 8, y, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=YELLOW)
            for x, w, n, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('Facebook, 2018 to 2021: what a judge found', ['Facebook tied 2,000 apps to', 'misuse. It told people about two.'], ['One mark is one app. Marked red: the apps whose users were told.']) + 50
    cols, rows, step, side = 50, APPS // 50, 42, 32; spots = [(L + step * (i % cols), y + step * (i // cols)) for i in range(cols * rows)]; assert len(spots) == APPS
    red = [(rows - 1) * cols + cols - 1 - 0, (rows - 1) * cols - 1]; assert len(red) == TOLD
    for i, (a, b) in enumerate(spots): c.d.rectangle([a, b, a + side - 1, b + side - 1], fill=ACCT if i in red else GREY)
    x = L + step * cols + 75; end = y + step * rows
    c.t(x, y - 12, f'{APPS:,}', 200, INK, 700); c.t(x, y + 225, 'apps, at least,', 76, INK2, 600); c.t(x, y + 315, 'tied to misuse', 76, INK2, 600)
    c.t(x, end - 190, str(TOLD), 330, ACCT, 700, 'ls'); c.t(x, end - 96, 'apps whose users', 66, ACCT, 600, 'ls'); c.t(x, end - 14, 'were told', 66, ACCT, 600, 'ls')
    y = end + 70; c.t(L, y, 'The judgment, word for word:', 84, INK, 650); y += 130
    y = c.quote(y, '"' + words('33') + '"', ['at least 2,000 unique apps', 'should have triggered a user notification'], 104) + 40
    c.foot(y, ['The 2,000 include apps that were only suspected of misuse.', 'Meta has said it will appeal. Source: First Judicial District Court, New Mexico,', 'judgment of October 21, 2026, findings 32 and 33.'], 'CARD.png')
    n = {GREY: 0, ACCT: 0}; im = Image.open(f'{ROOT}/CARD.png').convert('RGB')
    for a, b in spots:
        h = '#%02x%02x%02x' % im.getpixel((a + side // 2, b + side // 2)); n[h] += 1
    assert n == {GREY: APPS - TOLD, ACCT: TOLD}, n; print('marks counted in the picture:', sum(n.values()), 'of them red:', n[ACCT])
def card2():
    c = Card(); y = c.head('Facebook, March 2021', ['Facebook closed the investigation', "and didn't tell the public"], ["The ADI, or App Developer Investigation, was the search for apps that", "misused people's data. A Facebook representative testified:"]) + 50
    y = c.quote(y, '"' + words('36_witness') + '"', ['nobody else remembers the ADI.'], 190) + 90
    c.t(L, y, 'The same words in the judgment, finding 36:', 84, INK, 650); y += 140
    s = Image.open(f'{ROOT}/sources/finding_36_end.png').convert('L'); k = (R - L - 60) / s.width; s = s.resize((int(s.width * k), int(s.height * k)), Image.LANCZOS).convert('RGB')
    m = Image.new('RGB', s.size, 'white'); d = ImageDraw.Draw(m)
    for a, b, e, f in MARKS: d.rectangle([a * s.width, b * s.height, e * s.width, f * s.height], fill=YELLOW)
    s = ImageChops.multiply(s, m); c.d.rectangle([L, y, R, y + s.height + 60], fill='white', outline=GREY, width=4); c.i.paste(s, (L + 30, y + 30)); y += s.height + 130
    c.foot(y, ['Meta, as the company is now called, has said it will appeal. Source: First Judicial', 'District Court, New Mexico, judgment of October 21, 2026, page 10.'], 'CARD_2.png')
MARKS = [(.688, .55, .975, .70), (.028, .80, .088, .95), (.800, .035, .975, .185), (.028, .295, .648, .445)]
card1(); card2()
