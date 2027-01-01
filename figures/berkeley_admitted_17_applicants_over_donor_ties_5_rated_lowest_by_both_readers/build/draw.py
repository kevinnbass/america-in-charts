#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow). The passages are cut out of the auditor's report, the yellow is ours."""
import csv, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, number
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe45c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def passage(name, width):
    """the piece of the page, marked in yellow, on the color of the card"""
    i = Image.open(f'{ROOT}/sources/{name}').convert('RGB'); m = Image.new('RGB', i.size, PAPER); d = ImageDraw.Draw(m)
    with open(f'{ROOT}/sources/yellow_marks.tsv', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['picture'] == name: d.rectangle([int(r[k]) for k in ('left', 'top', 'right', 'bottom')], fill=YELLOW)
    return ImageChops.multiply(i, m).resize((width, round(i.height * width / i.width)), Image.LANCZOS)
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('UC Berkeley, school years 2016-17 to 2018-19', ['Berkeley let in 17 low-rated', 'applicants sent by its', 'fundraising office'], ["California's state auditor counted 42 improper admissions outside of", 'sports. The fundraising office had referred these 17.']) + 90
    p = passage('page_23_passage.png', 1850); b = c.t(L - 25, y - 20, str(number('donors')), 620, ACCT, 700); c.i.paste(p, (R - p.width, y + 40)); c.t(R - p.width + 20, y + 40 + p.height + 25, "From the auditor's report, page 23", 70, MUTE); y = max(b[3], y + 40 + p.height + 110) + 90
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 50
    five = {5: 'Five'}[number('both_lowest')]; c.t(L, y, f'{five} of the {number("donors")}: lowest rating, twice', 130, INK, 700); y += 200
    p = passage('page_24_passage.png', R - L); c.i.paste(p, (L, y)); c.t(L + 15, y + p.height + 20, 'Page 24, on those 17 applicants', 70, MUTE); y += p.height + 160
    c.foot(y, ["Counted by the auditor in admissions records and emails. A tie to a donor or potential", "donor isn't proof of a payment. Readers advise, admissions staff decide. Yellow added.", 'Source: California State Auditor, Report 2019-113, September 22, 2020.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('UC Berkeley, three applications', ["Berkeley took a donor's child", 'and denied a better-rated', 'low-income student'], ["The state auditor's own figure, made from Berkeley's admissions records"]) + 60
    p = passage('page_26_figure_5.png', R - L + 40); c.i.paste(p, (L - 20, y)); y += p.height + 70
    c.foot(y, ["Three examples, no year given. It isn't shown that Applicant 2 took Applicant 3's place.", 'Two readers rate a freshman application, admissions staff decide.', 'Source: California State Auditor, Report 2019-113, September 22, 2020, Figure 5, page 26.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
