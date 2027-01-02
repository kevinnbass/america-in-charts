#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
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
    def crop(s, y, name, k, marks=(), x=L):
        g = Image.open(f'{ROOT}/sources/{name}.png').convert('L'); g = g.point(lambda v: max(0, min(255, int((v - 40) * 255 / 135))))
        g = g.resize((int(g.width * k), int(g.height * k)), Image.LANCZOS).convert('RGB'); m = Image.new('RGB', g.size, 'white'); d = ImageDraw.Draw(m)
        for a, b, e, h in marks: d.rectangle([a * k, b * k, e * k, h * k], fill=MARK)
        g = ImageChops.multiply(g, m); s.d.rectangle([x, y, x + g.width + 40, y + g.height + 30], fill='white', outline=LINE, width=4); s.i.paste(g, (x + 20, y + 15)); return y + g.height + 30
def card():
    c = Card(); y = c.title(75, ['Washington put encryption', 'on its weapons list,', 'beside tanks and missiles'], 236)
    c.t(L, y, 'State Department, United States Munitions List, July 22, 1993', 88, INK, 650); y += 135
    k = 2.55
    y = c.crop(y, 'munitions_list_1993_category_4_heading', k) + 28
    y = c.crop(y, 'munitions_list_1993_category_7_heading', k) + 28
    k = (R - L - 40) / 698
    y = c.crop(y, 'munitions_list_1993_category_13_b_1', k, ((102, 142, 326, 177), (256, 251, 682, 285), (20, 287, 680, 322))) + 40
    c.t(L, y - 25, '10 years', 300, ACCT, 700); x = L + c.d.textlength('10 years', font=font('i', 300, 700)) + 75
    c.t(x, y + 45, 'in prison was the most you could get for', 74, INK, 650); c.t(x, y + 135, 'sending it abroad without a license', 74, INK, 650); c.t(x, y + 225, 'on purpose.', 74, INK, 650); y += 365
    c.foot(y, ['Encryption is math that keeps a message secret. Cash machines and some other uses were exempt. Most of it moved to', 'the Commerce Department in 1996. Sources: Federal Register, pages 39287, 39288 and 39290; 22 U.S. Code 2778.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['The book was free to go.', "The same code on disk wasn't."], 236)
    c.t(L, y, 'The State Department on one piece of encryption code, 1994', 92, INK, 650); y += 200
    c.t(L, y, 'Printed in a book', 150, ACCT, 700); y += 215
    y = c.said(y, '"' + words('karn', 'the book') + '"', ['not subject to the jurisdiction of the Department of State'], 138) + 20
    c.t(L + 75, y, 'The court, on the answer of March 2, 1994', 78, INK2); y += 210
    c.t(L, y, 'Saved on a disk', 150, ACCT, 700); y += 215
    y = c.said(y, 'The disk "' + words('karn', 'the disk') + '"', ['defense article'], 138) + 20
    c.t(L + 75, y, 'The department, quoted by the court', 78, INK2); y += 190
    c.foot(y, ['The ITAR are the rules for exporting weapons. The programmer who had asked about both sued. The judge ruled for the', 'government on March 22, 1996. Source: Karn v. Department of State, U.S. District Court, District of Columbia.'], 'CARD_2.png')
card(); card2()
