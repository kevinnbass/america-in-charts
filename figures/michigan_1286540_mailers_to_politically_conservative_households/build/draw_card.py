"""Draws CARD.png and three previews: the goal and the mailers as the report prints them, mailers per home in two campaigns, the rest of the campaign, the plan."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#e1dcd0', '#b23a14', '#a9a294', '#f6df8e'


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

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, True), [], []
        m = mark.split()
        hits = [i for i in range(len(words)) if m and words[i:i+len(m)] == m]
        need(len(hits) == bool(m), 'mark: '+mark)
        a, b = (hits[0], hits[0]+len(m)) if m else (-1, -1)
        for i in range(len(words)):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.82, x2+8, y+size*.27), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def envelope(x, y, w, h, part, c, back):
        """one mailer; part is how much of it is there, cut from the left"""
        z = Image.new('RGB', (w, h), PAPER)
        e = ImageDraw.Draw(z)
        e.rectangle((3, 3, w-4, h-4), fill=back, outline=c, width=7)
        e.line((6, 6, w/2, h*.56, w-7, 6), fill=c, width=7, joint='curve')
        im.paste(z.crop((0, 0, max(1, round(w*part)), h)), (round(x), round(y)))

    Q = {r['what']: r['exact words'] for r in table('quotations')}
    sb, uw = table('mailers_per_home')
    S = {r['what']: r['number in the report'] for r in table('what_was_sent')}
    for r in (sb, uw):
        need(f"{int(r['mailers'])/int(r['homes']):.2f}" == r['mailers per home'], 'the division')
    need(S['mailers'] == f"{int(sb['mailers']):,}" and S['homes'] == f"{int(sb['homes']):,}", 'one number, two tables')
    q = {k: v.replace("'", '’') for k, v in Q.items()}

    s1, s2 = 'Whitmer’s commission: 1.3 million mailers', 'to “conservative households”'
    size = 206
    while d.textlength(s1, font=font(size, 600, True)) > RR-L:
        size -= 1
    t(L, 196, s1, size, 600, serif=True)
    t(L, 196+size*1.03, s2, size, 600, RUST, serif=True)
    y = 196+size*1.03+112
    t(L, y, 'Mail for the Covid shot in rural Michigan, summer 2021, funded by the governor’s vaccine commission. From its final report.', 58, 450, SEC, width=RR-L)
    y += 46
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+92, '1  The goal and the mailers, cut out of page 33 of the report', 66, 780)
    y = int(y+130)
    crops = []
    for n in ('head', 'goal', 'mailers'):
        with Image.open(ROOT/'build/crops'/(n+'.png')) as z:
            crops.append(z.convert('RGB'))
    k = (RR-L-60)/crops[1].width
    crops = [z.resize((round(z.width*j), round(z.height*j)), Image.Resampling.LANCZOS) for z, j in zip(crops, (k*.62, k, k))]
    bar = crops[0].height
    h = bar+40+crops[1].height+76+crops[2].height+34
    d.rectangle((L, y, RR, y+h), fill='#ffffff', outline='#bdb6a6', width=3)
    d.rectangle((L, y, RR, y+bar), fill=crops[0].getpixel((2, bar//2)))
    im.paste(crops[0], (L+14, y))
    im.paste(crops[1], (L+30, y+bar+40))
    yy = y+bar+40+crops[1].height+38
    for i in range(3):
        d.ellipse((L+46+i*34, yy-6, L+58+i*34, yy+6), fill=MUTE)
    im.paste(crops[2], (L+30, yy+38))
    y += h
    t(L, y+72, 'SBAM is the Small Business Association of Michigan. The commission gave it money, and it led the campaign. Marks are ours.', 56, 500, SEC, width=RR-L)
    y += 116
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+94, '2  About six mailers for each conservative home. About four in the other campaign.', 66, 780, width=RR-L)
    y += 134
    ew, eh, gap, x0 = 232, 160, 26, 1240
    for r, lab, sub, c, back in ((sb, 'Conservative homes', '“rural, politically conservative”', RUST, '#f3d9cd'),
                                 (uw, 'United Ways campaign', 'focus on 20 “high-need counties”', MUTE, '#eceadf')):
        v = float(r['mailers per home'])
        t(L, y+64, lab, 78, 780, c if c == RUST else INK)
        t(L, y+134, sub, 58, 500, SEC)
        t(L, y+204, f"{int(r['mailers']):,} to {int(r['homes']):,} homes", 58, 500, SEC)
        n = 0
        while v-n > 0.005:
            envelope(x0+n*(ew+gap), y+30, ew, eh, min(1, v-n), c, back)
            n += 1
        t(RR, y+168, f'{v:.1f}', 170, 640, c if c == RUST else INK, a='r', serif=True)
        y += 250
    t(L, y+36, 'One envelope is one mailer per home, on average. Mailers sent, divided by homes: our division.', 54, 450, MUTE)
    y += 78
    d.line((L, y, RR, y), fill=INK, width=4)

    top, x2 = y, 1500
    t(L, top+94, '3  With the mail came', 66, 780)
    y1 = top+128
    for n, s in ((S['TV and radio ads'].replace('+', ''), 'and more TV and radio ads'), (S['billboards'], 'billboards'),
                 (f"{int(S['impressions online'].replace(',', ''))/1e6:.1f} million", '“highly targeted impressions” online'),
                 (S['local newspapers with ads'], 'local newspapers with its ads')):
        t(L, y1+100, n, 126, 640, RUST, serif=True)
        t(L, y1+170, s, 58, 500, SEC)
        y1 += 216
    t(x2, top+94, '4  What the plan asked for', 66, 780)
    y2 = top+190
    for lab, key, mark in (('Whom to reach', 'goal 1', 'generally conservative, vaccine hesitant'),
                           ('Whose goodwill to use', 'goal 2', 'organizational integrity and goodwill'),
                           ('Who should speak', 'the voices', 'conservative political leaders.”')):
        t(x2, y2, lab, 56, 700, RUST)
        y2 = para(x2, y2+84, '“'+q[key]+'”', 77, RR-x2, mark=mark)+36
    d.line((x2-60, top+40, x2-60, max(y1, y2-60)), fill=RULE, width=3)
    y = max(y1+10, y2-50)+20
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The association’s president, a former Republican lieutenant governor, was also a co-chair of the commission.', SEC),
                 ('The commission had workgroups for many others, too: seniors, faith, African American, Latinx, rural. The plan also says:', SEC),
                 ('“Be clear that we respect the choice of individuals in becoming vaccinated”. The report doesn’t say who made the list of homes.', SEC),
                 ('Source: Report of the Protect Michigan Commission, December 31, 2021, pages 5, 24, 33 and 35. The president’s former office: Wikipedia.', MUTE)):
        y += 74
        t(L, y, s, 54, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
