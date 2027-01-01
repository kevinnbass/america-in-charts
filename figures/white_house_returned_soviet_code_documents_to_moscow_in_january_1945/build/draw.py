#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, P, days
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 92, INK2); y += 118
        return y
    def cut(s, y, parts):
        ims = []
        for name, box, marks in parts:
            p = Image.open(f'{ROOT}/sources/{name}').convert('L'); m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
            for b in marks: d.rectangle(b, fill=MARK)
            p = ImageChops.multiply(p.convert('RGB'), m).crop(box or (0, 0) + p.size); z = (R - L - 120) / p.width; ims.append(p.resize((int(p.width * z), int(p.height * z)), Image.LANCZOS))
        h = sum(i.height for i in ims) + 50 * (len(ims) - 1) + 90; s.d.rectangle([L, y, R, y + h], fill='white', outline=LINE, width=4); q = y + 45
        for n, i in enumerate(ims):
            s.i.paste(i, (L + 60, q)); q += i.height + 50
            if n + 1 < len(ims): s.d.rectangle([L + 60, q - 27, L + 360, q - 24], fill=MUTE)
        return y + h
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(3750); y = c.head('The official history of the codebreakers', ['Washington bought Soviet code', 'documents and gave them', 'back to Moscow'], ['American spies had bought them from Finnish codebreakers in', 'late 1944. What came next, on page xviii of the history:'])
    y = c.cut(y + 45, [('history_page_xviii_cut.png', (0, 7, 1460, 164), [(962, 4, 1458, 54), (12, 58, 540, 108), (1190, 58, 1450, 106), (12, 112, 858, 160)])]) + 75
    assert 'no surviving copies' in P['copies']['exact_words']
    b = c.t(L, y, '0', 560, ACCT, 700); c.t(L + 470, y + 135, 'surviving copies in the archives', 128, INK, 650); c.t(L + 470, y + 295, 'of the CIA and the NSA', 128, INK, 650)
    c.foot(b[3] + 85, ["Note 33 of the history says that America's spy chief might have copied them before", 'they went back. It calls them "unidentified". Source: National Security Agency and', 'Central Intelligence Agency, "Venona", 1996, introduction, page xviii.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('December 1944', ['The offer was meant for', "the head of Moscow's spies"], [])
    c.t(L, y + 10, 'December 16: Soviet spies in New York to "Viktor"', 92, INK, 650)
    y = c.cut(y + 145, [('cable_page_393_cut.png', (40, 0, 1330, 158), [(50, 4, 300, 36), (50, 97, 1310, 127), (50, 127, 542, 158)]), ('cable_page_393_note_cut.png', (40, 2, 1330, 32), [(270, 2, 830, 32)])]) + 60
    m = f"{days('cable', 'memo_offer')} days later"; f = font('i', 150, 700); n = c.d.textlength(m, font=f); x = (W - n) / 2; c.d.rectangle([L, y + 92, x - 50, y + 96], fill=MUTE); c.d.rectangle([x + n + 50, y + 92, R, y + 96], fill=MUTE); c.t(x, y, m, 150, ACCT, 700); y += 235
    c.t(L, y, 'December 27: the Secretary of State to the President', 92, INK, 650)
    y = c.cut(y + 135, [('memo_page_59_cut.png', (40, 0, 1330, 132), [(935, 90, 1262, 130)]), ('memo_page_59_cut.png', (40, 519, 1330, 602), [(185, 519, 1155, 556), (50, 560, 288, 600)])]) + 75
    c.foot(y, ['"General Fetin" is Pavel Fitin, head of the KGB\'s foreign spying. Camp-2 is "probably"', "Los Alamos, where the atomic bomb was built. The memo doesn't say if the message", 'had gone out yet. Source: NSA and CIA, "Venona", 1996, pages 59 and 393.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
