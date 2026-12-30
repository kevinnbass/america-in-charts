"""Draws CARD.png and three previews: question 12 of a recruiting form, the same question on eight forms, and the request of November 2021."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f'
ANSWERS = ['Very liberal', 'Somewhat liberal', 'Neutral', 'Somewhat conservative', 'Very conservative', 'Prefer not to answer']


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

    def crop(name, x, y, width, pad=20):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-2*pad, round(z.height*(width-2*pad)/z.width)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+width, y+z.height+2*pad), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+z.height+2*pad-3), fill='white')
        im.paste(z, (x+pad, y+pad))
        return y+z.height+2*pad

    F, M = table('the_question_on_eight_forms'), table('three_orders_to_fors_marsh')
    need(len(F) == 8 and sum(int(r['groups']) for r in F) == 18, 'the forms')
    total = round(sum(float(r['obligated in dollars']) for r in M)/1e6)

    t(L, 196, 'Biden’s COVID campaign wanted conservatives', 206, 600, serif=True, width=RR-L)
    x = L+t(L, 398, 'in the room. ', 196, 600, serif=True)
    t(x, 398, 'Liberal? “TERMINATE”', 196, 600, RUST, serif=True, width=RR-x)
    t(L, 506, 'The health department’s form for picking a focus group on the COVID shot, April 22, 2021', 60, 450, SEC, width=RR-L)
    d.line((L, 550, RR, 550), fill=INK, width=4)

    t(L, 642, '1  The caller asks about your politics. The wrong answer ends the call.', 68, 780, width=RR-L)
    x2 = 2790
    y = crop('question12.png', L, 680, x2-L-60)
    t(L, y+62, 'Page 3 of the form. Red marks: the call ends. Blue marks: it goes on. The marks are ours.', 44, 500, MUTE, width=x2-L-60)
    w2 = RR-x2
    t(x2, 780, '$75', 210, 700, serif=True)
    t(x2, 860, 'for 90 minutes in the group', 50, 550, SEC, width=w2)
    d.line((x2, 900, RR, 900), fill=RULE, width=3)
    t(x2, 1058, f'${total}', 180, 700, serif=True, width=w2)
    t(x2, 1172, 'million', 100, 700, serif=True, width=w2)
    for k, s in enumerate(('obligated for the whole ad', 'campaign, We Can Do This,', 'to one firm, Fors Marsh')):
        t(x2, 1244+k*60, s, 50, 550, SEC, width=w2)
    t(x2, 1452, 'At the foot of page 1', 46, 600, SEC, width=w2)
    crop('internal.png', x2, 1474, w2, 6)
    y += 104
    t(L, y+44, 'Page 1 of the same form tells the recruiters who may come', 50, 600, SEC)
    y = crop('all_participants.png', L, y+68, RR-L, 16)

    y += 56
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  Eight forms asked the question. On two of them the answer decided.', 68, 780, width=RR-L)
    y += 128
    x0, cw = 1370, (RR-1370)/6
    for k, a in enumerate(ANSWERS):
        one, two = {'Neutral': ('', 'Neutral'), 'Prefer not to answer': ('Prefer not', 'to answer')}.get(a) or a.split(' ')
        for s, yy in ((one, y+46), (two, y+98)):
            t(x0+cw*(k+.5), yy, s, 48, 600, SEC, 'm', width=cw-10)
    t(L, y+98, 'The form is for', 48, 600, SEC)
    t(x0-40, y+98, 'Groups', 48, 600, SEC, 'r')
    y += 122
    h = 82
    for i, r in enumerate(F):
        top = i < 2
        t(L, y+58, r['for whom'], 54, 700 if top else 500, width=x0-L-200)
        t(x0-70, y+58, r['groups'], 54, 700 if top else 500, INK, 'r')
        for k, a in enumerate(ANSWERS):
            stop = r[a] == 'TERMINATE'
            need(stop or r[a] == 'CONTINUE', a)
            d.rectangle((x0+cw*k+4, y+4, x0+cw*(k+1)-4, y+h-4), fill=RUST if stop else '#dfe6ee')
            t(x0+cw*(k+.5), y+57, r[a], 46, 750 if stop else 500, 'white' if stop else BLUE, 'm')
        y += h
        if i == 1:
            y += 18

    y += 40
    d.line((L, y, RR, y), fill=INK, width=4)
    xs = 2430
    t(L, y+88, '3  In November 2021 it wanted conservatives again', 68, 780, width=xs-L-60)
    t(xs, y+88, 'The form for persons of color', 54, 700, width=RR-xs)
    a = crop('november.png', L, y+122, xs-L-70)
    b = crop('second_form.png', xs, y+122, RR-xs, 14)
    t(L, a+62, 'The request to the White House budget office. The Black and Latino', 48, 500, SEC, width=xs-L-70)
    t(L, a+122, 'groups were to be a mix of all politics.', 48, 500, SEC)
    t(xs, b+58, 'April 2021: here conservatives are sent off', 46, 500, SEC, width=RR-xs)
    y = max(a+140, b+76)+26
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('“[RECRUIT A MIX]” stands behind this question on 7 of the 8 forms. Here page 1 and the answers leave only conservatives.', INK),
                 ('The form for persons of color turns it around, and in 13 of the 18 groups everybody could stay, whatever their politics.', SEC),
                 ('This is the plan. No document I have shows that these groups met. The consent form has the department’s name and logo on it.', SEC),
                 (f'Ad agencies and health campaigns do such research, too. The ${total} million is an obligation, not a payment, first order August 2020.', SEC),
                 ('Sources: White House budget office, file 0990-0476, reginfo.gov; USAspending.gov. Every document with its address on the page.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+54)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
