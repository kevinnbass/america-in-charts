#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, DAT
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 65
    def marked(s, y, text, marks, size, x0, x1=R):
        f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]
        for w in text.split(' '):
            hot = any(a <= p + (w[0] == '"') < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, text, marks, size):
        top = y; y = s.marked(y, text, marks, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
    def between(s, y, m):
        f = font('i', 104, 700); n = s.d.textlength(m, font=f); x = (W - n) / 2
        s.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); s.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); s.t(x, y, m, 104, ACCT, 700); return y + 180
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        rows = ['']; f = font('i', 68)
        for w in ' '.join(lines).split(' '):
            if s.d.textlength((rows[-1] + ' ' + w).strip(), font=f) > R - L: rows.append('')
            rows[-1] = (rows[-1] + ' ' + w).strip()
        for l in rows: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.title(75, ['This 1977 bill would have put', 'gene science on a leash'], 236)
    c.t(L, y, 'S. 1217, introduced in the Senate on April 1, 1977', 96, INK, 650); y += 145
    g = Image.open(f'{ROOT}/sources/senate_bill_1217_section_3_hearing_page_11.png').convert('L')
    k = (R - L - 40) / g.width; g = g.resize((int(g.width * k), int(g.height * k)), Image.LANCZOS).convert('RGB'); m = Image.new('RGB', g.size, 'white'); d = ImageDraw.Draw(m)
    for a, b, e, h in ((1706, 150, 1784, 212), (176, 274, 1786, 346), (180, 400, 774, 464), (1482, 764, 1789, 834), (302, 890, 962, 958)): d.rectangle([a * k, b * k, e * k, h * k], fill=MARK)
    g = ImageChops.multiply(g, m); c.d.rectangle([L, y, L + g.width + 40, y + g.height + 40], fill='white', outline=LINE, width=4); c.i.paste(g, (L + 20, y + 20)); y += g.height + 90
    y = c.between(y, 'Five years later')
    c.t(L, y, 'The FDA on human insulin made by bacteria', 96, INK, 650); y += 155
    y = c.said(y, '"' + words('the approval').replace(', after only 5 months of review,', '') .replace('On October 28, 1982 the', 'On October 28, 1982, [...] the') + '"', ['the first approved medical product of any kind that derived from this technology'.replace('the first', 'first')], 112) + 15
    c.foot(y, ['Recombinant DNA: spliced genes. The bill never reached the floor. The health secretary could exempt work without', 'significant risk. Sources: Senate hearing on S. 1217, April 6, 1977, page 11; FDA, "100 Years of Insulin".'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['Cambridge halted gene experiments in 1976.', 'Gene splicing became medicine in 1982.'], 236) + 10
    M = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    rows = [d for d in DAT if d['month'] not in ('1975-02', '1977-02')]; x = 1010; top = y
    hot = {'1976-07', '1982-10'}; pos = []
    for d in rows:
        h = d['month'] in hot; f = font('i', 108, 700 if h else 500); ls = ['']
        for w in d['what'].split(' '):
            if c.d.textlength((ls[-1] + ' ' + w).strip(), font=f) > R - x - 110: ls.append('')
            ls[-1] = (ls[-1] + ' ' + w).strip()
        c.t(L, y, M[int(d['month'][5:]) - 1] + ' ' + d['month'][:4], 92, ACCT if h else INK2, 700 if h else 500); pos.append((y + 62, h))
        for l in ls: c.t(x + 110, y - 8, l, 108, ACCT if h else INK, 700 if h else 500); y += 136
        y += 92
    c.d.rectangle([x - 5, pos[0][0], x + 5, pos[-1][0]], fill=LINE)
    for p, h in pos: r = 34 if h else 24; c.d.ellipse([x - r, p - r, x + r, p + r], fill=ACC if h else MUTE)
    c.foot(y - 10, ['The stop was for the riskier class of experiments and ended in February 1977. The Senate bill never reached the floor.', 'Sources: Science History Institute; Congressional Research Service, 1982; The Harvard Crimson; Senate hearing on S. 1217; FDA.'], 'CARD_2.png')
card(); card2()
