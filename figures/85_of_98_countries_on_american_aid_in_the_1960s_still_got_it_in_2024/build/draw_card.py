"""draw_card.py OUT.png : one thin row for each of the 98 countries, 1961 to 2024 from left to right, filled in each year with American economic aid. Needs Pillow; the same tables give the same picture."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R, X0 = 3000, 110, 2890, 690
PAPER, INK, SEC, RULE = '#faf9f5', '#141413', '#4a4843', '#dcd7ca'
RUST, DEEP, BLUE = '#c9694a', '#7a2a12', '#1d5c96'
STEP, MARK = 21, {'THA': 'Thailand', 'PAN': 'Panama', 'CRI': 'Costa Rica'}


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def px(y):
    return X0+(y-1961)*(R-X0)/64


def main(out):
    t = lambda n: list(csv.DictReader((HERE.parent/'tables'/n).open(encoding='utf-8'), delimiter='\t'))
    aid = {r['iso']: r for r in t('AID_BY_YEAR.tsv')}
    rows = [r for r in t('WHOLE.tsv') if r['in_the_98'] == 'yes']
    still = [r for r in rows if r['verdict'] != 'out of the count']
    off = sorted((r for r in rows if r['verdict'] == 'out of the count'), key=lambda r: (int(r['last_year_with_aid_to_2024']), r['country']))
    plain = [r for r in still if r['iso'] not in MARK]
    for k, at in (('THA', 20), ('PAN', 26), ('CRI', 32)):        # all three have aid in every year, so they may stand anywhere among those rows
        plain.insert(at, next(r for r in still if r['iso'] == k))
    still = plain
    top = 655
    yo = top+90+len(still)*STEP+70
    names = yo+len(off)*STEP+100
    H = names+4*100+30+4*62+60
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    tf = font(186, 650, True)
    g.text((L, 230), f'{len(rows)} countries got American aid', font=tf, fill=INK, anchor='ls')
    a = 'in the 1960s. '
    g.text((L, 430), a, font=tf, fill=INK, anchor='ls')
    g.text((L+tf.getlength(a), 430), f'{len(still)} still got it.', font=tf, fill='#9a3e20', anchor='ls')
    g.text((L, 556), 'Still in 2024. One row a country, filled in each year with American economic aid.', font=font(70, 520), fill=SEC, anchor='ls')
    for d in (1961, 1980, 2000, 2024):
        x = px(d) if d < 2024 else R
        g.text((x, top+62), str(d), font=font(76, 600), fill=SEC, anchor={1961: 'ls', 2024: 'rs'}.get(d, 'ms'))
    for y0, part in ((top+90, still), (yo, off)):
        for i, r in enumerate(part):
            y = y0+i*STEP
            c = BLUE if part is off else DEEP if r['iso'] in MARK else RUST
            for d in range(1961, 2025):
                if float(aid[r['iso']][str(d)]) > 0:
                    g.rectangle((round(px(d)), y+1, round(px(d+1))-4, y+STEP-(4 if r['iso'] not in MARK else 1)), fill=c)
            if r['iso'] in MARK:
                g.text((X0-28, y+STEP/2), MARK[r['iso']], font=font(86, 700), fill=DEEP, anchor='rm')
    for y, n, s, c in ((top+80, len(still), ('still on it', 'in 2024'), RUST), (yo-20, len(off), ('out of the', 'count'), BLUE)):
        f = font(230, 700, True)
        c = '#9a3e20' if c == RUST else c
        g.text((L-6, y+165), str(n), font=f, fill=c, anchor='ls')
        for k, z in enumerate(s):
            g.text((L, y+165+92*(k+1)), z, font=font(84, 650), fill=c, anchor='ls')
    f, y = font(80, 620), names+76
    cols = [L, L+570, L+1300, L+2060]
    order = [f"{SHORT.get(r['iso'], r['country'])} {r['last_year_with_aid_to_2024']}" if r['iso'] != 'ISR' else 'Israel*' for r in off]
    for i, s in enumerate(order):
        g.text((cols[i % 4], y+(i//4)*100), s, font=f, fill=BLUE, anchor='ls')
    g.text((cols[1], y+300), '(last year in the count)', font=font(70, 500), fill=SEC, anchor='ls')
    y = names+4*100+30
    for s in ('In the 1960s: aid in at least 3 years of 1961 to 1970. On it in 2024: all but two of the 85 for $1 million or more.',
              '*The OECD stopped counting Israel after 1996. Big American economic grants ran on until 2007, and military aid still runs.',
              'Military aid is in no row. Many countries got richer, those on aid and those out of the count.',
              'Source: what the United States reports to the OECD, gross official development assistance.'):
        y += 62
        g.text((L, y), s, font=font(49, 500), fill=SEC, anchor='ls')
    print(im.size, round(H/W, 3))
    im.save(out)
    for w, name in ((1000, 'preview1000.png'), (390, 'preview390.png')):
        im.resize((w, round(H*w/W)), Image.Resampling.LANCZOS).save(Path(out).parent/name)


SHORT = {'TTO': 'Trinidad'}
if __name__ == '__main__':
    main(sys.argv[1])
