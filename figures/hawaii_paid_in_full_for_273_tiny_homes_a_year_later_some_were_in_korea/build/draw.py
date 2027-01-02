#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, v, tsv
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, GREY, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#bdb7aa', '#ffe14d'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.head("Hawaii's homelessness emergency", ['Hawaii paid in full. A year later,', 'some homes were in Korea.']) + 10
    b = c.t(L - 12, y, str(v('homes')), 560, ACCT, 700); x = b[2] + 90; m = (b[1] + b[3]) // 2
    for j, l in enumerate(('tiny homes, paid in full', 'on October 11, 2024')): c.t(x, m - 125 + 125 * j, l, 112, INK, 700, 'lm')
    c.t(x, m + 125, f"${v('contract') / 1e6:.1f} million of public money", 92, INK2, 400, 'lm')
    y = b[3] + 105; c.t(L, y, "A year later, the state auditor asked the official in charge:", 88, INK, 650); y += 140
    p = Image.open(f'{ROOT}/sources/audit_page_26_passage.png').convert('RGB'); bg = p.getpixel((5, 5)); m = Image.new('L', p.size, 0); d = ImageDraw.Draw(m)
    for r in tsv('sources/marked_words'): d.rectangle([int(r['x0']) - 10, int(r['y0']), int(r['x1']) + 10, int(r['y1'])], fill=255)
    white = Image.merge('RGB', [q.point(lambda z, g=g: min(255, round(z * 255 / g))) for q, g in zip(p.split(), bg)]); hot = ImageChops.multiply(white, Image.new('RGB', p.size, YELLOW))
    c.d.rectangle([L, y, R, y + p.height + 60], fill=bg); c.i.paste(Image.composite(hot, p, m), (L, y + 30)); y += p.height + 60 + 60
    c.foot(y, ["SOHHS is the state's office on homelessness. HomeAid is the nonprofit that was paid.", "The report doesn't say how many homes were in Korea, where they were shipped from.", 'Source: Hawaii Office of the Auditor, Report No. 26-11, October 2026, page 26.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('The 273 tiny homes', ['Hawaii paid over $726,000 more than', 'its contractor said it spent']) + 110; full = R - L - 40
    for l, k, n, col, tc in (('Paid by the state in October 2024', 'contract', f"${v('contract') / 1e6:.2f} million", ACCT, PAPER), ("Costs in the contractor's own final report", 'reported_cost', f"about ${v('reported_cost') / 1e6:.2f} million", GREY, INK)):
        c.t(L, y, l, 104, INK, 700); y += 150; x = L + full * v(k) / v('contract'); c.d.rectangle([L, y, x, y + 300], fill=col); c.t(x - 50, y + 150, n, 180, tc, 700, 'rm'); y += 400
    y += 10; c.t(L, y, "The auditor on the state's files:", 92, INK2); y += 135; c.d.rectangle([L, y + 8, L + 16, y + 400], fill=ACCT)
    for l in ('"SOHHS\'s records contain no evidence', 'of any repayment or credit of', 'that amount from HomeAid."'): c.t(L + 75, y, l, 118, INK, 500, k='n'); y += 138
    y += 70
    c.foot(y, ["SOHHS is the state's office on homelessness. HomeAid is the nonprofit that was paid.", 'The office says it will recover amounts that it finds were not owed.', 'Source: Hawaii Office of the Auditor, Report No. 26-11, October 2026, pages 6, 26 and 64.'], 'CARD_2.png')
card1(); card2()
