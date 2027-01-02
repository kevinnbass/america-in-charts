#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, DRUGS, TERROR, SUM, WORDS, days
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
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
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        return y
    def said(s, y, who, text, mark, size):
        top = y; s.t(L + 75, y, who, 88, INK, 650); y += 130
        y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 62
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card():
    c = Card(); c.head('Federal courts, fiscal years 2007 to 2024', ["The Patriot Act's secret searches", 'went to the drug war'], ['Requests for secret search warrants, every year'])
    y0, y1, top, x0, x1 = 2990, 1080, 14000, 330, 2850; Y = lambda v: y0 - v * (y0 - y1) / top; step = (x1 - x0) / len(YEARS)
    for v in range(0, top + 1, 2000): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'{v:,}', 72, MUTE, 400, 'rm')
    for k, y in enumerate(YEARS):
        x = x0 + step * k + 8
        c.d.rectangle([x, Y(DRUGS[y]), x + 74, y0], fill=ACC); c.d.rectangle([x + 82, Y(TERROR[y]), x + 124, y0], fill=INK)
        if y in (2007, 2012, 2018, 2024): c.t(x + 62, y0 + 35, str(y), 84, INK if y in (2007, 2024) else MUTE, 700 if y in (2007, 2024) else 400, 'ma')
    c.d.rectangle([x0 + 20, 1030, 1625, 2010], fill=PAPER)
    c.t(x0 + 45, 1290, f"{SUM['warrants_drugs']:,}", 250, ACCT, 700, 'ls'); c.t(x0 + 52, 1415, 'for drugs', 110, ACCT, 650, 'ls')
    c.t(x0 + 45, 1755, f"{SUM['warrants_terrorism']:,}", 250, INK, 700, 'ls'); c.t(x0 + 52, 1880, 'for terrorism', 110, INK, 650, 'ls')
    c.foot(3160, ['Warrants asked for, not homes: trackers on cars can be among them. Other crimes', "aren't drawn. The law never limited these searches to terrorism.", 'Source: the federal courts, 18 yearly reports on delayed-notice search warrants.'], 'CARD.png')
def card_2():
    c = Card(); n = days('2001-09-11', '2001-09-24'); assert n == 13
    y = c.head('House Judiciary Committee, September 24, 2001', ['A congressman asked if the Justice', 'Department was using September 11'], ['Thirteen days after the attacks, on the draft that led to the Patriot Act']) + 50
    q = WORDS[1]; part = q[q.index('now seeks'):]; m = part[part.index('take advantage'):part.index(' to obtain authorities')]
    y = c.said(y, 'Rep. Bob Barr, Republican of Georgia, asked if the Department', f'"{part}"', m, 138)
    y = c.said(y, 'The Justice Department answered', f'"{WORDS[3]} {WORDS[4]}"', 'in some instances', 112)
    y += 10; c.t(L, y, 'What secret searches were requested for, 2007 to 2024', 96, INK, 650); y += 165
    for lab, v, col in (('Drugs', SUM['warrants_drugs'], ACC), ('Terrorism', SUM['warrants_terrorism'], INK)):
        s = 100 * v / SUM['warrant_requests']; x = 700; w = 1500 * s / 100; c.t(L, y + 65, lab, 100, INK2, 600, 'lm'); c.d.rectangle([x, y, x + w, y + 130], fill=col)
        c.t(x + w + 35, y + 68, f'{s:.0f} of 100' if s > 1 else 'less than 1 of 100', 120, ACCT if col == ACC else INK, 700, 'lm'); y += 190
    c.foot(y + 35, ["Barr's question was about the whole bill; he listed the secret searches in it. He voted for", 'the law, which never limited them to terrorism. Bars: share of warrant requests.', "Sources: House hearing, pp. 57-59; the federal courts' yearly reports."], 'CARD_2.png')
card(); card_2()
