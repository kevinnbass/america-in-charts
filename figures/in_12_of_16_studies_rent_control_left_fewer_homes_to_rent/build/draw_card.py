"""draw_card.py OUT.png : above, the published study's own sentence on San Francisco (build/crops, page 24 of the authors' copy, its lines broken anew). Below, one square a study on the homes left to rent (tables/REVIEWS.tsv)."""
import csv
import json
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RUST, GRAY, BLUE, DARK, YELLOW = '#faf9f5', '#141413', '#4a4843', '#b03a1c', '#d3cec1', '#2f6b8f', '#8d8879', '#ffe27a'


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


T = {r['question']: [int(r[k]) for k in ('lower_or_fewer', 'no_effect', 'higher_or_more')] for r in csv.DictReader((HERE.parent/'tables'/'REVIEWS.tsv').open(encoding='utf-8', newline=''), delimiter='\t') if r['review'] == 'Kholodilin 2024, all studies'}
n, inside = T['Number of homes for rent'], T['Rent in the homes under the cap']
assert (n, inside) == ([12, 3, 1], [56, 6, 3]), (n, inside)
im = Image.new('RGB', (W, 4000), PAPER)
d = ImageDraw.Draw(im)
f, y = font(212, 650, True), 250
for s, c in (('In San Francisco, future', INK), ('renters paid for rent control.', RUST)):
    assert f.getlength(s) <= R-L, s
    d.text((L, y), s, font=f, fill=c, anchor='ls')
    y += 228
d.text((L, y-66), 'The study’s own words, published in 2019:', font=font(88, 520), fill=SEC, anchor='ls')
# the sentence, word by word from the page's print
page = Image.open(HERE/'crops'/'page24_two_lines.png').convert('RGB')
words = json.loads((HERE/'crops'/'words.json').read_text())
lines = [[]]
for w in words:
    if w[4] in ('transfer', 'to'):
        lines.append([])
    lines[-1].append(w)
S, gap, lh = 1.0, 40, 216
top = y+10
d.rectangle((L, top, R, top+lh*len(lines)+90), fill='white', outline=GRAY, width=6)
yy, mark = top+60, False
for line in lines:
    x = L+70
    for a, b, c, e, t in line:
        row = min(w[1] for w in words if abs(w[1]-b) < 60)  # the word's own line on the page
        cut = page.crop((a-6, row-14, c+8, row+160))
        cut = cut.resize((round(cut.width*S), round(cut.height*S)), Image.Resampling.LANCZOS)
        if t == 'transfer':
            mark = True
        if mark:
            hl = Image.new('RGB', (cut.width+(gap if t not in ('city', '1994,') else 0), cut.height), YELLOW)
            im.paste(hl, (x, yy))
            cut = ImageChops.multiply(cut, Image.new('RGB', cut.size, YELLOW))
        im.paste(cut, (x, yy))
        x += cut.width+gap
        assert x < R+gap, (t, x)
    yy += lh
y = top+lh*len(lines)+90+150
d.text((L, y), '15% less rental housing', font=font(120, 760), fill=RUST, anchor='ls')
d.text((L+font(120, 760).getlength('15% less rental housing')+34, y), 'in the capped buildings', font=font(104, 620), fill=INK, anchor='ls')
y += 90
d.line((L, y, R, y), fill=GRAY, width=6)
y += 160
g = font(120, 760)
d.text((L, y), f'{n[0]} of {sum(n)} studies', font=g, fill=RUST, anchor='ls')
d.text((L+g.getlength(f'{n[0]} of {sum(n)} studies')+34, y), 'found fewer homes to rent', font=font(104, 620), fill=INK, anchor='ls')
P = (R-L+18)/16
for i, c in enumerate([RUST]*n[0]+[GRAY]*n[1]+[DARK]*n[2]):
    x = L+i*P
    d.rounded_rectangle((x, y+62, x+P-18, y+62+P-18), 14, fill=c)
y += 62+P+90
k, x = font(74, 560), L
for c, s in ((RUST, 'fewer'), (GRAY, 'no change'), (DARK, 'more')):
    d.rounded_rectangle((x, y-60, x+66, y+6), 10, fill=c)
    d.text((x+90, y), s, font=k, fill=INK, anchor='ls')
    x += 90+k.getlength(s)+100
t = f'The rent of those inside fell in {inside[0]} of {sum(inside)}.'
assert k.getlength(t) <= R-x, (k.getlength(t), R-x)
d.text((R, y), t, font=k, fill=BLUE, anchor='rs')
y += 150
for s in ('Diamond, McQuade and Qian, American Economic Review, 2019, page 24 of the authors’ copy. Its', 'own print, its lines broken anew by us, the yellow is ours. Studies: Kholodilin, 2024.'):
    assert font(60, 460).getlength(s) <= R-L, s
    d.text((L, y), s, font=font(60, 460), fill=SEC, anchor='ls')
    y += 84
im = im.crop((0, 0, W, round(y+30)))
out = Path(sys.argv[1])
im.save(out)
for w in (390, 1000):
    im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(out.with_name(f'{out.stem}_{w}.png'))
print(im.size, round(im.height/im.width, 3))
