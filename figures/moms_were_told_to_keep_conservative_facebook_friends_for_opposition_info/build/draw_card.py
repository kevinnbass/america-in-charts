"""Draws CARD.png and three previews: page 5 and page 8 of the Parent Playbook as marked crops, the teachers' union's eleven payments, the names the guide has for each side."""
import csv
import datetime
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#e1dcd0', '#b23a14', '#8d887c'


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

    def crop(name, x, y, x2):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        need(z.width <= x2-x-6, 'crop too wide: '+name)
        d.rectangle((x, y, x2, y+z.height+36), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x2-3, y+z.height+33), fill='white')
        im.paste(z, (x+(3 if z.width > x2-x-40 else 20), y+18))
        return y+z.height+36

    pay, osf, names = table('union_payments'), table('open_society_grants'), table('names_counted')
    total, grants = sum(int(r['dollars']) for r in pay), sum(int(r['dollars']) for r in osf)
    right = [(r['name'], int(r['times in the 17 pages'])) for r in names if r['side'] == 'right']
    left = [(r['name'], int(r['times in the 17 pages'])) for r in names if r['side'] == 'left' and r['times in the 17 pages'] != '0']
    need(len(pay) == 11 and len(left) == 1, 'the tables')

    t(L, 204, 'Moms were told to keep conservative', 206, 600, serif=True, width=RR-L)
    z = t(L, 418, 'Facebook friends ', 196, 600, serif=True)
    t(L+z, 418, 'for “opposition info”', 196, 600, RUST, serif=True, width=RR-L-z)
    t(L, 530, 'The Parent Playbook of Red Wine & Blue, a group that counts more than 650,000 suburban women. 2026 edition.', 60, 450, SEC, width=RR-L)
    d.line((L, 576, RR, 576), fill=INK, width=4)

    t(L, 672, '1  Page 5: how to get “the opposition info you need”', 70, 780)
    y = crop('page5_ways.png', L, 712, RR)
    t(L, y+72, 'Five tips follow. The first four: watch the school board, meet officials, follow conservative news, search online. The fifth:', 56, 550, SEC, width=RR-L)
    y = crop('page5_friends.png', L, y+104, RR)+44
    d.line((L, y, RR, y), fill=INK, width=4)

    # the money: every payment one column, one scale
    t(L, y+98, '2  A national teachers’ union paid the group eleven times', 70, 780, width=RR-L)
    y += 130
    t(L, y+190, f'${total:,}', 210, 650, RUST, serif=True, width=1030)
    for i, s in enumerate(('from the American Federation', 'of Teachers to Red Wine & Blue,', 'December 2021 to May 2024')):
        t(L, y+284+i*64, s, 54, 500, INK)
    t(L, y+552, f'+ ${grants:,}', 120, 600, INK, serif=True)
    for i, s in enumerate(('from George Soros’s Open Society', 'network, 2023 and 2024, for', '“nonpartisan civic engagement”')):
        t(L, y+628+i*60, s, 50, 500, SEC)
    x0, step, base, k = 1230, (RR-1230)/11, y+640, 500/200000
    d.line((x0, base, RR, base), fill=INK, width=3)
    for i, r in enumerate(pay):
        v, day = int(r['dollars']), datetime.date.fromisoformat(r['day'])
        cx = x0+step*(i+.5)
        d.rectangle((cx-66, base-v*k, cx+66, base-2), fill=RUST)
        t(cx, base-v*k-18, f'${v:,}', 41, 650, a='m', width=step-8)
        t(cx, base+54, f'{day:%b} {day.day}', 44, 500, SEC, a='m')
        if i == 0 or pay[i-1]['day'][:4] != r['day'][:4]:
            n = sum(q['day'][:4] == r['day'][:4] for q in pay)
            d.line((x0+step*i+8, base+76, x0+step*(i+n)-8, base+76), fill=GRAY, width=3)
            t(x0+step*(i+n/2), base+130, r['day'][:4], 50, 700, a='m')
    y += 800
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+96, '3  Page 8: then the “opposition research” gets used', 70, 780, width=2130)
    crop('page8_research.png', L, y+136, L+2146)
    x = 2390
    t(x, y+96, '4  Whom the 17 pages name', 70, 780, width=RR-x)
    yy, one = y+136, 44
    for lab, group, col in (('Names for the right', right, RUST), ('Names for the left', left, GRAY)):
        n = sum(v for _, v in group)
        t(x, yy+50, lab, 50, 700, col if col == RUST else SEC)
        t(RR, yy+56, str(n), 84, 700, col if col == RUST else SEC, a='r', serif=True)
        yy += 66
        for name, v in group:
            t(x, yy+46, name.replace('right-wing or right wing', 'right-wing'), 46, 500)
            for j in range(v):
                d.rectangle((x+330+j*one, yy+12, x+330+j*one+34, yy+46), fill=col)
            t(x+330+v*one+12, yy+46, str(v), 46, 650)
            yy += 62
        yy += 20
    y = max(y+136+443, yy)+30
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('Page 5 also says “Parents are not the enemy” and “Empathy is our superpower”, and asks moms to understand how the other side thinks.', 550, INK),
                       ('The union’s last payment came before this edition. Its reports give the purpose as “Program Support” or “Contribution” and don’t mention the guide.', 550, INK),
                       ('“Progressive” and one “conservative” stand in the same line: “This isn’t about progressive or conservative”.', 450, SEC),
                       ('Sources: Parent Playbook, 2026 edition; the union’s reports to the Labor Department; Open Society Action Fund’s tax returns. Marks on the pages are ours.', 450, MUTE)):
        y += 70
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
        print(n, p.size, round(p.height/p.width, 3))
