#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LINE as SUMS, OFF, groups, listed, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#ffe45c'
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
    def quote(s, y, text, mark, size):
        """the passage word for word, the marked words on yellow"""
        top = y; x0 = L + 75; a = text.index(mark); b = a + len(mark); f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for r in rows:
            for j, (x, w, n, hot) in enumerate(r):
                if hot: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(r) and r[j + 1][3] else 10), y + size * 1.12], fill=MARK)
            for x, w, n, hot in r: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def save(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.head('United States, federal tax debt', ['Congress let Washington take', 'your passport over a tax debt'], []) + 30
    b = c.t(L, y, f'${SUMS[2027]:,}', 400, ACCT, 700); x = b[2] + 90
    for i, l in enumerate(('is the line in 2027', 'for seriously delinquent', 'federal tax debt')): c.t(x, b[1] + i * 112, l, 88, INK2, 500)
    y = b[3] + 130; c.t(L, y, 'The law of December 4, 2015', 96, INK, 650); y += 150
    q = words('law', 'refusal'); cut = ' described in such section.'; assert q.endswith(cut)
    y = c.quote(y, '"' + q[:-len(cut)] + '"', 'shall not issue a passport', 140) + 50
    q = words('law', 'revocation'); cut = ' to any individual described in paragraph (1)(A).'; assert q.endswith(cut)
    y = c.quote(y, '"' + q[:-len(cut)] + '"', 'may revoke a passport', 140) + 70
    b = c.t(L, y, f'{listed():,}', 230, INK, 700)
    for i, l in enumerate(('taxpayers were on the IRS list', 'on May 17, 2019')): c.t(b[2] + 70, b[1] - 12 + i * 108, l, 88, INK2, 500)
    c.save(b[3] + 100, ['It takes a lien or a levy first. Emergencies, humanitarian reasons, payment plans and', 'hardship are excepted. Sources: IRS, page reviewed December 14, 2026; Public Law', '114-94, section 32101; Treasury Inspector General for Tax Administration, 2019.'], 'CARD.png')
def card2():
    g = groups(); c = Card(); y = c.head('IRS passport list, early 2018 to May 17, 2019', ['Only 7% of those taken off the', 'passport list paid in full'], [f'Why the IRS took {OFF:,} taxpayers off the list of tax debtors', 'that it sends to the State Department']) + 60
    x0, big = 1300, max(n for _, n in g); step = 172
    for k, n in g:
        hot = k == 'Paid in full'; x = x0 + (2500 - x0) * n / big
        c.t(x0 - 40, y + 62, k, 76, INK if hot else INK2, 700 if hot else 400, 'rm'); c.d.rectangle([x0, y, x, y + 124], fill=ACCT if hot else PALE); c.t(x + 28, y + 62, f'{n:,}', 84, ACCT if hot else INK, 700, 'lm'); y += step
    c.save(y + 40, ['One reason for each taxpayer. Payment plans and settlements include pending requests.', 'Source: IRS Passport Program Office, in a report of the Treasury Inspector General for', 'Tax Administration, September 19, 2019, figure 1 (18 reasons, grouped here into 11).'], 'CARD_2.png')
card1(); card2()
