#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, AFTER, SCORE
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe16b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 75
    def passage(s, y, label, text, marks, size):
        """the words of the report, the key words marked in yellow"""
        s.t(L, y, label, 84, INK2, 600); y += 135; top = y; x0 = L + 75; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f)
        text = '"' + text.replace('\u2019', "'").replace('\u201c', '\u2018').replace('\u201d', '\u2019') + '"'; spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = next((i for i, (a, b) in enumerate(spans) if a < p + len(w) and p < b), None); p += len(w) + 1; n = s.d.textlength(w, font=f if hot is None else g)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot is not None: s.d.rectangle([x - 10, y + size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] == hot else 10), y + size * 1.12], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=f if hot is None else g, fill=INK)
            y += int(size * 1.3)
        s.d.rectangle([L, top + 8, L + 18, y - 10], fill=ACC); return y + 75
    def big(s, y, num, size, l1, l2):
        b = s.t(L - 8, y + size, num, size, ACCT, 700, a='ls'); x = b[2] + 75; m = (b[1] + b[3]) // 2
        s.t(x, m - 18, l1, 124, INK, 650, a='ls'); s.t(x, m + 112, l2, 92, INK2, 400, a='ls'); return b[3] + 95
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.head('Balfour Beatty Communities (BBC), 2013 to 2022', ["A military landlord destroyed tenants'", 'comment cards and kept the keys'])
    y = c.passage(y, 'U.S. Justice Department, December 22, 2021:', words('cards'), ['destroyed and falsified resident comment cards', 'performance incentive fees which BBC had not earned.'], 130)
    y = c.big(y, str(AFTER), 480, 'bases where it still ran housing', 'with the military, four months after its guilty plea')
    c.foot(y, ["The release doesn't say how many cards, or on which bases. The company said the", 'wrongdoing was "completely contrary to the way we expect our people to behave".', 'Sources: Justice Department; company testimony to the Senate, April 26, 2022.'], 'CARD.png')
def card_2():
    c = Card(); y = c.head('Fort Gordon, Georgia, October 2021 to February 2022', ['One family reported mold. Its landlord', 'logged plumbing and painting'])
    y = c.passage(y, 'Senate report on Balfour Beatty Communities, April 26, 2022, p. 39:', words('logged'), ['did not log any of these requests into Yardi as mold-related.', '\u2018plumbing\u2019 and \u2018painting\u2019 issues.'], 138)
    y = c.big(y, SCORE, 385, 'out of 5 for repairs', "was Fort Gordon's average, the company said")
    c.foot(y, ['Yardi is the repair log. This is one of nine families in the report. The company\'s answer', 'speaks of "individual work order errors".', "The score is from an outside firm's surveys, January 1, 2021 to April 25, 2022.", 'Sources: Senate staff report, pp. 9 and 39; company testimony, April 26, 2022, p. 4.'], 'CARD_2.png')
card(); card_2()
