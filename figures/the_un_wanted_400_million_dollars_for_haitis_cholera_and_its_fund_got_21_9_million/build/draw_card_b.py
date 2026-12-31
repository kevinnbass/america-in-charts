"""draw_card_b.py : draws CARD.png: the UN's refusal of July 2013 as its own report quotes it (build/refusal_cut.png), and what is left in the fund (tables/fund.tsv)."""
import csv
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a'


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


left = [r for r in csv.DictReader((ROOT/'tables'/'fund.tsv').open(encoding='utf-8'), delimiter='\t') if r['key'] == 'left'][0]
assert float(left['dollars']) == 0.56
cut = Image.open(HERE/'refusal_cut.png').convert('RGB')
# the marked sentence, as parts of the cut's width and height: from "As these claims" to "this matter."
for x0, y0, x1, y1 in ((0.5645, 0.665, 0.998, 0.826), (0.004, 0.832, 0.824, 0.992)):
    box = tuple(round(v) for v in (x0*cut.width, y0*cut.height, x1*cut.width, y1*cut.height))
    part = cut.crop(box)
    cut.paste(ImageChops.multiply(part, Image.new('RGB', part.size, YELLOW)), box[:2])
k = (R-L-80)/cut.width
cut = cut.resize((round(cut.width*k), round(cut.height*k)), Image.Resampling.LANCZOS)
im = Image.new('RGB', (W, 3000), PAPER)
g = ImageDraw.Draw(im)
A, B1, B2 = "Haiti’s cholera victims asked the UN", 'for a meeting. ', 'It refused.'
n = next(n for n in range(210, 100, -2) if font(n, 650, True).getlength(A) <= R-L)
t = font(n, 650, True)
g.text((L, 60+n), A, font=t, fill=INK, anchor='ls')
y = 60+round(n*2.06)
g.text((L, y), B1, font=t, fill=INK, anchor='ls')
g.text((L+t.getlength(B1), y), B2, font=t, fill=RUST, anchor='ls')
y += 130
g.rectangle((L, y, R, y+cut.height+80), fill='white', outline=RULE, width=4)
im.paste(cut, (L+40, y+40))
y += cut.height+80+190
g.text((L, y), 'Left in the UN’s cholera fund for Haiti at the end of 2025', font=font(88, 600), fill=INK, anchor='ls')
g.text((L-8, y+330), '56 cents', font=font(400, 650, True), fill=RUST, anchor='ls')
y += 330+140
for s in ("The UN’s top lawyer in July 2013, quoted in a UN expert’s report. The yellow is ours.",
          'The fund took in $21.9 million, and five UN bodies got it. Other aid ran outside it.',
          'Sources: UN report A/71/367, paragraph 29; UN Haiti Cholera Response fund, statement for 2025.'):
    g.text((L, y), s, font=font(56, 500), fill=SEC, anchor='ls')
    y += 74
im = im.crop((0, 0, W, y+10))
im.save(ROOT/'CARD.png')
for w in (390, 1000):
    im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(ROOT/f'CARD_{w}.png')
print(im.size)
