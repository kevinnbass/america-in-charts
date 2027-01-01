#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PA, OWN
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffdf5d'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 75
    def marked(s, y, text, marks, size, x0, x1=R):
        """sets a passage and lays yellow behind the words in marks"""
        f = font('n', size, 500); sp = s.d.textlength(' ', font=f); hot = [False] * len(text)
        for m in marks: a = text.index(m); hot[a:a + len(m)] = [True] * len(m)
        lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            n = s.d.textlength(w, font=f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot[p + (w[0] in '"(')])); x += n + sp; p += len(w) + 1
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 8, y, x + n + (sp if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=YEL)
            for x, w, n, h in l: s.d.text((x, y), w, font=f, fill=INK)
            y += int(size * 1.24)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.head('IRS guide to income, for 2025 tax returns, page 36', ['The IRS tells thieves to', 'report their loot as income'])
    # the passage itself, cut out of page 36; the picture starts at point 36, 361 of the page, 800 dots an inch
    p = Image.open(f'{ROOT}/sources/p525_2025_p36_stolen_property.png').convert('RGB'); k = (R - L) / p.width; p = p.resize((R - L, round(p.height * k)), Image.LANCZOS)
    q = lambda x, yy: ((x - 36) * 800 / 72 * k, (yy - 361) * 800 / 72 * k); m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
    for x0, x1, top in ((110, 210.8, 364.6), (41.2, 210.8, 374.1), (41.2, 82.2, 383.6)): d.rectangle([*q(x0, top), *q(x1, top + 9.5)], fill=YEL)
    p = ImageChops.multiply(p, m); c.i.paste(p, (L, y)); c.d.rectangle([L, y, R, y + p.height], outline='#bdb7aa', width=4); y += p.height + 30
    c.t(L, y, 'FMV = fair market value, what it would sell for', 84, INK2); y += 190
    b = c.t(L - 10, y + 400, str(len(OWN)), 520, ACCT, 700, a='ls'); x = b[2] + 90
    c.t(x, y + 20, 'yearly editions in a row have', 128, INK, 650); c.t(x, y + 172, 'an entry for thieves', 128, INK, 650); c.t(x, y + 328, f'for {OWN[0]} to {OWN[-1]} tax returns', 96, INK2); y += 530
    c.foot(y, ['Counted in all 31 editions for 1995 to 2025. The first nine name "stolen or embezzled', 'funds" as illegal income. It is a rule on income; it gives no number of who obeys.', 'Source: Internal Revenue Service, Publication 525, February 25, 2026.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('IRS guide to income, for 2025 tax returns', ['The IRS wants bribes and drug', 'money on the tax return, too'])
    for k, h, marks in (('bribes', 'Bribes', ['include it in your income']), ('illegal', 'Illegal activities', ['money from dealing illegal drugs, must be included in your income']), ('found', 'Found property', ["it's taxable to you"])):
        r = PA[k]; w = r['words']; w = w[:w.index(' on Schedule 1')] + ' ...' if k == 'illegal' else w; top = y
        c.t(L + 75, y, f'{h}, page {r["page"]}', 92, INK2); y = c.marked(y + 130, '"' + w + '"', marks, 150 if k == 'bribes' else 128, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 10], fill=ACC); y += 75
    c.foot(y + 5, ['FMV = fair market value. The guide gives the rule, not how many follow it.', 'In 1961 the Supreme Court ruled that embezzled money is income.', 'Sources: Internal Revenue Service, Publication 525, February 25, 2026;', 'James v. United States, 366 U.S. 213.'], 'CARD_2.png')
card1(); card2()
