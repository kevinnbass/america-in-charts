"""Draws CARD.png and two previews: the plan of a session, cut out of a contract, who gave it, and the eight clients of the firm."""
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

    Q, C = table('quotations'), table('eight_clients')
    words = [r['exact words'] for r in Q]
    need(len(C) == 8 and [int(r['dollars received, by the report']) for r in C] == [6000]+[0]*7, 'the eight clients')
    six = f"${int(C[0]['dollars received, by the report']):,}"

    def crop(name, x, y, w, inner):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*inner), round(z.height*inner)), Image.Resampling.LANCZOS)
        need(z.width+40 <= w, 'crop too wide: '+name)
        h = z.height+44
        d.rectangle((x, y, x+w, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+w-3, y+h-3), fill='white')
        im.paste(z, (x+20, y+22))
        return y+h

    t(L, 200, f'Canada paid {six} for a lesson', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'on right-wing messaging', 206, 600, RUST, serif=True)
    t(L, 526, 'The lesson was for its embassy in Washington. The contract is from March 2025, on file at the Justice Department.', 58, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 668, '1  The plan for the lesson, cut out of the contract', 66, 780)
    with Image.open(ROOT/'build/crops/session.png') as z:
        k = (RR-L-46)/z.width
    y = crop('session.png', L, 712, RR-L, k)+26
    with Image.open(ROOT/'build/crops/slant.png') as z:
        w = round(z.width*k)+50
    b = crop('slant.png', L, y, w, k)
    x = L+w+80
    t(x, y+262, six, 300, 700, RUST, serif=True, width=RR-x)
    t(L, b+90, 'Maslow’s hierarchy of needs is the pyramid from psychology', 60, 550, SEC, width=w)
    t(L, b+166, 'class. Food and sleep are at the bottom.', 60, 550, SEC, width=w)
    t(x+20, y+392, 'paid on April 16, 2025', 64, 600, INK, width=RR-x)
    y = max(b+166, y+392)+56
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+96, '2  The head of the firm came from Nancy Pelosi’s office', 66, 780, width=RR-L)
    t(L, y+176, 'Its chief executive signed the contract. When he joined the firm in 2019, it said that he was', 56, 500, SEC, width=RR-L)
    say = next(s for s in words if s.startswith('responsible for'))
    y = para(L, y+276, '“'+say+'”', 88, RR-L, 500, lh=1.24, mark='Democrats taking back control of the U.S. House of Representatives')
    y -= 30
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+96, '3  The firm trained eight clients. Only Canada’s filing names the right, and only Canada paid.', 66, 780, width=RR-L)
    x2, y = 1090, y+168
    t(L, y, 'Client', 46, 600, MUTE)
    t(x2, y, 'What its filing says about the job, in 2025', 46, 600, MUTE)
    t(RR, y, 'Paid', 46, 600, MUTE, 'r')
    y += 24
    MON = ('Jan.', 'Feb.', 'March')
    for i, r in enumerate(C):
        d.line((L, y, RR, y), fill=RULE, width=3)
        top = i == 0
        if top:
            d.rectangle((L-20, y+4, RR+20, y+96), fill=MARK)
        m, day = r['day of the agreement'].split('-')[1:]
        s = r['words of its filing on the job']
        if 'European Delegation' in s:
            s = s.split(' to the ')[0]+'” to the delegation “in one meeting'
        need(all(p in r['words of its filing on the job'] for p in s.split('” to the delegation “')), 'words of a filing')
        name = {'Delegation of the European Union': 'European Union'}.get(r['client'], r['client'].replace('Embassy of ', ''))
        t(L, y+68, name, 58, 800 if top else 600, RUST if top else INK)
        t(x2-330, y+68, f'{MON[int(m)-1]} {int(day)}', 46, 450, SEC)
        t(x2, y+68, '“'+s+'”', 56, 600 if top else 450, INK, width=RR-x2-250, serif=True)
        t(RR, y+68, f"${int(r['dollars received, by the report']):,}", 60, 800 if top else 500, RUST if top else SEC, 'r')
        y += 100
    y += 16
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('The firm trained five other embassies in the same half year. The contract orders the lesson; no document I have shows what was said in the room.', 450, SEC),
                       (f'The {six} also covers one hour of media training. The press told of the lesson in Canada in 2025. The head of the firm left Pelosi’s office in 2019.', 450, SEC),
                       ('Sources: contract filed May 5, 2025, page 20; the firm’s report of Aug. 29, 2025, items 11 and 14; its press release of Sept. 24, 2019; its other filings.', 450, MUTE)):
        y += 66
        t(L, y, s, 48, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
