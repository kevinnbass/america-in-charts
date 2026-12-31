#!/usr/bin/env python3
"""python3 build/draw.py          draws CARD.png from tables/ (needs Pillow)
python3 build/draw.py --spare FILE   draws the second form: felony assaults for every 100 robberies"""
import csv, os, sys
sys.dont_write_bytecode = True
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
D = {int(r['year']): r for r in csv.DictReader(open(f'{ROOT}/tables/1_robberies_and_felony_assaults.tsv', encoding='utf-8'), delimiter='\t')}
ROB, ASS = ({y: int(r[k]) for y, r in D.items()} for k in ('robberies', 'felony_assaults'))

T = lambda n: list(csv.DictReader(open(f'{ROOT}/tables/{n}', encoding='utf-8'), delimiter='\t'))
PREM, MTA = [(r['felony_assaults'], r['robberies']) for r in T('three_counts_2025.tsv')][1:]
NO_POLICE = {int(r['year']): r['all_but_officers'] for r in T('3_felony_assaults_by_who_was_attacked.tsv')}

def font(kind, size, wt=400):
    f = ImageFont.truetype(f"{ROOT}/build/fonts/{'newsreader' if kind == 'n' else 'inter'}.woff2", size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f

class Card:
    def __init__(s, kicker, title, sub, H):
        s.H = H; s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im); x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 220
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        s.y = 280 + len(title) * int(z * 1.07) + 45; s.t(L, s.y, sub, 90, INK2)
    def t(s, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2 and b[3] <= s.H - 40, ('past the margin', q, b)
        s.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def foot(s, y, bold, lines, out):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600)
        for k, q in enumerate(lines): b = s.t(L, y + 160 + k * 95, q, 72, MUTE)
        s.im = s.im.crop((0, 0, W, int(b[3]) + 95)); assert s.im.size[1] <= 1.2 * W, s.im.size
        s.im.save(out, optimize=True); print(os.path.basename(out), s.im.size)

KICK = 'NEW YORK CITY SUBWAY, 1999 TO 2025'
SRC = ["1999 to 2001 are years ending in June. 2002 to 2005 are missing.", "Source: Mayor's Management Report, then NYPD complaint file."]

def card(out):
    c = Card(KICK, ['In 2025 the New York subway had', 'more felony assaults than robberies'], "Counted each year on the NYPD's transit beat", 3700); d = c.d
    X0, X1, Y1, Y0 = 395, 2150, c.y + 250, 2895; X = lambda q: X0 + (q - 1999) * (X1 - X0) / 26; Y = lambda v: Y0 - v * (Y0 - Y1) / 1800
    for v in (0, 500, 1000, 1500): d.rectangle([X0, Y(v) - 2, X1, Y(v) + 1], fill=LINE); c.t(X0 - 30, Y(v), f'{v:,}', 78, MUTE, a='rm')
    for q in (1999, 2006, 2015, 2025): b = q in (1999, 2025); c.t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    d.rectangle([X(2023) - 2, Y(1040), X(2023) + 1, Y0], fill=MUTE)
    c.t(X(2023) + 30, Y(1040) - 206, '2023', 92, wt=700, a='rs'); c.t(X(2023) + 30, Y(1040) - 116, 'felony assaults pass robberies', 76, INK2, 600, 'rs'); c.t(X(2023) + 30, Y(1040) - 24, f'{ASS[2023]} to {ROB[2023]}', 76, INK2, 600, 'rs')
    for s, col in ((ROB, BLUE), (ASS, ACC)):
        a, b = (X(2001), Y(s[2001])), (X(2006), Y(s[2006])); n = 9
        for k in range(n):
            u, v = (k + .3) / n, (k + .75) / n; d.line([a[0] + u * (b[0] - a[0]), a[1] + u * (b[1] - a[1]), a[0] + v * (b[0] - a[0]), a[1] + v * (b[1] - a[1])], fill=col, width=9)
        for part in ([q for q in s if q < 2002], [q for q in s if q > 2005]):
            p = [(X(q), Y(s[q])) for q in part]; d.line(p, fill=col, width=20, joint='curve')
            for x, y in p: d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=col)
        for q in (1999, 2025): d.ellipse([X(q) - 27, Y(s[q]) - 27, X(q) + 27, Y(s[q]) + 27], fill=col)
    c.t(X(1999) + 62, Y(ROB[1999]) - 4, f'{ROB[1999]:,} robberies', 96, BLUE, 700, 'lm')
    d.rectangle([X(1999) + 2, Y(500) - 3, X(1999) + 900, Y(500) + 3], fill=PAPER)
    c.t(X(1999) + 10, Y(ASS[1999]) - 62, f'{ASS[1999]} felony assaults', 96, ACC, 700, 'ls')
    c.t(X1 + 60, Y(ASS[2025]) - 62, f'{ASS[2025]} felony', 96, ACC, 700, 'lm'); c.t(X1 + 60, Y(ASS[2025]) + 48, 'assaults', 96, ACC, 700, 'lm')
    c.t(X1 + 60, Y(ROB[2025]) + 48, f'{ROB[2025]} robberies', 96, BLUE, 700, 'lm')
    c.foot(3060, f'Without the cases coded as attacks on police: {NO_POLICE[2025]} to {ROB[2025]} in 2025.', [f"On subway premises alone {PREM[0]} to {PREM[1]}; the MTA's subway table {MTA[0]} to {MTA[1]}."] + SRC, out)

def spare(out):
    c = Card(KICK, ['For every 100 subway robberies', 'there were 148 felony assaults in 2025'], 'Felony assaults for every 100 robberies, each year', 3700); d = c.d
    P = {y: 100 * ASS[y] / ROB[y] for y in D}; X0, X1, Y1, Y0 = 330, 2805, c.y + 330, 2895; n = 27; st = (X1 - X0) / n; Y = lambda v: Y0 - v * (Y0 - Y1) / 150
    for y in P: x = X0 + (y - 1999) * st; d.rectangle([x + 10, Y(P[y]), x + st - 10, Y0], fill=ACC if P[y] > 100 else '#b9b4a8')
    d.rectangle([X0, Y0, X1, Y0 + 3], fill=LINE); q = X0
    while q < X1: d.rectangle([q, Y(100) - 3, min(q + 34, X1), Y(100) + 3], fill=INK2); q += 58
    c.t(X0 - 25, Y(100), '100', 82, wt=700, a='rm'); c.t(X0 + 10, Y(100) - 30, 'As many felony assaults as robberies', 80, INK2, 600, 'ls')
    for y in (1999, 2006, 2015, 2025): b = y in (1999, 2025); c.t(X0 + (y - 1998.5) * st, Y0 + 46, str(y), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    for y in (1999, 2025): c.t(X0 + (y - 1998.5) * st, Y(max(P[y], P.get(y + 1, 0))) - 28, f'{P[y]:.0f}', 104, INK2 if y == 1999 else ACC, 700, 'ms')
    c.foot(3060, f'{ASS[2025]} felony assaults and {ROB[2025]} robberies in 2025.', SRC, out)

if __name__ == '__main__': spare(sys.argv[2]) if sys.argv[1:2] == ['--spare'] else card(f'{ROOT}/CARD.png')
