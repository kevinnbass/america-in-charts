"""Draws CARD.png and three previews: the plan of the ads cut out of the news page, and every receiver of the fund that paid the group."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#d8d2c4', '#f6df8e'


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

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, z in enumerate(words):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    Q = {r['what']: r for r in table('quotations')}
    N = {r['what']: r['count'] for r in table('what_was_counted')}
    R = table('receivers_of_the_fund')
    usd = lambda s: int(s.strip('$').replace(',', ''))
    ff, dd = usd(N['dollars to Future Forward USA Action']), usd(N['dollars to Defending Democracy Together'])
    need(dd == 2000000 and ff//dd == 28 and sum(usd(r['dollars']) for r in R) == usd(N['dollars in all grants']), 'the sums')
    need('71% said that Congress should not' in Q['the poll']['exact words'] and 'more than 50 Republican voters' in Q['the videos']['exact words'], 'poll and videos')

    def crop(name, x, y, w, pad=26):
        """a cut-out, w pixels wide with its frame; gives back its lower edge"""
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            z = z.resize((w-2*pad, round(z.height*(w-2*pad)/z.width)), Image.Resampling.LANCZOS)
        low = y+z.height+2*pad
        d.rectangle((x, y, x+w, low), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+w-3, low-3), fill='#ffffff')
        im.paste(z, (x+pad, y+pad))
        return low

    t(L, 184, 'Group behind Republicans for Ukraine', 200, 600, serif=True, width=RR-L)
    t(L, 406, 'took $2 million from a pro-Biden fund', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 520, 'The group is Defending Democracy Together. The money came from the Impetus Fund.', 72, 450, SEC, width=RR-L)
    d.line((L, 566, RR, 566), fill=INK, width=4)

    t(L, 660, '1  How the ads work, in the words of the campaign’s strategy director', 78, 780, width=RR-L)
    cw, x = 2480, L+2480+80
    y0 = 706
    y = crop('words', L, y0, cw)
    t(x, y0+210, '$2 million', 250, 700, RUST, serif=True, width=RR-x)
    for k, s in enumerate(('to the group behind the ads,', 'from the fund that gave', f'${ff/1e6:.1f} million to the nonprofit', 'behind Biden’s outside spending')):
        t(x, y0+322+k*80, s, 57, 600, width=RR-x)
    t(L, y+70, 'Voice of America, August 16, 2023', 56, 500, MUTE)
    y += 126
    w = (RR-L-3*70)//4
    for k, (big, one, two) in enumerate((('50+', 'Republican voters sent', 'in videos for the aid'), ('71%', 'of Republicans were against', 'more money for Ukraine'), (N['cost of Republicans for Ukraine in 2023'], 'was the cost of the', 'campaign in 2023'), (N['members on the report card'], 'House Republicans were given', 'a grade, no Democrat was'))):
        x = L+k*(w+70)
        d.line((x, y, x+w, y), fill=RULE, width=4)
        t(x, y+132, big, 130, 650, serif=True, width=w)
        t(x, y+212, one, 60, 500, SEC, width=w)
        t(x, y+284, two, 60, 500, SEC, width=w)
    y += 336
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, '2  The fund gave 28 times as much to the nonprofit behind Biden’s outside spending', 78, 780, width=RR-L)
    t(L, y+180, f"All {N['receivers']} receivers of the Impetus Fund, July 2020 to June 2025, by its {N['tax returns of the fund']} tax returns", 62, 450, SEC, width=RR-L)
    y += 226
    x0, top, full = 1130, max(usd(r['dollars']) for r in R), 1900
    for k, r in enumerate(R):
        biden, group = r['receiver'] == 'Future Forward USA Action', r['receiver'] == 'Defending Democracy Together'
        col = BLUE if biden else RUST if group else SEC
        step = 210 if biden else 92
        base = y+(90 if biden else 66)
        t(L, base, r['receiver'], 66 if biden or group else 60, 750 if biden or group else 480, col, width=x0-L-30)
        b = max(4, round(full*usd(r['dollars'])/top))
        d.rectangle((x0, base-52, x0+b, base+8), fill=col if biden or group else PALE)
        t(x0+b+24, base, r['dollars'], 74 if biden else 62, 750 if biden or group else 520, col)
        if biden:
            t(L, base+82, 'The nonprofit behind the outside spending for Biden and Harris in 2024. $55,851,537 of it came in the year of the 2020 election.', 58, 480, SEC, width=RR-L)
        y += step
        if k == 2:
            ya = y
    # beside the short bars: one of the two gifts
    x, w = 1960, RR-1960
    t(x, ya+66, 'One of the two gifts, cut out of the tax return', 66, 750, width=w)
    z = crop('gift', x, ya+100, w, 30)
    t(x, z+110, 'It names no project.', 100, 700, serif=True)
    z = para(x, z+200, 'The purpose on both gifts reads “Civil rights, social action, advocacy”. The tax returns don’t say that the money paid for the Ukraine ads.', 62, w, 450, SEC, 1.32, False)
    need(z < y-40, 'the gift runs into the foot')
    y += 26
    d.line((L, y, RR, y), fill=INK, width=4)
    need(Q['the rule on candidates']['exact words'].startswith('FUNDS MAY NOT BE USED TO SUPPORT OR OPPOSE ANY CANDIDATE'), 'the rule')
    for s, col in (('The fund’s tax returns say that its grants may not be used “to support or oppose any candidate for public office”.', SEC),
                   ('The leaders are conservatives themselves: a Republican pollster and the pundit Bill Kristol. The voters in the videos are Republicans.', SEC),
                   ('The fund gave to many. Most of its money for the nonprofit behind Biden’s outside spending came years before the gifts to the group.', SEC),
                   ('The 71% are from a CNN poll of 2023. The grades are of April 2024. The gifts came between July 2023 and June 2025.', SEC),
                   ('Sources: tax returns at the IRS (data files, drawn in a browser), Voice of America, Republicans for Ukraine, Sludge. Yellow is ours.', MUTE)):
        y += 74
        t(L, y, s, 56, 700 if s.startswith('The fund’s tax returns') else 450, INK if s.startswith('The fund’s tax returns') else col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
