#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, n, posts, vote, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y + 60
    def quote(s, y, text, marks, size):
        """text with its marked words on yellow, a bar at the left"""
        top, x0 = y, L + 75; f, g = font('n', size, 500), font('n', size, 750); sp = s.d.textlength(' ', font=f)
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; lines, x, p = [[]], x0, 0
        for w in text.split(' '):
            hot = any(a <= p < b or a <= p + 1 < b and w[0] == '"' for a, b in spans); p += len(w) + 1; m = s.d.textlength(w, font=g if hot else f)
            if x + m > R: lines.append([]); x = x0
            lines[-1].append((x, w, m, hot)); x += m + sp
        for l in lines:
            for j, (x, w, m, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y, x + m + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, m, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 45
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 35
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
LAW = '"uses any interactive computer service to display in a manner available to a person under 18 years of age, any comment ... that, in context, depicts or describes, in terms patently offensive ... sexual or excretory activities or organs ... shall be fined ... or imprisoned not more than two years"'
def card1():
    c = Card(); y = c.title(75, ['In 1996 a bad word online', 'could mean two years in prison'])
    c.t(L, y, 'The Senate, June 14, 1995', 96, INK, 650); b = c.t(L, y + 120, f"{vote('Yea')} to {vote('Nay')}", 250, ACCT, 700); c.t(b[2] + 60, y + 292, 'for the plan that became this law', 92, INK2); y += 455
    c.t(L, y, 'The law, February 8, 1996', 96, INK, 650); y = c.quote(y + 145, LAW, ['patently offensive', 'imprisoned not more than two years'], 128)
    c.t(L, y, 'The Supreme Court, June 26, 1997, striking it down', 96, INK, 650)
    y = c.quote(y + 145, '"' + words('The interest in') + '"', ['theoretical but unproven benefit of censorship'], 128)
    c.foot(y + 5, ["Title: the government's own expert said that using one of seven \"dirty words\" could be a", 'felony (Court, part VII). The rest of the law stayed. The Senate passed an earlier version.', 'Sources: Congressional Record; Public Law 104-104, section 502; Reno v. ACLU.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['The Senate heard 900,000 pictures.', 'The 83.5 percent came from 5,033.'])
    for l in ('In June 1995 the Senate was told that 83.5 percent of 900,000 pictures', 'on the internet were pornographic. The study behind it says otherwise.'): c.t(L, y, l, 84, INK2); y += 108
    y += 90; full = R - L
    for v, col, a, b in ((n('pictures_named_by_grassley'), GREY, 'pictures on the internet, as the Senate was told', "The study's 917,410 were file listings of adult bulletin boards."), (posts(), ACCT, 'picture posts that the 83.5 percent was counted from', 'In 32 internet discussion groups, in one week of 1994.')):
        c.t(L, y, f'{v:,}', 250, INK if col == GREY else ACCT, 700); y += 300; c.t(L, y, a, 92, INK, 600); y += 140
        c.d.rectangle([L, y, L + full * v / n('pictures_named_by_grassley'), y + 230], fill=col); y += 265; c.t(L, y, b, 84, INK2); y += 210
    c.foot(y, ['Bars drawn from zero. The 83.5 percent are the 4,206 posts in the 17 groups that had', 'pornography, every picture in them counted. There was pornography online.', 'Sources: Congressional Record, June 26, 1995; Georgetown Law Journal, 1995.'], 'CARD_2.png')
card1(); card2()
