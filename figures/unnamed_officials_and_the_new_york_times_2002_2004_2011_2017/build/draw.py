#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from the crops and the quotations in sources/ (Python 3 and Pillow).
  python3 build/draw.py          both cards
  python3 build/draw.py 1        one card (1 or 2)"""
import csv, os, sys
sys.dont_write_bytecode = True
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f9cfb6'
W, L, R = 3000, 135, 2865
with open(f'{ROOT}/sources/quotations.tsv', encoding='utf-8') as f:
    WORDS = {r['key']: r['exact_words'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
def q(key, part):
    assert part in WORDS[key], (key, part); return '"' + part + '"'
def font(kind, size, wt=400):
    f = ImageFont.truetype(f'{ROOT}/build/fonts/' + ('newsreader' if kind == 'n' else 'inter') + '.woff2', size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f); assert b[2] <= R + 30 and b[3] <= 3750, ('runs out', txt, b)
        s.d.text((x, y), txt, font=f, fill=col); return b[2]
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y
    def crop(s, name, x, y, width, marks=(), frame=False):
        """marks: boxes in parts of the crop's width and height; the colour is multiplied, so the print stays as it is"""
        c = Image.open(f'{ROOT}/sources/{name}.png').convert('RGB'); m = Image.new('RGB', c.size, 'white'); d = ImageDraw.Draw(m)
        for a in marks: d.rectangle([a[0] * c.width, a[1] * c.height, a[2] * c.width, a[3] * c.height], fill=MARK)
        c = ImageChops.multiply(c, m); h = round(c.height * width / c.width); c = c.resize((width, h), Image.LANCZOS)
        s.i.paste(ImageChops.multiply(c, Image.new('RGB', c.size, PAPER)) if not frame else c, (x, y))
        if frame: s.d.rectangle([x - 4, y - 4, x + width + 3, y + h + 3], outline=LINE, width=4)
        return y + h
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 72, MUTE); y += 88
        return y
    def save(s, y, name):
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card()
    y = c.title(70, ["The FBI's note on the Times story:", q('fbi_1', 'misleading and inaccurate')], 190) + 40
    c.t(L, y, f'Comey under oath, asked if the story was {q("cotton", "almost entirely wrong")}: {q("yes", "Yes.")}', 84, INK2); y += 150
    c.t(L, y, 'The New York Times, February 14, 2017', 88, INK, 650); y += 130
    y = c.crop('times_2017_headline_and_date', L - 12, y, 1900) + 5
    y = c.crop('times_2017_first_paragraph', L - 12, y, 2400) + 30
    c.t(L, y, "The FBI's comment beside that paragraph", 88, INK, 650); y += 130
    y = c.crop('fbi_comment_1', L, y, 2540, [(.433, .038, .872, .097), (.028, .1, .313, .159), (.327, .1, .95, .159), (.028, .163, .712, .224)]) + 50
    y = c.foot(y, ['IOs are intelligence officers. The black bars are the government\'s.', f'The Times in July 2020: {q("stand", "We stand by our reporting")}.', 'Source: U.S. Senate Judiciary Committee, released July 17, 2020.'])
    c.save(y, 'CARD.png')
def card2():
    c = Card(); X = L + 130
    y = c.title(70, ['The government quoted', 'The New York Times', 'quoting the government'], 236) + 110
    dots = []
    def step(y, day, who): dots.append(y + 52); c.t(X, y, day, 104, ACCT, 700); c.t(X, y + 135, who, 84, INK2); return y + 255
    y = step(y, 'Sunday, September 8, 2002', 'The lead story of The New York Times, with unnamed officials:')
    for l in ('"U.S. Says Hussein Intensified Quest', 'for A-Bomb Parts"'): c.t(X, y, l, 132, INK, 600, 'n'); y += 150
    assert 'U.S. Says Hussein Intensified Quest for A-Bomb Parts' in WORDS['lead']; y += 110
    y = step(y, 'The same morning', 'Vice President Dick Cheney on NBC, on tubes for an atomic bomb:')
    said = q('cheney_1', "There's a story in The New York Times this morning")
    for l in (said[:27], said[28:], '... ' + q('cheney_2', "it's now public")): c.t(X, y, l, 132, INK, 600, 'n'); y += 150
    y += 110
    y = step(y, 'March 31, 2005', "A presidential commission on those tubes, page 66:")
    y = c.crop('commission_2005_page_66', X - 10, y, R - X + 10, [(.745, .345, .99, .5), (.828, .51, .99, .66), (.01, .675, .408, .825)]) + 60
    c.d.rectangle([L + 22, dots[0], L + 28, dots[-1]], fill=ACC)
    for v in dots: c.d.ellipse([L - 5, v - 30, L + 55, v + 30], fill=ACC)
    y = c.foot(y, ["NBC's host said later that he didn't know who the Times's sources were.", "Sources: the Times's note of May 26, 2004; NBC; PBS; the commission's report."])
    c.save(y, 'CARD_2.png')
if __name__ == '__main__':
    for n in sys.argv[1:] or ['1', '2']: {'1': card1, '2': card2}[n]()
