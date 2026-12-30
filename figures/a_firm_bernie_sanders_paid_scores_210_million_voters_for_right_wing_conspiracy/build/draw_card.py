"""Draws CARD.png and three previews: page 76 of a guide to voter scores, how its test came out, and who paid the firm."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#d8d2c4'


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

    def crop(name, y):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((RR-L-46, round(z.height*(RR-L-46)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+36
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        im.paste(z, (L+23, y+18))
        return y+h

    N = {r['what']: r['number'] for r in table('what_was_counted')}
    T, C = table('the_test_on_page_76'), table('all_42_payers')
    bern = sum(round(float(r['dollars'])*100) for r in C if r['committee'] in ('BERNIE 2016', 'BERNIE 2020'))
    need(f'{bern/100:.2f}' == N["dollars, Sanders's two campaigns for president"], 'the sum')

    t(L, 200, 'A firm Bernie Sanders paid scores', 206, 600, serif=True, width=RR-L)
    t(L, 412, '210 million voters', 206, 600, serif=True)
    t(L, 624, 'for “right_wing_conspiracy”', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 772, 'In its poll, whoever said “unlikely” counted as a believer.', 80, 550, SEC)
    d.line((L, 826, RR, 826), fill=INK, width=4)
    t(L, 922, '1  The page in the firm’s guide to its scores', 72, 780)
    y = crop('question.png', 962)
    t(L, y+70, 'Lower on the same page: who counts as a believer, and the firm’s inside name for the score', 54, 600, SEC, width=RR-L)
    y = crop('rule.png', y+98)
    t(L, y+74, 'Every voter gets the score. The guide sets a flag for the top 10 percent.', 58, 600, width=RR-L)
    y += 116
    d.line((L, y, RR, y), fill=INK, width=4)

    # left: the test; right: who paid
    x2, w1, w2 = 2080, 1800, RR-2080
    t(L, y+94, '2  Where it was surest, half said “definitely no”', 72, 780, width=w1)
    t(L, y+166, 'Its test: ten groups by score. Of 100 people in each, this many count as believers', 50, 500, SEC, width=w1)
    base, top, bw, step = y+960, y+350, 140, 180
    for i, r in enumerate(T):
        v, n = int(r['of 100, counted as believers']), int(r['of 100, said definitely no'])
        need(v+n == 100, 'of 100')
        x, last = L+i*step, i == len(T)-1
        k = (base-top)/60
        d.rectangle((x, base-v*k, x+bw, base), fill=RUST if last else PALE)
        t(x+bw/2, base-v*k-20, str(v), 92 if last else 60, 750, RUST if last else SEC, 'm')
        t(x+bw/2, base+62, r['tenth of the test group, by score'], 50, 600, SEC, 'm')
    d.line((L, base, L+9*step+bw, base), fill=INK, width=3)
    t(L, base+128, 'lowest scores', 48, 500, SEC)
    t(L+9*step+bw, base+128, 'highest scores', 48, 500, SEC, 'r')
    z = t(L, y+400, T[-1]['of 100, said definitely no'], 200, 700, INK, serif=True)
    t(L+z+36, y+326, 'of 100 in the highest group', 58, 600)
    t(L+z+36, y+400, 'had said “definitely no”', 58, 600)
    d.line((1990, y+40, 1990, base+130), fill=RULE, width=3)
    t(x2, y+94, '3  Who paid the firm', 72, 780, width=w2)
    t(x2, y+274, f'${bern/100:,.0f}', 170, 700, RUST, serif=True, width=w2)
    t(x2, y+362, 'Sanders’s two campaigns for president', 54, 600, width=w2)
    t(x2, y+430, 'for the elections of 2016 and 2020', 50, 500, SEC)
    t(x2, y+556, f'All {len(C)} payers in federal reports, 2015 to spring 2026', 54, 700, width=w2)
    yy = y+646
    for lab, key in (('Democratic', 'Democratic'), ('No party given', 'none given'), ('Independent', 'independent'), ('Republican', 'Republican')):
        n = sum(r['party in the FEC file'] == key for r in C)
        t(x2, yy, lab, 54, 500)
        if n:
            d.rectangle((x2+440, yy-46, x2+440+n*26, yy+6), fill=MUTE)
        t(x2+440+n*26+(24 if n else 0), yy, str(n), 60, 750)
        yy += 92
    t(x2, base+128, 'By party. The independent is Sanders’s Senate campaign.', 48, 500, SEC, width=w2)
    y = base+180
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (
            ('The inside name says “possible”. Sanders’s payments were for the 2016 and 2020 elections, this score is from 2025. Trump’s 2016 campaign used the firm’s models, too,', 450, SEC),
            (f'through another company. Of the guide’s {N["inside names in the guide"]} inside names, {N["inside names with right_wing"]} say right_wing (this score, and the same score turned around) and {N["inside names with left_wing"]} say left_wing.', 450, SEC),
            ('Sources: L2/Haystaq National Models User Guide 2025, pages 2, 76 and 77; Federal Election Commission; Scientific American, 2016. The yellow marks are ours.', 450, MUTE)):
        y += 68
        t(L, y, s, 49, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
