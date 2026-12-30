"""Draws CARD.png and three previews: Third Way's website beside its tax return, its ten gifts of 2024, and all 417 gifts that speak of extremism."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#c3bcac'
NAMES = {'PROTECT OUR FAMILIES INC': 'Protect Our Families', 'NATIONAL URBAN LEAGUE INC': 'National Urban League', "YOUNG PEOPLE'S ALLIANCE EDUCATION FUND": 'Young People’s Alliance Education Fund', 'CIVIC ATTENTION INC': 'Civic Attention', 'FOR FACTS SAKE': 'For Facts Sake', 'THE WELCOME PARTY INC': 'The Welcome Party', 'THE NEXT 50 NETWORK LLC': 'The Next 50 Network', 'FOR FACTS SAKE ACTION': 'For Facts Sake Action', 'THE NEWDEAL FORUM': 'The NewDEAL Forum', 'COMMON SENSE COALITION': 'Common Sense Coalition'}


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

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, width):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (width-46)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+44
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+23, y+22))
        return y+h

    G, E = table('third_way_gifts_2024'), table('all_417_gifts_with_the_word')
    top, right, left = G[0], sum(r['side named'] == 'right' for r in E), sum(r['side named'] == 'left' for r in E)
    need(len(G) == 10 and top['dollars'] == '475000' == max(G, key=lambda r: int(r['dollars']))['dollars'] and 'RIGHT-WING EXTREMISM' in top['purpose as printed'], 'the ten gifts')
    need((len(E), right, left) == (417, 6, 0), 'the 417 gifts')
    mod = [int(r['dollars']) for r in G if r['kind'] == 'moderate power']
    need(len(mod) == 7, 'moderate power')

    t(L, 200, 'Extremism “on both sides”, they say.', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'The $475,000 names one side.', 206, 600, RUST, serif=True)
    t(L, 526, 'Third Way, a Washington think tank: its website, read on December 30, 2026, beside its tax return for 2024.', 58, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 672, 'Its website', 66, 780)
    y = crop('website.png', L, 706, RR-L)
    t(L, y+100, 'Its tax return: three lines on its largest gift, as the IRS publishes them', 66, 780)
    top_y = y+134
    y = crop('gift.png', L, top_y, 2440)
    x = 2620
    t(x, top_y+186, '$'+format(int(top['dollars']), ','), 210, 650, RUST, serif=True, width=RR-x)
    for i, s in enumerate(('Third Way’s largest gift', 'of 2024, to a group in', 'Salt Lake City')):
        t(x, top_y+300+i*82, s, 66, 550, INK, width=RR-x)
    y += 56
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, 'All ten gifts on that return. One names extremism.', 76, 780, width=RR-L)
    y += 146
    x0, full = 1290, 1130
    for r in G:
        one = r['kind'] == 'extremism'
        v = int(r['dollars'])
        t(L, y+58, NAMES[r['group']], 54, 750 if one else 520, RUST if one else INK, width=x0-L-30)
        w = round(full*v/475000)
        d.rectangle((x0, y+16, x0+w, y+66), fill=RUST if one else GRAY)
        z = t(x0+w+22, y+58, f'${v:,}', 54, 750, RUST if one else INK)
        s = {'extremism': '“right-wing extremism”', 'moderate power': '“moderate power”'}.get(r['kind']) or ('start and expand businesses' if 'BUSINESSES' in r['purpose as printed'] else 'clean energy')
        t(2760, y+58, s, 54, 750 if one else 450, RUST if one else SEC, width=RR-2760)
        y += 80
    y += 36
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, f'{len(E)} gifts in the IRS data have the word extremism or extremist', 76, 780, width=RR-L)
    y += 150
    n, step = 70, (RR-L)/70
    for i in range(len(E)):
        cx, cy = L+step*(i % n+.5), y+step*(i//n+.5)
        d.ellipse((cx-17, cy-17, cx+17, cy+17), fill=RUST if i < right else GRAY)
    y += step*((len(E)-1)//n+1)+20
    for xx, num, s, c in ((L, right, 'say right-wing, far-right or hard-right', RUST), (1790, left, 'say left-wing or far-left', INK)):
        z = t(xx, y+112, str(num), 150, 700, c, serif=True)
        t(xx+z+30, y+104, s, 64, 650, c, width=1600-z)
    y += 158
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in ((f'Most gifts against extremism name no side. Seven of the ten gifts, ${sum(mod):,} together, are for “moderate power”.', SEC),
                   ('Third Way also warns Democrats against going too far left. What the $475,000 paid for is open. Some givers name the “radical left”, without the word extremism.', SEC),
                   ('Sources: Third Way, About; IRS, tax return of Third Way for 2024 (Schedule I, gifts in the U.S.); 24.9 million gifts in IRS data, tax years 2014 to 2025. One dot is one gift.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
