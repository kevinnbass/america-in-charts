"""Draws CARD.png and three previews: three times that the White House brought up Facebook's score for news sites, what the score did, and who did research for the document."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'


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

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.24, serif=True, mark=''):
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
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
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, y):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (RR-L-46)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+30
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        im.paste(z, (L+23, y+15))
        return y+h

    Q = {r['no']: r for r in table('quotations')}
    M = [r for r in table('every_page_that_names_the_score') if r['counted as'] == 'the White House brings it up']
    S = table('what_the_score_did')
    paid = sum(int(r['dollars']) for r in table('unite_the_country_to_gqr'))
    up, down = [[r['site'] for r in S if r['after the 2020 election'] == k] for k in ('more visible', 'less visible')]
    need(sorted(r['day'] for r in M) == ['2021-04-14', '2021-04-23', '2021-06-15'], 'three times')
    need(all(x in Q['10']['exact words'] for x in up+down) and down == ['Breitbart', 'Occupy Democrats'], 'up and down')
    need('correcting conservative misinformation' in Q['12']['exact words'] and 'like NEQ score' in Q['1']['exact words'], 'the words')

    t(L, 186, 'Biden’s White House kept citing', 184, 600, serif=True, width=RR-L)
    t(L, 384, 'a Facebook score that hit right-wing Breitbart', 184, 600, RUST, serif=True, width=RR-L)
    t(L, 500, 'Facebook gives news sites a hidden score for quality: News Ecosystem Quality, or NEQ. It came up three times in 2021.', 60, 450, SEC, width=RR-L)
    d.line((L, 546, RR, 546), fill=INK, width=4)

    def head(y, day, s):
        k = t(L, y+88, day, 78, 800, RUST)
        t(L+k+34, y+88, s, 66, 680, width=RR-L-k-34)
        return y+118

    y = head(546, 'April 14', 'On a call with Facebook, Biden’s digital director is “nervous” that it was pulled back')
    y = crop('april14.png', y)
    t(L, y+72, 'On the same call he asks about changing what people see', 56, 650, SEC)
    y = crop('april14_sites.png', y+98)+26
    d.line((L, y, RR, y), fill=INK, width=4)
    y = head(y, 'April 23', 'He sends Facebook a document that wants a score like it for health posts')
    y = crop('april23.png', y)+26
    d.line((L, y, RR, y), fill=INK, width=4)
    y = head(y, 'June 15', 'The third time, it goes beyond the vaccine')
    y = crop('june15.png', y)
    say = Q['6']['exact words']
    y = para(L, y+168, '“'+say[:say.index(' \u2013')]+'”', 158, RR-L, 600, lh=1.1, mark='outside of COVID')-104
    d.line((L, y, RR, y), fill=INK, width=4)
    x2 = 1500
    w1, w2 = x2-L-90, RR-x2
    t(L, y+88, 'When it was turned up in 2020', 66, 780, width=w1)
    t(x2, y+88, 'Two who did research for the April 23 document', 66, 780, width=w2)
    top = y
    for x, k, col, sites in ((L, 'More visible', SEC, up), (L+700, 'Less visible', RUST, down)):
        t(x, top+176, k, 56, 750, col)
        for i, s in enumerate(sites):
            t(x, top+262+i*84, s, 66, 600, serif=True, width=640)
        if k == 'Less visible':
            t(x, top+262+2*84-20, 'a page on the left', 48, 500, SEC)
    z = t(x2, top+176, 'Media Matters', 56, 750, RUST)
    t(x2+z+24, top+176, 'says that its job is', 54, 450, SEC)
    para(x2, top+262, '“correcting conservative misinformation”', 84, w2, 600, mark='conservative')
    z = t(x2, top+366, 'GQR', 56, 750, RUST)
    t(x2+z+24, top+366, 'a polling firm for Democrats', 54, 450, SEC)
    z = t(x2, top+520, f'${paid:,}', 164, 700, RUST, serif=True)
    t(x2+z+40, top+440, 'is what a super PAC for Biden', 54, 600, width=w2-z-40)
    t(x2+z+40, top+508, 'paid GQR for the 2020 election', 54, 600, width=w2-z-40)
    y = top+564
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The score hit the left, too: Occupy Democrats. The White House said that the April 23 document was no endorsement, and it is about health posts.', SEC),
                   ('No document here shows an order, that Facebook brought the score back, or that the super PAC’s money paid for the research.', SEC),
                   ('Sources: Facebook’s notes and an e-mail, House Judiciary Committee, May 1, 2024, printed pages 136, 137, 352, 146; The New York Times in CBN News; FEC. Gray box: a first name.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
