"""Draws CARD.png and three previews: a grant plan's own words cut out of its public record, what the congressman said, and how often the words stand in all grants."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#e1dcd0', '#b23a14'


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

    def para(x, y, s, size, width, w=480, c=INK, lh=1.22):
        line = ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=font(size, w, True)) > width:
                t(x, y, line, size, w, c, serif=True)
                y, line = y+size*lh, ''
            line = (line+' '+z).strip()
        t(x, y, line, size, w, c, serif=True)
        return y+size*lh

    def crop(name, x, y, width):
        """the cut-out in a thin frame; gives back the lower edge"""
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-50, round(z.height*(width-50)/z.width)), Image.Resampling.LANCZOS)
        low = y+z.height+36
        d.rectangle((x, y, x+width, low), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, low-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+25, y+18))
        return low

    Q = {r['key']: r for r in table('quotations')}
    G = table('the_two_grants')
    C = {r['exact words in the description']: int(r['grants in the files, fiscal 2008 to 2026']) for r in table('what_was_counted')}
    need('CONSERVATIVE POLITICS' in Q['blames']['exact words'] and 'THE LEGISLATURE' in Q['education']['exact words'], 'the words')
    need([g['has the word conservative'] for g in G] == ['yes', 'no'], 'the two grants')
    t(L, 206, 'A federal climate grant for Texas', 228, 600, serif=True, width=RR-L)
    t(L, 440, 'blames “conservative politics”', 228, 600, RUST, serif=True, width=RR-L)
    t(L, 558, 'From NOAA, the federal weather and ocean agency, to Texas State University. September 1, 2022, under Joe Biden.', 62, 450, SEC, width=RR-L)
    d.line((L, 604, RR, 604), fill=INK, width=4)
    t(L, 704, '1  The plan’s own words, cut out of the public grant record', 72, 780)
    cw = 2500
    y = crop('blames.png', L, 744, cw)
    x = L+cw+70
    t(x, 940, G[0]['awarded'], 190, 700, serif=True, width=RR-x)
    for k, (s, wt, col) in enumerate((('of federal money, after', 600, INK), ('a request by Rep. Lloyd', 600, INK), ('Doggett, Democrat', 600, INK), ('of Austin', 600, INK))):
        t(x, 1042+k*76, s, 62, wt, col, width=RR-x)
    t(x, 1400, 'Written by the applicant,', 54, 450, SEC, width=RR-x)
    t(x, 1466, 'not by NOAA or Doggett', 54, 450, SEC, width=RR-x)
    t(L, y+84, 'The next sentence says what the money is for', 60, 640, SEC)
    y = crop('education.png', L, y+116, RR-L)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, '2  What Doggett said about the project', 72, 780)
    y += 130
    gap, cols = 70, 3
    w3 = (RR-L-gap*(cols-1))/cols
    den, dfm = Q['denial']['exact words'].replace("'", '’'), Q['defeatism']['exact words'].replace("'", '’')
    say = (('In his written request', '“'+Q['children']['exact words'].replace('developing ', '')+'”'),
           ('To reporters, June 2022', '“'+den[:den.index(' But')]+' But ... there are practical people out there at the city and county level who want to do something about it.”'),
           ('To the radio station KUT, June 2022', '“'+dfm.split(' \u2014')[0]+'”'))
    low = y
    for k, (head, s) in enumerate(say):
        x = L+k*(w3+gap)
        t(x, y+66, head, 52, 700, RUST, width=w3)
        low = max(low, para(x, y+146, s, 66, w3))
    y = low-16
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, '3  The words in all federal grant descriptions since 2008', 66, 780, width=1950)
    x2 = 2240
    t(x2, y+100, '4  2023: $2 million more', 66, 780, width=RR-x2)
    need(G[1]['awarded'] == '$2,000,000' and G[1]['signed'].startswith('2023'), 'the second grant')
    t(1990, y+176, 'grants', 48, 450, MUTE, 'r')
    y3 = para(x2, y+196, 'The same project, and the word “conservative” isn’t in the published record. It begins:', 60, RR-x2, 480)
    para(x2, y3+24, '“'+Q['second']['exact words']+'”', 60, RR-x2, 560)
    y += 190
    for w in ('conservative politics', 'liberal politics', 'progressive politics', 'conservative states', 'liberal states'):
        hot = C[w] > 0
        t(L, y+66, '“'+w+'”', 64, 780 if hot else 500, RUST if hot else INK)
        if hot:
            d.rectangle((1080, y+8, 1760, y+82), fill=RUST)
            t(1110, y+63, 'this one, for Texas', 50, 640, PAPER)
        t(1990, y+68, str(C[w]), 72, 780, RUST if hot else INK, 'r')
        d.line((L, y+92, 1990, y+92), fill=RULE, width=3)
        y += 100
    y += 34
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The applicant wrote the sentence. Doggett’s request doesn’t have the word conservative. Towns get climate models that they can plan their water with.', SEC),
                   ('We searched for exact words. One other plan, for drug prevention in Escondido, Calif., gives a “politically conservative” city as one reason for its work.', SEC),
                   ('Sources: USAspending, grants NA22OAR4690649 and NA23OAR4690623; Doggett’s requests for fiscal 2022; Austin Chronicle; KUT. The marks are ours.', MUTE)):
        y += 72
        t(L, y, s, 54, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
