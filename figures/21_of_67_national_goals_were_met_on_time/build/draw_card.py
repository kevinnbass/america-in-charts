"""draw_card.py OUT.png : draws every judged goal of tables/WHOLE.tsv on one time axis. A thin line runs from the promise to its due day.
Green with a dot: met by the day. Amber: late, the line runs on to the year it came. Red with a cross: missed. Needs Pillow; the same table gives the same picture."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE = '#faf9f5', '#141413', '#4a4843', '#dcd7ca'
GREEN, AMBER, RED = '#00875a', '#c47f00', '#9a3e20'
STEP, HEAD = 32, 130
NAMES = {'1': 'The Moon, due 1969', '49': '67.5% own homes, due 2000', '55': 'Acid rain, due 2010',
         '9': 'Energy from home, due 1980', '25': '4% unemployment, due 1983',
         '7': 'Clean rivers, due 1983', '35': 'Drug-free, due 1995', '40': 'First in math, due 2000', '44': 'Every student proficient, due 2014'}
BLOCKS = [('met on time', GREEN, 'met on time'), ('late', AMBER, 'came late'), ('missed', RED, 'missed')]


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def px(y):
    return L+30+(y-1961)*(R-L-60)/(2026-1961)


def main(out):
    rows = [r for r in csv.DictReader((HERE.parent/'tables'/'WHOLE.tsv').open(encoding='utf-8'), delimiter='\t') if r['verdict'] != 'not judged']
    n = {k: sum(r['verdict'] == k for r in rows) for k, _, _ in BLOCKS}
    title = [[('Of %d national goals with a date,' % len(rows), INK)], [('%d were met on time' % n['met on time'], RED)]]
    top = 60+2*205+34+2*82+60
    H = top+90+3*HEAD+len(rows)*STEP+2*30+60+3*64+70
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    tf, y = font(190, 650, True), 60
    for line in title:
        y += 200
        g.text((L, y-20), line[0][0], font=tf, fill=line[0][1], anchor='ls')
    y += 34
    for s in ('Each line runs from the promise to its due day.', 'Set by presidents, Congress and health officials, Kennedy to Obama.'):
        y += 80
        g.text((L, y), s, font=font(64, 520), fill=SEC, anchor='ls')
    y0 = top
    bottom = top+90+3*HEAD+len(rows)*STEP+2*30
    af = font(70, 560)
    for d in range(1970, 2021, 10):
        g.line((px(d), y0+90, px(d), bottom), fill=RULE, width=4)
        g.text((px(d), y0+72), str(d), font=af, fill=SEC, anchor='ms')
    y, boxes, wanted = y0+90, [], []
    for k, c, words in BLOCKS:
        hf = font(104, 700)
        s = f'{n[k]} {words}'
        g.rectangle((L, y+20, L+hf.getlength(s)+16, y+HEAD-14), fill=PAPER)
        g.text((L, y+HEAD-42), s, font=hf, fill=c, anchor='ls')
        boxes.append((L, y+20, L+hf.getlength(s)+20, y+HEAD-20))
        y += HEAD
        for r in sorted((r for r in rows if r['verdict'] == k), key=lambda r: ((-float(r['x_reached']) if k == 'late' else float(r['x_due'])), float(r['x_set']), int(r['no']))):
            m = y+STEP/2
            a, b = px(float(r['x_set'])), px(float(r['x_due']))
            e = px(float(r['x_reached'])) if r['x_reached'] else b
            g.line((a, m, b, m), fill=c, width=11)
            if k == 'met on time':
                g.ellipse((b-15, m-15, b+15, m+15), fill=c)
            elif k == 'late':
                x = b+10
                while x < e-8:
                    g.line((x, m, min(x+14, e), m), fill=c, width=11)
                    x += 26
                g.line((b, m-16, b, m+16), fill=c, width=9)
                g.ellipse((e-15, m-15, e+15, m+15), fill=PAPER, outline=c, width=7)
            else:
                for q in (-1, 1):
                    g.line((b-14, m-14*q, b+14, m+14*q), fill=c, width=9)
            boxes.append((a-10, m-17, e+18, m+17))
            if r['no'] in NAMES:
                wanted.append((NAMES[r['no']], a, b, e, m, y))
            y += STEP
        y += 30
    lf = font(78, 640)
    for s, a, b, e, m, _ in wanted:                                   # the free place nearest to the end of its own line
        w, best = lf.getlength(s), None
        for dy in range(-420, 421, 6):
            for x in range(L, int(R-w), 15):
                box = (x-8, m+dy-34, x+w+8, m+dy+48)
                if box[1] < y0+100 or box[3] > bottom or any(box[0] < q[2] and box[2] > q[0] and box[1] < q[3] and box[3] > q[1] for q in boxes):
                    continue
                right, left = abs(x-(e+30)), abs(x+w-(a-24))
                cost, how = min((right+2.2*abs(dy), 'right'), (left+2.2*abs(dy), 'left'))
                mid = x+w/2                                           # or straight above or below its line, with nothing in between
                if a+40 < mid < e-40 and abs(dy) > 50:
                    up, down = sorted((m+dy, m))
                    free = not any(q[0] < mid+6 and q[2] > mid-6 and q[1] < down-20 and q[3] > up+20 for q in boxes if q[1] > m or q[3] < m)
                    if free and 60+2.2*abs(dy) < cost:
                        cost, how = 60+2.2*abs(dy), 'over'
                if best is None or cost < best[0]:
                    best = (cost, x, dy, how)
        if not best:
            raise SystemExit('NO PLACE FOR '+s)
        _, x, dy, how = best
        box = (x-8, m+dy-34, x+w+8, m+dy+48)
        boxes.append(box)
        g.rectangle((x-10, m+dy-36, x+w+10, m+dy+36), fill=PAPER)
        end, near = {'right': ((e+20, m), (x-12, m+dy)), 'left': ((a-6, m), (x+w+12, m+dy)), 'over': ((x+w/2, m), (x+w/2, m+dy+(36 if dy < 0 else -36)))}[how]
        if how != 'over' or abs(dy) > 70:
            g.line((*end, *near), fill=INK, width=4)
        g.text((x, m+dy), s, font=lf, fill=INK, anchor='lm')
        print(s, 'dy', dy, how)
    y = bottom+40
    for s in ('The goals we found and could judge, not every goal ever set. 13 more could not be judged.',
              'Two of the 21 (budget, deficit) were met early and lost again by the due day. Later presidents are not in it.',
              'Sources: the laws, the speeches and the official figures, listed goal by goal on the page.'):
        y += 62
        g.text((L, y), s, font=font(47, 500), fill=SEC, anchor='ls')
    print(im.size, round(H/W, 3))
    im.save(out)
    for w, name in ((1000, 'preview1000.png'), (390, 'preview390.png')):
        im.resize((w, round(H*w/W)), Image.Resampling.LANCZOS).save(Path(out).parent/name)


if __name__ == '__main__':
    main(sys.argv[1])
