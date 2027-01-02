#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, W as words
from PIL import Image, ImageDraw, ImageFont, ImageChops
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 55
    def marked(s, y, text, marks, size):
        f, g, x, p, lines = font('n', size, 500), font('n', size, 700), L + 75, 0, [[]]; sp = s.d.textlength(' ', font=f)
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]
        for w in text.split(' '):
            a = p + (w[0] == '"'); hot = any(i <= a < j for i, j in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = L + 75
            lines[-1].append((x, w, n, hot)); x += n + sp
        top = y
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.27)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, lines, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 34)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title(75, ['In Florida, deserting your', 'wife is a felony. Deserting', "your husband isn't."], 250)
    c.t(L, y, 'Florida Statutes 856.04, as printed for 2026', 96, INK2); y += 165
    law = words('fl_who'); a = 'Any man who shall in this state desert his wife'; b = 'shall be guilty of a felony of the third degree'; assert law.startswith(a) and law.endswith(b)
    y = c.marked(y, f'"{a} ... {b}"', ['Any man', 'desert his wife', 'felony'], 176) + 70
    m = (L + R) // 2; h = 640
    c.d.rectangle([L, y, m - 25, y + h], fill=MARK); c.d.rectangle([m + 25, y, R, y + h], outline=LINE, width=6)
    for x, who, big, small, col in ((L + 60, 'HE DESERTS HER', f'{YEARS} years', 'in prison, the normal limit', ACCT), (m + 85, 'SHE DESERTS HIM', 'Nothing', 'this law has no line for it', INK2)):
        c.t(x, y + 50, who, 92, col, 700); c.t(x - 6, y + 165, big, 270, col, 700); c.t(x, y + 505, small, 90, INK2)
    y += h + 75
    c.foot(y, ['A mother who deserts her children is in the law, too. A husband is safe if there were', 'grounds for divorce and he supported his children. This is the law, not a count of cases.', 'Source: Florida Senate, 2026 Florida Statutes, 856.04 and 775.082.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['Palm Beach prosecutors have', 'one desertion form for him,', 'one for her'], 250)
    c.t(L, y, 'State Attorney, Charge Book 2026, page 78', 96, INK2); y += 165
    im = Image.open(f'{ROOT}/sources/charge_book_page_78_two_forms.png').convert('RGB'); k = 300 / 72; x0, y0 = int(64 * k), int(343 * k)
    lay = Image.new('RGB', im.size, 'white'); d = ImageDraw.Draw(lay)
    for a in ((284, 362.5, 318.5, 375), (88.5, 376.5, 161.5, 389), (276.5, 445.5, 319.5, 458), (88.5, 459.3, 224, 472)): d.rectangle([a[0] * k - x0, a[1] * k - y0, a[2] * k - x0, a[3] * k - y0 + 3], fill=MARK)
    im = ImageChops.multiply(im, lay); cut = round((426 - 343) * k)
    for n, (part, cap) in enumerate(((im.crop((0, 0, im.width, cut)), 'For a man: his wife is in it'), (im.crop((0, cut, im.width, im.height)), 'For a woman: only her children are'))):
        c.t(L, y, cap, 120, ACCT if n == 0 else INK, 700); y += 180
        p = part.resize((R - L - 60, round(part.height * (R - L - 60) / part.width)), Image.LANCZOS)
        c.d.rectangle([L, y, R, y + p.height + 40], fill='#ffffff', outline=LINE, width=4); c.i.paste(p, (L + 30, y + 20)); y += p.height + 115
    c.foot(y, ['"3 DEG FEL" is a felony of the third degree, up to 5 years in prison. Updated on August', "25, 2026. The book lists charges and doesn't say how often they were filed.", 'Source: Office of the State Attorney, 15th Judicial Circuit, Palm Beach County, Florida.'], 'CARD_2.png')
card1(); card2()
