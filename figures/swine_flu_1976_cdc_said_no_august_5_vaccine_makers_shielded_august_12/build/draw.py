#!/usr/bin/env python3
"""Draws CARD.png, CARD_2.png and CARD_3.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, DAYS, EV, NO, SIGNED, words
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 30
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(3750); y0 = c.head('The swine flu shot, August 1 to 12, 1976', ["It wasn't swine flu. The vaccine", 'makers got their shield anyway.']) + 130; step = 198; X = 560; Y = lambda d: y0 + (d - DAYS[0]).days * step
    c.d.rectangle([L, Y(NO) - 99, R, Y(NO) + 99], fill=YEL)
    c.d.rectangle([X - 5, Y(DAYS[0]), X + 5, Y(DAYS[-1])], fill=GREY); c.d.rectangle([X - 11, Y(NO), X + 11, Y(SIGNED)], fill=ACCT)
    for d in DAYS:
        y = Y(d); r = EV.get(d); hot = d in (NO, SIGNED)
        c.t(X - 75, y, f'Aug. {d.day}', 100 if r else 84, ACCT if hot else INK if r else MUTE, 700 if r else 400, 'rm')
        q = 42 if hot else 27 if r else 13; c.d.ellipse([X - q, y - q, X + q, y + q], fill=ACCT if hot else INK if r else ACCT if d > NO else GREY)
        if r: c.t(X + 85, y, r['on_the_card'], 150 if hot else 108, ACCT if hot else INK, 700 if hot else 500, 'lm')
    m = (Y(DAYS[6]) + Y(DAYS[8])) / 2; n = (SIGNED - NO).days; b = c.t(X + 85, m, str(n), 400, ACCT, 700, 'lm'); c.t(b[2] + 50, m - 62, 'days after the CDC', 108, INK2, 600, 'lm'); c.t(b[2] + 50, m + 70, 'said no, it was law', 108, INK2, 600, 'lm')
    c.foot(Y(DAYS[-1]) + 140, ["The law: people hurt by the shot couldn't sue its maker, only the government.", "The government could still go after a careless maker. Legionnaires' disease was real.", 'Sources: "The Swine Flu Affair" (U.S. health department, 1978); Public Law 94-380.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('The swine flu law, House of Representatives, August 10, 1976', ['Most of the House had', 'no copy of the bill'] ) + 60
    def said(y, who, text, mark, size):
        c.t(L + 75, y, who, 92, INK2, 600); top = y; y += 145; a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = c.d.textlength(' ', font=f); x = L + 75; p = 0; ln = [[]]
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = c.d.textlength(w, font=g if hot else f)
            if x + n > R: ln.append([]); x = L + 75
            ln[-1].append((x, w, n, hot)); x += n + sp
        for l in ln:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: c.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=YEL)
            for x, w, n, hot in l: c.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        c.d.rectangle([L, top + 8, L + 16, y - 10], fill=ACC); return y + 75
    y = said(y, 'A federal appeals court, 1980:', '"' + words(13) + '"', 'most of the congressmen did not even have copies', 134)
    y = said(y, 'Congressman Moss, in the debate:', '"' + words(15) + '"', 'I cannot get a copy of it', 134)
    y = said(y, 'Congressman Eckhardt, who backed the bill:', '"' + words(14).split(' This is')[0] + '"', 'have held the American people hostage', 134)
    c.foot(y, ['The House passed it three to one. Its backers said that without it', 'the swine flu shots could not go forward.', 'Sources: Hunt v. United States, D.C. Circuit, 1980; "The Swine Flu Affair", 1978.']); c.save('CARD_3.png')
def card3():
    c = Card(3750); y = c.head("President Ford's reading copy, August 6, 1976", ['Ford was "greatly relieved". It', "wasn't swine flu. He pushed on."]) + 50
    p = Image.open(f'{ROOT}/sources/ford_reading_copy_page_1_passage.png').convert('L'); q = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(q)
    for m in ((340, 38, 2790, 146), (40, 346, 1096, 452)): d.rectangle(m, fill=YEL)
    q = ImageChops.multiply(q, Image.merge('RGB', (p, p, p))); z = R - L - 80; q = q.resize((z, round(p.height * z / p.width)), Image.LANCZOS)
    c.d.rectangle([L, y, R, y + q.height + 80], fill='white', outline=LINE, width=4); c.i.paste(q, (L + 40, y + 40)); y += q.height + 80 + 90
    b = c.t(L, y, str((SIGNED - NO).days), 400, ACCT, 700); c.t(b[2] + 60, b[1] + 20, 'days after the CDC ruled out swine flu,', 108, INK2, 600); c.t(b[2] + 60, b[1] + 165, "he signed the vaccine makers' shield.", 108, INK2, 600); y = b[3] + 110
    c.foot(y, ['The paper from which he spoke before the TV cameras, with the marks on it.', 'The makers of the vaccine could no longer be sued by people hurt by it.', 'Source: Gerald R. Ford Presidential Library, Box 37; Public Law 94-380.']); c.save('CARD_2.png')
card1(); card2(); card3()
