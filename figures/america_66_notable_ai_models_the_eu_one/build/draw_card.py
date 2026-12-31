"""draw_card.py OUT.png : notable AI models a year, America beside the European Union, and under them in the same years the words of EU digital law, added up. Everything is read from tables/."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 100, 2900
PAPER, INK, SEC, RULE, RUST, BLUE = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#2f5f94'


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def rows(n):
    with (HERE.parent/'tables'/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


m, w = rows('models_by_year.tsv'), rows('law_words_by_year.tsv')
assert [r['year'] for r in m] == [r['year'] for r in w] == [str(y) for y in range(2016, 2027)]
im = Image.new('RGB', (W, 3900), PAPER)
d = ImageDraw.Draw(im)
f = font(208, 650, True)
d.text((L, 225), 'In 2025 America made 66', font=f, fill=INK, anchor='ls')
d.text((L, 441), 'notable AI models.', font=f, fill=INK, anchor='ls')
d.text((L, 657), 'The EU made one.', font=f, fill=RUST, anchor='ls')
f = font(70, 620)
x, y = L, 822
for c, s in ((BLUE, 'America'), (RUST, 'European Union (EU)')):
    d.rectangle((x, y-54, x+58, y+4), fill=c)
    d.text((x+82, y), s, font=f, fill=INK, anchor='ls')
    x += round(82+f.getlength(s)+90)
g = font(60, 520)
d.text((R, y), 'notable AI models a year', font=g, fill=SEC, anchor='rs')
slot = (R-L)/11
base, k = 2090, 1080/88
bw = 100
mid = [L+slot*(i+0.5) for i in range(11)]
nf, last = font(72, 700), font(118, 760)
for x, r in zip(mid, m):
    a, e = int(r['america']), int(r['european_union'])
    big = r['year'] == '2025'
    d.rounded_rectangle((x-bw-3, base-a*k, x-3, base), 8, fill=BLUE, corners=(True, True, False, False))
    d.rounded_rectangle((x+3, base-e*k, x+bw+3, base), 8 if e > 1 else 3, fill=RUST, corners=(True, True, False, False))
    d.text((x-bw/2-3, base-a*k-20), str(a), font=last if big else nf, fill=INK, anchor='ms')
    n = last if big else nf
    ty = base-e*k-20
    cx = x+bw/2+3
    d.text((cx, ty), str(e), font=n, fill=INK, anchor='ms')
d.line((L, base, R, base), fill=INK, width=5)
yf = font(66, 600)
for x, r in zip(mid, m):
    d.text((x, base+82), r['year'], font=yf, fill=INK, anchor='ms')
top = base+215
d.text((L, top), 'EU digital law for companies: words written since 2016', font=font(70, 620), fill=INK, anchor='ls')
b2, k2 = top+790, 590/700559
for x, r in zip(mid, w):
    v = int(r['words_since_2016'])
    d.rounded_rectangle((x-bw-3, b2-v*k2, x+bw+3, b2), 8, fill=RUST, corners=(True, True, False, False))
    if r['year'] in ('2016', '2019', '2022', '2025'):
        s = 'about 700,000 words' if r['year'] == '2025' else f'{round(v/1000)},000'
        d.text((x, b2-v*k2-22), s, font=font(60, 700), fill=INK, anchor='ms')
d.line((L, b2, R, b2), fill=INK, width=5)
d.text((L, top+150), 'Longer than War and Peace', font=font(110, 600, True), fill=RUST, anchor='ls')
s = font(62, 520)
y = b2+112
china = sum(int(r['china']) for r in m)
for t in ('Notable: on Epoch AI\u2019s list of Dec. 31, 2026, which still grows.',
          'A model counts for every country that had a hand in it.',
          'In 55 of the EU\u2019s 80 since 2016 an American organization took part.',
          f'China made {m[9]["china"]} in 2025, {china} since 2016. The gap is older than these laws.',
          'Laws: the 21 that two readers marked as binding companies, with annexes.',
          'Sources: Epoch AI; Publications Office of the EU.'):
    assert s.getlength(t) <= R-L, t
    d.text((L, y), t, font=s, fill=SEC, anchor='ls')
    y += 80
im = im.crop((0, 0, W, y+20))
out = Path(sys.argv[1])
im.save(out)
for n in (390, 1000):
    im.resize((n, round(im.height*n/W)), Image.Resampling.LANCZOS).save(out.with_name(f'{out.stem}_{n}.png'))
print(im.size, round(im.height/im.width, 3))
