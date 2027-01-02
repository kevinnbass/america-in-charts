#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, num
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4600), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 4600, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] in '"\u201c') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, text, mark, size):
        top = y; y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
    def person(s, x, y, h, col=INK):
        r = h * .21; cx = x + h * .36
        s.d.ellipse([cx - r, y, cx + r, y + 2 * r], fill=col)
        s.d.rounded_rectangle([x, y + 2 * r + h * .05, x + h * .72, y + h * 1.4], radius=int(h * .3), fill=col); s.d.rectangle([x - 4, y + h, x + h * .72 + 4, y + h * 1.42], fill=PAPER)
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 28
        for l in lines: s.t(L, y, l, 64, MUTE); y += 82
        i = s.i.crop((0, 0, W, y + 28)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def sentence():
    """Point 79 out of the page of the complaint (sources/complaint_point_79.png, 1,200 dots an inch). The words are the page's own pixels; only the line breaks are changed and the yellow is added."""
    im = Image.open(f'{ROOT}/sources/complaint_point_79.png').convert('L'); k = 1200 / 72; ox, oy = 1100 / k, 10700 / k
    def piece(a, b, top): return im.crop((round((a - ox) * k), round((top - oy) * k), round((b - ox) * k), round((top + 16.2 - oy) * k)))
    first, second = 650.28, 677.88
    rows = [[(143.2, 279.2, first, 1)], [(280.4, 408.6, first, 0)], [(409.6, 482.9, first, 0), (483.9, 508.8, first, 0)], [(510.0, 540.4, first, 1), (71.6, 104.0, second, 1)]]
    rows = [rows[0], rows[1], rows[2] + rows[3]]
    z = 15.2; out = Image.new('RGB', (int(206 * z), int(3 * 17.2 * z)), 'white'); d = ImageDraw.Draw(out); text = Image.new('L', out.size, 255)
    for n, row in enumerate(rows):
        x = 0; y = int(n * 17.2 * z); hot0 = None
        for a, b, top, hot in row:
            p = piece(a, b, top); p = p.resize((round((b - a) * z), round(16.2 * z)), Image.LANCZOS)
            if hot: hot0 = x if hot0 is None else hot0; hot1 = x + p.width
            text.paste(p, (x, y)); x += p.width + int(1.4 * z)
        if hot0 is not None: d.rectangle([hot0, y + int(1.6 * z), hot1, y + int(15.4 * z)], fill=MARK)
    return ImageChops.multiply(out, Image.merge('RGB', [text] * 3))
def card():
    c = Card(); y = c.title(75, ['The Times lectures on fairness.', 'Now it must explain a shortlist'], 226) - 5
    c.t(L, y, "The finalists for a deputy editor's job in 2025, by the complaint", 96, INK, 650); y += 160
    h = 390
    for n in range(num('finalists for the job', 2025)): c.person(L + 20 + n * 355, y, h)
    c.t(1650, y - 40, str(num('white men among the finalists', 2025)), 470, ACCT, 700); c.t(1990, y + 62, 'white men among', 104, ACCT, 650); c.t(1990, y + 190, 'the four finalists', 104, ACCT, 650); y += h + 95
    c.t(L, y, "The U.S. government's complaint, May 5, 2026, point 79", 96, INK, 650); y += 145
    p = sentence(); w = R - L - 60; c.d.rectangle([L + 60, y, L + 60 + w, y + p.height * 2420 // p.width + 90], fill='#ffffff', outline=LINE, width=4)
    p = p.resize((2420, p.height * 2420 // p.width), Image.LANCZOS); c.i.paste(p, (L + 60 + 60, y + 45)); c.d.rectangle([L, y, L + 16, y + p.height + 90], fill=ACC); y += p.height + 90 + 70
    c.t(L, y, 'The New York Times, "A Call to Action", February 2021', 96, INK, 650); y += 140
    y = c.said(y, '"' + words(3) + '"', '48 percent', 132) + 4
    c.t(L + 75, y, 'Three sentences later:', 88, INK2); y += 128
    y = c.said(y, '"' + words(4) + '"', None, 132) + 14
    c.foot(y, ['One finalist was a white woman. The Times denies that race or gender played a role.', 'This is a charge. No court has ruled on it. Line breaks of the crop changed, yellow added.', 'Sources: EEOC v. The New York Times Company, complaint; The New York Times Company.'], 'CARD.png')
def card_2():
    c = Card(); y = c.title(75, ["Men were 60 percent of the Times's", 'leaders. By 2024, 44 percent'], 226) - 5
    c.t(L, y, 'Share of leadership jobs at The New York Times, in percent', 92, INK, 650); y += 190
    top, base = y, y + 1500; X0, X1 = 1080, 2080; Y = lambda v: base - (base - top) * v / 70
    for v in (0, 20, 40, 60): c.d.rectangle([L + 160, Y(v) - 2, R, Y(v) + 2], fill=MUTE if v == 0 else LINE); c.t(L + 120, Y(v), str(v), 76, MUTE, 400, 'i', 'rm')
    for g, col, wt in (('women', MUTE, 18), ('men', ACC, 30)):
        a, b = num(f'{g} in leadership', 2015), num(f'{g} in leadership', 2024); tc = ACCT if g == 'men' else INK2
        c.d.line([X0, Y(a), X1, Y(b)], fill=col, width=wt)
        for x, v in ((X0, a), (X1, b)): c.d.ellipse([x - 40, Y(v) - 40, x + 40, Y(v) + 40], fill=col)
        for x, v, side in ((X0 - 80, a, 'rm'), (X1 + 80, b, 'lm')): q = c.d.textbbox((x, Y(v)), f'{g.capitalize()} {v}', font=font('i', 130, 700), anchor=side); c.d.rectangle([q[0] - 24, q[1] - 10, q[2] + 24, q[3] + 10], fill=PAPER)
        c.t(X0 - 80, Y(a), f'{g.capitalize()} {a}', 130, tc, 700, 'i', 'rm'); c.t(X1 + 80, Y(b), f'{g.capitalize()} {b}', 130, tc, 700, 'i', 'lm')
    c.t(X0, base + 40, '2015', 96, INK, 650, 'i', 'ma'); c.t(X1, base + 40, '2024', 96, INK, 650, 'i', 'ma'); y = base + 210
    c.foot(y, ['Lines join the two years that the chart labels. Leadership in the newsroom means deputy', f"editors and above. White people's share of leadership: {num('white people in leadership', 2015)} percent in 2015, {num('white people in leadership', 2024)} in 2024.", "Source: The Times's charts, reprinted in EEOC v. The New York Times Company, pages 7, 8."], 'CARD_2.png')
card(); card_2()
