#!/usr/bin/env python3
"""Draws CARD.png (the printed lines on the postcard) and CARD_2.png (four rulings on one time line). Reads sources/. Python 3 and Pillow."""
import csv, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import votes, DAY
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f3d9a4'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.boxes = []
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
        for q, n in s.boxes: assert b[2] <= q[0] or b[0] >= q[2] or b[3] <= q[1] or b[1] >= q[3], ('covers', txt, n)
        s.boxes.append((b, txt)); return b
    def head(s, kick, title, top=226):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225; z = top
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        return y + 50
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head("A girl's adoption in New York, 1979", ['He mailed no postcard,', 'so the adoption went', 'ahead without him'])
    c.t(L, y, 'The U.S. Supreme Court in 1983, page 264, as printed:', 84, INK2); y += 140
    p = Image.open(f'{ROOT}/sources/ruling_1983_page_264_six_lines.png').convert('L'); x0 = L + 50; k = (R - x0) / p.width
    p = p.resize((R - x0, int(p.height * k)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: 0 if v < 95 else 255 if v > 160 else int((v - 95) * 255 / 65)); h = p.height / 6
    back = Image.new('RGB', p.size, PAPER); b = ImageDraw.Draw(back)
    for line, a, e in ((0, 796, 1254), (4, 0, 1254)): b.rectangle([max(0, a * k - 8), line * h + 6, e * k, (line + 1) * h + 2], fill=MARK)
    back.paste(INK, (0, 0), ImageChops.invert(p)); c.i.paste(back, (x0, y))
    c.t(x0 + 14, int(y + 3.72 * h), '[the girl].', 104, MUTE, 400, 'ls', 'n')
    c.d.rectangle([L, y + 8, L + 16, y + p.height - 8], fill=ACC); y += p.height + 70
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 50; m = 1560
    wk = (DAY['the judge signs the adoption'] - DAY['the man files his petition']).days // 7; v = votes('new_york')
    c.t(L, y, f'{wk} weeks', 250, ACCT, 700); c.t(m, y, f'{v[0]} to {v[1]}', 250, ACCT, 700); y += 300
    for a, e in (('before the adoption, he had', 'the Supreme Court let the'), ("sued to be named the girl's", 'adoption stand. New York'), ('father. The judge knew.', 'had followed its law.')): c.t(L, y, a, 92, INK); c.t(m, y, e, 92, INK); y += 116
    y += 50
    c.foot(y, ["He had never supported the girl, the Court wrote. He said that her mother hid from him.", "The law had seven groups of men who got notice, and he was in none of them.", "Source: 463 U.S. 248 (1983). The girl's name is left out."]); c.save('CARD.png')
def card2():
    with open(f'{ROOT}/sources/four_rulings.tsv', encoding='utf-8') as f: q = sorted(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE), key=lambda r: r['decided'])
    c = Card(); y = c.head('Four rulings on fathers, 1972 to 1989', ['Four times the law', 'looked past the father']); y += 10; x = 800; dot = 690; top = y + 75; h = 560
    c.d.rectangle([dot - 5, top, dot + 5, top + 3 * h], fill=ACC)
    for r in q:
        n = votes(r['case']); assert f'{n[0]} to {n[1]}' in r['card_result']
        c.d.ellipse([dot - 34, y + 41, dot + 34, y + 109], fill=ACC)
        c.t(L, y, r['decided'][:4], 170, ACCT, 700); c.t(L, y + 205, r['state'], 92, INK, 650)
        c.t(x, y + 12, 'The father', 70, MUTE); c.t(x, y + 92, r['card_father'], 88, INK, 650)
        c.t(x, y + 222, 'The law', 70, MUTE); c.t(x, y + 302, r['card_law'], 88, ACCT, 650)
        c.t(x, y + 418, r['card_result'], 74, INK2); y += h
    c.foot(y + 5, ['The year is that of the ruling. All but Alabama are rulings of the U.S. Supreme Court.', "New York: he had never supported the girl. California: the husband was raising her.", 'Illinois: a judge ruled him unfit in 1973. By his lawyer\'s account he got them back.', 'Sources: 405 U.S. 645; 398 So. 2d 686; 463 U.S. 248; 491 U.S. 110; 41 N.Y.U. RLSC 569.']); c.save('CARD_2.png')
card1(); card2()
