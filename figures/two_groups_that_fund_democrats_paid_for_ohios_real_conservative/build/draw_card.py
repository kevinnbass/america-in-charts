"""Draws CARD.png and three previews: the ad, every gift of the two groups in 2026, what the PAC spent, what its reports showed."""
import csv
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def num(s):
    return float(s.strip('$%').replace(',', ''))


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

    def crop(name, x, y, x2):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (x2-x-50)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+44
        d.rectangle((x, y, x2, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x2-3, y+h-3), fill='white')
        im.paste(z, (x+25, y+22))
        return y+h

    def dot(x, y, r, c):
        big = Image.new('L', (int(8*r)+16, int(8*r)+16), 0)
        ImageDraw.Draw(big).ellipse((8, 8, 8+8*r, 8+8*r), fill=255)
        m = big.resize((big.width//4, big.height//4), Image.Resampling.LANCZOS)
        im.paste(c, (round(x-m.width/2), round(y-m.height/2)), m)

    def line(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    G = table('gifts_of_the_two_groups')
    K = {r['what']: r['count'] for r in table('what_was_counted')}

    t(L, 200, 'Two groups that fund Democrats paid', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'for Ohio’s “real conservative”', 206, 600, RUST, serif=True)
    t(L, 526, 'An ad in the Ohio Senate race of November 3, 2026, and who gave the money to the PAC behind it', 58, 450, SEC, width=RR-L)
    line(572)

    t(L, 664, '1  What the ad told voters in Ohio', 66, 780)
    y = crop('ad.png', L, 706, 2400)
    t(L, y+58, 'The Washington Sun, Oct. 31, 2026. Bill Redpath is the Libertarian who was on the ballot.', 46, 450, MUTE, width=2300)
    x = 2480
    t(x, 850, K['raised by Buckeye Freedom'], 200, 650, RUST, serif=True, width=RR-x)
    for i, s in enumerate(('is what the PAC, Buckeye', 'Freedom, raised. All of it came', 'from two groups, two weeks', 'before the election.')):
        t(x, 950+i*78, s, 60, 560, width=RR-x)
    t(x, 1310, 'American Opportunity Action', 54, 700, width=RR-x)
    t(x, 1376, K['to it from American Opportunity Action'], 60, 700, RUST, serif=True)
    t(x, 1460, 'Opportunity Action Fund', 54, 700, width=RR-x)
    t(x, 1526, K['to it from Opportunity Action Fund'], 60, 700, RUST, serif=True)
    y = max(y+58, 1526)+50
    line(y)

    t(L, y+92, '2  In the same year, the two gave $21 million to elect Democrats to the Senate', 66, 780, width=RR-L)
    t(L, y+164, 'Every gift of 2026 to SMP, the big super PAC for Democratic senators, and to Buckeye Freedom. One dot is one gift, its area the dollars. M is a million.', 50, 450, SEC, width=RR-L)
    X1, X2, D1, D2 = 800, 2990, date(2026, 3, 20), date(2026, 12, 10)

    def at(s):
        return X1+(X2-X1)*(date.fromisoformat(s)-D1).days/(D2-D1).days
    top = y+262
    rows, yy = [], top
    for who in ('American Opportunity Action', 'Opportunity Action Fund'):
        rows.append((who, yy+50, yy+180, yy+370))
        yy += 480
    end = yy-20
    for day, s, c, a in (('2026-11-03', 'Election, Nov. 3', INK, 'r'), ('2026-12-03', 'Donors named, Dec. 3', INK, 'm')):
        d.line((at(day), top, at(day), end), fill=c, width=4)
        t(at(day)+(20 if a == 'r' else 60), top-18, s, 46, 700, c, a)
    t(RR, top-18, 'Together', 46, 700, SEC, 'r')
    for m, s in enumerate(('April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'), 4):
        a = at(f'2026-{m:02d}-01')
        d.line((a, end-14, a, end+10), fill=MUTE, width=3)
        if m < 12:
            t((a+at(f'2026-{m+1:02d}-01'))/2, end+52, s, 46, 450, MUTE, 'm')
    d.line((X1, end, X2, end), fill=MUTE, width=3)
    small = {'2026-10-28', '2026-10-30'}
    for who, h, y1, y2 in rows:
        t(L, h, who, 56, 750, width=X1-L+300)
        for to, yr, c, lab in (('SMP', y1, BLUE, 'to SMP'), ('Buckeye Freedom PAC', y2, RUST, 'to Buckeye Freedom')):
            t(L, yr+16, lab, 54, 600, c, width=X1-L-40)
            d.line((X1, yr, X2, yr), fill=RULE, width=3)
            g = [r for r in G if r['giver'] == who and r['receiver'] == to]
            for r in g:
                v, a = num(r['dollars']), at(r['day'])
                q = 57*(v/4.5e6)**.5
                dot(a, yr, q, c)
                if to != 'SMP':
                    d.rectangle((a-q-590, yr-30, a-q-8, yr+30), fill=PAPER)
                    t(a-q-20, yr+17, r['dollars']+date.fromisoformat(r['day']).strftime(' on Oct. %-d'), 52, 700, c, 'r')
                elif r['day'] in small:
                    t(a+q, yr-q-22, f'${v/1e6:g}M', 46, 600, c, 'r')
                else:
                    down = r['day'] in ('2026-09-24', '2026-09-11', '2026-07-28')
                    t(a, yr+q+46 if down else yr-q-16, f'${v/1e6:g}M', 46, 600, c, 'm')
            total = K[('to SMP from ' if to == 'SMP' else 'to it from ')+who]
            need(num(total) == sum(num(r['dollars']) for r in g), 'sum of '+who)
            t(RR, yr+22, total, 74, 650, c, 'r', serif=True, width=RR-X2-20)
    d.line((L, top+455, RR, top+455), fill=RULE, width=3)
    y = end+90
    line(y)

    # left: what it spent; right: what its reports showed
    M = 1500
    t(L, y+92, '3  Half for him, half against the Republican', 62, 780, width=M-L)
    total = num(K['spent on ads, mail and texts'])
    for i, (k, s, c) in enumerate((('for Bill Redpath', 'for Bill Redpath, Libertarian', RUST), ('against Jon Husted', 'against Senator Jon Husted, Republican', '#6d675b'))):
        b = y+140+i*188
        w = (M-L)*num(K[k])/total*1.9
        d.rectangle((L, b, L+w, b+92), fill=c)
        t(L+26, b+69, K[k], 70, 700, 'white', serif=True)
        t(L, b+148, s, 52, 560, width=M-L)
    t(M+100, y+92, '4  Before the vote, its reports showed $0', 62, 780, width=RR-M-100)
    z = crop('zero.png', M+100, y+132, RR)
    t(M+100, z+58, 'Campaign Legal Center, Dec. 2, 2026. The PAC named its donors on Dec. 3.', 46, 450, MUTE, width=RR-M-100)
    d.line((M+50, y+30, M+50, y+482), fill=RULE, width=3)
    y = y+512
    line(y)

    C = (('One has a famous backer', '$17 million', ('from two groups in George Soros’s', 'Open Society network to American', 'Opportunity Action in 2025, which', 'gave Media Matters $3.25 million')),
         ('The pollster', K['to Impact Research'], ('from Buckeye Freedom to Impact', 'Research, the firm of Joe Biden’s', 'chief pollster in 2020')),
         ('The Democratic mailer', '“MAGA”', ('is what a mailer called Redpath. The', 'Ohio Democratic Party paid for it. He', 'says that he isn’t a Trump supporter.')),
         ('Republicans did it, too', '$2.6 million', ('from Conservative Americans PAC', 'to a PAC that pushed a socialist', 'in the same race')))
    need(num(K['from the two groups of Soros\'s network']) == 17e6 and num(K['to Enough Promises Ohio, the other side\'s PAC']) == 2.6e6 and num(K['from American Opportunity Action to Media Matters']) == 3.25e6, 'the sums below')
    w = 802
    for i, (h, n, s) in enumerate(C):
        x = L+i*(w+64)
        t(x, y+88, h, 54, 780, width=w)
        t(x, y+198, n, 108, 650, INK, serif=True)
        for j, v in enumerate(s):
            t(x, y+268+j*60, v, 48, 500, SEC, width=w)
        if i:
            d.line((x-32, y+30, x-32, y+456), fill=RULE, width=3)
    y += 482
    line(y)
    for s, wt, col in ((f"Against a big reading: Democrat Sherrod Brown won by {K[chr(66)+'rown'+chr(39)+'s lead']} votes, and Redpath got {K['votes for Bill Redpath']} in all.", 650, INK),
                       (f"Soros’s network gave {K['share of Soros'+chr(39)+'s network']} of what American Opportunity Action took in during 2025, for “nonpartisan” civic engagement.", 450, SEC),
                       ('Redpath told The Washington Sun that he is conservative on the economy but “generally not on social issues”.', 450, SEC),
                       ('Sources: Federal Election Commission, reports up to Nov. 23, 2026; tax returns for 2025; InfluenceWatch; Harvard; WOSU; Wikipedia. Yellow marks are ours.', 450, MUTE)):
        y += 68
        t(L, y, s, 50, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
