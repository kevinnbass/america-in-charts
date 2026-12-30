"""Draws CARD.png and three previews: two passages cut out of a campaign's website, who paid its PAC and when, and what the agency told an awards jury."""
import csv
import datetime
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK, GRAY = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#e1dcd0', '#b23a14', '#f6df8e', '#8d877a'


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


def quote(part):
    """a passage of the quotations table, only if it stands there once"""
    hits = [r for r in table('quotations') if part in r['exact words']]
    need(len(hits) == 1, 'quotation: '+part)
    return part.replace("'", '’')


def count(what):
    r = [r for r in table('what_was_counted') if r['what'] == what]
    need(len(r) == 1, what)
    return float(r[0]['dollars'])


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, mark='', lh=1.22):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, True), [], []
        m = mark.split()
        hits = [i for i in range(len(words)) if m and words[i:i+len(m)] == m]
        need(len(hits) == (1 if m else 0), 'mark: '+mark)
        a, b = (hits[0], hits[0]+len(m)) if m else (-1, -1)
        for i in range(len(words)):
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
            d.text((x, y), ' '.join(words[i] for i in line), fill=INK, font=f, anchor='ls')
            y += size*lh
        return y

    total, ufd, rest, ads = [count(k) for k in ('All that the PAC took in, 2023 and 2024', 'From United for Democracy', 'From everybody else', 'Ad payments to the agency')]
    share = f'{ufd/total*100:.0f}%'
    t(L, 196, 'Porn stars campaigned against conservatives.', 186, 600, serif=True, width=RR-L)
    t(L, 396, 'A left-wing group paid the PAC.', 186, 600, RUST, serif=True, width=RR-L)
    t(L, 508, f'United for Democracy gave ${ufd:,.0f} to the PAC behind the 2024 campaign Hands Off My Porn: {share} of all that the PAC took in.', 58, 450, SEC, width=RR-L)
    d.line((L, 556, RR, 556), fill=INK, width=4)

    # 1 the website's words, and the money beside them
    t(L, 656, '1  The target, in the words of the campaign’s website', 72, 780)
    y0, x1, y = 700, 2380, 700
    boxes = []
    for name, wide in (('conservatives', 2090), ('zealots', 2090)):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            boxes.append(z.resize((wide, round(z.height*wide/z.width)), Image.Resampling.LANCZOS))
    for z in boxes:
        h = z.height+110
        d.rectangle((L, y, x1, y+h), fill=z.getpixel((z.width-2, 2)))
        im.paste(z, (L+95, y+55))
        y += h+28
    y1 = y-28
    x = 2480
    t(x, y0+48, 'The PAC got', 54, 600, SEC)
    t(x, y0+232, f'${ufd:,.0f}', 196, 700, RUST, serif=True, width=RR-x)
    t(x, y0+318, 'from United for Democracy,', 54, 600, SEC, width=RR-x)
    t(x, y0+386, 'October 2024', 54, 600, SEC)
    d.line((x, y0+440, RR, y0+440), fill=RULE, width=3)
    t(x, y0+520, 'Among its founding members', 54, 700, INK, width=RR-x)
    y = y0+600
    for s in ('American Federation of Teachers', 'National Education Association', 'Planned Parenthood Action Fund'):
        quote(s)
        t(x, y, s, 66, 520, serif=True, width=RR-x)
        y += 80
    d.line((x, y-14, RR, y-14), fill=RULE, width=3)
    t(x, y+66, 'What it was founded for', 54, 700, INK)
    t(x, y+144, 'To “'+quote('rein in the Court')+'”,', 66, 520, serif=True)
    t(x, y+224, 'the Supreme Court', 66, 520, serif=True)
    y = y1+66
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2 the days: dots with area by dollars
    t(L, y+100, '2  Eight days before the election the last $400,000 came in. The next day $425,000 went out.', 72, 780, width=RR-L)
    M = [r for r in table('money_of_the_pac') if r['direction'] == 'in' or r['direction'] == 'out' and 'agency' in r['who']]
    base = datetime.date(2024, 10, 1)
    def at(day):
        return 190+(datetime.date.fromisoformat(day)-base).days*71
    ax, ya, yb = y+880, y+345, y+720
    d.line((at('2024-11-05'), y+180, at('2024-11-05'), ax), fill=INK, width=4)
    t(at('2024-11-05')+20, y+222, 'Election day', 50, 700)
    d.line((L, ax, 2900, ax), fill=GRAY, width=3)
    for day, s in (('2024-10-01', 'October 1'), ('2024-10-08', '8'), ('2024-10-15', '15'), ('2024-10-22', '22'), ('2024-10-29', '29'), ('2024-11-05', 'November 5')):
        d.line((at(day), ax, at(day), ax+18), fill=GRAY, width=3)
        t(at(day), ax+68, s, 46, 500, MUTE, a='m')
    t(L, y+200, 'From United for Democracy to the PAC', 54, 700, RUST)
    t(L, y+545, 'From the PAC to the ad agency, for ads', 54, 700, INK)
    big = Image.new('RGBA', (W*2, 1000*2), (0, 0, 0, 0))
    e = ImageDraw.Draw(big)
    up = {'2024-10-04': 0, '2024-10-16': 0, '2024-10-18': 1, '2024-10-24': 0, '2024-10-25': 1, '2024-10-29': 0, '2024-11-04': 0}
    for r in M:
        v = float(r['dollars'])
        q, cx, cy = 100*(v/425000)**.5, at(r['day']), ya if r['direction'] == 'in' else yb
        e.ellipse([2*(cx-q), 2*(cy-y-q), 2*(cx+q), 2*(cy-y+q)], fill=RUST if r['direction'] == 'in' else '#3a3833')
        s = f'${v:,.0f}'
        if r['direction'] == 'in':
            t(cx-q-22, cy+20, s, 60, 750, a='r')
        else:
            below = up[r['day']]
            large = v > 100000
            t(cx-(40 if v < 5000 else 0), cy+(q+56 if below else -q-(20 if large else 22)), s, 60 if large else 46, 750 if large else 600, a='m')
    big = big.resize((W, 1000), Image.Resampling.LANCZOS)
    im.paste(big, (0, int(y)), big)
    for yy, s, c in ((ya, ufd, RUST), (yb, ads, INK)):
        t(RR, yy+30, f'${s:,.0f}', 104, 700, c, a='r', serif=True)
        t(RR, yy-80, 'together', 48, 500, MUTE, a='r')
    y = ax+160
    t(L, y, f'All that the PAC took in, 2023 and 2024: ${total:,.0f}', 54, 700)
    x2 = L+(RR-L)*ufd/total
    d.rectangle((L, y+32, x2, y+142), fill=RUST)
    d.rectangle((x2+5, y+32, RR, y+142), fill='#cfc8b8')
    t(L+30, y+107, f'United for Democracy ${ufd:,.0f}, {share}', 58, 700, '#ffffff')
    t(RR, y+206, f'everybody else ${total-ufd:,.0f}', 48, 600, SEC, a='r')
    need(round(total-ufd, 2) == rest, 'the rest')
    y += 246
    d.line((L, y, RR, y), fill=INK, width=4)

    # 3 what the jury read
    t(L, y+100, '3  Afterward: what the agency told an awards jury', 72, 780, width=RR-L)
    y += 190
    low = y
    for x, wide, head, s, m in ((L, 1290, 'Why', '“'+quote('Kamala Harris faced significant challenges with male voters, particularly young men, jeopardizing the election.')+'”', 'jeopardizing the election.”'),
                                (1500, 900, 'The way in', '“'+quote('44% of men aged 18–29')+'” had “'+quote('viewed porn in the past month')+'”', '“44% of men aged 18–29”'),
                                (2520, 980, 'The effect', '“'+quote('Conservative groups scrambled to respond')+'”', 'scrambled to respond”')):
        t(x, y, head, 54, 700, RUST)
        low = max(low, para(x, y+80, s, 68, wide, mark=m))
    t(2520, low-20, 'It won the prize for “'+quote('Government & Politics')+'”.', 50, 600, SEC, width=980)
    for x in (1445, 2465):
        d.line((x, y-40, x, low-20), fill=RULE, width=3)
    y = low+40
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('Project 2025, a plan by Trump’s allies, does call for outlawing pornography. Trump had not endorsed a ban, NPR reported. The porn stars weren’t paid, the agency says.', 650, INK),
                       ('The $650,000 went to the PAC. The giver’s tax return explains it with one word: “POLITICAL”. The website is quoted as it read on December 30, 2026.', 450, SEC),
                       ('Sources: Federal Election Commission, C00703082; tax return of United for Democracy; its start release, 2023; Shorty Awards, 17th season; NPR.', 450, MUTE)):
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
