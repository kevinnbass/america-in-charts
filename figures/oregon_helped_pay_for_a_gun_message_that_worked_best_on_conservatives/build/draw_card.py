"""Draws CARD.png and three previews out of tables/ and build/crops."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#c9c3b4'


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
    Q = {r['key']: r['exact words'] for r in table('quotations')}
    V = {r['name in the study']: r['percent who would get the shot as soon as possible'] for r in table('vaccine_slogans') if r['survey'] == 'second'}
    award = [int(r['dollars']) for r in table('cdc_awards_to_the_center') if r['fiscal year'] == '2015']
    need(len(award) == 1 and len(V) == 5, 'the award or the slogans')

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None, a='l'):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 46, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, c=INK, lh=1.24, serif=False):
        line, f = '', font(size, w, serif)
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y, line = y+size*lh, z
            else:
                line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y+size*lh

    def crop(name, x, y, width, pad=0):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (width-2*pad)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        if pad:
            d.rectangle((x, y, x+width, y+z.height+2*pad), fill='#bdb6a6')
            d.rectangle((x+3, y+3, x+width-3, y+z.height+2*pad-3), fill='white')
        im.paste(z, (int(x+pad), int(y+pad)))
        return y+z.height+2*pad

    t(L, 196, 'Oregon helped pay for a gun message', 206, 600, serif=True, width=RR-L)
    t(L, 404, 'that worked best on conservatives', 206, 600, RUST, serif=True, width=RR-L)
    need('more than 800 gun owners' in Q['test'] and '39 adult gun owners' in Q['interviews'], 'the numbers')
    t(L, 516, 'Tested on more than 800 gun owners. It asks: in a suicide crisis, let somebody else keep the guns for a while.', 62, 450, SEC, width=RR-L)
    d.line((L, 562, RR, 562), fill=INK, width=4)

    t(L, 654, '1  The brochure that the Oregon Health Authority offers on its website', 72, 780, width=RR-L)
    y = 696
    cw, low = 675, y+1380
    with Image.open(ROOT/'build/crops/cover.png') as z:
        z = z.convert('RGB')
        z = z.resize((cw, round(z.height*cw/z.width)), Image.Resampling.LANCZOS)
        im.paste(z.crop((0, 0, cw, low-y)), (L, y))
    x = L+cw+30
    with Image.open(ROOT/'build/crops/we_believe.png') as z:
        navy = z.convert('RGB').getpixel((5, 5))
    a = y+round((RR-x)*.81*1267/2871)
    d.rectangle((x, y, RR, a-1), fill=navy)
    crop('we_believe.png', x, y, round((RR-x)*.81))
    a += 30
    with Image.open(ROOT/'build/crops/flag.png') as z:
        fw = round((low-a)*z.width/z.height)
    crop('flag.png', x, a, fw)
    x += fw+50
    t(x, a+132, f'${award[0]:,}', 170, 700, RUST, serif=True)
    para(x, a+220, 'from the CDC in 2015 for a suicide research center at the University of Rochester. It helped pay for the study behind these words, and so did Oregon’s health agency. The sum is for the whole center.', 58, RR-x, 500, SEC, 1.2)
    y = low+40
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+92, '2  On whom it worked best', 72, 780, width=RR-L)
    y += 172
    x = 2210
    t(L, y, 'Out of the summary of the team’s study of 2020', 54, 600, SEC)
    t(x, y, 'The first study, published in 2017', 54, 600, SEC)
    b = crop('summary.png', L, y+34, 2030, 50)
    v = y+92
    for big, s in (('39', 'gun owners in rural Oregon were interviewed for the words'), ('800+', 'gun owners got one of four messages in the survey')):
        t(x, v+46, big, 120, 700, serif=True)
        para(x+350, v+2, s, 56, RR-x-350, 500, SEC, 1.18)
        v += 150
    v = para(x, v+6, 'The usual advice alone did no better than one sentence. With the new page, gun owners were the likeliest to say they’d act.', 54, RR-x, 600, INK, 1.22)
    y = max(b, v-54)+40
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+92, '3  In 2021 two of the researchers tested slogans for the COVID vaccine', 72, 780, width=RR-L)
    y += 172
    t(L, y, 'The four slogans. A page of vaccine facts came right after them.', 54, 600, SEC, width=2030)
    t(x, y, 'Said they’d get the shot “as soon as possible”', 54, 600, SEC, width=RR-x)
    b = crop('slogans.png', L, y+34, 2030, 48)
    v = y+52
    for key, lab in (('control', 'No slogan'), ('choice', 'Choice'), ('families', 'Families'), ('government', 'Government'), ('liberty', 'Don’t tread')):
        on = key == 'liberty'
        t(x, v+38, lab, 54, 750 if on else 500, RUST if on else INK)
        x0, n = x+350, float(V[key])
        d.rectangle((x0, v-4, x0+n*14, v+44), fill=RUST if on else GRAY)
        t(x0+n*14+20, v+40, V[key]+'%', 54, 750, RUST if on else INK)
        v += 66
    y = max(b, v)+70
    need('were small' in Q['small'] and 'program evaluation' in Q['evaluation'] and 'Deschutes County Health Department' in Q['evaluation'], 'the new passages')
    t(L, y, f'After “Don’t tread on me”, {V["liberty"]}% against {V["control"]}% without a slogan. The study itself says that the effects “were small”.', 54, 600, INK, width=RR-L)
    y += 58
    x = 1300
    b = crop('evaluation.png', x, y+66, RR-x, 48)
    t(x, y+44, 'Out of the study, on its two surveys', 54, 600, SEC)
    t(L, y+128, '“You don’t have to', 122, 650, RUST, serif=True, width=x-L-60)
    t(L, y+250, 'trust the government”', 122, 650, RUST, serif=True, width=x-L-60)
    para(L, y+336, 'Tested in a review at a county health department. That is the government, too.', 56, x-L-60, 600, INK, 1.2)
    y = max(b, y+410)+40
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('It is suicide prevention, and a gun kept away in a crisis can save a life. “Worked” means answers in a survey: gun owners said what they would do.', SEC),
                 ('The researchers say the slogans aren’t a way to get people to take the vaccine, but a way to get information heard. The state’s website', SEC),
                 ('does say that the brochure is based on research with rural Oregonians. Percentages: the second of two surveys. Suicide & Crisis Lifeline: 988.', SEC),
                 ('Sources: brochure of May 1, 2023; Social Science & Medicine, 2020; Oregon State University, 2017; NIH database; PLOS One, Sept. 16, 2026. The marks are ours.', MUTE)):
        y += 63
        t(L, y, s, 52, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    need(p.height <= 1.2*p.width, 'too tall')
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
