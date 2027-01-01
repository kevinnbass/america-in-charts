#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STATES48, income, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 75
    def quote(s, y, text, mark, size, x0=L + 75, x1=R, breaks=()):
        """a passage word for word, its key words on yellow, a bar at its left; breaks: the words that begin a new line"""
        top = y; text = '"' + text + '"'; a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1 or w in breaks: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        s.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.head('Form I-864, signed for the green card of a husband or wife', ['Divorce ends the marriage,', 'not the green card contract'])
    c.t(L, y, 'The form, page 9:', 96, INK2, 600); y = c.quote(y + 150, words(11), 'Divorce does not terminate your obligations', 204, breaks=('terminate', 'under')) + 110
    c.t(L, y, 'What the sponsor promised, page 8:', 96, INK2, 600)
    y = c.quote(y + 150, words(2).split(' for his or her')[0], 'at least 125 percent', 118) + 70
    b = c.t(L, y, f'${income(STATES48, 1):,}', 330, ACCT, 700); x = b[2] + 70
    c.t(x, y + 85, 'a year for one person', 104, INK, 600); c.t(x, y + 215, 'in most states, 2026', 104, INK2); y += 445
    c.foot(y, ['It ends with citizenship, 40 quarters of work (about ten years), loss of the green card', 'and departure, a new green card in removal court, or death. Active duty: 100 percent.', 'Sources: Form I-864, edition 08/24/26, Part 8; HHS poverty guidelines, 48 states.'], 'CARD.png')
def card_2():
    c = Card(); y = c.head('Who asked sponsors to pay back welfare benefits', ['In 2009, only two states said', 'they had pursued sponsors'])
    b = c.t(L, y - 60, '2', 720, ACCT, 700); x = b[2] + 110
    for k, l in enumerate(('states told auditors they had', 'pursued sponsors over cash', 'welfare, Medicaid, food stamps')): c.t(x, y + 90 + k * 150, l, 118, INK, 600)
    y += 800; c.t(L, y, "Congress's auditors, the GAO, May 2009, page 24:", 96, INK2, 600)
    y = c.quote(y + 150, words(18), 'only two states', 140) + 70
    c.t(L, y, 'The law, 8 U.S.C. 1183a(b): the agency', 96, INK2, 600)
    y = c.quote(y + 150, words(15).split(' in an amount')[0], 'shall request reimbursement', 140) + 60
    c.foot(y, ["A survey of state officials, as of 2009. On December 17, 2025, the Health Department's", 'deputy secretary wrote: "This week, I sent letters to sponsors demanding repayment."', 'Sources: GAO-09-375, quoted by House Ways and Means, May 29, 2009; U.S. Code.'], 'CARD_2.png')
card(); card_2()
