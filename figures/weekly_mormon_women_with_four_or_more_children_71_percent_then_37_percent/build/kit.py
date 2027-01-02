#!/usr/bin/env python3
"""Shared by count.py and draw.py of this page: reads the tables in sources/, checks numbers, sets type (Pillow only for drawing)."""
import csv, gzip, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(name):
    p = f'{ROOT}/sources/{name}'; f = gzip.open(p, 'rt', encoding='utf-8') if name.endswith('.gz') else open(p, encoding='utf-8')
    with f: return list(csv.DictReader(f, delimiter='\t'))
class Check:
    """count.py --check: every number of the page and of the post counted again"""
    def __init__(s): s.bad = 0
    def ok(s, what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'(the page says {want})'); s.bad += got != want
def main(tables, check):
    """tables() gives {file name: rows}; check(ok) compares the numbers"""
    T = {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in tables().items()}
    if '--check' in sys.argv:
        c = Check()
        for n, x in T.items():
            with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: c.ok('table ' + n, f.read() == x, True)
        check(c.ok); print('ALL OK' if not c.bad else f'{c.bad} BAD'); sys.exit(bool(c.bad))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in T.items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
PAPER, INK, INK2, MUTE, LINE, ACC, RUST, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7a8'
W, L, R = 3000, 130, 2870
class Card:
    def __init__(s, title, sub, h=3750):
        from PIL import Image, ImageDraw
        s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.H = h; z = 240; y = 80
        while max(s.w(l.replace('*', ''), z, 650, 'n') for l in title) > R - L: z -= 2
        for l in title:
            x = L
            for k, part in enumerate(l.split('*')): s.d.text((x, y), part, font=s.f(z, 650, 'n'), fill=RUST if k % 2 else INK); x += s.w(part, z, 650, 'n')
            y += int(z * 1.04)
        y += 40
        for l in s.wrap(sub, 80, 500): s.t(L, y, l, 80, INK2, 500); y += 106
        s.y = y
    def f(s, size, wt=400, k='i'):
        from PIL import ImageFont
        f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if k == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if k == 'n' else [28, wt]); return f
    def w(s, txt, size, wt=400, k='i'): return s.d.textlength(txt, font=s.f(size, wt, k))
    def wrap(s, paragraphs, size, wt=400, width=R - L):
        out = []
        for p in paragraphs:
            out.append('')
            for word in p.split(' '):
                n = (out[-1] + ' ' + word).strip()
                if s.w(n, size, wt) > width: out.append(word)
                else: out[-1] = n
        return out
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = s.f(size, wt, k); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.H, ('runs out', txt, b); return b
    def bars(s, y, data, h=200, gap=60, size=92, big=130, x0=None, unit=None):
        """data: (name, value, label, strong)"""
        x0 = x0 or L + max(s.w(n, size, 600) for n, *_ in data) + 45; room = R - x0 - max(s.w(l, big, 700) for _, _, l, _ in data) - 40; unit = unit or room / max(v for _, v, *_ in data)
        for n, v, l, strong in data:
            s.t(x0 - 45, y + h / 2, n, size, INK if strong else INK2, 600, 'rm'); s.d.rectangle([x0, y, x0 + max(6, v * unit), y + h], fill=RUST if strong else GREY); s.t(x0 + max(6, v * unit) + 35, y + h / 2, l, big, RUST if strong else INK2, 700, 'lm'); y += h + gap
        return y
    def save(s, y, foot, name='CARD.png'):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in s.wrap(foot, 62): s.t(L, y, l, 62, MUTE); y += 82
        i = s.i.crop((0, 0, W, int(y + 40))); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
