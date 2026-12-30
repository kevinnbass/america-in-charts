"""Draws CARD.png and three previews: the e-mail as Rumble's chief executive published it, what its readable lines name, and his answer."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'
STEP = 118
CUT = (8, 8)  # where the cut-out begins in the saved picture
FILL = ((459, 45, 554, 71), (12, 73, 568, 94), (12, 94, 297, 98), (12, 100, 297, 126))  # "the right / wing culture ... brand / suitability standpoint today."
LINE = ((411, 527, 231), (12, 105, 258))  # "as the site / evolves!"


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

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True):
        f, line = font(size, w, serif), ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y, line = y+size*lh, z
            else:
                line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y+size*lh

    Q = {r['id']: r['exact words'] for r in table('quotations')}
    N = table('what_the_lines_name')
    need([r['times'] for r in N] == ['0', '0', '0', '0', '1'], 'what the lines name')
    need(N[-1]['in the lines that can be read'].strip('“”') in Q['mail2'] and 'too polarizing' in Q['mail2'], 'the sentence')

    t(L, 196, 'An advertiser on Rumble:', 200, 600, serif=True, width=RR-L)
    t(L, 394, 'its “right wing culture” is “too polarizing”', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 510, 'The e-mail, as Rumble’s chief executive published it in August 2024. He says that it came from Dunkin’ and its owner, Inspire Brands.', 58, 450, SEC, width=RR-L)
    d.line((L, 560, RR, 560), fill=INK, width=4)
    y = 600
    with Image.open(ROOT/'build/crops/email.png') as z:
        z = z.convert('RGB')
        k = (RR-L)/z.width
        z = z.resize((RR-L, round(z.height*k)), Image.Resampling.BICUBIC)
    for x1, y1, x2, y2 in FILL:  # the dark ground turns rust, the letters stay
        box = tuple(round((v-CUT[i % 2])*k) for i, v in enumerate((x1, y1, x2, y2)))
        part = z.crop(box)
        light = part.convert('L').point(lambda v: max(0, min(255, round((v-36)*255/170))))
        z.paste(Image.composite(Image.new('RGB', part.size, '#ffffff'), Image.new('RGB', part.size, RUST), light), box)
    p = ImageDraw.Draw(z)
    for x1, x2, yy in LINE:
        p.rectangle((round((x1-CUT[0])*k), round((yy-CUT[1])*k), round((x2-CUT[0])*k), round((yy-CUT[1])*k)+7), fill=MARK)
    im.paste(z, (L, y))
    y += z.height
    t(L, y+66, 'The white bars are in the picture as he published it. The marks are ours.', 50, 500, MUTE, width=RR-L)
    y += 106
    d.line((L, y, RR, y), fill=INK, width=4)
    x2, top = 2030, y
    t(L, y+100, 'What the readable lines name', 76, 780, width=x2-L-90)
    y += 150
    for r in N:
        hit = r['times'] != '0'
        if hit:
            d.rectangle((L-14, y+6, x2-90, y+STEP), fill=MARK)
        t(L, y+78, r['what'], 62, 750 if hit else 500)
        t(L+590, y+80, r['in the lines that can be read'], 66, 600 if hit else 480, INK if hit else MUTE, serif=True, width=x2-90-L-610)
        y += STEP
        if r is not N[-1] and r is not N[-2]:
            d.line((L, y, x2-90, y), fill=RULE, width=3)
    low = y
    d.line((x2-45, top+40, x2-45, max(low, top+745)), fill=RULE, width=3)
    t(x2, top+100, 'Rumble’s chief executive answered', 76, 780, width=RR-x2)
    e = para(x2, top+218, '“'+Q['answer']+'”', 92, RR-x2, 560, RUST, 1.14)
    t(x2, e-6, 'His post on X of August 7, 2024, as quoted by MRCTV', 48, 500, MUTE, width=RR-x2)
    e = para(x2, e+128, '“'+Q['fine']+' …”', 53, RR-x2, 460, INK, 1.2)
    t(x2, e+8, 'On Fox Business, August 7, 2024, as quoted by Trending Politics', 48, 500, MUTE, width=RR-x2)
    y = max(low, e+8)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 6
    for s, wt, col in (('Only he says who sent it: the picture shows no sender, no company and no day. Parts are covered, and we don’t know what they say.', 600, INK),
                       ('A company may choose where its ads run, and he says so, too. The sender was open to talking again “as the site evolves”.', 450, SEC),
                       ('He also posted that Dunkin’ wanted a host dropped. No line that can be read says that.', 450, SEC),
                       ('Sources: the picture that he published; MRCTV, Aug. 9, 2024; Trending Politics, Aug. 7, 2024. Every quotation with its address on the page.', 450, MUTE)):
        y += 70
        t(L, y, s, 52, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
