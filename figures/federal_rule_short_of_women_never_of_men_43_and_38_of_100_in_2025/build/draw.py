#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WORDS, women, men, people
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, YELL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 40
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, marks, size, x0, x1=R):
        hots = []
        for m in marks: a = text.index(m); hots.append((a, a + len(m)))
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p < b for a, b in hots); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .08, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.06], fill=YELL)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.3)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('Federal hiring rule, in the rule book since 1979', ['By this federal rule, no job', 'is ever short of men'], ['How the rule says when a kind of job is short of a group:'])
    full = WORDS['definition']; a = full.index(' of the total number of employees'); b = full.index('than the percentage women'); e = full.index(', in accordance')
    y += 35; top = y; y = c.marked(y, '"' + full[:a] + ' ... ' + full[b:e] + '"', ['women or members of a minority group', 'women or the minority'], 122, L + 75); c.d.rectangle([L, top + 12, L + 16, y - 25], fill=ACC)
    y += 75; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 70
    n = str(round(men(2025, 'Clerical'))); b = c.t(L, y + 430, n, 560, ACCT, 700, 'ls'); x = b[2] + 90
    for i, (l, z, col, wt) in enumerate(((f'of 100 clerical federal jobs', 108, INK, 700), ('were held by men in 2025.', 108, INK, 700), (f"Men were {round(people(2025, 'labor force', 'men'))} of 100 American workers.", 92, INK2, 400), ('The rule has no word for that.', 92, ACCT, 700))): c.t(x, y + 10 + i * 128, l, z, col, wt)
    y += 590
    c.foot(y, ['Men count only as members of a minority group. Men held 54 of 100 federal jobs in all.', 'Sources: 5 CFR 720.202(a), text in force December 30, 2026; Office of Personnel', 'Management, program report for fiscal 2025.']); c.save('CARD.png')
def card2():
    c = Card(); c.head('United States, federal jobs, 2025', ['43 women in 100 is a shortage,', '38 men is nothing'], ['Who held two kinds of federal jobs, by the test of the hiring rule of 1979:', 'is the share lower than among all American workers?'])
    base, tall, b = 2700, 1700, 620; Y = lambda p: base - p / 60 * tall
    for mid, p, lab, who, job, say, col, ink in ((L + 680, women(2025, 'Administrative'), people(2025, 'labor force', 'women'), 'Women', 'in administrative jobs', "Short, by the rule's test", PALE, INK2), (R - 680, men(2025, 'Clerical'), people(2025, 'labor force', 'men'), 'Men', 'in clerical jobs', 'The rule has no word', ACCT, ACCT)):
        c.d.rectangle([mid - b / 2, Y(p), mid + b / 2, base], fill=col); c.t(mid, Y(p) + 60, f'{round(p)}%', 250, 'white' if col == ACCT else INK, 700, 'ma')
        for x in range(int(mid - b / 2 - 90), int(mid + b / 2 + 90), 50): c.d.rectangle([x, Y(lab) - 5, x + 30, Y(lab) + 5], fill=INK)
        c.t(mid, Y(lab) - 35, f'{round(lab)}% of American workers', 84, INK, 600, 'ms')
        c.t(mid, base + 35, who, 110, INK, 700, 'ma'); c.t(mid, base + 165, job, 88, INK2, 400, 'ma'); c.t(mid, base + 290, say, 96, ink, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3165, ['Women were much scarcer in blue-collar jobs, 13 of 100, and the rule counts that.', 'Permanent jobs without the Postal Service, September 30, 2025.', 'Sources: Office of Personnel Management, report for fiscal 2025; 5 CFR 720.202(a).']); c.save('CARD_2.png')
card1(); card2()
