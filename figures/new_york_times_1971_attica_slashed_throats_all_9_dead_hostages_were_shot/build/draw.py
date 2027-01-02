#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, LST
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 65
    def marked(s, y, text, marks, size, x0, x1=R):
        f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]
        for w in text.split(' '):
            hot = any(a <= p + (w[0] == '"') < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, text, marks, size):
        top = y; y = s.marked(y, text, marks, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
    def between(s, y, m):
        f = font('i', 104, 700); n = s.d.textlength(m, font=f); x = (W - n) / 2
        s.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); s.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); s.t(x, y, m, 104, ACCT, 700); return y + 180
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        rows = ['']; f = font('i', 68)
        for w in ' '.join(lines).split(' '):
            if s.d.textlength((rows[-1] + ' ' + w).strip(), font=f) > R - L: rows.append('')
            rows[-1] = (rows[-1] + ' ' + w).strip()
        for l in rows: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.title(75, ['The Times printed cut throats.', 'All nine dead hostages', 'had been shot.'], 236)
    c.t(L, y, 'The New York Times, editorial, September 14, 1971', 96, INK, 650); y += 145
    g = Image.open(f'{ROOT}/sources/massacre_at_attica_editorial_paragraph_1971_09_14.png').convert('L').crop((0, 8, 1060, 270))
    k = (R - L - 40) / g.width; g = g.resize((int(g.width * k), int(g.height * k)), Image.LANCZOS).convert('RGB'); m = Image.new('RGB', g.size, 'white'); d = ImageDraw.Draw(m)
    for a, b, e, h in ((40, 90, 1030, 131), (40, 134, 168, 176)): d.rectangle([a * k, b * k, e * k, h * k], fill=MARK)
    g = ImageChops.multiply(g, m); c.d.rectangle([L, y, L + g.width + 40, y + g.height + 40], fill='white', outline=LINE, width=4); c.i.paste(g, (L + 20, y + 20)); y += g.height + 95
    y = c.between(y, 'The same day')
    c.t(L, y, 'John Edland, medical examiner, after the autopsies', 96, INK, 650); y += 145
    y = c.said(y, '"' + words(7) + '"', ['died of gunshot wounds', 'no evidence of slashed throats'], 150) + 10
    c.t(L, y - 30, '0 of 9', 330, ACCT, 700); x = L + c.d.textlength('0 of 9', font=font('i', 330, 700)) + 80
    c.t(x, y + 50, 'dead hostages had died', 128, INK, 650); c.t(x, y + 200, 'of a cut throat.', 128, INK, 650); y += 410
    c.foot(y, ['Hostages who died on September 13, 1971. Edland examined eight, a hospital the ninth. One had a small cut', "on the back of the neck. Two guards who lived had cuts on their throats. Sources: The New York Times,", 'September 14, 15, 17 and 20, 1971, clippings in the Weisberg archive, Hood College.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ["The state's list doesn't say", 'who shot the Attica hostages'], 236)
    c.t(L, y, 'New York State Department of Corrections', 96, INK, 650); y += 125
    c.t(L, y, 'List of its dead, file of 2019', 88, INK2); y += 165
    c.t(L, y, 'A guard, killed in 1916', 96, INK, 650); y += 140
    y = c.said(y, '"' + LST[0]['what_the_list_says'] + '"', ['shot to death by an escaping inmate'], 138) + 45
    c.t(L, y, 'Nine Attica hostages, killed in 1971, the same words for each', 90, INK, 650); y += 140
    h = [r for r in LST if r['date_of_death'] == '1971-09-13']; assert len(h) == 9 and len({r['what_the_list_says'] for r in h}) == 1
    y = c.said(y, '"' + h[0]['what_the_list_says'] + '"', ['died while being held hostage by inmates'], 138) + 45
    y = c.between(y, 'What a state court wrote in 1983')
    c.t(L, y, 'On one of the nine, a prison clerk', 96, INK, 650); y += 140
    y = c.said(y, '"' + words(15) + '"', ['discharged by one of the State troopers'], 124) + 25
    c.foot(y, ['The list says "shot" of other men who were killed by prisoners. Sources: New York State, "Line of Duty Deaths', '1861-2011"; Appellate Division, Fourth Department, Jones v. State, November 4, 1983.'], 'CARD_2.png')
card(); card2()
