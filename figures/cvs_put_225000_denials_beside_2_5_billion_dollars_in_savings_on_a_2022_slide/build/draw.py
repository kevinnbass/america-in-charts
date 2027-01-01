#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, NO, SAVED, june
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe16b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.h = 3750; s.i = Image.new('RGB', (W, s.h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 40
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('A CVS slide, October 2022', ['CVS counted 225,000', 'coverage denials as', '$2.5 billion in savings']) + 10
    for x, l, v in ((L, 'Denied Volume', f'{NO}K'), (1500, 'Medical Cost Savings', f'${SAVED / 1e9:.1f}B')):
        c.t(x, y, f'"{l}"', 92, INK2, 600); f = font('i', 330, 700); n = c.d.textlength(v, font=f)
        c.d.rectangle([x - 15, y + 150, x + n + 35, y + 470], fill=MARK); c.t(x + 8, y + 310, v, 330, INK, 700, 'lm')
    y += 530
    with Image.open(f'{ROOT}/sources/cvs_slide_october_2022_senate_report_page_33.png') as q: q = q.convert('RGB')
    m = Image.new('RGB', q.size, 'white'); d = ImageDraw.Draw(m)
    for b in ((660, 172, 752, 198), (893, 172, 946, 198)): d.rectangle(b, fill=MARK)
    q = ImageChops.multiply(q, m).crop((135, 26, 1065, 552)); h = round((R - L) * q.height / q.width); s = q.resize((R - L, h), Image.LANCZOS)
    c.i.paste(s, (L, y)); y += h + 45
    c.foot(y, ['Savings: gross, estimated by CVS. Denied: 15% of requests for hospital and other', 'inpatient care, in all kinds of plans. The slide doesn\'t say how many were appealed.', 'Source: slide CVS-PSI-170588 in a U.S. Senate staff report, October 2024, page 33.']); c.save('CARD.png')
def card2():
    j = june('CVS Health'); c = Card(); y = c.head('CVS Medicare Advantage plans, June 2024', ['CVS reversed 375 of 382', 'appealed nursing home denials'])
    c.t(L, y, 'Requests for a short nursing home stay with nursing or therapy', 84, INK2); y += 190
    for l, k, col in (('Denied', 'denied', GREY), ('Appealed', 'appealed', ACC), ('Reversed by CVS', 'reversed', ACCT)):
        c.t(L, y, l, 104, INK, 700); y += 150; x = L + j[k] / j['denied'] * (R - L - 620); c.d.rectangle([L, y, x, y + 260], fill=col)
        c.t(x + 45, y + 130, f'{j[k]:,}', 250, ACCT if k == 'reversed' else INK, 700, 'lm'); y += 390
    c.t(L, y - 10, f"{j['silent']:,} denials were never appealed", 104, INK, 700); y += 190
    c.foot(y, ['One month. The report says that the data can\'t show whether or how many denials', 'were wrong. All 19 insurers: 13,458 denied, 2,445 appealed, 2,313 reversed.', 'Source: HHS Office of Inspector General, OEI-09-24-00331, June 2026, page 16.']); c.save('CARD_2.png')
card1(); card2()
