#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, say, ALL, PARENT, OTHER, SPOUSE, AGE
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 105
    def quote(s, y, text, marks, size):
        """the passage word for word, the words in marks on yellow"""
        hot = [any(text.find(m) <= i < text.find(m) + len(m) for m in marks) for i in range(len(text))]; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); x0 = L + 75; top = y; lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            h = hot[min(p + (w[0] == '"'), len(text) - 1)]; p += len(w) + 1; n = s.d.textlength(w, font=g if h else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, h)); x += n + sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 10, y - size * .07, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.05], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.27)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def end(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.head('Homeland Security inspector general, March 2025', ['In one week of 2023,', 'Washington released three', 'children to their spouses'])
    y = c.quote(y, '"' + say('SPOUSES') + '"', ['released to their spouses,', f'{AGE} years old.'], 186) + 20
    c.t(L + 75, y, 'UACs are unaccompanied alien children. The law says: under 18.', 84, INK2); y += 190
    b = c.t(L - 10, y, str(AGE), 620, ACCT, 700); x = b[2] + 90; m = (b[1] + b[3]) // 2
    c.t(x, m - 190, 'years old: one of the spouses', 122, INK, 650); c.t(x, m - 30, f'Three of more than {ALL:,} children', 96, INK2); c.t(x, m + 90, 'released in that week of November', 96, INK2); y = b[3] + 110
    c.t(L, y, "And the refugee office's policy may have allowed it:", 96, INK, 650); y += 150
    y = c.quote(y, '"Although these relatives may have been appropriately qualified based on ORR\'s policy ..."', ['may have been appropriately qualified'], 118) + 60
    assert "these relatives may have been appropriately qualified based on ORR's policy" in say('QUALIFIED').replace('\u2019', "'")
    c.end(y, ["ORR: the health department's refugee office, which chose the sponsors. The report", "doesn't give the children's ages and doesn't say that a rule was broken.", 'Source: report OIG-25-21, March 25, 2025, page 8.'], 'CARD.png')
def card_2():
    c = Card(); y = c.head('Unaccompanied children, one week in November 2023', [f'Three of more than {ALL:,} children', 'that week went to spouses']); c.t(L, y - 25, 'Who the health department released them to', 84, INK2); y += 165; k = (R - L) / ALL
    for v, num, words, col, tc in ((ALL, f'more than {ALL:,}', 'all children released to sponsors', GREY, INK), (PARENT, f'more than {PARENT:,}', 'to a parent or legal guardian', GREY, INK), (OTHER, f'about {OTHER}', 'to unrelated sponsors or distant family', GREY, INK), (SPOUSE, str(SPOUSE), f'to their spouses, one of them {AGE} years old', ACC, ACCT)):
        b = c.t(L, y, num, 150, tc, 700); c.t(b[2] + 45, y + 153, words, 92, INK2, 600, a='ls'); c.d.rectangle([L, y + 210, L + max(v * k, 3), y + 400], fill=col); y += 545
    c.end(y, ["Bars start at zero and use the report's rounded numbers. The report doesn't say who", 'took the others, and it gives no count of spouses for any other week.', 'Source: Homeland Security inspector general, OIG-25-21, March 2025, page 8.'], 'CARD_2.png')
card(); card_2()
