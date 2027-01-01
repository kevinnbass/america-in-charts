#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BIG, GAN, after, before, total, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe07a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 55
    def said(s, y, who, text, mark, size):
        top = y; s.t(L + 75, y, who, 100, INK, 650); y += 145; x0 = L + 75; a = text.index(mark); b = a + len(mark); f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for l in rows:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y + size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.12], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.25)
        s.d.rectangle([L, top + 8, L + 16, y - 10], fill=ACC); return y + 60
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: assert s.t(L, y, l, 70, MUTE)[2] <= R + 5, l; y += 88
        i = s.i.crop((0, 0, W, y + 36)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.head('Public Law 116-260, December 27, 2020', ['Congress gave the press its', 'own door to the COVID loans'])
    q = words('barred'); a = q[:q.index(' registered')] + ' [...] ' + q[q.index('shall be ineligible'):q.index(' under this paragraph')]
    q = words('owner'); b = q[q.index('the Administrator'):q.index(', which for')] + ' [...] is an issuer'
    y = c.said(y, 'Companies on the stock exchange', f'"{a}"', 'shall be ineligible', 122); y = c.said(y, 'News outlets that such a company owns', f'"{b}"', 'shall not consider', 122)
    y += 10; c.t(L - 8, y, '$16.4 million', 330, ACCT, 700); y += 400
    for l in ('in these loans, all forgiven, reported for 2021 by Gannett, the owner', 'of USA TODAY. Gannett was on the New York Stock Exchange.'): c.t(L, y, l, 86, INK2, 500); y += 112
    c.foot(y + 40, ('"Issuer": a company that issues shares. "Administrator": head of the loan agency.', 'Hotels and restaurants had a special rule on size, without this line on owners.', 'Sources: Public Law 116-260, sections 342 and 317; Gannett, Form 10-K for 2021.'), 'CARD.png')
NAMES = {'THE MCCLATCHY CO LLC': 'McClatchy', 'NEWSDAY LLC': 'Newsday', 'LOS ANGELES TIMES COMMUNICATIONS LLC': 'Los Angeles Times', 'THE PHILADELPHIA INQUIRER LLC': 'Philadelphia Inquirer', 'ADVANCE LOCAL HOLDINGS CORP.': 'Advance Local', 'STAR TRIBUNE MEDIA COMPANY LLC': 'Star Tribune', 'SEATTLE TIMES COMPANY AND SUBSIDIARIES': 'Seattle Times', 'SAN DIEGO UNION-TRIBUNE LLC THE': 'San Diego Union-Tribune', 'TIMES HOLDING COMPANY': 'Times Holding, Florida', 'PAXTON MEDIA GROUP LLC': 'Paxton Media', 'WOODWARD COMMUNICATIONS, INC.': 'Woodward, Iowa', 'GFR MEDIA': 'GFR Media, Puerto Rico', 'OAHU PUBLICATIONS, INC.': 'Oahu Publications', 'PG PUBLISHING CO': 'PG Publishing'}
def card2():
    c = Card(); y = c.head('Newspaper publishers, COVID loans of $5 million and more', ['8 of the 14 biggest newspaper', 'loans came after the exception']); c.t(L, y - 10, 'On December 27, 2020, Congress opened the loans wider to news outlets.', 82, INK2); y += 135; M = ('', 'January', 'February', 'March', 'April')
    for name, rows, col in (('After the exception, 2021', after(BIG), ACCT), ('Before the exception, April 2020', before(BIG), GREY)):
        c.t(L, y, name, 100, col if col == ACCT else INK2, 700); y += 145
        for r in rows:
            v = float(r['approved_dollars']) / 1e6; x = 1560; m, d = int(r['approved'][5:7]), int(r['approved'][8:]); c.t(L, y + 56, NAMES[r['borrower']], 84, INK, 600, 'lm'); c.t(x - 35, y + 56, f'{M[m][:3]} {d}', 76, MUTE, 400, 'rm')
            e = x + v / 10 * (R - 10 - x); c.d.rectangle([x, y, e, y + 112], fill=col); c.t(e - 30, y + 56, f'${v:.1f} million', 80, PAPER if col == ACCT else INK, 700, 'rm'); y += 136
        y += 50
    c.foot(y, ("The loan file doesn't say which rule let a borrower in. One loan: at most $10 million.", 'Single loans under the industry code for newspaper publishers, by day of approval.', "The 34 loans of 2021 that add up to Gannett's $16.4 million were each below $5 million.", 'Source: Small Business Administration, loan files of September 30, 2024.'), 'CARD_2.png')
card1(); card2()
