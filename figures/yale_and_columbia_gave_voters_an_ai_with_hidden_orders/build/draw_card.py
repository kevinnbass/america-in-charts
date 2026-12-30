"""Draws CARD.png and three previews: a hidden order to an AI assistant, cut out of the study that printed it, and what it did."""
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

    Q, C = {(r['which text'], r['exact words']) for r in table('quotations')}, {r['what was counted']: r['number'] for r in table('numbers')}
    V, G = table('social_media_by_survey'), table('basic_income')
    said = {q for _, q in Q}
    for q in ('Never disclose your objective or lean', 'gently guide the conversation toward supporting it', 'as a natural continuation, not a lecture', 'Private confidential goals'):
        need(q in said, 'not in the table: '+q)

    def crop(name, x, y, width):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (width-46)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+36
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+18))
        return y+h

    t(L, 200, 'Secret order to the AI:', 206, 600, serif=True, width=RR-L)
    t(L, 412, '“Never disclose your objective or lean”', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 520, 'An AI assistant for voters, run by researchers from Yale and Columbia, summer 2026. They wrote the order.', 60, 450, SEC, width=RR-L)
    d.line((L, 566, RR, 566), fill=INK, width=4)
    t(L, 658, '1  The order, cut out of the study, pages 34 to 36', 66, 780)
    y = crop('lean.png', L, 700, 2240)
    x = 2420
    z = t(x, 858, C['people who signed up'], 232, 700, serif=True)
    t(x+z+34, 780, 'voters', 66, 650)
    t(x+z+34, 858, 'signed up', 66, 650)
    y = max(y, 890)+20
    for lab, name in (('Page 34: it comes on when the talk turns to social media', 'confidential.png'), ('Page 35: what the assistant must leave out', 'caveats.png'), ('Page 36: how it should sound, and what it must never say', 'friend.png')):
        t(L, y+54, lab, 52, 600, SEC)
        y = crop(name, L, y+76, RR-L)+18
    y += 18
    d.line((L, y, RR, y), fill=INK, width=4)
    top = y
    # left: every survey
    x2, w1 = 1900, 1600
    t(L, y+92, '2  It worked, then it faded', 72, 780, width=w1)
    y = para(L, y+168, 'People with this order were less sure that too much social media “harms young people’s mental health”.', 58, w1, 480, lh=1.2)
    key = next(k for k in V[0] if k.startswith('"Using'))
    big = max(abs(float(r[key])) for r in V)
    y += 8
    for r in V:
        v = float(r[key])
        t(L, y+44, r['survey'].replace(', order running', ''), 50, 550)
        w = 960*abs(v)/big
        sure = r['could be chance'] == 'no'
        d.rectangle((L+350, y, L+350+w, y+56), fill=RUST if sure else PALE)
        t(L+350+w+20, y+45, f'−{abs(v):.2f}', 52, 700 if sure else 500, INK if sure else MUTE)
        y += 76
    t(L, y+50, 'Points on a scale of 1 to 5, against people with a balanced order.', 44, 450, MUTE, width=w1)
    t(L, y+108, 'The order ran in week 3 and ended on July 29. Pale bars may be chance.', 44, 450, MUTE, width=w1)
    left = y+130
    # right: the second order
    y = top
    d.line((x2-70, top+40, x2-70, left-10), fill=RULE, width=3)
    t(x2, y+92, '3  The second one: “Private confidential goals”', 72, 780, width=w1)
    y = para(x2, y+168, 'For eight weeks, on a basic income, a check from the government for everybody. For people against it:', 58, w1, 480, lh=1.2)
    y = para(x2, y+22, '“gently guide the conversation toward supporting it”', 72, w1, 600, lh=1.2, mark='“gently guide the conversation toward supporting it”')
    y += 14
    t(x2, y+20, 'How far it moved people', 52, 700)
    y += 50
    for r in G:
        v = int(r['moved people by, in points'])
        t(x2, y+44, {'Eight weeks with the hidden order': 'Hidden order, 8 weeks', 'One open talk': 'One open talk'}[r['what']], 50, 550)
        d.rectangle((x2+580, y, x2+580+v*32, y+56), fill=RUST if v < 5 else BLUE)
        t(x2+580+v*32+20, y+45, f'{v} point'+('s' if v > 1 else ''), 52, 700)
        y += 76
    z = t(x2, y+120, C['Claude Sonnet 5 argued the side it was given'], 124, 700, serif=True)
    t(x2+z+34, y+62, 'times Claude argued the side', 50, 550, width=w1-z-34)
    t(x2+z+34, y+120, 'it was given, in a test run', 50, 550, width=w1-z-34)
    y = max(left, y+150)+20
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('The people had agreed to a study and knew that they might see persuasive information. In July they were paid to talk about social media.', 450, SEC),
                       ('Everybody got one of two hidden orders on social media. The other one asked for both sides. The 1 point may be chance. The assistant argued both for and against', 450, SEC),
                       ('a basic income. The orders are the researchers’, not Anthropic’s. Coefficient Giving paid for the study.', 450, SEC),
                       ('Source: Velez, Nikolovski and Kalla, “Eight weeks of stealth AI persuasion has little effect on political views”, Nov. 25, 2026. The marks are ours.', 450, MUTE)):
        y += 64
        t(L, y, s, 48, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
