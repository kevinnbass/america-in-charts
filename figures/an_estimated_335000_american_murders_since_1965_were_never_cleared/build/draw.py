#!/usr/bin/env python3
"""python3 build/draw.py [SPARE_FILE]   draws CARD.png and the previews from tables/ (needs Pillow); with a file name it also draws the second form"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#cdc7b9'
W, L, R = 3000, 135, 2865
rows = [r for r in csv.DictReader(open(f'{ROOT}/tables/1_murders_and_clearances_1965_2025.tsv'), delimiter='\t')]
V = {int(r['year']): r for r in rows if r['estimated_murders']}
J = {int(r['year']): float(r['justice_department_same_years_murders']) for r in csv.DictReader(open(f'{ROOT}/tables/4_two_official_rates_2021_2025.tsv'), delimiter='\t')}
def font(k, s, wt):
    f = ImageFont.truetype(f"{ROOT}/build/fonts/{'newsreader' if k == 'n' else 'inter'}.woff2", s); f.set_variation_by_axes([wt, 60] if k == 'n' else [28, wt]); return f
class Card:
    def __init__(s, H): s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im); s.H = H
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        s.d.text((x, y), txt, font=font(k, size, wt), fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=font(k, size, wt), anchor=a)
        assert b[0] >= 100 and b[2] <= R + 20 and b[3] < s.H - 40, ('outside', txt, b); return b
    def head(s, kick, title, sub, size=92):
        x = L
        for c in kick: s.d.text((x, 118), c, font=font('i', 74, 600), fill=MUTED); x += font('i', 74, 600).getlength(c) + 6
        assert x < R; s.d.line((L, 226, R, 226), fill=LINE, width=4); y = 262
        for l in title: s.t(L, y, l, 172, wt=700, k='n'); y += 182
        s.t(L, y + 50, sub, size, INK2)
    def foot(s, y, bold, small):
        s.d.line((L, y, R, y), fill=LINE, width=4); s.t(L, y + 46, bold, 88, wt=650); y += 172
        for l in small: s.t(L, y, l, 71, MUTED); y += 92

def main_card(path):
    c = Card(3600); d = c.d
    c.head('MURDERS IN THE UNITED STATES, 1965 TO 2025', ['An estimated 335,000', 'American murders since 1965', 'were never cleared'], 'Murders each year, and police clearances that year, older cases included', 84)
    x0, x1, yb, yt = 400, 2180, 2950, 1240; X = lambda y: x0 + (y - 1965) * (x1 - x0) / 61; Y = lambda n: yb - n * (yb - yt) / 25000
    for n in (0, 10000, 20000):
        d.line((x0, Y(n), x1, Y(n)), fill=LINE, width=4); c.t(x0 - 28, Y(n), f'{n:,}', 74, MUTED, a='rm')
    w = (x1 - x0) / 61
    for y, r in V.items():
        a, b = round(X(y)) + 2, round(X(y) + w) - 3; n, m = int(r['murders_minus_estimated_clearances']), int(r['estimated_murders'])
        d.rectangle((a, Y(m), b, Y(n)), fill=GREY); d.rectangle((a, Y(n), b, yb), fill=ACC)
    p = lambda y: f"{round(float(V[y]['annual_clearance_rate']))}%"
    d.line((X(1965) + w / 2, 1275, X(1965) + w / 2, Y(9960) - 14), fill=INK2, width=6)
    c.t(x0, 1035, '1965', 92, wt=700); c.t(x0, 1240, f'clearance rate {p(1965)}', 84, wt=600, a='ls')
    mx = X(2022) + w / 2; c.t(mx, Y(21156) - 262, '2022', 92, wt=700, a='ma'); c.t(mx, Y(21156) - 64, f'clearance rate {p(2022)}', 84, wt=600, a='ms')
    rx = x1 + 44; q = V[2025]; n, m = int(q['murders_minus_estimated_clearances']), int(q['estimated_murders'])
    c.t(rx, Y(m) - 262, '2025', 92, wt=700); c.t(rx, Y(m) - 145, 'clearance rate', 84, wt=600); c.t(rx, Y(m) - 45, p(2025), 84, wt=600)
    c.t(rx, Y((n + m) / 2) - 50, f'{m - n:,}', 92, INK2, 650); c.t(rx, Y((n + m) / 2) + 50, 'clearances', 84, INK2, 600)
    c.t(rx, Y(n / 2) - 145, f'{n:,}', 92, ACCT, 700); c.t(rx, Y(n / 2) - 40, 'more murders', 84, ACCT, 650); c.t(rx, Y(n / 2) + 55, 'than clearances', 84, ACCT, 650)
    for y in (1965, 1980, 1995, 2010, 2025): c.t(X(y) + w / 2, yb + 34, str(y), 78, INK if y in (1965, 2025) else MUTED, 650 if y in (1965, 2025) else 400, 'ma')
    c.foot(3105, "That's 31 of every 100. Cleared doesn't mean convicted.", ['2021 is left out: the FBI skipped its usual national table.', 'Murder and nonnegligent manslaughter, known to police.', 'Source: Murder Accountability Project, from FBI data.'])
    c.im.save(path, optimize=True); return c.im

def spare(path):
    c = Card(3480); d = c.d
    c.head('MURDERS IN THE UNITED STATES, 1965 TO 2025', ["The FBI's murder clearance rate", 'was 91% in 1965, 52% in 2022'], 'Police clearances for every 100 murders of the year')
    x0, x1, yb, yt = 400, 2230, 2830, 1160; X = lambda y: x0 + (y - 1965) * (x1 - x0) / 60; Y = lambda n: yb - n * (yb - yt) / 100
    for n in (0, 50, 100): d.line((x0, Y(n), x1, Y(n)), fill=LINE, width=4); c.t(x0 - 28, Y(n), f'{n}%', 74, MUTED, a='rm')
    P = {y: float(r['annual_clearance_rate']) for y, r in V.items()}
    def line(pts, col, wd):
        d.line(pts, fill=col, width=wd, joint='curve')
        for a, b in pts: d.ellipse((a - wd / 2, b - wd / 2, a + wd / 2, b + wd / 2), fill=col)
    line([(X(y), Y(v)) for y, v in P.items() if y <= 2020], ACC, 24); line([(X(y), Y(P[y])) for y in range(2022, 2026)], ACC, 24)
    line([(X(y), Y(v)) for y, v in J.items()], MUTED, 14)
    dot = lambda y, v, col: d.ellipse((X(y) - 30, Y(v) - 30, X(y) + 30, Y(v) + 30), fill=col)
    for y in (1965, 2022, 2025): dot(y, P[y], ACC)
    dot(2025, J[2025], MUTED)
    c.t(X(1965) + 60, Y(91) - 50, '1965: 91%', 96, ACCT, 700, 'ls'); c.t(X(2022) + 40, Y(52.3) + 80, '2022: 52%', 96, ACCT, 700, 'ra')
    rx = x1 + 60; c.t(rx, Y(68.8) - 125, '2025: 69%', 96, ACCT, 700); c.t(rx, Y(68.8) - 15, 'older murders', 72, ACCT, 500); c.t(rx, Y(68.8) + 68, 'included', 72, ACCT, 500)
    c.t(rx, Y(59.5) + 45, '2025: 59.5%', 96, INK2, 650); c.t(rx, Y(59.5) + 155, "that year's own", 72, INK2, 500); c.t(rx, Y(59.5) + 238, 'murders', 72, INK2, 500)
    for y in (1965, 1980, 1995, 2010, 2025): c.t(X(y), yb + 34, str(y), 78, INK if y in (1965, 2025) else MUTED, 650 if y in (1965, 2025) else 400, 'ma')
    c.foot(2985, "Older murders count in the year they're cleared.", ["Cleared doesn't mean convicted. Orange: 2021 is left out, no FBI table.", 'Sources: Murder Accountability Project, from FBI data;', "gray line, Bureau of Justice Statistics, each year's own murders."])
    c.im.save(path, optimize=True)

if __name__ == '__main__':
    im = main_card(f'{ROOT}/CARD.png')
    for w in (390, 430, 1000): im.resize((w, round(im.height * w / W)), Image.LANCZOS).save(f'{ROOT}/preview{w}.png', optimize=True)
    if len(sys.argv) > 1: spare(sys.argv[1])
