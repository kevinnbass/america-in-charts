#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources.tsv and sources/quotations.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, title
from PIL import Image, ImageDraw, ImageFont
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
        return y + 70
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, text, mark, size):
        top = y; y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in lines: s.t(L, y, l, 72, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def one():
    c = Card(); q = lambda n: '"' + words(n) + '"'
    y = c.title(75, ["The Times didn't report its", "own publisher's A.I. speech"], 236)
    c.t(L, y, 'What the publisher said', 120, ACCT, 700); y += 155
    c.t(L, y, 'A.G. Sulzberger, The New York Times. Marseille, June 1, 2026', 90, INK2, 500); y += 145
    y = c.said(y, q(1), 'unwilling to pay for the high-quality journalism it uses', 168) + 95
    c.t(L, y, 'What his newspaper reported of it', 120, ACCT, 700); y += 155
    c.t(L, y, 'Mark Hertsgaard, The New Republic, June 20, 2026', 90, INK2, 500); y += 145
    y = c.said(y, q(2), "didn't report on the speech.", 210) + 75
    c.foot(y, ["From the prepared text. It also names OpenAI, Meta, Microsoft, Perplexity and others.", "The Times did print what others accused Anthropic of (second card).", "Sources: The New York Times Company, press page; The New Republic."], 'CARD.png')
def two():
    c = Card(); y = c.title(75, ["The Times printed other people's", "charges against Anthropic"], 236)
    rows = [('June 4, 2025', 'News', title('nyt_reddit'), 0), ('September 5, 2025', 'News', title('nyt_authors'), 0),
            ('June 1, 2026', "Its own publisher's speech in Marseille", words(2), 1), ('August 24, 2026', 'Opinion, by an author who had sued', title('nyt_essay'), 0)]
    for d, kind, txt, hot in rows:
        c.t(L, y, d, 104, ACCT, 700); c.t(L + c.d.textlength(d, font=font('i', 104, 700)) + 45, y + 14, kind, 84, INK2); y += 150
        y = c.said(y, '"' + txt + '"', txt if hot else None, 138)
        if hot: c.t(L + 75, y, 'Mark Hertsgaard, The New Republic, June 20, 2026', 76, INK2); y += 100
        elif d.startswith('August'): c.t(L + 75, y, 'The essay says that the company "' + words(6) + '".', 76, INK2); y += 100
        y += 65
    c.foot(y, ['Three pieces that the Times printed, not a full list. Headlines word for word.', 'Anthropic said that it disagreed with Reddit\'s claims. It settled with the authors.', 'Sources: The New York Times; The New Republic; Press Gazette.'], 'CARD_2.png')
if __name__ == '__main__': one(); two()
