#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, row, edge, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y
    def chip(s, y, txt, fill, col):
        f = font('i', 72, 700); n = s.d.textlength(txt, font=f); s.d.rounded_rectangle([R - n - 70, y, R, y + 118], 20, fill=fill); s.d.text((R - n - 35, y + 59), txt, font=f, fill=col, anchor='lm')
    def marked(s, y, text, mark, size, x0=L + 75, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        top = y
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.12], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 35
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 35)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title(75, ["Obama's White House left out", 'the test that women won']) + 30
    c.t(L, y, 'Who did professors prefer, the woman or the equal man?', 88, INK2); y += 165
    a, b, d = row('2012', 'pay'), row('2015', 'ranked'), row('repeat', 'pay'); usd = lambda v: f'${float(v):,.0f}'; pct = lambda v: f'{float(v):.0f}%'
    rows = [(a, '2012', 'Pay offered for a student\'s lab job', ('Jennifer', 'John'), usd, 36000, f'She was offered {-edge(a):.0f}% less', 'IN THE 2016 REPORT', (MARK, INK)),
            (b, '2015', "Ranked first for a professor's job", ('Woman', 'Man'), pct, 75, 'She won 2 to 1', 'LEFT OUT OF THE REPORT', (ACCT, PAPER)),
            (d, '2024', 'Pay offered, the 2012 test run again', ('Jennifer', 'John'), usd, 36000, f'She was offered {edge(d):.0f}% more', 'AFTER THE REPORT', (LINE, INK2))]
    for r, yr, what, who, f, top, verdict, tag, col in rows:
        c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 38
        c.t(L, y - 8, f'{yr}: {int(r["professors"]):,} professors', 112, INK, 700); c.chip(y, tag, *col); y += 145
        c.t(L, y, what, 84, INK2); c.t(R, y - 6, verdict, 96, ACCT, 700, 'ra'); y += 130
        for n, v, k in ((who[0], r['woman'], ACC), (who[1], r['man'], GREY)):
            c.t(L, y + 75, n, 92, INK, 600, 'lm'); x0 = 620; x1 = x0 + float(v) / top * (R - x0 - 20); c.d.rectangle([x0, y, x1, y + 150], fill=k); c.t(x1 - 35, y + 75, f(v), 104, PAPER if k == ACC else INK, 700, 'rm'); y += 172
        y += 38
    c.foot(y, ['2015: 363 ranked, 339 counted. 2024: date of the results; 6% of those asked took part.', 'The jobs differ: a student lab manager in 2012 and 2024, a professor in 2015.', 'Sources: PNAS 2012 and 2015; White House report, Nov. 2016; Rutgers University, 2024.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['One finding made the report.', "The other one didn't."]) + 70
    c.t(L, y, 'White House report to federal agencies, November 2016', 92, INK, 700); y += 140
    y = c.marked(y, '"' + words(1).replace('academic positions', 'academic positions [sic]') + '"', 'Gender bias impacts hiring.', 128) + 25
    c.t(L + 75, y, 'Its source: the 2012 test with 127 professors', 84, INK2); y += 215
    c.t(L, y, 'The 2015 test, not mentioned in the report', 92, INK, 700); y += 140
    q = words(2); y = c.marked(y, '"' + q + '"', 'preferred female applicants 2:1 over identically qualified males', 128) + 25
    c.t(L + 75, y, 'Main test: 363 professors. Supported by a federal grant', 84, INK2); y += 185
    c.foot(y, ['The report does say that women are favored in nursing. The jobs differ: a student', 'lab manager in the 2012 test, an assistant professor in the 2015 test.', 'Sources: White House report, Nov. 29, 2016, p. 34, note 82; PNAS, April 13, 2015, p. 1.'], 'CARD_2.png')
card1(); card2()
