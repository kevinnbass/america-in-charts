"""Draws CARD.png and three previews: the goal and the count out of a memo, what two newspapers wrote, and the money."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK, GRAY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e', '#a39c8c'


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

    def marked(x, y, parts, size):
        for s, on in parts:
            f = font(size, 480, True)
            n = d.textlength(s, font=f)
            if on:
                d.rectangle((x-6, y-size*.84, x+n+6, y+size*.28), fill=MARK)
            d.text((x, y), s, fill=INK, font=f, anchor='ls')
            x += n
        need(x < RR-20, 'quotation too wide')

    def frame(y, names):
        """lines of the real page under each other in one frame"""
        zs = []
        for n in names:
            with Image.open(ROOT/'build/crops'/(n+'.png')) as z:
                zs.append(z.convert('RGB'))
        need(all(z.width <= RR-L-56 for z in zs), 'crop too wide')
        gap = 14
        h = sum(z.height for z in zs)+gap*(len(zs)-1)+48
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        yy = y+24
        for z in zs:
            im.paste(z, (L+28, yy))
            yy += z.height+gap
        return y+h

    q = {r['id']: r['exact words'] for r in table('quotations')}
    money = {int(r['year']): int(r['dollars']) for r in table('money')}
    need('over 65 Town Halls' in q['count'] and 'more than 60 town hall' in q['dispatched'], 'the counts')

    t(L, 212, 'An immigration group recruited', 200, 600, serif=True, width=RR-L)
    t(L, 412, 'conservatives for more than 65 town halls', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 524, 'The National Immigration Forum, summer of 2013. It wanted House Republicans to pass immigration reform.', 62, 450, SEC, width=RR-L)
    d.line((L, 576, RR, 576), fill=INK, width=4)

    t(L, 678, '1  The memo says so', 78, 780)
    t(L, 760, 'The goal', 54, 650, SEC)
    y = frame(786, ('goal1', 'goal2', 'goal3'))
    t(L, y+76, 'The count', 54, 650, SEC)
    y = frame(y+102, ('count',))
    t(L, y+68, 'Memo of the National Immigration Forum Action Fund, September 12, 2013, page 2', 50, 450, MUTE)
    y += 118
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+102, '2  Two newspapers wrote it, too', 78, 780)
    t(L, y+188, 'Roll Call, August 5, when the recess began', 54, 650, SEC)
    a, b = 'The forum is ', "making sure its supporters show up to members' town halls."
    need(a+b == q['plan'], 'Roll Call')
    marked(L, y+290, (('“'+a, 0), (b.replace("'", '’')+'”', 1)), 92)
    t(L, y+398, 'The New York Times, September 8, as the recess ended', 54, 650, SEC)
    y = frame(y+424, ('times1', 'times2'))+50
    d.line((L, y, RR, y), fill=INK, width=4)

    x2 = 2330
    t(L, y+102, '3  The action fund’s money jumped', 78, 780)
    t(L, y+176, 'Income in a year, for all its work', 54, 500, SEC)
    full = 900
    for i, (yr, col) in enumerate(((2012, GRAY), (2013, RUST))):
        yy = y+220+i*190
        t(L, yy+104, str(yr), 66, 700)
        n = round(full*money[yr]/money[2013])
        d.rectangle((L+190, yy+10, L+190+n, yy+150), fill=col)
        t(L+190+n+34, yy+122, f'${money[yr]:,}', 150 if i else 100, 650, col if i else INK, serif=True)
    d.line((x2-70, y+50, x2-70, y+590), fill=RULE, width=4)
    ford = [money[k] for k in (2019, 2020, 2021)]
    need(ford == [100000]*3, 'three payments of $100,000')
    t(x2, y+102, 'Ford paid the network later', 78, 780, width=RR-x2)
    t(x2, y+262, f'${sum(ford):,}', 150, 650, serif=True)
    for i, s in enumerate(('from the Ford Foundation, 2019 to 2021,', '$100,000 a year, to “broaden base of', 'immigration supporters”')):
        t(x2, y+356+i*76, s, 58, 480, width=RR-x2)
    y += 630
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Opponents of the bill planned to bring their people to town halls, too. The Times saw little effect in Washington.', SEC),
                   ('It was no secret: Roll Call reported it that August. The memo calls the recruits conservative leaders and speaks of no pay.', SEC),
                   ('The income is for everything the fund did, not only for town halls. Ford’s money came six years later.', SEC),
                   ('Sources: the memo, page 2, with the Times story on pages 47 and 48; Roll Call; tax returns of the action fund and of Ford. The yellow is ours.', MUTE)):
        y += 72
        t(L, y, s, 54, 450, col, width=RR-L)
    y = int(y+60)
    need(y <= 1.2*W, 'too tall')
    return im.crop((0, 0, W, y))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
