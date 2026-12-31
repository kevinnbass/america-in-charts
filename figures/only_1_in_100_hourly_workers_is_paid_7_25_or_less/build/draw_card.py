"""draw_card.py OUT.png : one line, 1979 to 2026, read from tables/by_year.tsv, over a cut of page 16 of the report of 2006."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW, BAND = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#ece7da'


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


V = {int(r['year']): float(r['of_100_hourly_workers']) for r in csv.DictReader((HERE.parent/'tables'/'by_year.tsv').open(encoding='utf-8', newline=''), delimiter='\t')}
assert sorted(V) == list(range(1979, 2027)) and [V[y] for y in (1980, 2005, 2010, 2026)] == [15.1, 2.5, 6.0, 1.0]
im = Image.new('RGB', (W, 4000), PAPER)
d = ImageDraw.Draw(im)
f, y = font(196, 650, True), 230
for line in ((('Only 1 in 100', RUST), (' hourly workers', INK)), (('is paid $7.25 or less', INK),)):
    x = L
    for s, c in line:
        d.text((x, y), s, font=f, fill=c, anchor='ls')
        x += f.getlength(s)
    assert x <= R, x
    y += 204
for s in ('Of 100 hourly workers, how many were paid', 'the federal minimum of the time or less'):
    d.text((L, y-60), s, font=font(80, 520), fill=SEC, anchor='ls')
    y += 104
top, bot, x0, x1 = y+60, y+1330, L+40, R-150
X = lambda t: x0+(x1-x0)*(t-1979)/47
Y = lambda v: bot-(bot-top)*v/16
for a, b, s in ((1990, 1991, '$4.25'), (1996, 1997, '$5.15'), (2007, 2009, '$7.25')):
    d.rectangle((X(a-.35), Y(11.2), X(b+.35), bot), fill=BAND)
    d.text(((X(a)+X(b))/2, Y(11.2)-90), 'raised to', font=font(56, 520), fill=SEC, anchor='ms')
    d.text(((X(a)+X(b))/2, Y(11.2)-18), s, font=font(64, 660), fill=INK, anchor='ms')
d.line((L, bot, R, bot), fill=INK, width=5)
P = [(X(t), Y(V[t])) for t in sorted(V)]
d.line(P, fill=RUST, width=20, joint='curve')
for p in (P[0], P[-1]):
    d.ellipse((p[0]-10, p[1]-10, p[0]+10, p[1]+10), fill=RUST)
big = font(150, 700)
for t, s, dx, dy, an in ((1980, '15', 96, 20, 'ls'), (2005, '2.5', -10, -70, 'ms'), (2010, '6', 34, -26, 'ls'), (2026, '1', 0, -60, 'ms')):
    px, py = X(t), Y(V[t])
    d.ellipse((px-26, py-26, px+26, py+26), fill=RUST)
    d.text((px+dx, py+dy), s, font=big, fill=RUST, anchor=an)
for t in (1980, 1990, 2005, 2010, 2026):
    d.text((X(t), bot+88), str(t), font=font(74, 600), fill=INK, anchor='ms')
y = bot+240
d.text((L, y), "Congress\u2019s own report in 2006, if Congress did nothing:", font=font(84, 640), fill=INK, anchor='ls')
c = Image.open(HERE/'crops'/'report_page_16.png').convert('RGB')
k = c.width/404                                                   # pixels a point; the cut starts at 104 and 372.5 points
b = tuple(round(v*k) for v in (266.4-104, 402.2-372.5, 420-104, 414.2-372.5))
c.paste(ImageChops.multiply(c.crop(b), Image.new('RGB', (b[2]-b[0], b[3]-b[1]), YELLOW)), b)
w = R-L-80
c = c.resize((w, round(c.height*w/c.width)), Image.Resampling.LANCZOS)
d.rectangle((L, y+44, R, y+44+c.height+70), fill='white', outline=RULE, width=4)
im.paste(c, (L+40, y+79))
y += 44+c.height+70
for s in ('Hourly workers are 55% of employees. Tips are not in the wage. 2026: January to November.', 'Congressional Research Service, RL33401, pages 15 and 16 (to 2005); Census Bureau files, our count (from 2006).'):
    y += 72
    ff = font(50, 500)
    assert ff.getlength(s) <= R-L, s
    d.text((L, y+6), s, font=ff, fill=SEC, anchor='ls')
im = im.crop((0, 0, W, y+80))
out = Path(sys.argv[1])
im.save(out)
for w in (390, 1000):
    im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(out.with_name(f'{out.stem}_{w}.png'))
print(im.size, round(im.height/im.width, 3))
