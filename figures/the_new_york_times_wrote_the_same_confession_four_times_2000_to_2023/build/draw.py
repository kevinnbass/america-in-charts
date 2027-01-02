#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/cases.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CASES, days
from datetime import date
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def day(s): d = date.fromisoformat(s); return f'{d:%B} {d.day}, {d.year}'
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b[2]
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 80
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 72, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def one():
    c = Card(); y = c.title(75, ['The New York Times wrote the', 'same confession four times'], 236); x0 = 690; axis = 575
    marks = []
    for k in CASES:
        marks.append(y + 75); c.t(L, y - 2, k['note'][:4], 130, INK, 700)
        c.t(x0, y + 10, 'It had believed ' + k['whom_it_had_believed'] + '.', 92, INK2)
        y = c.marked(y + 140, '"' + k['card_line'] + '"', k['marked'], 146, x0) + 75
    c.d.rectangle([axis - 5, marks[0], axis + 5, marks[-1]], fill=ACC)
    for m in marks: c.d.ellipse([axis - 34, m - 34, axis + 34, m + 34], fill=ACC)
    c.foot(y, ['The newspaper\'s own notes on four of its stories, chosen for this card.', '2004: the sentence is about one story, of December 20, 2001.', 'Source: The New York Times, September 26, 2000; May 26, 2004;', 'December 18, 2020; October 23, 2023.'], 'CARD.png')
def two():
    c = Card(); y = c.title(75, ['The claim came first. The', 'confession took up to 953 days.'], 236)
    c.t(L, y - 15, 'Days from the story to the note of The New York Times', 96, INK2); y += 190; full = R - L - 420; most = max(map(days, CASES))
    names = {'Los Alamos': 'The FBI case at Los Alamos', 'Iraq': "The Iraqi defector's weapons sites", 'Caliphate': 'The podcast "Caliphate"', 'Gaza hospital': 'The hospital in Gaza'}
    for k in CASES:
        c.t(L, y, names[k['case']], 100, INK, 650); c.t(L, y + 125, day(k['printed']) + ' to ' + day(k['note']), 78, MUTE); y += 250
        n = days(k); w = full * n / most; c.d.rectangle([L, y, L + w, y + 170], fill=ACC); c.t(L + w + 35, y + 2, str(n), 136, ACCT, 700); y += 270
    c.foot(y + 10, ['Counted from the two dates in each row. The podcast: from the episode', "that Canada's Parliament spoke of on May 11, 2018, to the note.", 'Sources: Court of Appeals; White House; House of Commons of Canada;', 'NPR; notes of The New York Times.'], 'CARD_2.png')
if __name__ == '__main__': one(); two()
