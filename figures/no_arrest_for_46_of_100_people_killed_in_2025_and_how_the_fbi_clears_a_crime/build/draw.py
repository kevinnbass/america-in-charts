#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, H, RULE, none, part
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe680'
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
        return y + 45
    def quote(s, y, text, mark, size):
        text = '"' + text + '"'; a = text.index(mark); b = a + len(mark); f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); x0 = L + 75; lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (1 if w[0] == '"' else 0) < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        top = y
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 50
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('How police count, FBI manual of June 2025', ['A drunk-driving arrest can solve', "a robbery in the FBI's books"])
    c.t(L, y, 'Page 160. LEA is the police, DUI is drunk driving:', 92, INK2); y += 145
    y = c.quote(y, RULE['drunk_driver']['words'], 'report the arrest offense for the robbery as 90D = Driving Under the Influence.', 122)
    y = c.quote(y, RULE['any_arrest']['words'], 'Any arrest (regardless of arrest offense reported)', 122) + 10
    n = f"{none('United States'):.0f}%"; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 55; b = c.t(L - 10, y, n, 470, ACCT, 700)
    for j, l in enumerate(('of the people killed in 2025:', 'police had recorded', 'no arrest')): c.t(b[2] + 90, y + 50 + 135 * j, l, 112, INK, 650 if j else 500)
    c.foot(y + 560, ['The driver must be tied to the robbery. The FBI manual of 2021 has the same rule.', '46% is an estimate. By the FBI\'s own, 2025 was the best year in a quarter century.', 'Sources: FBI; Bureau of Justice Statistics, table 6; Murder Accountability Project.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('United States, people killed in 2025', ['Police recorded no arrest for 46%', 'of the people killed in 2025'])
    c.t(L, y, 'Percent of victims with no arrest recorded, by age', 92, INK2); y += 150
    c.d.rectangle([L, y + 10, L + 70, y + 80], fill=ACCT); c.t(L + 95, y + 45, 'case open', 84, INK, 500, 'lm'); c.d.rectangle([L + 640, y + 10, L + 710, y + 80], fill=PALE); c.t(L + 735, y + 45, 'cleared without an arrest', 84, INK, 500, 'lm'); y += 165
    y0 = y; x0, full = 860, 2560; X = lambda p: x0 + p * (full - x0) / 50; G = [('United States', 'All victims')] + [(g, g + (' years' if g[0] == '1' and g != '11 or younger' or g[0] in '23' else '')) for g, r in H.items() if r['kind'] == 'age']
    for i, (g, name) in enumerate(G):
        h = 210 if i == 0 else 165; o, v = part(g)[2], none(g); c.t(x0 - 40, y + h / 2, name, 92, INK, 700 if i == 0 else 500, 'rm'); c.d.rectangle([x0, y, X(o), y + h], fill=ACCT); c.d.rectangle([X(o), y, X(v), y + h], fill=PALE)
        c.t(X(v) + 35, y + h / 2, f'{v:.0f}%', 150 if i == 0 else 118, ACCT if i == 0 else INK, 700, 'lm'); y += h + (85 if i == 0 else 45)
    c.d.rectangle([x0 - 4, y0 - 20, x0, y - 25], fill=GREY)
    c.foot(y + 30, ['Estimates, each about 1 to 2 points either way. An arrest can come later. A court', 'summons counts as one. Cleared without one: for example, the killer is dead or the', 'prosecutor declined. Source: Bureau of Justice Statistics, October 2026, table 6.'], 'CARD_2.png')
card1(); card2()
