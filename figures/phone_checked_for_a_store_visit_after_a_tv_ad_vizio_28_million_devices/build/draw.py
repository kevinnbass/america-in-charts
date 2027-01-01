#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, Q, devices
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe270'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick, 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        y += 40
        for l in sub: s.t(L, y, l, 88, INK2); y += 112
        return y
    def quote(s, y, text, mark, size):
        """the passage word for word, the words of MARK on yellow"""
        top = y; text = '"' + text + '"'; a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); x0 = L + 75; x = x0; p = 0; lines = [[]]
        for w in text.split(' '):
            hot = a <= p < b or a <= p + 1 < b and w[0] == '"'; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y + size * .01 if w == '>' else y), w, font=font('i', int(size * .8), 700) if w == '>' else g if hot else f, fill=INK)  # the serif font has no '>'
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('VIZIO PRIVACY POLICY, DECEMBER 10, 2026', ['Your Vizio can help check if', 'your phone went to the store'], ["Vizio's own example of what an advertiser may do when the", 'TV\'s "Viewing Data" and the phone\'s location tracking are on:']) + 50
    y = c.quote(y, Q['store'], 'a commercial location was visited by a device with location tracking enabled (e.g., a smartphone) after a related promotion was viewed', 128) + 70
    b = c.t(L - 10, y + 330, f'{devices()} million+', 290, ACCT, 700, a='ls'); x = b[2] + 60
    for i, l in enumerate(('devices opted in,', "says Vizio's data company")): c.t(x, y + 210 + 112 * i, l, 88, INK if i == 0 else INK2, 700 if i == 0 else 400, a='ls')
    c.foot(y + 440, ['For summary reports "without connecting the information to any known person".', 'The policy gives no count of phones checked. Devices: active within 365 days.', 'Sources: VIZIO Privacy Policy; Inscape TV Market Trends Q2 2026.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('VIZIO PRIVACY POLICY, DECEMBER 10, 2026', ['One Vizio setting has a switch.', 'The other takes a factory reset'], ['How to turn each one off after setup, in the words of the policy.']) + 70
    for name, what, q, m in (('Viewing Data', 'What is playing on the screen. It feeds the store check.', Q['viewing_off'], 'All Settings > Privacy & Legal > Viewing Data.'), ('Activity Data', 'Settings, inputs, clicks.', Q['activity_off'], 'resetting your TV to factory settings')):
        c.t(L, y, name, 128, INK, 700); y += 170; c.t(L, y, what, 88, INK2); y += 150; y = c.quote(y, q, m, 140) + 110
    c.foot(y - 20, ['Both can be refused at setup. Without Activity Data, certain features are disabled.', 'On older TVs, Viewing Data is under Admin & Privacy.', 'Source: VIZIO Privacy Policy, "Tell me more" and "Activity Data".'], 'CARD_2.png')
card1(); card2()
