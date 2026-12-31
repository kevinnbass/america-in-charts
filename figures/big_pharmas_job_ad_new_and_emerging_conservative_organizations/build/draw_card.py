"""Draws CARD.png and three previews: two passages out of a job ad of PhRMA's, its six ads for the alliance team, the 19 groups on a letter that had taken PhRMA's money, and four receivers of PhRMA's money."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#f6df8e'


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
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]).rstrip(','), font=f)
                d.rectangle((x1-8, y-size*.86, x2+1, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    Q, S, B, G = [table(n) for n in ('quotations', 'six_alliance_ads', 'whole_board', 'phrma_gifts_2024_2025')]
    words = [r['exact words'] for r in Q]
    low, high = [r.split(' per')[0] for r in words if r.endswith('per annum.')][0].split(' – ')
    bms = [r['exact words'].split(' – ')[1] for r in Q if r['who wrote it'] == 'Bristol Myers Squibb' and r['exact words'].startswith('$')]
    need(len(bms) == 2 and len(set(bms)) == 1, 'the two jobs at Bristol Myers Squibb')
    letter = [r for r in words if 'signatories' in r][0].split()
    signed, paid = int(letter[2]), int(letter[4])
    need(any('just over $9 million' in r for r in words), 'the sum of the Washington Examiner')
    need([r['names a political side'] for r in S].count('conservative') == 1 and len(S) == 6, 'the six ads')

    def crop(name, x, y, w):
        with Image.open(ROOT/'build/crops'/name) as c:
            c = c.convert('RGB')
            k = (w-46)/c.width
            c = c.resize((round(c.width*k), round(c.height*k)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+w, y+c.height+40), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+w-3, y+c.height+37), fill='#ffffff')
        im.paste(c, (x+23, y+22))
        return y+c.height+40

    t(L, 190, 'Big Pharma’s job ad:', 200, 600, serif=True)
    t(L, 374, '“new and emerging conservative organizations”', 176, 600, RUST, serif=True, width=RR-L)
    t(L, 478, 'PhRMA, the lobby of the big drug companies, wanted a director in Washington. The ad went up on February 8, 2026.', 58, 450, SEC, width=RR-L)
    d.line((L, 520, RR, 520), fill=INK, width=4)

    # panel 1: the ad and the pay
    w1, x2 = 2080, 2270
    y1 = crop('partnerships.png', L, 556, w1)
    t(x2, 612, 'The pay', 66, 780)
    t(x2, 860, high, 250, 700, RUST, serif=True, width=RR-x2)
    t(x2, 956, 'a year at most, '+low+' at least', 58, 550, SEC, width=RR-x2)
    t(x2, 1160, 'The first issue on the list', 66, 780)
    t(x2, 1306, '“price controls”', 150, 700, RUST, serif=True, width=RR-x2)
    yy = para(x2, 1406, 'That is PhRMA’s name for rules that hold down the price of your medicine.', 58, RR-x2, 550, SEC, 1.26, serif=False)
    y = crop('price_controls.png', L, max(y1, int(yy)-40)+30, RR-L)
    t(L, y+60, 'Two passages out of the ad. The marks and the bold type are ours.', 48, 450, MUTE)
    y += 92
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 2: the six ads for the alliance team
    z = t(L, y+88, 'Six PhRMA ads for its alliance team. One names a political side.', 78, 780, width=RR-L)
    t(L+z+30, y+88, 'Whom each job deals with, word for word', 48, 450, MUTE, width=RR-L-z-30)
    y += 116
    M = ('', 'Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.')
    for i, r in enumerate(S):
        on = r['names a political side'] != 'none'
        a, b, c = r['posted'].split('-')
        t(L, y+66, f'{M[int(b)]} {int(c)}, {a}', 56, 780 if on else 550, RUST if on else SEC)
        para(L+520, y+66, '“'+r['groups the job deals with, word for word']+'”', 62, RR-L-520, 700 if on else 480, lh=1.2, mark='conservative' if on else '')
        y += 88
        if i < len(S)-1:
            d.line((L, y, RR, y), fill=RULE, width=3)
    y += 26
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 3: the letter on the left, the tax returns on the right
    xr, top = 1880, y
    wl = 1620
    t(L, y+84, 'February 2026: conservative groups', 66, 780, width=wl)
    t(L, y+160, 'wrote to Congress against Trump’s push', 66, 780, width=wl)
    t(L, y+236, f'to force down drug prices: {signed} signatures', 66, 780, width=wl)
    cell, n = 152, 7
    need(2*n < paid <= 3*n, 'three rows of seven')
    for i in range(paid):
        cx, cy = L+(i % n)*cell, y+280+(i//n)*cell
        d.rectangle((cx, cy, cx+132, cy+132), fill=RUST)
    yl = y+280+3*cell
    z = t(L, yl+60, f'{paid} groups', 60, 800, RUST)
    t(L+z+18, yl+60, 'on the letter had taken money from PhRMA,', 60, 600)
    t(L, yl+130, 'just over $9 million from 2019 to 2024', 60, 600)
    t(L, yl+194, 'Counted by the Washington Examiner', 48, 450, MUTE)

    t(xr, y+84, 'What four groups got from PhRMA in 2024 and 2025', 66, 780, width=RR-xr)
    names = (('American Action Network', '“center-right policies”', RUST), ('Republican Governors Association', '', RUST),
             ('Democratic Governors Association', '', BLUE), ('Texas Conservative Coalition Research Institute', '', RUST))
    sums = [sum(int(r['dollars']) for r in G if r['receiver'] == k) for k, _, _ in names]
    need(sums == sorted(sums, reverse=True), 'the bars in order')
    by, full = y+120, RR-xr-350-40
    for (k, sub, col), v in zip(names, sums):
        z = t(xr, by+58, k, 54, 600, width=RR-xr)
        if sub:
            t(xr+z+20, by+58, sub, 50, 450, SEC, width=RR-xr-z-20)
        wd = round(full*v/sums[0])
        d.rectangle((xr, by+78, xr+wd, by+134), fill=col)
        t(xr+wd+20, by+126, f'${v:,}', 60, 780, col)
        by += 158
    t(xr, by+44, 'PhRMA’s tax returns for the two years', 48, 450, MUTE)
    y = max(yl+194, by+44)+40
    d.line((xr-60, top+36, xr-60, y-20), fill=RULE, width=3)
    d.line((L, y, RR, y), fill=INK, width=4)

    # the strip: Bristol Myers Squibb
    z = t(L, y+92, 'Bristol Myers Squibb', 70, 800, RUST)
    t(L+z+24, y+92, f'wanted a director for “Conservative Organizations”, too: up to {bms[0]}', 66, 650, width=RR-L-z-24)
    t(L, y+166, 'The same day it advertised a second job at the same pay, for think tanks “across the ideological spectrum”.', 56, 450, SEC, width=RR-L)
    y += 204
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('PhRMA pays both parties. No document shows that the ad has to do with the letter to Congress.', 700, INK),
                       ('Conservative groups may be against price controls anyway. Other PhRMA ads look for lobbyists to work with House Republicans or with Democrats.', 450, SEC),
                       ('Sources: job board of the Public Affairs Council; PhRMA’s tax returns; Washington Examiner, Feb. 24, 2026. Every ad with its address is on the page.', 450, MUTE)):
        y += 68
        t(L, y, s, 54 if wt == 700 else 48, wt, col, width=RR-L)
    print('height', y+50, round((y+50)/W, 3)) if '--write' in sys.argv else None
    need(y+50 <= 1.2*W, 'too tall')
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
