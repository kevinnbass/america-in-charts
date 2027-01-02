#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import COOK, HOUS, ROOT, big, m, mix, w
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#8f897c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def dot(s, x, y, r, col): s.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    def head(s, kick, title, sub):
        s.t(L, 80, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 222; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        y += 26
        for l in sub: s.t(L, y, l, 84, INK2); y += 102
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in src: s.t(L, y, l, 70, MUTE); y += 86
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def pairs(c, y, T, names, thick, thin):
    """one row a charge: grey dot women, red dot men; the named rows with words and numbers"""
    x0, x1 = 1130, 2760; X = lambda p: x0 + p * (x1 - x0) / 100; B = big(T, 50); top = y + 190; end = top + sum(thick if k in names else thin for k in B)
    assert all(k in B for k in names)
    c.dot(L + 28, y + 122, 28, GREY); c.t(L + 72, y + 122, 'women', 88, INK2, 700, 'lm'); c.dot(L + 428, y + 122, 28, ACCT); c.t(L + 472, y + 122, 'men', 88, ACCT, 700, 'lm')
    for p in (0, 25, 50, 75, 100): c.d.rectangle([X(p) - 1, top - 20, X(p) + 1, end + 8], fill=LINE); c.t(X(p), top - 40, f'{p}%', 70, MUTE, 400, 'ms')
    y = top
    for k, t in B.items():
        n = k in names; h = thick if n else thin; mid = y + h / 2; a, b = X(w(t)), X(m(t)); r = 27 if n else 11
        c.d.rectangle([a, mid - (7 if n else 3), b, mid + (7 if n else 3)], fill=ACC if n else '#e3b8a6'); c.dot(a, mid, r, GREY if n else '#b9b3a5'); c.dot(b, mid, r, ACCT if n else '#cf8a70')
        if n: c.t(L, mid, names[k], 80, INK, 600, 'lm'); c.t(a - 42, mid, f'{w(t):.0f}', 74, INK2, 700, 'rm'); c.t(b + 42, mid, f'{m(t):.0f}', 74, ACCT, 700, 'lm')
        y += h
    return y
def card1():
    c = Card(4200); y = c.head('Cook County (Chicago), sentences 2011 to 2024', ['49 of 49 felonies in Chicago:', 'men went to prison more often'], ['Of 100 people found guilty, how many were sent to prison:', 'all 49 felony charges with at least 50 men and 50 women'])
    y = pairs(c, y, COOK['main'], {('RETAIL THEFT', '3'): 'Shoplifting', ('THEFT', '3'): 'Theft', ('FORGERY', '3'): 'Forgery', ('BURGLARY', '2'): 'Burglary', ('RESIDENTIAL BURGLARY', '1'): 'Burglary of a home', ('ROBBERY', '2'): 'Robbery', ('ARMED ROBBERY', 'X'): 'Armed robbery', ('POSSESSION OF A CONTROLLED SUBSTANCE', '4'): 'Drug possession', ('AGGRAVATED DRIVING UNDER THE INFLUENCE OF ALCOHOL', '4'): 'Felony drunk driving', ('AGGRAVATED BATTERY', '2'): 'Aggravated battery', ('IDENTITY THEFT', '3'): 'Identity theft'}, 98, 31)
    c.foot(y + 34, ["11 charges named, one class each; the thin rows are the other 38. This file shows", "no earlier convictions. Houston, no earlier case there, same mix of charges: locked", "up 41% of men and 23% of women. Our count from the prosecutor's file \"Sentencing\"."]); c.save('CARD.png')
def card2():
    _, _, a, b = mix(HOUS['main']); c = Card(4200); y = c.head('Houston (Harris County), cases filed 2005 to 2024', ['First case in Houston:', f'{b:.0f}% of men locked up, {a:.0f}% of women'], ['No earlier case on the county\'s file, same mix of felony charges.', 'Below: all 35 charges with at least 50 men and 50 women'])
    y = pairs(c, y, HOUS['main'], {('THEFT $1500 20K', 'F S'): 'Theft, $1,500 to $20,000', ('FORGERY', 'F S'): 'Forgery', ('CREDIT/DEBIT CARD ABUSE', 'F S'): 'Credit card abuse', ('AGG ASSAULT W/DEADLY WEAPON', 'F 2'): 'Assault, deadly weapon', ('AGG ASSAULT FAMILY MEMBER', 'F 2'): 'Felony family assault', ('BURGLARY OF HABITATION', 'F 2'): 'Burglary of a home', ('AGG ROBBERY DEADLY WPN', 'F 1'): 'Armed robbery', ('ROBBERY BODILY INJURY', 'F 2'): 'Robbery with injury', ('POSS CS PG 1 <1G', 'F S'): 'Hard drugs, under 1 g', ('DWI W/CHILD UNDER 15 YOA', 'F S'): 'Drunk driving with child'}, 104, 38)
    c.foot(y + 34, ['Locked up: jail or prison, not probation. Only people 17 or younger', 'when the file begins in 1990; other counties are not in it. Source: Harris', 'County District Clerk, criminal files, version of April 2026. Our count.']); c.save('CARD_2.png')
card1(); card2()
