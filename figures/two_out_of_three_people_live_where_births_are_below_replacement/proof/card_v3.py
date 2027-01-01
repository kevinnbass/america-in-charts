"""Draws CARD__v3.png from the passage of the UN's page 21 and the places of its words in source/: python3 -IB proof/card_v3.py OUT.png   (needs Pillow)"""
import functools, json, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
H = Path(__file__).resolve().parent
PAPER, INK, INK2, MUTED, LINE, ACC, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', (255, 226, 122)
W, M, CW = 2000, 90, 1820

@functools.lru_cache(256)
def font(name, size, *axes): f = ImageFont.truetype(str(H / 'fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def serif(size, weight=650): return font('newsreader.woff2', size, weight, 72)

def lines(text, f, width):
    """as few lines as fit, and those as even as they get: no single word alone on the last one"""
    L = wrap(text, f, width); lo, hi = width * .5, width
    if len(L) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo + hi) / 2
            try: q = wrap(text, f, mid)
            except ValueError: lo = mid; continue
            if len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
def wrap(text, f, width):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= width: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    wide = max(f.getlength(l) for l in out)
    if wide > width: raise ValueError(f'a word is wider than the picture: {max(out, key=len)[:60]}')
    return out

def mark(im, boxes):
    lay = Image.new('RGB', im.size, 'white'); d = ImageDraw.Draw(lay)
    for b in boxes: d.rectangle([round(v) for v in b], fill=YELLOW)
    return ImageChops.multiply(im, lay)
def shaved(c, h):
    """ink on the border of a cut that is no ruled line: a letter is cut through"""
    g = c.convert('L'); w, t = g.size; dark = max(60, g.resize((1, 1), Image.BOX).getpixel((0, 0)) * .55); out = []
    for name, box in (('above', (0, 0, w, 1)), ('below', (0, t - 1, w, t)), ('left', (0, 0, 1, t)), ('right', (w - 1, 0, w, t))):
        run = 0; runs = []
        for v in list(g.crop(box).get_flattened_data() if hasattr(g, 'get_flattened_data') else g.crop(box).getdata()) + [255]:
            if v < dark: run += 1
            elif run: runs.append(run); run = 0
        if any(x < h * 2 for x in runs): out.append(name)
    return out
def on_white(c, bg):
    """words out of a tinted box stand on white like all others, or the yellow has two tones, word by word. White paper and white letters on a dark ground stay as they are"""
    return c if min(bg) >= 245 or min(bg) < 128 else Image.merge('RGB', [ch.point([min(255, round(v * 255 / b)) for v in range(256)]) for ch, b in zip(c.split(), bg)])
def enlarge(im, ws, letter, width):
    """the marked words once more, cut out of the same picture of the page and enlarged; only the line breaks are ours"""
    q = im.convert('RGB').crop([round(min(w[1] for w in ws)), round(min(w[2] for w in ws)), round(max(w[3] for w in ws)), round(max(w[4] for w in ws))]); bg = max(q.getcolors(q.width * q.height))[1]; h0 = sorted(w[4] - w[2] for w in ws)[len(ws) // 2]; k = letter / h0; gap = letter * .24; L, cur, x = [], [], 0
    for w in ws:
        ww = (w[3] - w[1]) * k
        if ww > width: raise ValueError(f'one word is too wide to enlarge: {w[0]}')
        if cur and x + gap + ww > width: L.append(cur); cur, x = [], 0
        cur.append(w); x += ww + (gap if x else 0)
    L.append(cur); lh = letter * 1.22; out = Image.new('RGB', (width, round(lh * len(L))), 'white'); boxes = []
    for i, l in enumerate(L):
        x = 8.; y = lh * i + (lh - letter) / 2; e = h0 * .10
        for w in l:
            c = im.crop([round(w[1] - e / 2), round(w[2]), round(w[3] + e / 2), round(w[4])]); more = 0
            while more < h0 * .12 and set(shaved(c, h0)) & {'above', 'below'}: more += max(1, round(h0 * .03)); c = im.crop([round(w[1] - e / 2), round(w[2] - more), round(w[3] + e / 2), round(w[4] + more)])      # no letter loses its top or tail
            c = on_white(c, bg).resize((max(1, round(c.width * k)), max(1, round(c.height * k))), Image.LANCZOS)
            px, py = round(x - e / 2 * k), round(y - more * k); out.paste(ImageChops.darker(out.crop((px, py, px + c.width, py + c.height)), c), (px, py)); end = x + (w[3] - w[1]) * k; x = end + gap
        boxes.append([0, lh * i + 3, end + 8, lh * (i + 1) - 3])
    return mark(out, boxes)
class Card:
    def __init__(s): s.im = Image.new('RGB', (W, 9000), PAPER); s.d = ImageDraw.Draw(s.im); s.y = 78
    def text(s, t, f, fill=INK, lh=1.25):
        for l in lines(t, f, CW): s.d.text((M, s.y), l, font=f, fill=fill); s.y += round(f.size * lh)
    def rule(s, fill=LINE, h=4): s.d.rectangle([M, s.y, W - M, s.y + h - 1], fill=fill); s.y += h
    def panel(s, im, bar=False, pad=30):
        w = CW - 2 * pad - (24 if bar else 0); im = im if im.width == w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); h = im.height + 2 * pad
        s.d.rectangle([M, s.y, W - M, s.y + h], fill=im.getpixel((2, 2)) if not bar else 'white', outline=LINE, width=4)
        if bar: s.d.rectangle([M, s.y, M + 13, s.y + h], fill=ACC)
        s.im.paste(im, (M + pad + (24 if bar else 0), s.y + pad)); s.y += h

page = Image.open(H / 'source/un_page_21_passage.png').convert('RGB'); J = json.loads((H / 'source/un_page_21_marked_words.json').read_text(encoding='utf-8'))
c = Card(); c.text("United Nations, World Population Prospects 2024\nSummary of Results, July 2024, page 21", inter(60, 600), INK2, 1.2); c.y += 14; c.rule(); c.y += 40
c.panel(mark(page, J['yellow'])); c.y += 26
c.panel(enlarge(page, J['words'], 112, CW - 84), bar=True); c.y += 48
c.text("The UN says it itself: two thirds of all people live where births average below 2.1 per woman.", serif(84), INK, 1.1); c.y += 14
c.text("2.1 is \"the level required for a population to maintain a constant size in the long run without migration\" (UN, Key Messages, July 2024). The yellow is ours.", inter(48), MUTED, 1.35)
c.im.crop((0, 0, W, c.y + 66)).save(sys.argv[1])
