"""Draws CARD.png and three previews out of tables/ and build/crops."""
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
    N = {r['what']: r['number'] for r in table('the_tour_in_numbers')}
    F = table('the_five_lawmakers')
    V = table('the_votes')

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 46, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, width, pad=26):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (width-2*pad)/z.width
            z = z.resize((width-2*pad, round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+2*pad
        d.rectangle((x, y, x+width, y+h), fill=z.getpixel((2, 2)), outline='#a79f93', width=3)
        im.paste(z, (x+pad, y+pad))
        return y+h

    t(L, 206, 'Climate movie nights to “hold Republican', 200, 600, serif=True, width=RR-L)
    t(L, 412, 'representatives accountable”', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 536, 'The company behind “The Social Dilemma” took its film on dying coral to South Carolina. The targets: state lawmakers.', 62, 450, SEC, width=RR-L)
    d.line((L, 582, RR, 582), fill=INK, width=4)
    t(L, 676, '1  What came of it, in the words of the company’s head of campaigns', 66, 780)
    y = crop('planner.png', L, 718, RR-L, 40)
    y += 192
    for x, key, lab in ((L, 'state house districts', 'state house districts'), (800, 'events in a year', 'events in a year'), (1520, 'Republican legislators came', 'Republican legislators came'),
                        (2430, "budget of the film's whole campaign", 'for the film’s campaign in all places')):
        t(x, y, N[key], 160, 650, RUST, serif=True, width=RR-x)
        t(x, y+74, lab, 58, 560, SEC)
    y += 122
    d.line((L, y, RR, y), fill=INK, width=4)
    need(len(F) == 5 and all(r['party in the case study'] == 'Republican' for r in F), 'the five')
    t(L, y+92, '2  Five lawmakers had come out for clean energy by the end. All five are Republicans.', 66, 780, width=RR-L)
    y = crop('five.png', L, y+134, RR-L, 40)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    w, x2 = 1670, 1830
    t(L, y+92, '3  How it kept score', 66, 780)
    t(x2, y+92, '4  One vote, as the case study tells it', 66, 780, width=w)
    a = crop('score.png', L, y+134, w)
    t(L, a+68, '* “For specific regional campaigns in the US”', 50, 480, SEC)
    b = crop('elliott.png', x2, y+134, w)
    t(x2, b+68, 'It ends: “solar.” Messages went to a site named “DearRepresentativeElliott.com”.', 50, 480, SEC, width=w)
    y = max(a, b)+112
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '5  What the case study says about the 2019 solar act', 66, 780)
    y = crop('pressure.png', L, y+134, RR-L, 3)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    need([r['no'] for r in V] == ['0', '0', '0'], 'the votes')
    for s, c in (('Nobody voted against the act, and Republicans were among its sponsors. That the tour did it is what the filmmakers’ side says. It was all done in the open.', SEC),
                 ('A local group, Conservation Voters of South Carolina, led the work. Other films were shown, too. No sum for South Carolina alone is printed.', SEC),
                 ('Sources: Skoll Center at UCLA, 2019; Doc Impact Hi5, case study of “Chasing Coral”, 2019, pages 11, 16, 34, 42, 45 and 58; Exposure Labs, “Film in the Field”.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
