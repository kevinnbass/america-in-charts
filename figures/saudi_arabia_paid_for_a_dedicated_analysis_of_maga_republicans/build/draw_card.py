"""Draws CARD.png and three previews: one sentence cut out of the contract, the sum, who is named, and the interviews as bars."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14', '#b9b2a2'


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
        need(size >= 46, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    pay = [r for r in table('payments') if 'this contract' in r['for what'] and 'not part' not in r['for what']]
    C = {(r['where'], r['letters searched']): int(r['times']) for r in table('what_was_counted')}
    G = table('interviews')
    need(len(pay) == 1, 'one payment')

    t(L, 214, 'Saudi Arabia paid for', 216, 600, serif=True)
    t(L, 420, '“a dedicated analysis of MAGA Republicans”', 216, 600, RUST, serif=True, width=RR-L)
    t(L, 534, 'The Saudi embassy ordered a survey of Americans in November 2025. Only one political group gets an analysis of its own.', 66, 450, SEC, width=RR-L)
    d.line((L, 584, RR, 584), fill=INK, width=4)

    # 1 the sentence
    t(L, 688, '1  One sentence out of the contract, page 6', 84, 780)
    parts = []
    for i in (1, 2, 3):
        with Image.open(ROOT/'build/crops'/f'sentence_{i}.png') as z:
            parts.append(z.convert('RGB'))
    k = (RR-L-90)/max(p.width for p in parts)
    parts = [p.resize((round(p.width*k), round(p.height*k)), Image.Resampling.LANCZOS) for p in parts]
    y = 734
    h = sum(p.height for p in parts)+2*18+2*30
    d.rectangle((L, y, RR, y+h), fill='#ffffff', outline='#bdb6a6', width=3)
    yy = y+30
    for p in parts:
        im.paste(p, (L+45, yy))
        yy += p.height+18
    y += h

    # the sum, and who is named
    x2 = 2130
    t(L-10, y+372, pay[0]['sum'], 400, 640, RUST, serif=True)
    t(L, y+530, 'paid by the Saudi embassy for the survey,', 70, 600)
    t(L, y+618, 'February 25, 2026', 70, 600)
    need(pay[0]['day'] == 'Feb. 25, 2026', 'the day')
    t(x2, y+130, 'How often the contract names them:', 70, 600, SEC)
    for i, (who, w) in enumerate((('MAGA Republicans', 'MAGA'), ('Democrats', 'Democrat'), ('independents', 'independent'))):
        n = C['contract of 2025', w]
        yy = y+296+i*158
        t(x2, yy, str(n), 160, 640, RUST if n else INK, serif=True)
        t(x2+130, yy-8, who, 74, 700 if n else 600, RUST if n else INK, width=RR-x2-130)
    y += 674
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2 the interviews
    t(L, y+104, '2  Who was asked, in one survey', 84, 780)
    top = y+206
    unit = 0.92
    for x, year, head in ((L, '2025', '1,600 interviews in this contract'), (1840, '2023', '3,250 interviews in the contract of 2023')):
        rows = [r for r in G if r['contract'] == year]
        need(f'{sum(int(r["interviews in one survey"]) for r in rows):,}' == head.split()[0], 'the sum '+year)
        t(x, top, head, 66, 700, RUST if year == '2025' else SEC, width=1660)
        yy = top+40
        for r in rows:
            n = int(r['interviews in one survey'])
            bar = 62 if year == '2023' else 96
            step = 84 if year == '2023' else 128
            d.rectangle((x, yy, x+round(n*unit), yy+bar), fill=RUST if year == '2025' else GRAY)
            z = t(x+round(n*unit)+22, yy+bar//2+20, f'{n:,}', 60, 750)
            t(x+round(n*unit)+22+z+20, yy+bar//2+20, r['group'], 56, 500, width=1640-round(n*unit)-z-42)
            yy += step
        if year == '2025':
            t(x, yy+76, 'And “a dedicated analysis of', 74, 750, RUST)
            t(x, yy+166, 'MAGA Republicans”', 74, 750, RUST)
        else:
            t(x, yy+76, 'No party named', 74, 750, SEC)
            low = yy+76
    y = low+56
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('These surveys have used the same method since 2017. They asked voters all over the country, not only Republicans.', SEC),
                 ('The contract doesn’t say why MAGA Republicans get an analysis of their own. The results belong to the embassy and are confidential.', SEC),
                 ('Other groups could be looked at, too: the firm gives its full tables on request.', SEC),
                 ('Sources: contracts and report of Certus Insights, filed with the Justice Department on Nov. 2, 2023, Jan. 27 and Aug. 12, 2026.', MUTE),
                 ('The sentence is cut out of the scan, straightened and set in three lines. Yellow marks are ours.', MUTE)):
        y += 76
        t(L, y, s, 60, 450, c, width=RR-L)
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
