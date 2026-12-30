"""Draws CARD.png and three previews: a passage on 1,528 comments from Fox News, a table of searched tweets with two outlets marked, and four collections side by side."""
import csv
import sys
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


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    q = {r['name']: r['exact words'] for r in table('quotations')}
    s = {r['search']: r for r in table('searches_for_tweets')}
    four = table('four_collections')

    def t(x, y, z, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(z, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+z)
        d.text((x, y), z, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(z, font=font(size, w, serif))

    def para(x, y, z, size, width, w=450, c=INK, lh=1.25):
        f, line = font(size, w), ''
        for k in z.split():
            if line and d.textlength(line+' '+k, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y, line = y+size*lh, ''
            line = (line+' '+k).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y+size*lh

    def crop(name, x, y, x2, pad=26):
        x, y, x2 = int(x), int(y), int(x2)
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            k = (x2-x-2*pad)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x2, y+z.height+2*pad), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x2-3, y+z.height+2*pad-3), fill='white')
        im.paste(z, (x+pad, y+pad))
        return y+z.height+2*pad

    need('1528 annotated comments (435 labeled as hateful)' in q['fox'] and four[0]['how much'] == '1,528 comments' and four[0]['marked as hateful'] == '435', 'the first collection')
    t(L, 206, 'To teach computers hate speech,', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'they collected Fox News readers', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 522, 'Where four teams of researchers took comments and tweets, to train AI to find hate or offensive speech. 2017 to 2021.', 58, 450, SEC, width=RR-L)
    d.line((L, 568, RR, 568), fill=INK, width=4)
    t(L, 664, '1  A university in Texas took its comments from one news site', 72, 780)
    x2, top = 2460, 704
    y = crop('fox', L, top, x2-80)
    yy = top+168
    for big, small, col in ((four[0]['how much'].split()[0], 'comments, all from the Fox News website', INK), (four[0]['marked as hateful'], 'of them marked as hateful', RUST), ('0', 'from any other news site', INK)):
        t(x2, yy, big, 236, 700, col, serif=True)
        t(x2, yy+92, small, 54, 600, width=RR-x2)
        yy += 350
    t(L, y+66, 'From the researchers’ report, 2017, page 2 of the file. The marks are ours.', 50, 500, SEC)
    y += 104
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '2  Another team tried both sides. The left one was dropped.', 72, 780)
    top = y+140
    x2 = 1450
    b = crop('table', L, top, x2-90)
    t(L, b+62, 'Every search for tweets in the report, 2019, page 3 of the file', 50, 500, SEC, width=x2-L-90)
    ny, br, ma, li = [s[k]['offensive %'] for k in ('to:NewYorker', 'to:BreitBartNews', 'MAGA', 'liberals')]
    need((ny, br, ma, li) == ('8.3', '31.6', '27.7', '38.0') and s['to:NewYorker']['part'].startswith('trial run') and s['to:BreitBartNews']['part'] == 'finished collection', 'the tweets')
    need('left (@NewYorker) and far-right (@BreitBartNews)' in q['left_right'], 'the names of the sides')
    x3 = 2520
    for x, big, col, head, what, end in ((x2, ny, BLUE, 'Tweets to The New Yorker', ('The report calls it “left”.', 'Offensive in the trial run:'), 'Dropped'),
                                         (x3, br, RUST, 'Tweets to Breitbart', ('The report calls it “far-right”.', 'Offensive in the finished set:'), 'Stayed')):
        t(x, top+58, head, 66, 800, col, width=980)
        d.line((x, top+86, x+980, top+86), fill=col, width=8)
        t(x, top+168, what[0], 54, 500, width=980)
        t(x, top+240, what[1], 54, 500, width=980)
        t(x, top+470, big+'%', 250, 700, col, serif=True)
        t(x, top+580, end, 84, 800, col)
    y = top+650
    d.line((x2, y, RR, y), fill=RULE, width=4)
    t(x2, y+84, 'But “liberals” drew more offensive tweets than “MAGA”', 66, 800, width=RR-x2)
    t(x2, y+160, 'Offensive tweets among those that the search for the word brought', 54, 500, SEC, width=RR-x2)
    y += 270
    words = sorted((r for r in s.values() if r['search'] in ('liberals', 'MAGA', 'antifa', 'conservatives')), key=lambda r: -float(r['offensive %']))
    for r in words:
        v = float(r['offensive %'])
        t(x2, y, '“'+r['search']+'”', 56, 600)
        d.rectangle((x2+480, y-48, x2+480+v*32, y+10), fill={'liberals': BLUE, 'MAGA': RUST}.get(r['search'], '#cfc8b8'))
        t(x2+480+v*32+24, y, r['offensive %']+'%', 56, 750)
        y += 92
    y = max(b+100, y)
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '3  No news site or forum of the left ended up in any of the four', 72, 780, width=RR-L)
    y += 190
    cols = (L, 1130, 2680)
    for x, z in zip(cols, ('Who', 'Where they went', 'How much')):
        t(x, y, z, 50, 600, MUTE)
    need(len(four) == 4 and 'The New Yorker' in four[3]['a news site or forum of the left looked at'] and 'Gab' in four[1]['where they went'] and 'YouTube' in four[2]['where they went'], 'the four')
    for r, who, where, much in zip(four, ('A university in Texas, 2017', 'UC Santa Barbara and Intel, 2019', 'A Greek university, 2021', 'Six researchers, 2019'),
                                   ('Fox News', 'The_Donald and nine more Reddit forums; Gab', 'The_Donald, three more forums; YouTube', 'Breitbart; everyday and political words'),
                                   ('1,528 comments', '56,100 posts and comments', '998 comments', '14,100 tweets')):
        need(r['year'] in who, 'the year')
        d.line((L, y+26, RR, y+26), fill=RULE, width=3)
        y += 92
        t(cols[0], y, who, 56, 650, width=cols[1]-cols[0]-50)
        first = next(k for k in ('Fox News', 'The_Donald', 'Breitbart') if where.startswith(k))
        z = t(cols[1], y, first, 56, 750, RUST)
        if where != first:
            t(cols[1]+z, y, where[len(first):], 56, 500, width=cols[2]-cols[1]-50-z)
        t(cols[2], y, much, 56, 500, width=RR-cols[2])
    n = [int(v.replace(',', '')) for v in ('22,324', '33,776')]
    need(sum(n) == 56100 and all(v in four[1]['how much'] for v in ('22,324', '33,776')) and '998' in four[2]['how much'] and '14,100' in four[3]['how much'], 'the sizes')
    t(L, y+84, 'The_Donald was the Reddit forum of Trump’s supporters. Gab is a network of its own.', 50, 500, SEC)
    y += 122
    d.line((L, y, RR, y), fill=INK, width=4)
    for z, col in (('Two teams write that they went where hate or offense was likely. The New Yorker’s tweets had little. That trial was small: 300 tweets, nine searches.', SEC),
                   ('The four are old, and most are small. No document here shows that today’s AI learns from them. A fifth team left out forums with a clear political side.', SEC),
                   ('Sources: the four reports and the Hate Speech Dataset Catalogue, which lists all four. Addresses on the page.', MUTE)):
        y += 66
        t(L, y, z, 48, 450, col, width=RR-L)
    need(y+56 <= 1.2*W, 'too tall: %d' % y)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for name, picture in pictures():
        picture.save(ROOT/name)
