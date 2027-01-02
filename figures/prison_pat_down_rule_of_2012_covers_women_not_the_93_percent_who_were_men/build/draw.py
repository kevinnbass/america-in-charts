#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, share, jail
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, lines):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 65
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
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
    def said(s, y, text, mark, size): top = y; y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 34)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.head('Federal rule for prisons and jails, 28 CFR 115.15', ["Washington's hands-off rule", 'for prisons left out the men'])
    y = c.said(y, '"... ' + words('cfr15', 'of female inmates') + '"', 'of female inmates,', 150)
    c.t(L + 75, y, 'Cross-gender: by a guard of the other sex. Exigent: an emergency.', 76, INK2); y += 190
    b = c.t(L - 10, y, '93%', 430, ACCT, 700); x = b[2] + 90; m = (b[1] + b[3]) / 2
    c.t(x, m - 75, 'of the people in prison were men', 110, INK, 650, a='lm'); c.t(x, m + 65, 'In jails it was 88%. Both from the 2012 rule.', 76, INK2, a='lm'); y = b[3] + 130
    c.t(L, y, 'Why no ban for them? The Justice Department, 2012:', 96, INK, 650); y += 145
    q = words('rule2012', 'could limit employment'); q = '"... ' + q[q.index('would impose'):] + '"'
    y = c.said(y, q, 'could limit employment opportunities for women."', 128) + 20
    c.foot(y, ['Its other reason: more women had been abused before prison. Strip searches by', 'the other sex are banned for both. States may protect men by rules of their own.', 'Sources: 28 CFR 115.15, edition of July 1, 2025; 77 FR 37134, June 20, 2012.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('U.S. prisons and jails for adults', ['Most staff found responsible', 'for sexual misconduct: women'])
    g = [('Women among prison officers, 2019', share('security_staff_in_prisons', '2019'), 0), ('Women among jail officers, 2019', jail(), 0), ('Women among staff found responsible for sexual misconduct, 2021-22', share('staff_misconduct', '2021-22'), 1)]
    y += 40
    for l, p, e in g:
        c.t(L, y, l, 80, INK, 700); y += 130; x = L + (R - L) * p / 100; c.d.rectangle([L, y, R, y + 270], fill='#f0ece2'); c.d.rectangle([L, y, x, y + 270], fill=ACCT if e else GREY)
        c.t(x + 45, y + 135, f'{p:.0f}%', 230, ACCT if e else INK, 700, a='lm'); y += 410
    c.t(L, y - 30, 'The full bar is 100%.', 76, INK2); y += 110
    c.foot(y, ['About 1,010 staff in cases that prisons and jails found proven. It includes', 'relationships, and staff who are not officers. In 2016-18 and 2019-20 it was 67%.', 'Women were 31% of the victims, more than their share of prisoners.', 'Source: Bureau of Justice Statistics, reports of 2021 to 2026.'], 'CARD_2.png')
card1(); card2()
