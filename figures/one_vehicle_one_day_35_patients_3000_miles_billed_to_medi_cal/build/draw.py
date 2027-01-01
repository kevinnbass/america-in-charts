#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, P, RATES, SPEED, auditor_miles, people, others, providers, too_much
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 45
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, marks, size, x0, x1=R):
        """the passage word for word, the key words on yellow"""
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; f, g = font('n', size, 450), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = next((i + 1 for i, (a, b) in enumerate(spans) if a <= p < b), 0); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] == hot else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def save(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 35)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head("Medi-Cal, California's health program for the poor", ['One vehicle, one day, 35 patients,', '3,000 miles on the bill']) + 15
    c.t(L, y, 'The State Auditor on one driver, October 15, 2026:', 88, INK2, 600); y += 150; top = y
    q = P['day']['words'] + ' ' + P['miles']['words']; cut = ', not to mention'; q = '"' + q[:q.index(cut)] + ' ..."'
    y = c.marked(y, q, ['only one vehicle', '35 beneficiaries on a single day,', 'more than 3,000 miles on that day'], 128, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 25], fill=ACC); y += 75
    b = c.t(L - 10, y, f'{SPEED:.0f} mph', 430, ACCT, 700); x = b[2] + 90
    for i, l in enumerate((f"That's {auditor_miles:,} miles", 'in 24 hours, without', 'a single stop.')): c.t(x, y + 62 + 122 * i, l, 104, INK, 600)
    c.save(y + 540, ['Billed miles of nine trips, driven one by one. The speed is our arithmetic.', f'The other {others} trips that day come on top. The state said that confirming', 'the trips would take a full investigation.', 'Source: California State Auditor, report 2025-605, page 19.'], 'CARD.png')
def card2():
    c = Card(); y = c.head("California's Medi-Cal, budget year 2024-25", ['Ambulance money for taxis and vans:', f'nearly ${too_much} million too much'], ['What Medi-Cal allowed for each mile of a planned ride']) + 90
    for i, (l, (k, v)) in enumerate(zip(('Car or taxi', 'Wheelchair van', 'Ambulance, no emergency'), RATES)):
        e = i == 2; c.t(L, y, l, 104, INK, 700); y += 150; x = L + float(v) / 3.55 * (R - L); c.d.rectangle([L, y, x, y + 280], fill=ACCT if e else GREY)
        c.t(x - 50 if e else x + 45, y + 140, f'${v}', 230 if e else 190, PAPER if e else INK, 700, 'rm' if e else 'lm'); y += 385
    c.t(L, y + 5, f'More than {providers} ride providers were paid the', 104, INK, 600); c.t(L, y + 135, 'ambulance rate for other vehicles.', 104, INK, 600); y += 345
    c.save(y, ['One health plan had told its providers to bill that rate, by mistake.', 'How many of the providers that covers, the report does not say.', 'Source: California State Auditor, report 2025-605, pages 17 to 20.'], 'CARD_2.png')
card1(); card2()
