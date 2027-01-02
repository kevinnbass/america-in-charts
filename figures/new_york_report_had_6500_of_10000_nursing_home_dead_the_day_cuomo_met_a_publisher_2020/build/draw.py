#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, DRAFT, PUBLISHED, LEFT_OUT, GUARANTEED, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa', '#ffe08a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, marks, size):
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; lines = [[]]; x = L + 75; p = 0
        for w in text.split(' '):
            hot = any(a <= p < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = L + 75
            lines[-1].append((x, w, n, hot)); x += n + sp
        top = y
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.3)
        s.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        h = y + 40; assert h <= 1.25 * W, h; s.i.crop((0, 0, W, h)).save(f'{ROOT}/{n}', optimize=True); print(n, h)
def card1():
    c = Card(); y = c.head('New York, July 6, 2020', ['Thousands of dead were left out.', 'Cuomo was selling a book.'], ["Nursing home residents dead of COVID-19, in the state's own report"]) + 70
    full = R - L
    for lab, v, col, tc in (('In the draft', DRAFT, GREY, INK), ('In the report published on July 6', PUBLISHED, ACCT, PAPER)):
        c.t(L, y, lab, 104, INK, 700); y += 150; x = L + full * v / DRAFT
        c.d.rectangle([L, y, x, y + 300], fill=col); c.t(L + 55, y + 150, f'about {v:,}', 190, tc, 700, 'lm')
        if v == PUBLISHED:
            for k in range(int(x) + 14, R, 44): c.d.rectangle([k, y, min(k + 22, R), y + 5], fill=ACC); c.d.rectangle([k, y + 295, min(k + 22, R), y + 300], fill=ACC)
            c.d.rectangle([R - 5, y, R, y + 300], fill=ACC); m = (x + R) / 2; c.t(m, y + 120, f'about {LEFT_OUT:,}', 128, ACCT, 700, 'mm'); c.t(m, y + 218, 'left out', 92, ACCT, 600, 'mm')
        y += 400
    y += 20; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 60
    c.t(L, y, 'The same day, Governor Cuomo met with a publisher', 100, INK, 600); y += 128
    c.t(L, y, 'about his book on leadership. The contract guaranteed him', 100, INK, 600); y += 150
    c.t(L - 10, y, f'${GUARANTEED} million', 380, ACCT, 700); y += 500
    c.foot(y, ['Left out: residents who died after a move, such as to a hospital. The label said "only in', 'NH facilities". The investigators don\'t say that the count was cut for the book.', 'Source: Davis Polk, report to the State Assembly, Nov. 22, 2021. Not a court ruling.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('New York, summer 2020', ["Witnesses: The official on Cuomo's", 'book decided which dead to count'], ["From the investigators' report to the New York State Assembly, page 40:"]) + 60
    y = c.marked(y, '"' + words('same_official') + '"', ['the same senior Executive Chamber official', 'key point person for the Book', 'made the decision that only in-facility deaths'], 178) + 70
    for a, b in (('Executive Chamber', "the governor's office"), ('The Book', "Cuomo's book on leadership in the pandemic"), ('In-facility deaths', 'residents who died inside the nursing home'), ('DOH Report', "the Health Department's report of July 6, 2020")): c.t(L, y, a, 80, INK, 700); c.t(L + 850, y, b, 80, INK2); y += 112
    y += 50
    c.foot(y, ['Witnesses also gave reasons: deaths outside the homes were harder to verify, and the', 'higher number "would have distracted from the overall message". Not a court ruling.', 'Source: Davis Polk, "Impeachment Investigation Report", November 22, 2021, p. 40.'], 'CARD_2.png')
card1(); card2()
