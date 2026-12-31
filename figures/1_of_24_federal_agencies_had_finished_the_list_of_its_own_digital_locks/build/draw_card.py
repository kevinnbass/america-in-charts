"""draw_card.py OUT.png : three rows of 24 squares, one square for each agency, filled where the agency had finished the step, and a line of four dates. Reads tables/. Needs Pillow."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#b9b2a2', '#9a3e20'
TITLE = (("Washington hadn't finished listing", INK), ('its digital locks: ', INK, '1 of 24 agencies had', RUST))


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def curl(s):
    return s.replace(' "', ' \u201c').replace('"', '\u201c', 1).replace('"', '\u201d').replace("'", '\u2019') if s.startswith('"') else s.replace("'", '\u2019')


def wrap(s, f, width):
    out = ['']
    for w in s.split():
        t = (out[-1]+' '+w).strip()
        if f.getlength(t) > width:
            out.append(w)
        else:
            out[-1] = t
    return out


def main(out):
    rows = lambda n: list(csv.DictReader((HERE.parent/'tables'/n).open(encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    H = 3200
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    n = 186
    while max(sum(font(n, 650, True).getlength(curl(s)) for s in part[::2]) for part in TITLE) > R-L:
        n -= 1
    tf = font(n, 650, True)
    for y, part in zip((215, 215+round(n*1.08)), TITLE):
        x = L
        for s, c in zip(part[::2], part[1::2]):
            g.text((x, y), curl(s), font=tf, fill=c, anchor='ls')
            x += tf.getlength(curl(s))
    g.text((L, 520), 'One square is one big agency. Filled: finished by September 2025.', font=font(76, 520), fill=SEC, anchor='ls')
    y, step = 625, (R-L+22)/24
    for r in rows('marks.tsv'):
        n, k = int(r['finished']), int(r['agencies'])
        s, f = f'{n} of {k}', font(210, 680, True)
        g.text((L-4, y+170), s, font=f, fill=RUST, anchor='ls')
        g.text((L+font(210, 680, True).getlength('0 of 24')+60, y+166), r['on_the_card'], font=font(104, 600), fill=INK, anchor='ls')
        for i in range(k):
            x = L+i*step
            g.rectangle((round(x), y+215, round(x+step)-22, y+215+round(step)-22), fill=RUST if i < n else None, outline=RUST if i < n else RULE, width=7)
        y += 215+round(step)+70
    y += 80
    px = lambda v: L+(v-2016.29)*(R-L)/(2033-2016.29)
    g.rectangle((L, y-4, R, y+4), fill=SEC)
    df, tf2 = font(80, 700), font(74, 500)
    T = rows('timeline.tsv')
    X = [px(float(r['year_on_the_line'])) for r in T]
    for i, r in enumerate(T):
        last = i == len(T)-1
        c = RUST if i == 2 else INK
        cx = min(max(X[i], L+20), R-20)
        g.ellipse((cx-20, y-20, cx+20, y+20), fill=c)
        a = 'rs' if last else 'ls'
        x = R if last else L if i == 0 else X[i]-20
        room = 420 if last else 560 if i == 2 else X[i+1]-X[i]-60
        g.text((x, y+116), r['when'], font=df, fill=c, anchor=a)
        for j, s in enumerate(wrap(curl(r['on_the_card']), tf2, room)):
            g.text((x, y+212+j*90), s, font=tf2, fill=c, anchor=a)
    y += 560
    for s in ('Unfilled is not "nothing done": 22 agencies had part of the list, 21 part of the bill, and 1 had begun to prepare tests.',
              'The list is for the most important systems. National security systems are not in it.',
              'Audit: Government Accountability Office, GAO-27-108740, as reported by Cybersecurity Dive and PostQuantum.com.'):
        y += 64
        s = s.replace('"nothing done"', '\u201cnothing done\u201d')
        n = 50
        while font(n, 500).getlength(s) > R-L:
            n -= 1
        g.text((L, y), s, font=font(n, 500), fill=SEC, anchor='ls')
    im = im.crop((0, 0, W, y+70))
    im.save(out)
    for w, name in ((1000, 'preview1000.png'), (390, 'preview390.png')):
        im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(Path(out).parent/name)
    print(im.size, round(im.height/W, 3))


if __name__ == '__main__':
    main(sys.argv[1])
