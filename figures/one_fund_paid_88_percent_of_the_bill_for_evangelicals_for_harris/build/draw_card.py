"""Draws CARD.png and three previews from the tables and the cut-out passages: who paid for the PAC behind Evangelicals for Harris."""
import csv
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GRAY, EDGE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#b9b2a2', '#bdb6a6'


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
    N = {r['what']: float(r['number']) for r in table('counted')}
    money = table('gifts_and_ads')
    fund = table('fund_gifts')

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, right, scale, pad=26):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*scale), round(z.height*scale)), Image.Resampling.LANCZOS)
        need(x+pad+z.width <= right, 'the cut-out is too wide: '+name)
        h = z.height+2*pad
        d.rectangle((x, y, right, y+h), fill=EDGE)
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+pad, y+pad))
        return y+h

    total, gift, rest, ads = [N[k] for k in ('dollars raised by the PAC in 2024', 'dollars from the Good Neighbor Fund in 2024', 'dollars from everybody else in 2024', 'dollars spent on ads for Harris in 2024')]
    t(L, 206, 'One fund paid 91% of the bill', 224, 600, serif=True, width=RR-L)
    t(L, 436, 'for “Evangelicals for Harris”', 224, 600, RUST, serif=True, width=RR-L)
    t(L, 552, f'Its PAC raised ${total:,.0f} in 2024. The Good Neighbor Fund gave ${gift:,.0f} of it.', 66, 450, SEC, width=RR-L)
    d.line((L, 600, RR, 600), fill=INK, width=4)

    # 1: the tax return and the share
    t(L, 694, '1  The gift in the fund’s tax return', 70, 780)
    y = crop('gift', L, 734, RR, (RR-L-60)/6346, 30)
    t(L, y+66, 'That is the PAC’s name today. The return runs from July 2024 to June 2025. The election commission’s file for 2024 has this:', 52, 500, SEC, width=RR-L)
    y += 106
    cut = L+round((RR-L)*gift/total)
    d.rectangle((L, y, cut, y+210), fill=RUST)
    d.rectangle((cut+6, y, RR, y+210), fill=GRAY)
    t(L+40, y+142, f'${gift:,.0f} from the Good Neighbor Fund', 104, 750, '#ffffff')
    t(cut+30, y+126, f'${rest:,.0f}', 60, 750, INK, width=RR-cut-50)
    t(RR, y+266, 'everybody else', 52, 550, SEC, 'r')
    t(L, y+266, 'All the money that the PAC raised in 2024', 52, 550, SEC)
    y += 306
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2: gifts and ads by day
    t(L, y+94, '2  Six gifts, four of them by Election Day', 70, 780)
    first, last, x0, x1 = date(2024, 8, 13), date(2025, 1, 3), 600, 2880
    px = lambda s: x0+(x1-x0)*(date.fromisoformat(s)-first).days/(last-first).days
    top, r1, r2, axis = y+270, y+410, y+712, y+850
    for s, a, line1, line2 in (('2024-08-15', 'l', 'Aug. 15: the founder', 'declines to name major donors'), ('2024-11-05', 'r', 'Nov. 5:', 'Election Day')):
        d.line((px(s), top-130, px(s), axis), fill=MUTE, width=4)
        g = 18 if a == 'l' else -18
        t(px(s)+g, top-88, line1, 50, 600, SEC, a)
        t(px(s)+g, top-28, line2, 50, 600, SEC, a)
    for yy, what, one, two, col, s in ((r1, 'gift of the Good Neighbor Fund to the PAC', 'The fund gives', 'to the PAC', RUST, gift), (r2, 'the PAC pays for ads', 'The PAC pays', 'for Harris ads', '#2b4a6f', ads)):
        d.line((x0, yy, x1, yy), fill=GRAY, width=4)
        t(L, yy-8, one, 56, 700, col)
        t(L, yy+58, two, 56, 700, col)
        got = 0
        for r in sorted((m for m in money if m['what'] == what and m['day'] < '2025'), key=lambda m: -int(m['dollars'])):
            v, x = int(r['dollars']), px(r['day'])
            q = 84*(v/1e6)**.5
            d.ellipse((x-q, yy-q, x+q, yy+q), fill=col, outline=PAPER, width=5 if v > 5000 else 0)
            got += v
            m, dd = int(r['day'][5:7]), int(r['day'][8:])
            lab, when = f'${v:,}', {9: 'Sept.', 10: 'Oct.', 11: 'Nov.', 12: 'Dec.'}[m]+f' {dd}'
            if r['day'] in ('2024-09-27', '2024-10-02', '2024-11-05'):    # beside the dot
                a, g = ('l', q+50) if v == 10000 else ('r', -q-22)
                t(x+g, yy-20, lab, 50, 700, col, a)
                t(x+g, yy+60, when, 50, 500, SEC, a)
            else:
                side = {'2024-10-23': 1, '2024-10-25': 1, '2024-11-04': -1}.get(r['day'], 0)    # over and under it; two close ones lean apart
                for s2, y2, w2, c2 in ((lab, yy-q-24, 700, col), (when, yy+q+58, 500, SEC)):
                    e = d.textlength(s2, font=font(50, w2))/2
                    m2 = x+side*(q-e)
                    if r['day'] == '2024-10-01' and s2 == when:    # under this dot stands the axis
                        t(x+q+22, yy+60, s2, 50, w2, c2)
                        continue
                    d.rectangle((m2-e-8, y2-46, m2+e+8, y2+14), fill=PAPER)
                    t(m2, y2, s2, 50, w2, c2, 'm')
        need(got == s, 'the row: '+one)
        t(RR, yy+24, f'${s:,.0f}' if yy == r1 else f'${s/1e6:.2f} million', 64, 750, col, 'r', True, width=RR-x1-20)
    for m, name in ((9, 'Sept. 1'), (10, 'Oct. 1'), (11, 'Nov. 1'), (12, 'Dec. 1')):
        x = px(f'2024-{m:02d}-01')
        d.line((x, axis-16, x, axis), fill=MUTE, width=4)
        t(x, axis+56, name, 46, 500, MUTE, 'm')
    d.line((x0, axis, x1, axis), fill=MUTE, width=4)
    y = axis+92
    d.line((L, y, RR, y), fill=INK, width=4)

    # 3: all gifts of the fund; the same president
    t(L, y+94, '3  Nobody got more from the fund', 70, 780)
    x2, k = 1700, 0
    t(x2, y+94, 'The fund’s president led Americans for Contraception, too', 70, 780, width=RR-x2)
    big = max(int(r['dollars']) for r in fund)
    yy = y+136
    for r in fund:
        v = int(r['dollars'])
        on = k == 0
        t(L, yy+48, r['name on the card'], 48, 700 if on else 500, RUST if on else INK)
        t(1580, yy+48, f'${v:,}', 48, 700, RUST if on else INK, 'r')
        d.rectangle((L, yy+62, L+round(1480*v/big), yy+80), fill=RUST if on else GRAY)
        yy += 98
        k += 1
    t(L, yy+50, 'All eight gifts, July 2024 to June 2025', 48, 500, SEC)
    z = y+140
    s = (RR-x2-46)/3966
    for name, cap in (('fund', 'Tax return, July 2024 to June 2025'), ('afc', 'Tax return for 2024')):
        t(x2, z+48, cap, 50, 600, SEC)
        z = crop(name, x2, z+74, RR, s, 22)+30
    t(x2, z+56, 'In September and October 2026 the fund gave the PAC another', 54, 500, SEC, width=RR-x2)
    a = t(x2, z+160, f"${N['dollars from the Good Neighbor Fund in September and October 2026']:,.0f}", 104, 700, RUST, serif=True)
    t(x2+a+30, z+160, 'The PAC’s ads were for Talarico, D-Texas.', 54, 500, SEC, width=RR-x2-a-30)
    y = max(yy+88, z+196)
    d.line((L, y, RR, y), fill=INK, width=4)

    # 4: the guest's idea
    t(L, y+94, '4  Years earlier: a guest’s idea at a charity’s meeting on politics', 70, 780, width=RR-L)
    yy = crop('notes', L, y+136, 2260, (2160-60)/3316, 30)
    xx = 2330
    for i, s in enumerate(('The charity is now Coefficient Giving.', 'In 2025 its political arm gave the fund', '$350,000, for “defense of foreign', 'assistance”. That was after the', 'election of 2024.')):
        t(xx, y+186+i*70, s, 56, 500, SEC, width=RR-xx)
    y = yy+50
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('A Baptist minister founded the campaign, and evangelical leaders backed it. The minister said that the money came from a “mix” of Christians and others.', SEC),
                 ('The fund gave to Black church groups, too. The documents don’t show that Coefficient or its funders paid for the campaign.', SEC),
                 ('Sources: Federal Election Commission; tax returns in the IRS archive; NOTUS, Aug. 15, 2024; the charity’s meeting notes. The marks are ours.', MUTE)):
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
