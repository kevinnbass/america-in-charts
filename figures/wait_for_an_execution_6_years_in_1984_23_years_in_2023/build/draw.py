#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WAITS, outcome
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#8c887c'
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
    m = {y: v / 12 for y, v in WAITS.items()}; a, z = min(m), max(m); c = Card(3800)
    c.head('United States, 1984 to 2023', ['The wait for an execution', 'went from 6 years to 23'], ['Average years between the last death sentence and the', 'execution, for the prisoners executed in each year'])
    x0, x1, y0, y1 = 280, 2770, 2960, 1180; X = lambda y: x0 + (y - a) * (x1 - x0) / (z - a); Y = lambda v: y0 - v * (y0 - y1) / 25
    for v in (0, 5, 10, 15, 20, 25): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), str(v), 78, MUTE, 400, 'rm')
    pts = [(X(y), Y(v)) for y, v in m.items()]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for y in m: c.d.ellipse([X(y) - 18, Y(m[y]) - 18, X(y) + 18, Y(m[y]) + 18], fill=ACC)
    for y in (a, z): c.d.ellipse([X(y) - 36, Y(m[y]) - 36, X(y) + 36, Y(m[y]) + 36], fill=ACCT)
    for y in (a, 1990, 2000, 2010, z): b = y in (a, z); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(a) + 10, Y(15.2), f'{int(m[a])} years', 220, INK, 700, 'ls'); c.t(X(a) + 16, Y(15.2) + 150, f'in {a} ({WAITS[a]} months)', 92, INK2, 600, 'ls')
    c.t(X(z) - 20, Y(7.2), f'{int(m[z])} years', 250, ACCT, 700, 'rs'); c.t(X(z) - 26, Y(7.2) + 160, f'in {z} ({WAITS[z]} months)', 92, INK2, 600, 'rs')
    c.foot(3135, ['Only prisoners who were executed. A new death sentence starts the clock over.', 'Before 1984: fewer than 10 executions a year, no average in the report.', 'Source: Bureau of Justice Statistics, July 2025, table 7.']); c.save('CARD.png')
def card2():
    o = outcome(); n = sum(o.values()); c = Card(3800)
    y = c.head('United States, 1973 to 2013', [f'America sentenced {n:,} to', f'death and executed {o["executed"]:,}'], ['What had become of everyone sentenced to death', 'from 1973 to 2013, by the end of 2013']) + 90
    rows = (('courts', 'A court struck the verdict, the sentence or the law'), ('waiting', 'Still under a death sentence'), ('executed', 'Executed'), ('died', 'Died of something else'), ('commuted', 'Sentence commuted'), ('other', 'Other or unknown'))
    full = R - L - 430
    for k, l in rows:
        hit = k == 'executed'; w = max(8, o[k] / o['courts'] * full); c.t(L, y, l, 84, ACCT if hit else INK, 700 if hit else 500)
        c.d.rectangle([L, y + 118, L + w, y + 268], fill=ACCT if hit else GREY); c.t(L + w + 40, y + 193, f'{o[k]:,}', 140, ACCT if hit else INK2, 700, 'lm'); y += 345
    c.foot(y + 20, [f'The six bars add up to {n:,}. People sentenced late had less time to be executed:', 'of those sentenced by 1993, 19% had been executed.', 'Source: Bureau of Justice Statistics, December 2014, table 16.']); c.save('CARD_2.png')
card1(); card2()
