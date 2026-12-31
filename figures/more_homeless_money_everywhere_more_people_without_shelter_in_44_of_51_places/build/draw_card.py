"""draw_card.py : draws CARD.png, both previews and ALT.txt from tables/. The same tables always give the same picture."""
import csv
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#8f897b'
TITLE = [[('More money everywhere. ', INK)], [('More people without shelter', RUST)], [('in 44 of 51 places.', INK)]]
SUB = 'The 50 States and Washington, D.C. January 2025 against January 2016.'
FOOT = ['People: HUD\u2019s count on one night in January. Money: Congress\u2019s yearly sum for HUD\u2019s homeless grants. Prices rose 34 percent. All 51',
        'were awarded more dollars (2016 to 2024); after prices, Alabama and Arkansas got less. None of this shows that the money caused it.',
        'The two longest red bars are cut. California\u2019s early figures for 2026 are 12.8 percent below 2024. Sources: HUD, CRS, Minneapolis Fed.']
SHORT = {'District of Columbia': 'Washington, D.C.'}
CUT = 400


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(str(ROOT/'build'/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def rows(name):
    with (ROOT/'tables'/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def data():
    p = [(SHORT.get(r['place'], r['place']), int(r['without_shelter_2016']), int(r['without_shelter_2025'])) for r in rows('the_51_places.tsv')]
    p.sort(key=lambda r: -(r[2]-r[1])/r[1])
    y = {r['year']: r for r in rows('the_nation_by_year.tsv')}
    return p, [int(y[k]['homeless_assistance_grants_million_dollars'])/1000 for k in ('2016', '2025')]


def label(a, b):
    return f'{"+" if b > a else "\u2212"}{abs(100*(b-a)/a):,.0f}%', f'{"+" if b > a else "\u2212"}{abs(b-a):,}'


def picture():
    places, money = data()
    im = Image.new('RGB', (W, 4200), PAPER)
    g = ImageDraw.Draw(im)
    y = 50
    for line in TITLE:
        y += 174
        x = L
        for t, c in line:
            g.text((x, y), t, font=font(180, 650, True), fill=c, anchor='ls')
            x += font(180, 650, True).getlength(t)
    y += 118
    g.text((L, y), SUB, font=font(66, 520), fill=SEC, anchor='ls')
    y += 62
    g.text((L, y+60), 'Washington\u2019s homeless grants', font=font(66, 650), fill=INK, anchor='ls')
    y += 90
    for k, v in zip(('2016', '2025'), money):
        x1 = 330+(R-330-560)*v/money[1]
        g.rectangle((330, y+8, x1, y+96), fill=INK if k == '2025' else GRAY)
        g.text((L, y+52), k, font=font(72, 600), fill=INK, anchor='lm')
        g.text((x1+30, y+52), f'${v:.2f} billion', font=font(80, 650, True), fill=INK, anchor='lm')
        y += 104
    y += 44
    g.text((L, y+60), 'People without shelter: change in percent, and in people', font=font(66, 650), fill=INK, anchor='ls')
    y += 96
    h, half = 86, 26
    for i, (n, a, b) in enumerate(places):
        col, k = divmod(i, half)
        x0, cy = (L+530, L+1440+530)[col], y+k*h+h/2
        up = b > a
        c = RUST if up else GRAY
        pc = 100*(b-a)/a
        wide = 390*min(pc, CUT)/CUT
        box = (x0, cy-30, x0+max(5, wide), cy+30) if up else (x0+wide, cy-30, x0, cy+30)
        g.rectangle(box, fill=c)
        if pc > CUT:
            e = x0+wide
            g.polygon([(e-62, cy+34), (e-34, cy-34), (e-16, cy-34), (e-44, cy+34)], fill=PAPER)
        g.text((x0-(26 if up else 98), cy), n, font=font(56, 560), fill=INK, anchor='rm')
        q, m = label(a, b)
        x1 = x0+(max(5, wide) if up else 0)+20
        g.text((x1, cy), q, font=font(60, 700), fill=c if up else SEC, anchor='lm')
        g.text((x1+font(60, 700).getlength(q)+22, cy), m, font=font(50, 480), fill=SEC, anchor='lm')
    y += half*h+34
    for s in FOOT:
        y += 58
        assert font(43, 500).getlength(s) <= R-L, s
        g.text((L, y), s, font=font(43, 500), fill=SEC, anchor='ls')
    return im.crop((0, 0, W, y+60))


def alt():
    places, money = data()
    one = lambda r: f'{r[0]} {label(r[1], r[2])[0]} ({r[1]:,} to {r[2]:,})'
    up, down = [r for r in places if r[2] > r[1]], [r for r in places if r[2] < r[1]]
    return ('More money everywhere. More people without shelter in 44 of 51 places.\n'+SUB+'\n'
            f'Two bars: Washington\'s homeless grants, ${money[0]:.2f} billion in 2016 and ${money[1]:.2f} billion in 2025.\n'
            f'Below, one bar for each place, the change in people without shelter. {len(up)} are up, in red: '+'; '.join(map(one, up))+f'.\n{len(down)} are down, in gray: '+'; '.join(map(one, down))+'.\n'
            +' '.join(FOOT)+'\n').replace('\u2019', "'").replace('\u2212', '-')


if __name__ == '__main__':
    im = picture()
    im.save(ROOT/'CARD.png')
    for w in (1000, 390):
        im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(ROOT/f'preview{w}.png')
    (ROOT/'ALT.txt').write_text(alt(), encoding='utf-8')
    print('ok', im.size, round(im.height/W, 3))
