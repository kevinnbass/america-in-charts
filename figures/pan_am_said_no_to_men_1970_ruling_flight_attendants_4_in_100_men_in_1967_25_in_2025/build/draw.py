#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SAID, SHARE
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8', '#e1dcd0'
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
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
    def said(s, y, text, mark, size):
        x0 = L + 75; a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0; top = y
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 55
def card():
    c = Card(); y = c.head('A federal court in Florida, April 8, 1970', ["Pan Am's psychiatrist on male stewards:", 'too manly, or not manly enough'], ['How the judge summed up his testimony. Then the judge', 'ruled that Pan Am could go on hiring only women.']) + 50
    q = SAID['psychiatrist']['exact_words'].split('He explained that ')[1]; x0 = L + 75; sz = 158; hot = ('more masculine than they', 'less masculine'); f = font('n', sz, 500); g = font('n', sz, 700); sp = c.d.textlength(' ', font=f)
    text = '"... ' + q + ' ..."'; marks = [(text.index(h), text.index(h) + len(h)) for h in hot]; lines = [[]]; x = x0; p = 0; top = y
    for w in text.split(' '):
        h = any(a <= p < b for a, b in marks); p += len(w) + 1; n = c.d.textlength(w, font=g if h else f)
        if x + n > R: lines.append([]); x = x0
        lines[-1].append((x, w, n, h)); x += n + sp
    for l in lines:
        for j, (x, w, n, h) in enumerate(l):
            if h: c.d.rectangle([x - 8, y + 2, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + sz * 1.1], fill='#ffe45c')
        for x, w, n, h in l: c.d.text((x, y), w, font=g if h else f, fill=INK)
        y += int(sz * 1.27)
    c.d.rectangle([L, top + 8, L + 16, y - 25], fill=ACC); y += 50
    st, wo = [int(SAID['emergency']['exact_words'].split(k)[0].split('%')[-2].split()[-1]) for k in (' would prefer stewards', ' would prefer stewardesses')]; assert (st, wo) == (54, 25)
    c.t(L, y, 'Who passengers wanted in an actual emergency', 96, INK, 650); y += 150; full = (R - L - 1150) / 60
    for v, n, col, tc in ((st, 'a steward', ACC, ACCT), (wo, 'a stewardess', GREY, INK)):
        c.t(L, y + 72, n, 96, INK2, 500, 'lm'); c.d.rectangle([L + 680, y, L + 680 + v * full, y + 145], fill=col); c.t(L + 720 + v * full, y + 72, f'{v}%', 170, tc, 750, 'lm'); y += 185
    c.foot(y + 30, ['For the whole job, 79% preferred a stewardess. The survey was made for the airlines.', 'An appeals court reversed the ruling in 1971. Source: 311 F. Supp. 559, pp. 565-566', 'and note 8.'], 'CARD.png')
def card_2():
    c = Card(); y = c.head('Men in two jobs, then and in 2025', ['Men among flight attendants:', '4 in 100 in 1967, 25 in 2025']) + 30
    s, g = 86, 14; size = 10 * s + 9 * g; xs = (L + 480, R - size)
    for job, lab in (('Flight attendants', ['Flight', 'attendants']), ('Registered nurses', ['Registered', 'nurses'])):
        for j, l in enumerate(lab): c.t(L, y + 190 + j * 104, l, 88, INK, 700)
        for x0, yr in zip(xs, [k[1] for k in SHARE if k[0] == job]):
            n = round(SHARE[job, yr]); b = c.t(x0, y, str(n), 170, ACCT, 750); c.t(b[2] + 30, y + 78, f'in 100, {yr}', 84, INK2, 500)
            for k in range(100): x = x0 + k % 10 * (s + g); yy = y + 205 + k // 10 * (s + g) * .72; c.d.rounded_rectangle([x, yy, x + s, yy + s * .72], 10, fill=ACC if k < n else GREY)
        y += 205 + int(10 * (s + g) * .72) + 60
    c.foot(y, ['Each box is 1 of 100 workers, marked boxes are men. 2025 is a survey: flight attendants', '25.3%, give or take 2.3 points. The counts name no cause. Sources: 311 F. Supp. 559,', 'p. 564; Census Bureau, report PC80-S1-15, and American Community Survey 2025.'], 'CARD_2.png')
card(); card_2()
