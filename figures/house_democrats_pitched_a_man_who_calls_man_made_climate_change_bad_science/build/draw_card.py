"""Draws CARD.png and three previews: the target, the pitch and the ballot line of the House Democrats' web page on Alaska, and every gift to two PACs that helped outsiders."""
import csv
import sys
from datetime import date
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


def num(s):
    return int(s.strip('$').replace(',', ''))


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

    N = {r['what']: r['count'] for r in table('what_was_counted')}
    G, V = table('gifts_of_house_majority_pac'), {(r['candidate'], r['count'].split(',')[0]): r['votes'] for r in table('votes')}
    P = {(r['PAC'], r['candidate as printed'], r['for or against']): r['dollars'] for r in table('spending_of_the_two_pacs')}
    AK, VP = 'Vote Alaska Before Party', 'Voter Protection Project'
    late = sum(num(g['dollars']) for g in G if '2024-10-15' <= g['day'] <= '2024-10-30')
    each = {k: sum(num(g['dollars']) for g in G if g['to'] == k) for k in (AK, VP)}
    need(late == num(N['dollars from October 15 to October 30']) and each[AK] == num(N['dollars to Vote Alaska Before Party in 2024']) and each[VP] == num(N['dollars to Voter Protection Project in 2024']) and len(G) == int(N['gifts to the two PACs in 2024']), 'the gifts')
    early = sum(num(g['dollars']) for g in G if g['to'] == AK and g['day'] < '2024-10-14')
    need(early == 5*10**6, 'the gifts before the page')
    pruss, begich = P[VP, 'PRUSS, TOM', 'for'], P[AK, 'BEGICH, NICHOLAS III', 'against']
    need(pruss == N['dollars Voter Protection Project spent for Tom Pruss'] and begich == N['dollars Vote Alaska Before Party spent against Nick Begich'], 'the spending')
    lead = num(V['Marcy Kaptur', 'November 5'])-num(V['Derek Merrin', 'November 5'])
    need(f'{lead:,}' == N['votes between the Democrat and the Republican in Ohio’s 9th'], 'Ohio')

    def crop(name, x, y, width):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-80, round(z.height*(width-80)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+44
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+40, y+28))
        return y+h

    t(L, 194, 'House Democrats pitched a man who, they said,', 150, 600, serif=True, width=RR-L)
    t(L, 386, 'believes man-made climate change is “bad science”', 150, 600, RUST, serif=True, width=RR-L)
    t(L, 522, 'The House Democrats’ campaign arm, on its public website, about Alaska’s seat in the House, October 2024', 66, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 674, '1  Whom the ads for him should reach', 74, 780)
    y = crop('target.png', L, 706, RR-L)
    y += 34
    d.line((L, y, RR, y), fill=INK, width=4)
    x2 = 2160
    t(L, y+100, '2  How to pitch him', 74, 780)
    t(x2, y+100, '3  What to do with the ballot', 74, 780, width=RR-x2)
    y = max(crop('pitch.png', L, y+134, x2-L-60), crop('ballot.png', x2, y+134, RR-x2))
    t(L, y+62, 'The page’s words as Must Read Alaska printed them on October 14, 2024. DCCC is the campaign arm. Alaskans rank their candidates.', 52, 450, MUTE, width=RR-L)
    y += 98
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, f'4  Their biggest outside group sent ${late/1e6:.1f} million to two PACs in 16 days', 74, 780, width=RR-L)
    t(L, y+176, 'Every gift of House Majority PAC to the two in 2024. One dot is one gift, its area is the dollars. Shaded: October 15 to 30.', 54, 450, SEC, width=RR-L)
    x0, x1, d0, d1 = 1500, 3020, date(2024, 7, 15), date(2024, 11, 8)
    X = lambda q: round(x0+(x1-x0)*(q-d0).days/(d1-d0).days)
    top, rh = y+300, 330
    a, b = X(date(2024, 10, 15))-16, X(date(2024, 10, 30))+16
    d.rectangle((a, top, b, top+2*rh), fill='#f3e3d3')
    t((a+b)//2, top-24, f'${late/1e6:.1f} million', 74, 700, RUST, a='m', serif=True)
    t(RR, top-24, 'All of 2024', 46, 600, SEC, a='r')
    v = X(date(2024, 11, 5))
    for i in range(0, 2*rh, 22):
        d.line((v, top+i, v, top+i+11), fill=MUTE, width=4)
    for i, (k, lab, says, came) in enumerate(((AK, 'Its ad for Howe:', '“the conservative Alaska candidate for Congress”', f"Howe: {V['John Wayne Howe', 'primary']} votes in the primary, {V['John Wayne Howe', 'November 5']} in November"),
                                              (VP, 'Its mail for a Libertarian in Ohio:', '“principled conservative”', f"He got {V['Tom Pruss', 'November 5']} votes. The Democrat won by {lead:,}"))):
        yy, mid = top+i*rh, top+i*rh+rh//2
        d.line((L, yy, RR, yy), fill=RULE, width=3)
        t(L, yy+78, k, 66, 780, width=1330)
        t(L, yy+144, lab, 50, 450, SEC, width=1330)
        t(L, yy+212, says, 62, 600, serif=True, width=1330)
        t(L, yy+282, came, 50, 600, SEC, width=1330)
        d.line((x0, mid, x1, mid), fill=PALE, width=4)
        side, last, used = 0, None, {}
        for g in [g for g in G if g['to'] == k]:
            q, m = date.fromisoformat(g['day']), num(g['dollars'])
            r = 38*(m/1e6)**.5
            side = (-1 if side >= 0 else 1) if last and (q-last).days < 6 else 0
            if q == last:
                side = 1
            elif last and (q-last).days < 6 and side == 0:
                side = -1
            c = mid+side*46
            d.ellipse((X(q)-r, c-r, X(q)+r, c+r), fill=RUST, outline=PAPER, width=4)
            last = q
        t(RR, mid+24, f'${each[k]:,}', 66, 700, RUST, a='r', serif=True)
    y = top+2*rh
    d.line((L, y, RR, y), fill=RULE, width=3)
    for q, s in ((date(2024, 8, 1), 'Aug.'), (date(2024, 9, 1), 'Sept.'), (date(2024, 10, 1), 'Oct.')):
        d.line((X(q), y, X(q), y+16), fill=MUTE, width=4)
        t(X(q), y+64, s, 46, 500, SEC, a='m')
    t(v, y+64, 'Nov. 5, election', 46, 600, SEC, a='m')
    y += 100
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('It failed in Alaska: the Republican won. The Republicans’ campaign arm did it, too, with a second Democrat who was in federal prison.', 650, INK),
                       (f'The money wasn’t all for the two outsiders: notices list ${num(begich)/1e6:.2f} million against Alaska’s Republican in 2024 and {pruss} for the Ohio man.', 450, SEC),
                       ('Nothing here shows that the campaign arm and the PACs worked together, or whom the Ohio man’s voters would have picked without him.', 450, SEC),
                       (f'The page was public. The Alaska PAC had ${early//10**6} million from the group before the page was in the news on October 14. The yellow marks are ours.', 450, SEC),
                       ('Sources: Must Read Alaska; The Downballot, Oct. 15, 2024; Washington Free Beacon, Oct. 28, 2024; Federal Election Commission; Wikipedia for the votes.', 450, MUTE)):
        y += 74
        t(L, y, s, 56, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
