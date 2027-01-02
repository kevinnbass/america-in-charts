#!/usr/bin/env python3
"""Draws CARD.png from the words cut out of the released diary and CARD_2.png from sources/letters.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LETTERS, tsv, with_malaise
from datetime import date
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#e6e2d8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 60
    def scan(s, y, part, marks, h, pitch, tail=''):
        """the words of the scan in their order, only the line breaks are new; a grey field stands for a name"""
        img = Image.open(f'{ROOT}/sources/diary_words.png').convert('L'); z = h / img.height; top = y; x = x0 = L + 75; gap = int(h * .23); g = font('i', int(h * .56), 500); row = []
        words = [r for r in tsv('sources/diary_words') if r['part'] == part]; hot = set()
        for m in marks:
            n = m.split(); at = [i for i in range(len(words)) if [w['word'] for w in words[i:i + len(n)]] == n]; hot |= {i for a in at for i in range(a, a + len(n))}; assert at, m
        for i, r in enumerate(words):
            c = None if r['kind'] == 'office' else img.crop((int(r['x']), 0, int(r['x']) + int(r['width']), img.height)).resize((int(int(r['width']) * z), h), Image.LANCZOS)
            n = int(s.d.textlength(r['word'], font=g)) + 50 if c is None else c.width
            if x + n > R: x = x0; y += pitch
            row.append((x, y, n, c, r, i)); x += n + gap
        for j, (x, y, n, c, r, i) in enumerate(row):
            if i in hot: e = x + n + gap + 1 if i + 1 in hot and j + 1 < len(row) and row[j + 1][1] == y else x + n + 10; s.d.rectangle([x - 10, y - 4, e, y + h + 4], fill=MARK)
        for x, y, n, c, r, i in row:
            if c is None: s.d.rounded_rectangle([x, y + int(h * .1), x + n, y + int(h * .95)], 18, fill=GREY); s.d.text((x + 25, y + h * .53), r['word'], font=g, fill=INK2, anchor='lm')
            else: b = (x, y, x + c.width, y + h); s.i.paste(ImageChops.multiply(s.i.crop(b), c.convert('RGB')), b)
        if tail: s.t(x + n + 20, y + h * .1, tail, int(h * .7), INK2)
        y += pitch; s.d.rectangle([L, top, L + 16, y - 20], fill=ACC); return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in src: s.t(L, y, l, 70, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.title(75, ["Biden's White House didn't like", 'his own word for feeling sick'], 236)
    c.t(L, y, "Anthony Fauci's diary, July 23, 2022", 100, INK, 650); y += 130
    c.t(L, y, "What Biden's doctor told him on the phone about the COVID coordinator", 78, INK2); y += 140
    y = c.scan(y, 'A', ['really trying to manipulate'], 172, 212, '...') + 55
    y = c.scan(y, 'B', ['“malaise”', 'exact word the president used', 'Jimmy Carter'], 172, 212, '...') + 45
    n = f'{len(with_malaise())} of {len(LETTERS)}'; b = c.t(L, y, n, 230, ACCT, 700); x = b[2] + 60
    c.t(x, y + 42, "public letters by Biden's doctor on that illness", 88, INK, 600); c.t(x, y + 152, 'have the word "malaise"', 88, INK, 600); y += 310
    c.foot(y, ["Words cut out of the released page, line breaks ours, two names replaced by offices.", "Fauci writes what the doctor told him. Source: diary, PDF p. 985, released by Senator", "Rand Paul, July 24, 2026; 16 letters, July 21 to August 7, 2022."], 'CARD.png')
def card_2():
    c = Card(); y = c.title(75, ["Biden's doctor wrote 16 letters.", 'None says "malaise"'], 236)
    c.t(L, y, "His letters to the public on Biden's COVID, July 21 to August 7, 2022", 78, INK2); y += 135
    H = ('fatigue', '99.4°F', 'body aches'); f = font('n', 90, 500); g = font('n', 90, 700)
    for r in LETTERS:
        c.d.rectangle([L, y - 12, R, y - 10], fill=LINE); d = date.fromisoformat(r['day']); c.t(L, y + 12, f'{d:%b} {d.day}', 80, INK2, 600); x = L + 330; t = r['short']; z = 90
        while c.d.textlength('"' + t + '"', font=font('n', z, 560)) > R - x: z -= 2
        f, g = font('n', z, 500), font('n', z, 700); t = '"' + t.replace('"', "'") + '"'; yy = y + 8 + (90 - z) // 2
        while t:
            at = min([(t.find(h), h) for h in H if h in t], default=(len(t), '')); a = t[:at[0]]; c.d.text((x, yy), a, font=f, fill=INK); x += c.d.textlength(a, font=f)
            if at[1]: n = c.d.textlength(at[1], font=g); c.d.rectangle([x - 6, yy, x + n + 6, yy + z * 1.12], fill=MARK); c.d.text((x, yy), at[1], font=g, fill=INK); x += n
            t = t[at[0] + len(at[1]):]
        assert x <= R + 10, (r['day'], x); y += 138
    y += 20; c.foot(y, ["Yellow: \"fatigue\", and the two things that the White House wanted out, by Anthony", "Fauci's diary. The test was positive again on July 30 and negative on August 6.", "Source: the 16 letters, July 21 to August 7, 2022, archived White House website."], 'CARD_2.png')
card(); card_2()
