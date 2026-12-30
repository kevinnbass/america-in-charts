"""Draws CARD.png and three previews: a sentence of the report beside a sentence of the ad, and what the survey found."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#e6e1d5'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, right):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (right-x-46)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+44
        d.rectangle((x, y, right, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, right-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+23, y+22))
        return y+h

    S = {r['id']: r for r in table('survey_numbers')}
    C = {r['id']: r for r in table('campaign_numbers')}
    A = table('the_six_ads')
    money = next(r['exact words'] for r in table('quotations') if r['what'] == 'the sum')
    need(len(A) == 6 and all(r['the word tax can be read'] == 'no' for r in A), 'the six ads')
    shown = int(C['shown']['together'].replace(',', ''))

    t(L, 205, 'A gun tax in the report.', 226, 600, serif=True, width=RR-L)
    t(L, 435, '“Your contributions” in the ad.', 226, 600, RUST, serif=True, width=RR-L)
    t(L, 552, f'A federal grant of {money} paid for a survey of gun owners, and for ads in Texas and Tennessee in 2024.', 64, 450, SEC, width=RR-L)
    d.line((L, 600, RR, 600), fill=INK, width=4)
    t(L, 698, '1  The report says what the ads were for', 74, 780)
    y = crop('goal.png', L, 736, RR)
    y += 106
    t(L, y, 'What people in Texas got to read', 74, 780)
    top = y+38
    y = crop('texas_ad.png', L, top, 2440)
    x = 2520
    t(x, top+150, f'{shown/1e6:.1f} million', 170, 600, RUST, serif=True, width=RR-x)
    t(x, top+228, 'times the ads were shown,', 60, 500, SEC)
    t(x, top+302, 'in Texas and Tennessee', 60, 500, SEC)
    t(x, top+498, '0 of 6', 170, 600, RUST, serif=True)
    t(x, top+576, 'ads printed in the report', 60, 500, SEC)
    t(x, top+650, 'show the word “tax”', 60, 500, SEC)
    y += 62
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, f'2  First they asked {int(S["knew"]["people asked"]):,} people who shoot or own a gun, but don’t hunt', 74, 780, width=RR-L)
    y += 150
    x0, x1 = 1660, 3240
    for key, a, b in (('knew', 'Knew that there is such a tax', ''),
                      ('waste', 'Said the money is wasted, or gave an', '“anti-government response”'),
                      ('self', 'Feel better about themselves when they', 'hear that their purchases help wildlife'),
                      ('support', 'Support the program,', 'once it was explained to them')):
        v = int(S[key]['percent'])
        t(L, y+(64 if b else 98), a, 70, 550)
        if b:
            t(L, y+136, b, 70, 550)
        d.rectangle((x0, y+28, x1, y+128), fill=PALE)
        d.rectangle((x0, y+28, x0+round((x1-x0)*v/100), y+128), fill=RUST if key == 'self' else BLUE)
        t(x1+30, y+112, f'{v}%', 104, 600, serif=True)
        y += 172
    y += 36
    t(L, y+66, 'What the study makes of the feeling', 74, 780)
    y = crop('blueprint.png', L, y+102, RR)
    y += 60
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, '3  Why the tax needed friends', 74, 780)
    y = crop('end_it.png', L, y+138, RR)
    y += 62
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in ((f'Most of them back it: {S["support"]["percent"]}% support the program, {S["oppose"]["percent"]}% oppose it. The tax pays for wildlife.', SEC),
                 ('The report prints only six of the ads. Five name firearms. The sixth, this one from Texas, goes on with “our purchases”.', SEC),
                 (f'The {S["waste"]["percent"]}% are two answers counted together, out of {int(S["waste"]["people asked"]):,} people asked. The marks are ours.', SEC),
                 ('Sources: grant F23AP00486, U.S. Fish and Wildlife Service, awarded February 2023; the survey, 2023; the report on the ads, 2024.', MUTE)):
        y += 74
        t(L, y, s, 54, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    need(p.height <= 1.2*W, 'too tall: '+str(p.height))
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
