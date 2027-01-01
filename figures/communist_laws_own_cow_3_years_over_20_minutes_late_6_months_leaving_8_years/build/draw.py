#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, S, numbers
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i', right=W - 40):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= right and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        return y
    def marked(s, y, text, mark, size, x0=L + 75, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    n = numbers(); c = Card(); y = c.title(75, ["Communism couldn't leave", 'ordinary life alone'], 236) + 55
    X2 = 1830
    c.t(L, y, 'WHAT YOU DID', 66, MUTE, 600); c.t(X2, y, 'WHAT IT COULD BRING', 66, MUTE, 600); y += 105
    T = [(['Slaughtered your own cow'], 'without permission. Cuba, 2022', f'up to {n["cow"][1]} years', 'in prison'),
         ([f'Came {n["late_minutes"][0] + 1} minutes late'], 'without a good reason. Soviet Union, 1941', f'up to {n["late"][0]} months', 'of correctional labor at work'),
         (['Lived off your car or home'], 'instead of a job. Soviet Russia, 1961', f'up to {n["car"][1]} years', 'of banishment'),
         (['Had no children'], 'Soviet Union, 1944', f'{n["children"][0]}%', 'of your income, as a tax'),
         (['Insulted the president'], 'even by a gesture. Cuba, 2022', f'up to {n["insult"][1]} years', 'in prison'),
         (['Left without permission'], 'East Germany, 1979', f'up to {n["serious"][1]} years', 'in prison')]
    for h, sub, big, what in T:
        c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 42
        c.t(L, y, h[0], 118, INK, 650, right=X2 - 20); c.t(L, y + 158, sub, 78, INK2, right=X2 - 20)
        hot = 'Left' in h[0]; up = big.startswith('up to '); big = big.removeprefix('up to '); x = X2 + (c.d.textlength('up to ', font=font('i', 92, 600)) + 8 if up else 0); w = x - X2 + c.d.textlength(big, font=font('i', 174, 700))
        if hot: c.d.rectangle([X2 - 20, y - 12, X2 + w + 20, y + 288], fill=MARK)
        up and c.t(X2, y + 175, 'up to', 92, ACCT, 600, 'ls'); c.t(x, y + 175, big, 174, ACCT, 700, 'ls'); c.t(X2, y + 198, what, 74, INK2); y += 318
    c.foot(y + 10, ['The eight years are for serious cases. For the cow, the court can give a fine instead.', 'The Soviet rule said more than 20 minutes. The tax: for people who paid income tax.', 'Sources: the laws themselves.'], 'CARD.png')
def card2():
    n = numbers(); c = Card(); y = c.title(75, ['East Germany promised the right', 'to leave, then punished leaving'], 216) + 60
    def said(y, head, law, text, mark, size):
        c.t(L, y, head, 104, INK, 650); y += 150; top = y; y = c.marked(y, text, mark, size); c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); c.t(L + 75, y + 6, law, 74, MUTE); return y + 175
    e = S['leave_1949']['english']
    y = said(y, 'The constitution of 1949', 'Article 10', '"' + e + '"', 'Every citizen is entitled to emigrate.', 138)
    y = said(y, 'The penal code of 1979', 'Paragraph 213, on crossing the border illegally', '"' + S['leave_serious']['english'] + '"', f'up to eight years.', 138)
    y = said(y, 'What could make it a serious case', 'Paragraph 213, one of six examples', '"' + S['leave_together']['english'] + '"', 'together with others', 138)
    c.foot(y, [f'Ordinary cases: up to {n["leave"][0]} years, probation or a fine. Repealed in 1990. Translated from', 'the German. Source: constitution of October 7, 1949; law of June 28, 1979.'], 'CARD_2.png')
card1(); card2()
