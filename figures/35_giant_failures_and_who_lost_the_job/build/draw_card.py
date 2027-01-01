"""draw_card.py OUT.png : one tile a failure, 35 of them, read from tables/WHOLE.tsv. Red: somebody was removed. Striped: the papers don't settle it. Gray: no removal on record; a dark bar: somebody said outright that nobody was fired."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 90, 2910
PAPER, INK, SEC, RUST, GRAY, STRIPE = '#faf9f5', '#141413', '#4a4843', '#9a3e20', '#e3dfd3', '#efd9cd'
COLS, GAP, TH = 3, 20, 214


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def fit(s, w, start, room):
    n = start
    while font(n, w).getlength(s) > room:
        n -= 1
    if n < 62:
        raise SystemExit(f'too long for a tile: {s}')
    return font(n, w)


rows = list(csv.DictReader((HERE.parent/'tables'/'WHOLE.tsv').open(encoding='utf-8', newline=''), delimiter='\t'))
order = {'removed': 0, 'unclear': 1, 'nobody on record': 2}
rows.sort(key=lambda r: (order[r['mark']], r['said_outright_that_nobody_was_fired'] != 'yes', int(r['no'])))
n = {k: sum(r['mark'] == k for r in rows) for k in order}
said = sum(r['said_outright_that_nobody_was_fired'] == 'yes' for r in rows)
assert (len(rows), n['removed'], n['unclear'], n['nobody on record'], said) == (35, 12, 9, 14, 2)
im = Image.new('RGB', (W, 3980), PAPER)
d = ImageDraw.Draw(im)
f = font(196, 650, True)
y = 215
for line in ((('35 giant Washington failures:', INK),), (('somebody was removed ', INK), ('in 12', RUST))):
    x = L
    for s, c in line:
        d.text((x, y), s, font=f, fill=c, anchor='ls')
        x += f.getlength(s)
    y += 204
f = font(64, 520)
y -= 90
d.text((L, y), 'U.S. government failures, 2001 to 2024, with an official report,', font=f, fill=SEC, anchor='ls')
d.text((L, y+82), 'each tied to at least 100 deaths or $1 billion', font=f, fill=SEC, anchor='ls')
y += 200


def stripes(box, a, b):
    t = Image.new('RGB', (box[2]-box[0], box[3]-box[1]), a)
    q = ImageDraw.Draw(t)
    for x in range(-t.height, t.width+40, 56):
        q.line((x, t.height, x+t.height, 0), fill=b, width=18)
    im.paste(t, box[:2])


tw = (R-L-(COLS-1)*GAP)//COLS
key = [('removed', f'{n["removed"]}: somebody removed'), ('unclear', f'{n["unclear"]}: unclear'), ('nobody on record', f'{n["nobody on record"]}: no removal on record')]
x = L
kf = font(68, 640)
for k, s in key:
    box = (x, y-54, x+64, y+10)
    if k == 'unclear':
        stripes(box, STRIPE, '#dcb29d')
    else:
        d.rectangle(box, fill=RUST if k == 'removed' else '#cfc9bb')
    d.text((x+84, y), s, font=kf, fill=INK, anchor='ls')
    x += round(84+kf.getlength(s)+76)
y += 62
for i, r in enumerate(rows):
    c, q = i % COLS, i//COLS
    x0, y0 = L+c*(tw+GAP), y+q*(TH+GAP)
    box = (x0, y0, x0+tw, y0+TH)
    k = r['mark']
    if k == 'unclear':
        stripes(box, STRIPE, '#eacdbe')
    else:
        d.rectangle(box, fill=RUST if k == 'removed' else GRAY)
    out = r['said_outright_that_nobody_was_fired'] == 'yes'
    if out:
        d.rectangle((x0, y0, x0+20, y0+TH), fill=INK)
    c1, c2 = ('#ffffff', '#f6e3da') if k == 'removed' else (INK, SEC)
    d.text((x0+42, y0+92), r['short_name'].replace("'", '\u2019'), font=fit(r['short_name'], 700, 82, tw-64), fill=c1, anchor='ls')
    d.text((x0+42, y0+176), r['size'], font=fit(r['size'], 500, 70, tw-64), fill=c2, anchor='ls')
note = font(60, 520)  # the free place behind the last tile
for j, s in enumerate(('Bank losses: FDIC estimate,', 'Sept. 30, 2026')):
    d.text((L+2*(tw+GAP)+42, y+11*(TH+GAP)+92+j*78), s, font=note, fill=SEC, anchor='ls')
y += 12*(TH+GAP)+48
d.rectangle((L, y-46, L+20, y+14), fill=INK)
g = font(60, 520)
d.text((L+42, y), f'Black edge, {said} of the {n["nobody on record"]}: somebody said outright that nobody had been fired.', font=g, fill=SEC, anchor='ls')
im = im.crop((0, 0, W, y+70))
im.save(sys.argv[1])
print(im.size, round(im.height/im.width, 3))
