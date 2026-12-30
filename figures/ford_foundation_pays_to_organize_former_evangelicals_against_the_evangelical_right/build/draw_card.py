"""Draws CARD.png and three previews: Ford's gift to Project 21:12, three passages cut out of the group's pages, and every gift of Ford's that names evangelicals."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2f6b4a', '#d8d2c4', '#ffe07a'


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

    Q, G, Y = table('quotations'), table('gifts_by_name'), table('ten_tax_returns_counted')

    def words(s):
        need(any(s.lower() in r['exact words'].lower() for r in Q), 'words: '+s)
        return s

    def paid(kind):
        return sum(int(r['dollars paid']) for r in G if r['kind'] == kind)

    def crop(name, y):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        d.rectangle((L, y, L+z.width+5, y+z.height+21), fill='#bdb6a6')
        d.rectangle((L+3, y+3, L+z.width+2, y+z.height+18), fill='#ffffff')
        im.paste(z, (L+3, y+11))
        return y+z.height+22

    lines = sum(int(r['gifts paid, lines']) for r in Y)
    need(lines == 34464 and sum(int(r['lines with evangelical in the purpose']) for r in Y) == 9, 'the count')
    t(L, 196, 'Ford Foundation pays to organize ex-evangelicals', 206, 600, serif=True, width=RR-L)
    t(L, 396, 'against the evangelical right', 206, 600, RUST, serif=True)
    t(L, 500, 'The group is called Project 21:12, after the Bible verse in which Jesus drives the money changers out of the temple.', 58, 450, SEC, width=RR-L)
    d.line((L, 544, RR, 544), fill=INK, width=4)

    t(L, 634, '1  What the money is for, in Ford’s words', 76, 780)
    t(L, 885, f"${paid('United States, former evangelicals'):,}", 250, 700, RUST, serif=True, width=1080)
    t(L, 985, 'paid, by Ford’s tax return for 2025', 54, 550, SEC, width=1080)
    d.line((1240, 700, 1240, 985), fill=RULE, width=4)
    para(1300, 822, '“'+words('to develop a community of former evangelicals who support social justice')+'”', 124, RR-1300, 550, lh=1.12, mark='former evangelicals')
    y = 1034
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+92, '2  The group in its own words, cut out of its pages', 76, 780)
    t(L, y+172, 'People who left still know people inside. That makes them useful:', 56, 600, SEC)
    y = crop('messengers.png', y+200)
    t(L, y+76, 'What churches offer families, it calls this:', 56, 600, SEC)
    y = crop('insidious.png', y+104)
    t(L, y+76, 'Its invitation to a meeting in Grand Rapids, April 2026:', 56, 600, SEC)
    y = crop('power.png', y+104)+38
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+92, '3  Two films that Ford paid for, as its tax returns describe them', 76, 780)
    x2, w1 = 1840, 1660
    t(L, y+178, 'About a Muslim undertaker', 60, 700, GREEN)
    a = para(L, y+290, '“'+words('aims to undo stereotypes by telling the nuanced narrative of a Muslim American mortician')+'”', 92, w1-60, 550, lh=1.16, mark='undo stereotypes')
    t(x2, y+178, 'About a people in Colombia and what it resists', 60, 700, RUST, width=w1)
    b = para(x2, y+290, '“'+words('massive coal mining projects, extreme evangelicals, paramilitary violence')+'”', 92, w1, 550, lh=1.16, mark='extreme evangelicals,')
    y = max(a, b)-40
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+92, '4  Every gift whose purpose names evangelicals, 2016 to 2025', 76, 780)
    y += 110
    rows = (('United States, former evangelicals', 'United States', 'to build a community of the ones who left', RUST),
            ('film, Jamaica', 'Jamaica', 'a film on homophobia “and the role played by white evangelicals”', INK),
            ('film, Colombia', 'Colombia', 'the film with the “extreme evangelicals”', INK),
            ('Brazil, rural evangelicals and the climate', 'Brazil', 'radio for rural evangelicals, on climate change and forests', INK),
            ('Brazil, Black evangelicals and racism', 'Brazil', 'for Black evangelicals, to challenge “structural racism”', INK))
    need(sum(paid(k) for k, *_ in rows) == sum(int(r['their dollars']) for r in Y) == 595000, 'the five add up')
    words('and the role played by white evangelicals')
    for i, (k, where, what, c) in enumerate(rows):
        y += 108
        t(L+440, y, f'${paid(k):,}', 78, 700, c, a='r', serif=True)
        t(L+500, y, where, 60, 750, c)
        t(L+960, y, what, 60, 480, c if c == RUST else INK, width=RR-L-960)
        if i < 4:
            d.line((L, y+34, RR, y+34), fill=RULE, width=3)
    y += 52
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The website’s words are the group’s and not Ford’s. The group says that it is against Christian nationalism and authoritarianism.', SEC),
                 ('Ford gives money to churches, too, Evangelical Lutheran ones among them. Those gifts don’t say “evangelical” in their purpose.', SEC),
                 (f'Sources: Ford’s ten tax returns, all {lines:,} gifts paid, printed there partly in capitals; project2112.org and the event page, read Dec. 30, 2026. The marks are mine.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, c, width=RR-L)
    need(y+44 <= 1.2*W, f'too tall: {y+44}')
    return im.crop((0, 0, W, int(y+44)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
