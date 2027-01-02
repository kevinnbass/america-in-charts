#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, days, AUT, on_call
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe45c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', mid=False):
        f = font(k, size, wt); x = x - s.d.textlength(txt, font=f) / 2 if mid else x
        s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def head(s, kicker, lines, z):
        s.t(L, 85, kicker, 76, MUTE, 600); s.d.rectangle([L, 200, R, 203], fill=LINE); y = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 75
    def marked(s, y, text, marks, size, x0, x1=R):
        hot_at = set()
        for m in marks: a = text.index(m); hot_at |= set(range(a, a + len(m)))
        f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = p + (w[0] == '"') in hot_at; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=YEL)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, who, text, marks, size):
        top = y
        if who: s.t(L + 75, y, who, 92, INK2); y += 130
        y = s.marked(y, text, marks, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 35
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def strip():
    """The three lines of the released page; in points of the page the piece runs from x 84 to 526 and y 567.5 to 619.2."""
    s = Image.open(f'{ROOT}/sources/diary_pdf_p13_three_lines.png').convert('RGB'); k = s.width / 442; m = Image.new('RGB', s.size, 'white')
    ImageDraw.Draw(m).rectangle([(249 - 84) * k, (586 - 567.5) * k, (413.5 - 84) * k, (601.5 - 567.5) * k], fill=YEL)
    s = ImageChops.multiply(s, m); return s.resize((R - L, round(s.height * (R - L) / s.width)), Image.LANCZOS)
def card():
    c = Card(); y = c.head('ANTHONY FAUCI ON THE ORIGIN OF THE VIRUS, 2020', ["Fauci's White House answer", 'left out what his diary said'], 236)
    c.t(L, y, 'His diary, January 31, 2020', 104, INK, 650); y += 145
    q = 'could not have occurred naturally'; assert q in words(1)
    y = c.said(y, 'Scientists on the phone, on a piece of the new virus:', f'"{q}"', [q], 158) + 15
    s = strip(); c.i.paste(s, (L, y)); c.d.rectangle([L - 2, y - 2, R + 2, y + s.height + 2], outline='#b9b3a5', width=4); y += s.height + 70
    m = f'{days(1, 8)} days later'; f = font('i', 104, 700); n = c.d.textlength(m, font=f); x = (W - n) / 2
    c.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); c.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); c.t(x, y, m, 104, ACCT, 700); y += 185
    c.t(L, y, 'The White House, April 17, 2020', 104, INK, 650); y += 145
    a = 'totally consistent with a jump of a species from an animal to a human.'; b = "I don't have the authors right now, but we can make that available to you."
    assert a in words(9) and b in words(10).replace('\u2019', "'")
    y = c.said(y, 'Asked about a laboratory in China, he cited a study:', f'"{a}"', ['from an animal to a human.'], 140) + 10
    y = c.said(y, None, f'"{b}"', ["I don't have the authors right now"], 140) + 15
    c.foot(y, ['By March, scientists from a call with him on February 1 had published that it was natural.', 'He sent a reporter the paper two days later. The origin is not settled.', "Sources: Fauci's diary, PDF p. 13, released by Senator Rand Paul; White House", 'transcript, April 17, 2020; House COVID report, December 2024, PDF pp. 42, 43, 69, 92.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('THE STUDY FAUCI CITED AT THE WHITE HOUSE, APRIL 17, 2020', ['Four of the five authors had', 'been on a call with Fauci'], 236)
    c.t(L, y, 'The five authors of the study, one figure each', 92, INK2); y += 230
    n = len(AUT); w = (R - L) / n
    for j, a in enumerate(AUT):
        x = L + w * (j + .5); on = a['on_the_call_of_february_1_2020'] == 'yes'; col = ACC if on else '#cfc9bb'
        c.d.ellipse([x - 105, y, x + 105, y + 210], fill=col); c.d.pieslice([x - 205, y + 250, x + 205, y + 890], 180, 360, fill=col)
    y += 640
    k = on_call(); c.d.rectangle([L + 40, y, L + w * k - 40, y + 14], fill=ACCT); c.d.rectangle([L + w * k + 40, y, R - 40, y + 14], fill=MUTE); y += 50
    c.t(L + w * k / 2, y, str(k), 300, ACCT, 700, mid=True); c.t(L + w * (k + .5), y, str(n - k), 300, MUTE, 700, mid=True); y += 370
    c.t(L + w * k / 2, y, 'on the call with him, February 1, 2020', 96, INK, 650, mid=True); c.t(L + w * (k + .5), y, 'not on it', 96, INK2, 650, mid=True); y += 220
    b = "I don't have the authors right now, but we can make that available to you."; assert b in words(10).replace('\u2019', "'")
    y = c.said(y, 'Fauci at the White House, April 17, 2020:', f'"{b}"', ["I don't have the authors right now"], 140) + 25
    c.foot(y, ['He sent a reporter the paper two days later. Another scientist organized the call.', 'Sources: House COVID report, December 4, 2024, PDF pp. 42, 52, 69 and 92;', 'White House transcript, April 17, 2020.'], 'CARD_2.png')
card(); card2()
