"""Draws CARD__v2.png: python3 -IB build/card_v2/draw.py OUT.png
The words come from card.json beside this file, the length of each bar from tables/5_how_the_133_cases_ended.tsv. Needs Pillow (build/requirements.txt)."""
import csv, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[2]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820          # width of the card, margin, width of the text


def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def wrap(text, f, width):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur+' '+w).strip()
            if f.getlength(t) <= width:
                cur = t
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out if max(map(f.getlength, out)) <= width else None


def lines(text, f):
    """as few lines as fit, and those as even as they get"""
    best, lo, hi = wrap(text, f, CW), CW*.5, CW
    if len(best) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo+hi)/2
            q = wrap(text, f, mid)
            if q and len(q) <= len(best):
                hi, best = mid, q
            else:
                lo = mid
    return best


def main(out):
    card = json.loads((Path(__file__).resolve().parent/'card.json').read_text(encoding='utf-8'))
    with (ROOT/'tables/5_how_the_133_cases_ended.tsv').open(encoding='utf-8', newline='') as f:
        table = list(csv.DictReader(f, delimiter='\t'))
    values = [sum(int(r['cases']) for r in table if r['ending'] == b['ending']) for b in card['rows']]
    if [str(v) for v in values] != [b['shown'] for b in card['rows']] or sum(values) != sum(int(r['cases']) for r in table):
        raise SystemExit(f'the table says {values}')
    im = Image.new('RGB', (W, 4000), PAPER)
    d = ImageDraw.Draw(im)
    y = 78

    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f):
            d.text((M, y), l, font=f, fill=fill)
            y += round(f.size*lh)

    def rule():
        nonlocal y
        d.rectangle([M, y, W-M, y+3], fill=LINE)
        y += 4

    text(card['top'], font('newsreader.woff2', 104, 650, 72), INK, 1.08)
    y += 16
    text(card['below'], inter(50), INK2, 1.3)
    y += 24
    rule()
    y += 28
    number = inter(58, 700)
    room = max(number.getlength(b['shown']) for b in card['rows'])+30
    for b, v in zip(card['rows'], values):
        on = b.get('point', False)
        text(b['label'], inter(54, 600 if on else 500), ACCT if on else INK, 1.25)
        y += 4
        w = (CW-room)*v/max(values)
        d.rectangle([M, y, M+w, y+74], fill=ACC if on else INK2)
        d.text((M+w+22, y+37), b['shown'], font=number, fill=INK, anchor='lm')
        y += 74+34
    rule()
    y += 22
    text(card['foot'], inter(48), MUTED, 1.32)
    im.crop((0, 0, W, y+66)).save(out)


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    main(sys.argv[1])
