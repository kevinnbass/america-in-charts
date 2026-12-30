"""Draws CARD.png and three previews: a passage cut out of Facebook's notes of a call with the CDC, and all 51 pages of the notes, call by call."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#e1dcd0', '#b23a14', '#e4dfd2'
MONTH = {'02': 'Feb.', '03': 'March', '04': 'April', '06': 'June', '07': 'July'}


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

    def lines(s, size, width, w, serif=True):
        out, line = [], ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=font(size, w, serif)) > width:
                out.append(line)
                line = z
            else:
                line = (line+' '+z).strip()
        return out+[line]

    P, Q, N = table('the_51_pages'), table('quotations'), table('words_counted')
    right = sum(int(r['places that name conservatives or Republicans']) for r in P)
    left = sum(int(r['places that name Democrats, liberals or progressives']) for r in P)
    need(len(P) == 51 and right == int(N[0]['places']) and left == sum(int(r['places']) for r in N[1:5]), 'the counts')
    calls = {}
    for r in P:
        calls.setdefault((r['day of the call'], r['Facebook with']), []).append(r)
    said = {r['printed page']: r for r in Q if r['exact words'].startswith(('Conservative circles', 'We aren', 'At the same time', 'One thing'))}

    t(L, 218, 'Facebook to the government, 2021:', 214, 600, serif=True, width=RR-L)
    t(L, 438, '“Conservative Republicans –', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 658, 'how to reach them”', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 780, 'Facebook’s notes of its call with the CDC on April 15, 2021. The subject was the COVID vaccine.', 66, 450, SEC, width=RR-L)
    d.line((L, 830, RR, 830), fill=INK, width=4)
    t(L, 930, '1  Facebook asks, the CDC answers. Cut out of page 154:', 76, 780, width=RR-L)
    with Image.open(ROOT/'build/crops/page_154.png') as z:
        z = z.convert('RGB')
        k = (RR-L-56)/z.width
        z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
    y, h = 972, z.height+60
    d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
    d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
    im.paste(z, (L+28, y+30))
    y += h+56
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, f'2  In {len(P)} pages of notes, only one side of politics is named', 84, 780, width=RR-L)
    y += 330
    a = t(L, y, str(right), 250, 700, RUST, serif=True)
    t(L+a+44, y-92, 'places name conservatives', 64, 600)
    t(L+a+44, y-12, 'or Republicans', 64, 600)
    a = t(1840, y, str(left), 250, 700, serif=True)
    t(1840+a+44, y-92, 'places name Democrats,', 64, 600)
    t(1840+a+44, y-12, 'liberals or progressives', 64, 600)
    y += 100
    t(L, y, 'All four, word for word:', 50, 500, SEC)
    t(1840, y, 'All 14 calls and meetings in the notes. One box is one page. Red: the four.', 50, 500, SEC, width=1660)
    y += 34
    mx, bx, bw, top = 1840, 2716, 104, y
    for (day, who), rows in sorted(calls.items()):
        hit = any(r['the words'] for r in rows)
        d.line((mx, y, RR, y), fill=RULE, width=3)
        col, wt = (RUST, 760) if hit else (SEC, 500)
        t(mx, y+62, f'{MONTH[day[5:7]]} {int(day[8:])}', 52, wt, col)
        t(mx+250, y+62, {'the CDC': 'CDC', 'the White House': 'White House', 'the health department': 'Health dept.', 'the health department and the White House': 'Health dept., White House'}[who], 48, wt, col, width=610)
        for i, r in enumerate(rows):
            on = bool(r['the words'])
            x = bx+i*(bw+8)
            d.rectangle((x, y+12, x+bw, y+78), fill=RUST if on else PALE)
            t(x+bw/2, y+60, r['printed page'], 42, 700 if on else 500, '#ffffff' if on else MUTE, a='m')
        y += 90
    blocks = []
    for r in sorted((r for r in P if r['the words']), key=lambda r: int(r['printed page'])):
        q, day = said[r['printed page']], r['day of the call']
        s = q['exact words'].replace("'", '’')
        if s.startswith('One thing'):
            s = s[s.index('Conservative'):s.index(' Would')]
        if s.startswith('At the same'):
            s = s[s.index('people in'):].rstrip('.')
        who = {'Facebook': 'Facebook', 'a White House adviser': 'a White House adviser', 'name blacked out': 'speaker’s name blacked out'}[q['who speaks']]
        blocks.append((f'{MONTH[day[5:7]]} {int(day[8:])}, page {r["printed page"]}, {who}', lines('“'+s+'”', 74, 1640, 540)))
    need(len(blocks) == right, 'four quotations')
    gap = (y-top-34-sum(56+82*len(b[1]) for b in blocks))/(len(blocks)-1)
    need(gap >= 40, 'the quotations are too long')
    yy = top+14
    for lab, ls in blocks:
        t(L, yy+42, lab, 48, 700, RUST, width=1580)
        for j, s in enumerate(ls):
            t(L, yy+122+82*j, s, 74, 540, serif=True)
        yy += 56+82*len(ls)+gap
    y += 14
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 6
    for s, wt, col in (('Facebook also named Black, Latino and rural communities on the April 15 call. The notes don’t show that a campaign for conservatives was made.', 550, INK),
                       ('These are notes by Facebook’s staff, not a word-for-word record. The marks are ours, and we covered the first name of a CDC employee.', 450, SEC),
                       ('Source: Facebook’s notes, February to July 2021, pages 126 to 176 of the appendix that the House Judiciary Committee published on May 1, 2024.', 450, MUTE)):
        y += 68
        t(L, y, s, 50, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
