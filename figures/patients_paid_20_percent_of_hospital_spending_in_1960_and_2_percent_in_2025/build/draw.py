#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, share, per_person, FAMILY, WORKER, EMPLOYER
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#8c887d'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.h = 3750
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub, z=236):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255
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
    c = Card(); y = c.head('United States, 1960 to 2025', ['Patients paid 20% of hospital', 'spending in 1960 and 2% in 2025'], ["Share paid out of the patient's own pocket"]) + 50
    x0, x1 = 290, 2790; X = lambda q: x0 + (q - 1960) * (x1 - x0) / 65
    y1, y0 = y + 110, y + 1060; Y = lambda p: y0 - p * (y0 - y1) / 100
    for p in (0, 50, 100): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for k, col, w in (('drugs', GREY, 16), ('hospital', ACC, 24)):
        c.d.line([(X(q), Y(share(k, q))) for q in YEARS], fill=col, width=w, joint='curve')
        for q in (1960, 2025): r = 30; c.d.ellipse([X(q) - r, Y(share(k, q)) - r, X(q) + r, Y(share(k, q)) + r], fill=ACCT if k == 'hospital' else GREY)
    c.t(X(1978), Y(86), 'Prescription drugs', 92, INK2, 600, 'ls'); c.t(X(1978), Y(86) + 105, 'from the pharmacy', 84, INK2, 400, 'ls')
    b = c.t(X(1960) + 50, Y(28), f'{share("hospital", 1960):.0f}%', 190, ACCT, 700, 'ls'); c.t(b[2] + 40, Y(28), 'Hospital care', 92, ACCT, 600, 'ls'); c.t(X(2025) + 30, y0 + 200, f'{share("hospital", 2025):.0f}%', 190, ACCT, 700, 'rs')
    c.t(X(2025) + 20, Y(18), f'{share("drugs", 2025):.0f}%', 110, INK2, 700, 'rs'); c.t(X(1961), Y(104), f'{share("drugs", 1960):.0f}%', 110, INK2, 700, 'ls')
    y = y0 + 250; c.t(L, y, 'Hospital spending per person, in dollars of 2025', 84, INK2); y += 200
    b1, b0 = y + 40, y + 870; Z = lambda v: b0 - v * (b0 - b1) / 5400
    top = [(X(q), Z(per_person('hospital', q))) for q in YEARS]; own = [(X(q), Z(per_person('hospital_self', q))) for q in YEARS]
    c.d.polygon([(x0, b0)] + top + [(x1, b0)], fill=SOFT); c.d.line(top, fill=ACC, width=20, joint='curve'); c.d.polygon([(x0, b0)] + own + [(x1, b0)], fill=ACCT)
    c.t(X(1960), Z(1350), f'${per_person("hospital", 1960):,.0f}', 150, INK, 700, 'ls'); c.t(X(2020), Z(5050), f'${per_person("hospital", 2025):,.0f}', 190, ACCT, 700, 'rs')
    c.t(X(2023), Z(1150), f"Patient's own part: ${per_person('hospital_self', 1960):,.0f} in 1960, ${per_person('hospital_self', 2025):,.0f} in 2025", 80, ACCT, 600, 'rs')
    for q in (1960, 1980, 2000, 2025): e = q in (1960, 2025); c.t(X(q), b0 + 30, str(q), 84, INK if e else MUTE, 700 if e else 400, 'ma')
    c.foot(b0 + 165, ["Premiums don't count as the patient's part. Drugs: retail only. Price index: CPI.", 'Source: Centers for Medicare & Medicaid Services, December 2026.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('United States, 2026', [f'Employers paid ${EMPLOYER:,} of the', f'${FAMILY:,} family premium in 2026'], ['Average yearly premium for family coverage through an employer']) + 120
    H = 560; m = L + (R - L) * WORKER / FAMILY
    c.d.rectangle([L, y, m - 10, y + H], fill=ACCT); c.d.rectangle([m + 10, y, R, y + H], fill='#e6b8a4')
    c.t(L + 45, y + H / 2, f'${WORKER:,}', 185, PAPER, 700, 'lm'); c.t(m + 80, y + H / 2, f'${EMPLOYER:,}', 330, INK, 700, 'lm'); y += H + 50
    for x, a, b in ((L, "Out of the", "worker's paycheck"), (m + 10, 'Paid by the employer,', "generally not counted in the worker's income")): c.t(x, y, a, 84, INK, 600); c.t(x, y + 108, b, 84, INK, 400) if x != L else c.t(x, y + 108, b, 76, INK, 600)
    c.foot(y + 300, ['Averages for covered workers at firms with ten or more workers, from a survey of', '1,937 firms. Premiums differ by firm, region and plan. Tax rule: 26 U.S.C. 106.', 'Source: KFF, Employer Health Benefits Survey, October 22, 2026.']); c.save('CARD_2.png')
card1(); card2()
