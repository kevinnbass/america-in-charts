#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, T
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe45c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def clip(page, box, turn, width, marks):
    """the words cut out of the scan of the page: turned straight, enlarged, the marked part in yellow; box and marks in pixels of the scan"""
    a = Image.open(f'{ROOT}/sources/hhs_inspector_general_1988_page_{page}.png').convert('L').rotate(turn, Image.BICUBIC, center=(box[0], box[1]), fillcolor=255).crop(box)
    k = width / a.width; a = a.resize((width, round(a.height * k)), Image.BICUBIC).filter(ImageFilter.GaussianBlur(k * .55)).point(lambda v: max(0, min(255, (v - 105) * 5)))
    c = Image.new('RGB', a.size, '#ffffff'); d = ImageDraw.Draw(c)
    for m in marks: d.rectangle([(m[0] - box[0]) * k, (m[1] - box[1]) * k, (m[2] - box[0]) * k, (m[3] - box[1]) * k], fill=MARK)
    a = ImageChops.multiply(c, Image.merge('RGB', (a, a, a))); b = Image.new('RGB', (a.width, a.height + 60), '#ffffff'); b.paste(a, (0, 30)); return b
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def put(s, im, x, y): s.d.rectangle([x - 6, y - 6, x + im.width + 5, y + im.height + 5], fill=GREY); s.i.paste(im, (x, y)); return y + im.height + 6
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    care, back = T[0][2019] / 1e6, T[1][2019] / 1e6; c = Card(3750)
    y = c.head('United States, fiscal 2019', ['Medicaid billed the dead. It got', 'back half a cent per dollar.'], [])
    y = c.put(clip('44', (628, 360, 1314, 391), .45, R - L, [(988, 360, 1303, 391)]), L, y + 40)
    c.t(L, y + 28, "What Michigan's lawmakers called a state bill for this, federal report, 1988", 76, INK2); y += 250
    c.t(L, y, 'Medicaid paid for long-term care', 96, INK, 600); y += 140
    c.d.rectangle([L, y, R, y + 480], fill=GREY); c.t(L + 70, y + 240, f'${care:.0f} billion', 300, INK, 700, 'lm'); y += 480 + 110
    c.t(L, y, 'The states got back from the estates of the dead', 96, INK, 600); y += 140
    w = (R - L) * back / care; c.d.rectangle([L, y, L + w, y + 480], fill=ACCT); c.t(L + 70, y + 240, f'${back:.1f} billion', 300, ACCT, 700, 'lm'); y += 480 + 110
    c.foot(y, ['Bars to scale. Care paid through managed care plans is missing, so the share is lower.', 'Sources: MACPAC, March 2021, table 3E-1; HHS inspector general, June 1988, page 44.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('Who pays the bill after the funeral', ['Utah told Washington in 1988', 'who gets the bill'], [])
    c.t(L, y + 30, "Utah's Medicaid staff, federal report of June 1988", 92, INK, 600)
    y = c.put(clip('14', (312, 236, 1452, 336), .66, R - L, [(315, 304, 1236, 336)]), L, y + 190) + 110
    f = font('i', 104, 700); w = c.d.textlength('33 years later', font=f); m = W / 2; c.t(m, y + 60, '33 years later', 104, ACCT, 700, 'mm')
    for a, b in ((L, m - w / 2 - 50), (m + w / 2 + 50, R)): c.d.rectangle([a, y + 58, b, y + 62], fill=MUTE)
    y += 190; c.t(L, y, "Congress's advisers on Medicaid, March 2021", 92, INK, 600); y += 160
    lines = ['"... estate recovery likely only', 'occurs for those without the', 'resources and awareness to', 'avoid it through estate planning"']
    z = 170; top = y; c.d.rectangle([L, top, L + 16, top + len(lines) * 205 - 10], fill=ACC)
    for i, l in enumerate(lines):
        f = font('n', z, 500)
        if i in (1, 2):
            pre = '' if i == 2 else 'occurs for those '; part = {1: 'without the', 2: 'resources and awareness'}[i]
            x0 = L + 75 + c.d.textlength(pre, font=f); c.d.rectangle([x0 - 10, y - 2, x0 + c.d.textlength(part, font=f) + 10, y + 184], fill=MARK)
        c.t(L + 75, y, l, z, INK, 500, k='n'); y += 205
    c.foot(y + 90, ['Estate recovery is the official name of the billing. Some with a house and no lawyer are', 'spared: a husband or wife alive, a young or disabled child, a case of hardship.', 'Sources: HHS inspector general, pages 13 and 14; MACPAC, page 94.']); c.save('CARD_2.png')
card1(); card2()
