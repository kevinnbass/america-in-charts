#!/usr/bin/env python3
"""Draws the card from tables/ (needs Pillow).
  python3 build/draw.py                CARD.png and the three previews
  python3 build/draw.py --spare FILE   the same finding from the class that began to repay in 2011"""
import csv, os, sys
from decimal import Decimal, ROUND_HALF_UP
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, L, R = 3000, 135, 2865
tab = lambda n: list(csv.DictReader(open(f'{ROOT}/tables/{n}', encoding='utf-8'), delimiter='\t'))

def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f

def card(path, kicker, title, sub, bars, bold, foot, H=3560):
    """bars: (number to print, height, label lines, accent or not)"""
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4 and b[3] <= H - 50, ('past the margin', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L
    for ch in kicker: d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
    assert x < R, 'the kicker is too long'
    d.rectangle([L, 218, R, 221], fill=LINE); z = 230
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
    for k, s in enumerate(title): t(L, 275 + k * int(z * 1.07), s, z, wt=650, k='n')
    y = 275 + len(title) * int(z * 1.07) + 45
    for s in sub: t(L, y, s, 92, INK2); y += 118
    n = len(bars); gap = 110 if n < 4 else 60; w = (R - L - gap * (n - 1)) / n; big = 240 if n < 4 else 170; lab = 98 if n < 4 else 78
    top, base = y + 80 + big, y + 80 + big + 1080; m = max(b[1] for b in bars)
    for k, (num, v, label, on) in enumerate(bars):
        x0 = L + k * (w + gap); h = (base - top) * v / m; d.rectangle([x0, base - h, x0 + w, base], fill=ACC if on else INK2)
        t(x0 + w / 2, base - h - 34, num, big, ACCT if on else INK, 700, 'ms')
        for j, s in enumerate(label): t(x0 + w / 2, base + 40 + j * int(lab * 1.22), s, lab, INK, 700 if on else 600, 'ma')
    d.rectangle([L, base, R, base + 5], fill=INK2); y = base + 40 + max(len(b[2]) for b in bars) * int(lab * 1.22) + 50
    d.rectangle([L, y, R, y + 3], fill=LINE); y += 42
    for s in bold: t(L, y, s, 84, wt=600); y += 112
    y += 6
    for s in foot: b = t(L, y, s, 72, MUTE); y += 94
    im = im.crop((0, 0, W, int(b[3]) + 90)); assert im.size[1] <= 1.2 * W, im.size; im.save(path, optimize=True); print(path, im.size, 'title', z); return im

def two_panels(path, kicker, title, head1, cut, head2, rows, bold, foot, H=3600):
    """cut: (percent, label, accent or not) of one bar of 100; rows: (percent to print, length, label, accent or not)"""
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); boxes = []
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i', right=R):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= right + 4 and b[3] <= H - 50, ('past the margin', s, b)
        assert not any(b[0] < o[2] and o[0] < b[2] and b[1] < o[3] and o[1] < b[3] for o in boxes), ('touches another line', s); boxes.append(b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L
    for ch in kicker: d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
    assert x < R, 'the kicker is too long'
    d.rectangle([L, 218, R, 221], fill=LINE); z = 230
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
    for k, s in enumerate(title): t(L, 268 + k * int(z * 1.05), s, z, wt=650, k='n')
    y = 268 + len(title) * int(z * 1.05) + 58
    for s in head1: t(L, y, s, 90, wt=600); y += 116
    y += 32; x0 = L; gap = 14; full = R - L - gap; h = 390; assert sum(c[0] for c in cut) == 100
    for v, label, on in cut:
        w = full * v / 100; d.rectangle([x0, y, x0 + w, y + h], fill=ACC if on else INK2)
        t(x0 + 50, y + 228, f'{v}%', 230, PAPER, 700, 'ls', right=x0 + w - 40); t(x0 + 56, y + 338, label, 92, PAPER, 600, 'ls', right=x0 + w - 40); x0 += w + gap
    y += h + 62; d.rectangle([L, y, R, y + 3], fill=LINE); y += 44
    for s in head2: t(L, y, s, 90, wt=600); y += 116
    y += 44; x1 = L + 1590; m = max(r[1] for r in rows); step, thick = 138, 104; span = R - x1 - 290; y1 = y
    for v, length, label, on in rows:
        mid = y + thick / 2; t(L, mid, label, 78, INK, 700 if on else 500, 'lm', right=x1 - 30); w = span * length / m; d.rectangle([x1, y, x1 + w, y + thick], fill=ACC if on else INK2)
        t(x1 + w + 30, mid, f'{v}%', 112, ACCT if on else INK, 700, 'lm'); y += step
    d.rectangle([x1 - 5, y1 - 12, x1, y - step + thick + 12], fill=INK2); y += 26
    d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
    for s in bold: t(L, y, s, 84, wt=600); y += 108
    y += 22
    for s in foot: b = t(L, y, s, 72, MUTE); y += 92
    im = im.crop((0, 0, W, int(b[3]) + 80)); assert im.size[1] <= 1.2 * W, im.size; im.save(path, optimize=True); print(path, im.size, 'title', z); return im

if __name__ == '__main__':
    if '--spare' in sys.argv:
        s = (35, 31, 18, 11, 4)                       # printed above the columns of chart 27, Council of Economic Advisers, 2016
        card(sys.argv[-1], 'FEDERAL STUDENT LOANS, EARLY DEFAULTS', ['Nearly two thirds of early', 'defaults were on debts under $10,000'], ['Share of all defaults within three years,', 'borrowers who began to repay in fiscal 2011'],
             [(f'{v}%', v, l, k < 2) for k, (v, l) in enumerate(zip(s, (['Under', '$5,000'], ['$5,000 to', '$10,000'], ['$10,000 to', '$20,000'], ['$20,000 to', '$40,000'], ['More than', '$40,000'])))],
             ['Debts above $40,000 were 4% of the defaults.'], ['Debt when repayment began. Shares are rounded and add up to 99%.', 'Source: White House Council of Economic Advisers, July 2016, chart 27.'])
    else:
        v = [int(r['percent_of_people_in_default']) for r in tab('1_in_default_2019_by_sum_borrowed.tsv')]
        g = {r['six_years_later']: r['percent_who_defaulted'] for r in tab('3_default_by_degree.tsv') if r['started_college'].startswith('2003-04')}
        name = {'no degree, not enrolled': 'Out of school, no degree or certificate', 'undergraduate certificate': 'Certificate', 'no degree, still enrolled at a less-than-4-year school': 'Still enrolled, less-than-4-year school', 'no degree, still enrolled at a 4-year school': 'Still enrolled, 4-year school', "associate's degree": "Associate's degree", "bachelor's degree or higher": "Bachelor's degree or higher"}
        assert set(name) == set(g), 'a group is missing'
        rows = [(int(Decimal(x).quantize(Decimal(1), ROUND_HALF_UP)), float(x), name[k], k == 'no degree, not enrolled') for k, x in sorted(g.items(), key=lambda q: -float(q[1]))]
        im = two_panels(f'{ROOT}/CARD.png', 'PEOPLE IN DEFAULT ON FEDERAL STUDENT LOANS', ['Most people in default', 'on student loans had', 'borrowed $12,000 or less'],
             ['In default at the end of 2019, by what they had borrowed'], [(v[0], '$12,000 or less', True), (v[1], 'more than $12,000', False)],
             ['Who defaulted within 12 years? Borrowers who started', 'college in 2003-04, by where they stood six years later'], rows,
             ['At the end of 2021, 1% of people in default', 'had borrowed only for graduate school.'],
             ['9.8 million were in default on Sept. 30, 2026; that count has no loan sizes.', 'Federal loans only.', 'Sources: Education Department, Federal Register, Jan. 11, 2023;', 'National Center for Education Statistics, 2017.'])
        for p in (390, 430, 1000): im.resize((p, round(im.size[1] * p / W)), Image.LANCZOS).save(f'{ROOT}/preview{p}.png')
