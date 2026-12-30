"""Draws CARD.png and three previews: a senator's sentence and the AI's mark, seven phrases of the list with their meanings, and who says them."""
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

    P = {r['phrase']: r for r in table('phrases_on_the_card')}
    N = {r['what']: int(r['number']) for r in table('what_was_counted')}
    risch, black = table('the_two_senators')
    need(risch['label'] == 'homophobic' and risch['hidden meaning'] == P['family values']['hidden meaning by the list'], 'the mark')

    def crop(name, x, y, width, pad=30, h=0):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        k = (width-2*pad)/z.width
        z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = h or z.height+2*pad
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+pad, y+(h-z.height)//2))
        return y+h

    t(L, 192, 'A Republican senator praised a cheese dairy.', 190, 600, serif=True, width=RR-L)
    t(L, 384, 'An AI marked it homophobic.', 190, 600, RUST, serif=True, width=RR-L)
    t(L, 486, 'GPT-4 searched sentences from Congress and Reddit for “dog whistles”, phrases that are said to carry a hidden message.', 60, 450, SEC, width=RR-L)
    d.line((L, 532, RR, 532), fill=INK, width=4)
    t(L, 626, '1  What the senator said about a family that makes cheese', 72, 780, width=2300)
    x2 = 2560
    t(x2, 626, 'What the AI marked it', 72, 780, width=RR-x2)
    y = crop('risch.png', L, 664, 2360)
    t(x2, 846, risch['label'], 196, 600, RUST, serif=True, width=RR-x2)
    t(x2, 944, 'Hidden meaning, by the list:', 58, 450, SEC, width=RR-x2)
    t(x2, 1020, '“'+risch['hidden meaning']+'”', 66, 650, INK, width=RR-x2)
    y = max(y, 1040)+66
    t(L, y, 'Senator Jim Risch of Idaho, Congressional Record, June 15, 2017', 54, 450, SEC, width=2360)
    y += 36
    d.line((L, y, RR, y), fill=RULE, width=3)
    said = "let's secure the border; let's secure our country"
    need(said in black['sentence'] and black['label'] == 'anti-Latino' and black['hidden meaning'] == P['secure the border']['hidden meaning by the list'], 'the second mark')
    t(L, y+122, '“'+said.replace("'", '’')+'”', 108, 550, serif=True, width=2360)
    t(L, y+202, 'Senator Marsha Blackburn of Tennessee, Congressional Record, January 27, 2021', 54, 450, SEC, width=2360)
    t(x2, y+130, black['label'], 140, 600, RUST, serif=True, width=RR-x2)
    t(x2, y+212, '“'+black['hidden meaning']+'”', 66, 650, INK, width=RR-x2)
    y += 248
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, '2  What you really mean, says the list behind it', 84, 780, width=RR-L)
    y += 150
    mid = 1500
    ROWS = ('school choice', 'Back the Blue', 'cut taxes', 'hard-working Americans', 'election integrity', 'religious freedom', 'save women\'s sports')
    for i, k in enumerate(ROWS):
        if i:
            d.line((L, y, RR, y), fill=RULE, width=3)
        s = k[0].upper()+k[1:]
        t(L, y+116, s.replace("'", '’'), 112, 600, serif=True, width=mid-L-110)
        t(mid-84, y+112, '=', 96, 500, MUTE)
        t(mid+20, y+116, P[k]['hidden meaning by the list'].replace("'", '’'), 104, 600, RUST, serif=True, width=RR-mid-20)
        y += 160
    y += 14
    t(L, y+52, 'Cut out of the list, on school choice. The words come from a blog, The Democracy Labs.', 54, 450, SEC, width=RR-L)
    y = crop('school_why.png', L, y+80, RR-L, 34)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+94, '3  Who says it in the list’s 337 examples', 72, 780, width=2100)
    t(x2, y+94, 'Phrases with the label', 72, 780, width=RR-x2)
    y += 128
    BARS = (('Republicans', 'examples from a Republican politician or the party', RUST), ('Democrats', 'examples from a Democrat', BLUE), ('Others with a name', 'examples from others who are named', PALE), ('No name', 'examples without a name', PALE))
    need(sum(N[k] for _, k, _ in BARS) == N['phrases in the file'] == 337, 'the bars add up')
    for i, (lab, k, col) in enumerate(BARS):
        yy = y+i*92
        t(L, yy+66, lab, 60, 650 if i < 2 else 450, INK if i < 2 else SEC)
        w = round(N[k]*11)
        d.rectangle((800, yy+14, 800+w, yy+80), fill=col)
        t(800+w+24, yy+68, str(N[k]), 66, 750 if i < 2 else 500, INK if i < 2 else SEC)
    for i, (lab, k, col) in enumerate((('anti-liberal', 'phrases labeled anti-liberal', INK), ('anti-conservative', 'phrases labeled anti-conservative', RUST))):
        t(x2, y+150+i*176, str(N[k]), 176, 600, col, serif=True)
        t(x2+130, y+142+i*176, '“'+lab+'”', 72, 600, INK, width=RR-x2-130)
    y += 4*92+30
    d.line((L, y, RR, y), fill=INK, width=4)
    r, m = N['of these, by Republicans'], N['of these, by Democrats']
    for s, col in ((f'The AI marked Democrats, too: {m:,} passages, against {r:,} from Republicans. Of 400 answers that were checked, about one in seven was wrong.', SEC),
                   ('The list’s authors say that most of its terms have harmless meanings “that may be more common”. No document I have shows a company training on it.', SEC),
                   ('Sources: Congressional Record. “From Dogwhistles to Bullhorns”, 2023, and its list. “Silent Signals, Loud Impact”, 2024, and its collection.', MUTE)):
        y += 72
        t(L, y, s, 56, 450, col, width=RR-L)
    y += 52
    need(y <= 4320, 'too tall: '+str(y))
    return im.crop((0, 0, W, int(y)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
