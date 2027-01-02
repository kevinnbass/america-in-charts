#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/*.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, DAT, long, days
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def n(s, txt, size, wt=400, k='i'): return s.d.textlength(txt, font=font(k, size, wt))
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.n(l, z, 650, 'n') for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def year(s, x, y, yr, size, wrong):
        a, b = yr[:3], yr[3]; m = s.n(a, size, 700); w = s.n(b, size, 700)
        if wrong: s.d.rectangle([x + m - 4, y + size * .1, x + m + w + 8, y + size * 1.12], fill=MARK)
        s.t(x, y, a, size, INK, 700); s.t(x + m, y, b, size, ACCT, 700)
    def quote(s, y, text, mark, size, x0=L + 75):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); top = y; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] in '"\'\u2018') < b; p += len(w) + 1; q = g if hot else f; n = s.d.textlength(w, font=q)
            if x + n > R: x = x0; y += int(size * 1.26)
            if hot: s.d.rectangle([x - 8, y - size * .02, x + n + 8, y + size * 1.08], fill=MARK)
            s.d.text((x, y), w, font=q, fill=ACCT if hot else INK); x += n + sp
        y += int(size * 1.26); s.d.rectangle([L, top + 8, L + 16, y - 12], fill=ACC); return y
    def save(s, y, name):
        i = s.i.crop((0, 0, W, y)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
    def foot(s, y, lines):
        s.rule(y); y += 32
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        return y + 35
def card():
    c = Card(); y = c.title(75, ['One wrong digit, and New York', 'threw out a sexual assault claim'], 236) + 50
    c.t(L, y, 'A man in prison said that a guard had sexually assaulted him twice.', 84, INK2); y += 190
    x2 = 1585; top = y
    c.t(L, y, 'His claim said', 100, INK, 650); c.t(x2, y, 'It should have said', 100, INK, 650); y += 165
    for r in (r for r in DAT if r['key'] == 'ruling'):
        for x, k in ((L, 'date_given'), (x2, 'right_date')):
            d, yr = long(r[k]).rsplit(' ', 1); c.t(x, y, d, 120, INK2); c.year(x, y + 125, yr, 470, k == 'date_given')
        y += 770
    c.d.rectangle([x2 - 110, top + 15, x2 - 107, y - 80], fill=LINE); y -= 10
    c.t(L, y, 'The appeals court, April 16, 2026, all five judges', 96, INK, 650); y += 145
    q = words(12).replace('" \'', '\u2018').replace('\' "', '\u2019')
    y = c.quote(y, '"' + q.rstrip('.') + '."', '\u2018harsh,', 108) + 50
    c.save(c.foot(y, ['No court in this case has tried the accusation. The State opposed the correction.', 'Source: New York Appellate Division, Third Department, 2026 NY Slip Op 02312.']), 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['It was no accident: courts', 'threw out other wrong dates, too'], 236) + 50
    c.t(L, y, 'New York appeals courts, claims against the State', 84, INK2); y += 175
    rows = [('death', 'A man died after care in a state-owned hospital', 'The notice said', 'He died on', 'Thrown out, 2019', True), ('wax', 'Hot wax burned a woman at a state dental school, she said', 'The notice said', 'Her claim said', 'Thrown out, 2022', True), ('hip', 'A prisoner said that his infected hip was badly treated', 'His claim said', 'His notice said', 'Allowed to fix it, 2019', False)]
    for k, who, a, b, end, out in rows:
        r = next(r for r in DAT if r['key'] == k); c.rule(y); y += 50
        c.t(L, y, who, 92, INK, 650); y += 150
        for x, lab, d in ((L, a, r['date_given']), (1130, b, r['right_date'])): c.t(x, y, lab, 74, INK2); c.t(x, y + 95, long(d), 118, INK, 600)
        c.t(2120, y, 'Days off', 74, INK2); c.t(2120, y + 75, str(days(r)), 250, ACCT if out else INK2, 700); y += 275
        n = c.n(end, 110, 700)
        if out: c.d.rectangle([L - 10, y - 8, L + n + 14, y + 138], fill=MARK)
        c.t(L, y, end, 110, ACCT if out else INK, 700); y += 205
    c.save(c.foot(y + 5, ['First case: the claim itself also had the year wrong once. Second: one judge voted for', "the woman. Third: the prisoner's first notice had the right date, his later claim didn't.", 'Sources: 172 AD3d 856; 211 AD3d 867; 177 AD3d 1300.']), 'CARD_2.png')
card(); card2()
