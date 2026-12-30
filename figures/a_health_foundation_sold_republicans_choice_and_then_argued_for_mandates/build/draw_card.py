"""Draws CARD.png and three previews: the foundation's word list, its president's sentence for mandates, the days between and the poll of August."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#bdb6a6'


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
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, right, pad):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (right-x-2*pad-6)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+2*pad+6
        d.rectangle((x, y, right, y+h), fill=PALE)
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='white')
        im.paste(z, (x+3+pad, y+3+pad))
        return y+h

    cost, luntz, assets = [int(r['dollars']) for r in table('money')]
    said = ' '.join(r['exact words'] for r in table('quotations'))
    F = {r['unvaccinated adults']: int(r['personal freedom, percent']) for r in table('freedom_or_safety')}

    t(L, 192, 'A health foundation sold Republicans', 206, 600, serif=True, width=RR-L)
    t(L, 402, '“choice” and then argued for mandates', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 512, 'In 2021 the de Beaumont Foundation asked 1,019 Trump voters about the COVID shot, then told others which words to use.', 66, 450, SEC, width=RR-L)
    d.line((L, 562, RR, 562), fill=INK, width=4)
    t(L, 658, '1  March 2021: say “choice” more and “mandates” less', 74, 780)
    x2 = 2570
    y = crop('words.png', L, 700, x2-80, 0)
    # the money
    yy = 700
    w2 = RR-x2
    for n, c, lines in ((f'${cost:,}', RUST, ('cost of the foundation’s polls and', 'focus groups on COVID in 2021')),
                        (f'${luntz:,}', RUST, ('from the foundation to the company', 'of the pollster, Frank Luntz, in 2021')),
                        (f'${assets//10**6} million', INK, ('what the foundation owned', 'at the end of 2021'))):
        d.line((x2, yy, RR, yy), fill=RULE, width=3)
        t(x2, yy+190, n, 200, 700, c, serif=True, width=w2)
        for i, s in enumerate(lines):
            t(x2, yy+282+i*68, s, 56, 500, SEC, width=w2)
        yy += 478
    y += 50
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '2  September 8, 2021: the foundation’s president argues for mandates', 74, 780, width=RR-L)
    y = crop('mandates.png', L, y+140, RR, 24)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    top, mid, x3 = y, 2150, 2270
    t(L, y+98, '3  From “if you choose to” to the mandate', 74, 780, width=mid-L)
    y += 134
    rows = (('March', 'The guide: take the shot', '“if you choose to, not because someone tells you to”', INK),
            ('April 12', 'The president of the foundation wants', '“the freedom to make the choice”\nand “almost no government mandates”', INK),
            ('May', '13 Republicans in the House make a video with its language.', 'An ad: “I fully respect that this is your decision to make”', INK),
            ('Sept. 8', 'The president of the foundation:', '“the time for education campaigns has passed”', RUST),
            ('Sept. 9', 'Joe Biden announces a rule for companies with 100 or more', 'workers: the shot or a negative test every week', INK))
    for day, a, b, c in rows:
        for part in b.split('“')[1:]:
            need(part.split('”')[0] in said, 'not among the quotations: '+part)
        d.line((L, y, mid, y), fill=RULE, width=3)
        t(L, y+92, day, 78, 700, c, serif=True)
        x = L+350
        t(x, y+74, a, 54, 500, SEC, width=mid-x)
        for i, s in enumerate(b.split('\n')):
            t(x, y+146+i*70, s, 60, 700, c, width=mid-x)
        y += 180+70*b.count('\n')
    low = y
    y = top
    t(x3, y+98, '4  August: freedom first', 74, 780, width=RR-x3)
    t(x3, y+168, 'Unvaccinated adults who put “personal', 50, 450, SEC, width=RR-x3)
    t(x3, y+230, 'freedom” before “public safety”', 50, 450, SEC, width=RR-x3)
    y += 272
    full = RR-x3-190
    for g, c in (('Republicans', RUST), ('Independents', PALE), ('Democrats', BLUE), ('All unvaccinated adults', INK)):
        t(x3, y+52, g, 54, 600, INK)
        d.rectangle((x3, y+72, x3+full, y+142), fill='#ece7db')
        d.rectangle((x3, y+72, x3+round(full*F[g]/100), y+142), fill=c)
        t(RR, y+134, f'{F[g]}%', 80, 750, INK if c == PALE else c, a='r')
        y += 184
    low = max(low, y)+16
    d.line(((mid+x3)//2, top+40, (mid+x3)//2, low-30), fill=RULE, width=3)
    y = low
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('Most of the unvaccinated Democrats put freedom first, too. The September release is about unvaccinated adults of all parties, the March guide about Trump voters.', SEC),
                 ('The guide says “less”, not “never”. The release doesn’t mention the rule that Joe Biden announced the next day.', SEC),
                 ('The $231,600 may be part of the $368,260. For the payment to the pollster’s company the tax return says only “program services”.', SEC),
                 ('Sources: de Beaumont Foundation, guide (page 4), release, poll of 956 adults, tax return for 2021; NPR; The Washington Post; DCPD-202100725.', MUTE)):
        y += 66
        t(L, y, s, 48, 450, c, width=RR-L)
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
