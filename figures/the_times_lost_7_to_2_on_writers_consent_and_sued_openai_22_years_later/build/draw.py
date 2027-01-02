#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, gap, in_2023
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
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
        return y + 70
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] in '"\u201c[') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        return y
    def said(s, y, who, text, mark, size):
        top = y
        if who: s.t(L + 75, y, who, 92, INK2); y += 130
        y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
    def between(s, y, m):
        f = font('i', 116, 700); n = s.d.textlength(m, font=f); x = (W - n) / 2; s.d.rectangle([L, y + 68, x - 50, y + 72], fill=MUTE); s.d.rectangle([x + n + 50, y + 68, R, y + 72], fill=MUTE); s.t(x, y, m, 116, ACCT, 700); return y + 215
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in lines: s.t(L, y, l, 66, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.title(75, ["The New York Times took writers'", 'work without asking, and lost'], 236)
    c.t(L, y, 'The Supreme Court, June 25, 2001', 104, INK, 650); y += 145
    y = c.said(y, 'On the Times and other publishers, 7 to 2:', '"' + words(1) + '"', 'have infringed the copyrights of the freelance authors.', 138) + 25
    y = c.between(y, f'{gap()} years later')
    c.t(L, y, 'The New York Times, December 27, 2023', 104, INK, 650); y += 145
    y = c.said(y, 'In its complaint against Microsoft and OpenAI:', '"' + words(19) + '"', 'using Times content without permission', 138) + 15
    c.foot(y, ['Two different questions of law. By mid-December 2026 no court had ruled on fair use in the', "Times's case. Sources: New York Times Co. v. Tasini, 533 U.S. 483, 488; The New York", 'Times Company v. Microsoft and OpenAI, complaint, paragraph 7.'], 'CARD.png')
def card_2():
    c = Card(); y = c.title(75, ['In 2001 the Times offered writers', 'no pay for their consent'], 236)
    c.t(L, y, 'The Supreme Court, June 25, 2001', 104, INK, 650); y += 145
    y = c.said(y, 'Writers and publishers', '"' + words(6) + '"', 'may enter into an agreement', 138) + 25
    c.t(L, y, "The Times's web page for those writers, 2001", 104, INK, 650); y += 145
    y = c.said(y, None, '"' + words(15) + '"', 'you agree that you will not be compensated', 138) + 15
    c.foot(y, ['The Times had listed 115,000 freelance articles for removal from Nexis. Its spokesman said', 'that it had fairly compensated the writers when they wrote. Sources: 533 U.S. at 505; the', 'web page as quoted by Ilkka Tuomi, 2004, page 9; J.D. Lasica, July 15, 2001.'], 'CARD_2.png')
card(); card_2()
