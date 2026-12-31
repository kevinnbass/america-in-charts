"""Draws CARD__v3.png (python3 -IB build/card_v3/draw.py OUT.png): one bar to scale (1,528 comments, 435 marked) over the passage of the report on screen names, page 3."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[2]
PAPER, INK, MUTE, TAUPE, RUST, YEL = '#faf9f5', '#141413', '#4a4843', '#a59d8c', '#9a3e20', (255, 225, 122)
W, H, L, RR = 3000, 3700, 130, 2870
total, marked = 1528, 435; rest = total-marked     # the report, page 2: tables/quotations.tsv
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(R/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w]); return f
im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
def t(x, y, z, s, w=550, c=INK, serif=False, a='l'):
    assert d.textlength(z, font=font(s, w, serif)) <= RR-L, z
    d.text((x, y), z, font=font(s, w, serif), fill=c, anchor=a+'s')
t(L, 270, '1,528 comments to teach', 200, 640, serif=True)
t(L, 480, 'computers hate speech.', 200, 640, serif=True)
t(L, 690, 'All from Fox News readers.', 200, 640, RUST, True)
t(L, 800, 'Collected by researchers at Texas A&M University for a report of 2017', 72, 450, MUTE)
t(L, 960, f'From the Fox News website: {total:,}', 80, 700)
k = (RR-L)/total; x = L+round(marked*k)
d.rectangle((L, 1000, x, 1200), fill=RUST); d.rectangle((x, 1000, RR, 1200), fill=TAUPE)
t(L+36, 1130, f'{marked} marked hateful', 74, 700, 'white'); t(x+40, 1130, f'{rest:,} not marked hateful', 74, 650)
t(L, 1330, 'From any other news site: 0', 80, 700)
# the passage, cut out of the page at whole lines
crop = Image.open(R/'build/card_v3/passage.png').convert('RGB'); px = crop.load()
for X0, Y0, X1, Y1 in json.loads((R/'build/card_v3/marks.json').read_text()):
    for a in range(X0, X1):
        for b in range(Y0, Y1): px[a, b] = tuple(p*c//255 for p, c in zip(px[a, b], YEL))
ww = RR-L-90; crop = crop.resize((ww, round(crop.height*ww/crop.width)), Image.Resampling.LANCZOS)
top = 1520; t(L, top-30, 'Their report on screen names, page 3. The yellow is ours.', 64, 650)
bot = top+crop.height+60
d.rectangle((L, top, RR, bot), fill='white', outline=TAUPE, width=4); im.paste(crop, (L+45, top+30))
t(L, bot+95, 'All comments under ten widely read articles, each marked as hateful or not (page 2).', 60, 450, MUTE)
t(L, bot+175, 'The report\'s example is a comment by nocommie11 that speaks of "unwashed masses".', 60, 450, MUTE)
t(L, bot+255, 'Lei Gao and Ruihong Huang, "Detecting Online Hate Speech Using Context Aware Models".', 60, 450, MUTE)
assert bot+350 <= H
im = im.crop((0, 0, W, bot+350)); im.save(sys.argv[1])
print(im.size, total, marked, rest, 'bar px', x-L, RR-L, round((x-L)/(RR-L), 4), round(marked/total, 4))
