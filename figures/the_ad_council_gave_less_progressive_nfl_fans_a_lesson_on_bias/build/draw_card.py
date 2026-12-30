"""Draws CARD.png and three previews: three passages cut out of an award entry, what the public and the jury read, and who paid, helped and won."""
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

    G = {r['what']: r['exact words'] for r in table('quotations')}
    N = {r['words']: r for r in table('what_was_counted')}

    def q(k, s):
        """the words s, only if they stand in the quotation k"""
        need(s in G[k], s)
        return s

    def crop(name, x, y, width, pad=22, bg='white', cut=0):
        """a cut-out in a thin frame"""
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB').crop((0, 0, z.width, z.height-cut))
            w = width-2*pad-6
            z = z.resize((w, round(z.height*w/z.width)), Image.Resampling.LANCZOS)
        h = z.height+2*pad+6
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill=bg)
        im.paste(z, (x+3+pad, y+3+pad))
        return y+h

    t(L, 214, 'The Ad Council gave “less progressive”', 206, 600, serif=True, width=RR-L)
    t(L, 422, 'NFL fans a lesson on bias', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 540, 'It took over the kiss cam at a football game in January 2017, and then told an awards jury why.', 72, 450, SEC, width=RR-L)
    d.line((L, 592, RR, 592), fill=INK, width=4)
    t(L, 694, '1  What the jury read about the fans', 78, 780, width=RR-L)
    t(L, 772, 'Cut out of the entry for the Shorty Social Good Awards, made by the Ad Council, its agency and film partners', 52, 550, SEC, width=RR-L)
    y = crop('fans.png', L, 802, RR-L)
    y = crop('forcing.png', L, y+28, RR-L)
    z = t(L-6, y+262, q('forcing', '60,000'), 270, 700, RUST, serif=True)
    t(L, y+372, 'fans in the seats, by the entry’s number', 50, 550, SEC, width=z)
    x2 = round(L+z+70)
    a = crop('results.png', x2, y+46, RR-x2)
    t(x2, a+70, 'The entry won gold.', 64, 780, RUST)
    y = max(y+372, a+70)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '2  One game, told in two ways', 78, 780)
    c1, c2 = 640, 2120
    t(c1, y+206, 'The press release', 64, 780)
    t(c2, y+206, 'The award entry', 64, 780, RUST)
    y += 232
    zero, one = [N[k]['press release'] for k in ('conservative', 'progressive')], [N[k]['entry, Social Good Awards'] for k in ('conservative', 'progressive')]
    need(zero == ['0', '0'] and one == ['1', '1'], 'the words')
    for head, l, r, m in (('The fans', '“'+q('a celebration', 'a celebration of all fans')+'”', '“'+q('the fans', 'less progressive than other major league sports fans')+'”', '“less progressive'),
                          ('In the seats', '“'+q('the reactions', 'Authentic reactions of surprise and support')+'”', '“'+q('forcing', 'more biased than they realized')+'”', '“more biased'),
                          ('Politics', 'Never says “conservative” or “progressive”', 'Says each word once, both times about the fans', '')):
        d.line((L, y, RR, y), fill=RULE, width=3)
        t(L, y+88, head, 64, 780, SEC)
        e1 = para(c1, y+88, l, 76, c2-c1-80, 480, lh=1.2)
        e2 = para(c2, y+88, r, 76, RR-c2, 480, lh=1.2, mark=m)
        y = int(max(e1, e2))-40
    y += 10
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '3  Who paid, who helped, how it was honored', 78, 780)
    y += 200
    brands = [q('the brands', b) for b in ('PepsiCo', 'P&G', 'State Farm', 'Unilever', 'Coca-Cola', 'Bank of America', 'Google', 'Johnson & Johnson')]
    groups = [q('the six groups', g) for g in ('Anti-Defamation League', 'Southern Poverty Law Center', 'Human Rights Campaign', 'AARP', 'Perception Institute', 'American Association of People with Disabilities')]
    q('the prizes, Social Good', 'Winner in NGO Gold Honor in Video')
    q('the prizes, 10th season', 'Gold Honor in Live Events, Non-Profit')
    q('the Emmy nomination', 'Nominee Outstanding Commercial - 2017')
    prizes = ['Shorty Social Good: winner, NGO', 'Shorty Social Good: gold, Video', 'Shorty Awards: gold, Live Events', 'Shorty Awards: gold, Non-Profit', 'Emmys: nominee, Outstanding Commercial']
    w3 = 1170
    for x, head, rows in ((L, 'Eight brands funded it', [f'{brands[i]}, {brands[i+1]}' for i in (0, 2, 4, 6)]), (L+w3, 'Six groups lent expertise', groups[:4]+groups[4:]), (L+2*w3, 'Four awards, one nomination', prizes)):
        t(x, y, head, 64, 780, RUST)
        for k, s in enumerate(rows):
            t(x, y+82*(k+1), s, 62, 480, serif=True, width=1050 if k == 5 or x > L+w3 else None)
    y += 82*6+56
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Its makers wanted to reach both sides: the campaign “'+q('all Americans', 'targets all Americans')+'”, and by the entry it made news on the right and the left.', SEC),
                   ('Its message was love and respect. The press release, too, asked viewers “'+q('bias in the release', 'to rethink their biases')+'”.', SEC),
                   ('The yellow marks are ours. The agency worked for free. A second entry, for the Shorty Awards of 2018, has the same words on the fans.', MUTE),
                   ('Sources: Shorty Awards, two entries; the Ad Council’s press release of Feb. 14, 2017; Television Academy.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    y += 56
    need(y <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, int(y)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
