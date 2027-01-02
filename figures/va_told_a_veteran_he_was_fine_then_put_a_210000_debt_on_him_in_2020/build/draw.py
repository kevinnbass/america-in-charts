#!/usr/bin/env python3
"""Draws CARD.png (the memo's own title, cut out of its first page) and CARD_2.png (what the VA told him, year by year) from sources/ (Python 3 and Pillow)."""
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
    def __init__(s): s.i = Image.new('RGB', (W, 3900), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def marked(s, y, text, marks, size, x0, x1=R):
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]
        f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p + (w[0] == '"') < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .1, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.06], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in lines: s.t(L, y, l, 70, MUTE); y += 86
        return y
    def save(s, y, name):
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
# the crop: points 176 to 522 across and 338 to 558 down on page 1, 8 pixels a point; the marked words in points
X0, Y0, PX = 176, 338, 8
MARKS = [(330.5, 340, 460.5, 376), (182, 384, 516.5, 420)]
def crop():
    i = Image.open(f'{ROOT}/sources/memo_title_page_1.png').convert('RGB'); m = Image.new('RGB', i.size, 'white'); d = ImageDraw.Draw(m)
    for a, b, c, e in MARKS: d.rectangle([(a - X0) * PX, (b - Y0) * PX, (c - X0) * PX, (e - Y0) * PX], fill=MARK)
    return ImageChops.multiply(i, m)
def card():
    c = Card(); y = c.title(75, ['The VA tried to make a veteran', 'pay for its own mistakes'], 250)
    c.t(L, y, "The title of its inspector general's memo, November 4, 2021", 92, INK, 650); y += 135
    i = crop(); w = 2300; h = round(i.height * w / i.width); i = i.resize((w, h), Image.LANCZOS)
    c.d.rectangle([L, y, R, y + h + 20], fill='white', outline='#cfc9bb', width=4); c.i.paste(i, (L + 130, y + 10)); y += h + 85
    c.t(L, y, 'The memo on the letter he got, dated October 20, 2020', 92, INK, 650); y += 135
    top = y; y = c.marked(y, '"' + words(15) + '"', ['would be waived', 'would not be responsible'], 122, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 45
    y = c.foot(y, ['Debt created October 19, 2020. Erased April 30, 2021, after the inspector stepped in.', 'One case. Source: VA Office of Inspector General, memo 21-02447-05, pp. 1 and 5.'])
    c.save(y, 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['Year after year, the VA told', 'a veteran he was fine'], 250)
    def row(y, year, who, text, hot=False, last=False):
        c.t(L, y - 18, year, 150, ACCT if hot else INK, 700); c.t(L + 560, y, who, 82, INK2, 600); z = y + 110
        z = c.marked(z, text, [text] if hot else [], 118, L + 560); c.d.rectangle([L, z + 22, R, z + 25], fill=LINE) if not last else None; return z + 62
    y = row(y, '2014', 'VA office in St. Petersburg, to a member of Congress', 'He has the 100 percent rating.')
    y = row(y, '2017', 'Atlanta and Waco', "He won't be responsible for any overpayment.")
    y = row(y, '2019', 'Winston-Salem', 'Any debt will be waived.')
    y = row(y, '2020', 'Houston, April and July', 'Any debt will be waived.')
    y = row(y, '2020', 'Louisville, October 19', 'A debt of almost $210,000', True)
    y = row(y, '2020', 'Louisville, letter of October 20', 'The overpayment will be waived.')
    y = row(y, '2021', "The VA's plan, found in April", 'Keep his whole monthly check, over $1,100, until the debt is paid', True, True)
    y = c.foot(y - 30, ['In short form, not word for word. The debt was erased on April 30, 2021, after the', 'inspector general stepped in. One case. Source: VA Office of Inspector General,', 'memo 21-02447-05, November 4, 2021, pp. 1 and 5.'])
    c.save(y, 'CARD_2.png')
card(); card2()
