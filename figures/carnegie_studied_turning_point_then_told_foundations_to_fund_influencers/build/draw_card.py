"""Draws CARD.png and three previews: passages cut out of Carnegie's guide, Ford's grant, and the guide's own words on Turning Point beside its words to funders."""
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

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True):
        line, f = '', font(size, w, serif)
        for z in s.split()+[None]:
            if z is None or line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y += size*lh
                line = z
            else:
                line = (line+' '+z).strip()
        return y

    def crop(name, y, k):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+32
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        im.paste(z, (L+20, y+16))
        return y+h

    Q = {r['on the card']: '“'+r['exact words'].replace("'", '’')+'”' for r in table('quotations') if r['on the card']}
    N = {r['what']: int(r['number']) for r in table('what_was_counted')}
    big = (RR-L-40)/3431

    t(L, 196, 'Carnegie studied Turning Point,', 214, 600, serif=True, width=RR-L)
    t(L, 412, 'then told foundations to fund influencers', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 516, 'The Carnegie Endowment is a big think tank in Washington. This is its guide on new media for nonprofits, September 2026.', 58, 450, SEC, width=RR-L)
    d.line((L, 560, RR, 560), fill=INK, width=4)
    t(L, 650, '1  Carnegie’s tip for the people who give the money, cut out of the guide', 66, 780)
    y = crop('streamer.png', 688, big)+20
    y = crop('stipend.png', y, big)+28
    z = t(L, y+216, f"${N['dollars for the new media pilot program']:,}", 236, 650, RUST, serif=True)
    x = L+z+60
    t(x, y+76, 'is what the Ford Foundation gave Carnegie in 2025', 60, 650, width=RR-x)
    para(x, y+140, Q['grant'], 52, RR-x, lh=1.12)
    t(x, y+258, 'The guide thanks Ford by name. Ford’s tax return doesn’t name the guide.', 50, 450, SEC, width=RR-x)
    y += 306
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+90, '2  The same model shaped Turning Point’s program, the guide says', 66, 780)
    y = crop('model.png', y+126, big)
    x1, x2, w1 = 470, 2010, 1450
    t(x1, y+80, 'What Turning Point did, by the guide', 60, 780, BLUE)
    t(x2, y+80, 'What Carnegie tells funders', 60, 780, RUST)
    y += 100
    for lab, key in (('Who', 'who'), ('The young', 'young'), ('The pay', 'pay'), ('Control', 'words')):
        d.line((L, y, RR, y), fill=RULE, width=3)
        t(L, y+76, lab, 56, 700, SEC)
        y = max(para(x1, y+76, Q[key+' TP'], 64, w1), para(x2, y+76, Q[key+' C'], 64, w1))-36
    y += 10
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+90, '3  Why you’d believe the streamer, in Carnegie’s words', 66, 780)
    y = crop('hidden.png', y+126, big)+34
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The guide also says: '+Q['disclosure']+' It says its case studies “are not endorsements”.', SEC),
                 ('It studies the left as well, with Zohran Mamdani’s campaign for mayor. The influencers would keep control of what they say.', SEC),
                 ('Sources: Carnegie Endowment, guide of Sept. 9, 2026, and report of Sept. 10, 2025 (the young, right side); Ford Foundation, tax return for 2025. Marks and side-by-side are ours.', MUTE)):
        y += 64
        t(L, y, s, 48, 450, c, width=RR-L)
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
