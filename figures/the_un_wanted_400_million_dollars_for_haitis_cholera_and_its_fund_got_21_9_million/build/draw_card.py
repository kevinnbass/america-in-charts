"""draw_card.py : draws CARD.png from the numbers in tables/fund.tsv and the cut of the fund's statement (build/statement_cut.png)."""
import csv
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#c4beb0'


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


rows = {r['key']: r for r in csv.DictReader((ROOT/'tables'/'fund.tsv').open(encoding='utf-8'), delimiter='\t')}
asked, came, left = (float(rows[k]['dollars']) for k in ('asked', 'came_in', 'left'))
cut = Image.open(HERE/'statement_cut.png').convert('RGB')
y0 = round(cut.height*0.5)                                # the lower of the two printed lines is the balance
low = cut.crop((0, y0, cut.width, cut.height))
cut.paste(ImageChops.multiply(low, Image.new('RGB', low.size, YELLOW)), (0, y0))
k = (R-L-60)/cut.width
cut = cut.resize((round(cut.width*k), round(cut.height*k)), Image.Resampling.LANCZOS)

im = Image.new('RGB', (W, 3000), PAPER)
g = ImageDraw.Draw(im)
A, B1, B2 = 'The UN wanted $400 million for Haiti.', 'Its fund got ', '$21.9 million.'
n = next(n for n in range(200, 100, -2) if font(n, 650, True).getlength(A) <= R-L)
t = font(n, 650, True)
g.text((L, 60+n), A, font=t, fill=INK, anchor='ls')
g.text((L, 60+round(n*2.06)), B1, font=t, fill=INK, anchor='ls')
g.text((L+t.getlength(B1), 60+round(n*2.06)), B2, font=t, fill=RUST, anchor='ls')
lab, big = font(88, 600), font(150, 650, True)
y = 60+round(n*2.06)+150
full = R-L
for name, value, text, c in (('Wanted in December 2016, with its apology for its role', asked, '$400 million', GRAY), ('Came in by the end of 2025', came, '$21.9 million', RUST)):
    g.text((L, y+70), name, font=lab, fill=INK, anchor='ls')
    w = full*value/asked
    g.rectangle((L, y+115, L+w, y+375), fill=c)
    inside = w > full/2
    g.text((L+50 if inside else L+w+40, y+245), text, font=big, fill=INK if inside else RUST, anchor='lm')
    y += 480
y += 10
g.text((L, y+70), 'Left in the account on December 31, 2025', font=lab, fill=INK, anchor='ls')
g.text((L-8, y+400), '56 cents', font=font(400, 650, True), fill=RUST, anchor='ls')
y += 490
g.rectangle((L, y, R, y+cut.height+60), fill='white', outline=RULE, width=4)
im.paste(cut, (L+30, y+30))
y += cut.height+60+80
for s in ("The last lines of the fund's own statement. The yellow is ours.",
          "The money went to five UN bodies. Other aid for Haiti ran outside this fund.",
          "Sources: UN News, Dec. 1, 2016; UN Haiti Cholera Response fund, certified statement for 2025."):
    g.text((L, y), s, font=font(56, 500), fill=SEC, anchor='ls')
    y += 74
im = im.crop((0, 0, W, y+10))
assert left == 0.56
im.save(ROOT/'CARD_FUND.png')
for w in (390, 1000):
    im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(ROOT/f'CARD_FUND_{w}.png')
print(im.size)
