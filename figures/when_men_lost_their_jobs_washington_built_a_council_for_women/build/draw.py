#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow). CARD_2 sets the words of page 9 in shorter lines, each word cut out of the page's own image."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LOST_M, LOST_W, NEW_M, NEW_W, tsv
from PIL import Image, ImageDraw, ImageFont, ImageChops
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8d897f'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.boxes = []
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
        for q, n in s.boxes: assert b[2] <= q[0] or b[0] >= q[2] or b[3] <= q[1] or b[1] >= q[3], ('covers', txt, n)
        s.boxes.append((b, txt)); return b
    def head(s, kick, title, z=232):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        return y + 40
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('United States, 2009', ['When men lost their jobs,', 'Washington built a', 'council for women'])
    c.t(L, y, "The shares in a report by Obama's own economists", 92, INK2); y += 190
    for head, sub, m, w in (('Jobs lost', 'November 2007 to November 2008', LOST_M, LOST_W), ('New jobs from his plan', 'forecast for the end of 2010', NEW_M, NEW_W)):
        b = c.t(L, y, head, 124, INK, 700); c.t(b[2] + 45, y + 42, sub, 80, MUTE); y += 180; h = 380; x = L + (R - L) * m / 100
        c.d.rectangle([L, y, x - 8, y + h], fill=ACC); c.d.rectangle([x + 8, y, R, y + h], fill=GREY)
        c.t(L + 50, y + h / 2, f'Men {m:.0f}%', 190, '#ffffff', 700, 'lm'); 
        if w > 30: c.t(R - 40, y + h / 2, f'Women {w:.0f}%', 170, '#ffffff', 700, 'rm')
        else: c.t(R - 40, y + 112, 'Women', 120, '#ffffff', 700, 'rm'); c.t(R - 40, y + 252, f'{w:.0f}%', 170, '#ffffff', 700, 'rm')
        y += h + 120
    c.t(L, y, 'Two months after the report, Obama founded the', 100, INK, 600); y += 125
    c.t(L, y, 'White House Council on Women and Girls.', 100, ACCT, 700); y += 190
    c.foot(y, ['Payroll jobs. A model plan, before the law. Shares are rounded, "roughly" in the report;', "men's are 100 minus women's. Source: Romer and Bernstein, January 9, 2009, page 9."]); c.save('CARD.png')
MARK = {'A': [('male', 'workers'), ('suffer', 'disproportionately')], 'B': [('likely', '42%')], 'C': [('women', '20%'), ('could', 'reflect'), ('skews', 'women,')]}
def card2():
    c = Card(); y = c.head("Page 9 of the jobs report, January 9, 2009", ["Obama's economists wrote it down:", 'recessions hit men harder']); src = Image.open(ROOT + '/build/page_9_of_the_report.png').convert('L').point(lambda v: 255 if v > 225 else v); S = .80; gap, lead = 42, 168
    for p in 'ABC':
        ws = [r for r in tsv('page_9_words') if r['passage'] == p]; on = set()
        for a, b in MARK[p]:
            i = max(n for n, r in enumerate(ws) if r['word'] == a and any(q['word'] == b for q in ws[n:])) if (p, a) != ('C', 'women') else next(n for n, r in enumerate(ws) if r['word'] == a)
            j = next(n for n in range(i, len(ws)) if ws[n]['word'] == b); on |= set(range(i, j + 1))
        x = L; y += 40; prev = None
        for n, r in enumerate(ws):
            q = [int(r[k]) for k in ('left', 'top', 'right', 'bottom')]; im = src.crop((q[0] - 4, q[1], q[2] + 4, q[3])); im = im.resize((round(im.width * S), round(im.height * S)), Image.LANCZOS)
            wide = im.width + (src.crop(tuple(int(ws[n + 1][k]) for k in ('left', 'top', 'right', 'bottom'))).width * S if r['word'] == 'less-' else 0)
            if x + wide > R: x = L; y += lead; prev = None
            if n in on: c.d.rectangle([(x if prev is None or n - 1 not in on else prev) - (8 if prev is None or n - 1 not in on else 0), y - 4, x + im.width + 8, y + im.height + 2], fill='#f6c9a8')
            box = (x, y); back = c.i.crop((x, y, x + im.width, y + im.height)); c.i.paste(ImageChops.multiply(back, Image.merge('RGB', (im,) * 3)), box); prev = x + im.width; x = prev + (0 if r['word'] == 'less-' else gap)
        y += lead + 30
        if p != 'C': c.d.rectangle([L, y, R, y + 2], fill=LINE)
    y += 20
    c.foot(y, ["The page's own print, set in shorter lines; the marks are ours. By the same forecast", 'men would still get about 58% of the new jobs. Source: Romer and Bernstein, page 9.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
