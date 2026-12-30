"""Draws CARD.png and three previews: what a consultant wrote on two California towns, how long Fallbrook pays, and the words a court took off Hemet's ballot."""
import csv
import re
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

    Q, S, T = table('quotations'), table('six_districts'), table('fallbrook_in_time')
    D = {r['district'].split()[0]: r for r in S}

    def said(who, words):
        need(any(r['who says it'].startswith(who) and words in r['exact words'] for r in Q), 'not in the table: '+words)
    said('KPBS', 'nearly $167 million')
    said('KPBS', 'would start after Prop X retires, resulting in no tax increase')
    said('California Court', '“No-Tax-Rate-Increase” in the ballot title with “Rate- Extension”')
    said('The dissenting', 'Measure I does not raise tax rates.')
    fin = {r['about']: re.search(r'\$ ([\d,]+),000,000', r['exact words'])[1] for r in Q if r['who says it'] == 'California City Finance'}
    need(all(D[k]['called conservative'] == 'yes' for k in ('Fallbrook', 'Hemet')) and len(S) == 6, 'the six')
    yes = {k: round(float(D[k]["yes votes, the firm's figure"].strip('%'))) for k in ('Fallbrook', 'Hemet')}
    (o1, o2), (n1, n2) = [(int(r['from']), int(r['to'])) for r in T]
    need(o2 == n1, 'the years')

    t(L, 212, 'How schools get a “conservative,', 232, 600, serif=True, width=RR-L)
    t(L, 442, 'tax-sensitive” town to vote yes', 232, 600, RUST, serif=True, width=RR-L)
    t(L, 552, 'The consultant CliffordMoss put its wins of 2026 on its website on December 10. These are two of the six.', 60, 450, SEC, width=RR-L)
    d.line((L, 596, RR, 596), fill=INK, width=4)

    # panel 1: what the consultant wrote on each town and on the message
    gap = 80
    cols = ((L, 2010, 'Fallbrook'), (L+2010+gap, 1310, 'Hemet'))
    y = 600
    for x, w, k in cols:
        z = t(x, y+122, k, 100, 800, RUST)
        t(x+z+30, y+122, f'{yes[k]}% voted yes', 58, 600, SEC, width=w-z-30)
        z = t(x, y+262, f'${fin[k]} million', 142, 700, serif=True)
        t(x+z+26, y+262, 'in school bonds', 58, 550, SEC, width=w-z-26)
    y += 326
    for lab, kind in (('What the consultant calls the town', 'town'), ('What the campaign told the voters', 'message')):
        t(L, y+64, lab, 62, 780)
        y += 92
        pic = []
        for x, w, k in cols:
            with Image.open(ROOT/'build/crops'/(k.lower()+'_'+kind+'.png')) as c:
                pic.append((x, w, c.convert('RGB')))
        hh = max(c.height for _, _, c in pic)+36
        for x, w, c in pic:
            need(c.width == w-46, 'crop width')
            d.rectangle((x, y, x+w, y+hh), fill='#bdb6a6')
            d.rectangle((x+3, y+3, x+w-3, y+hh-3), fill='#ffffff')
            im.paste(c, (x+23, y+16))
        y += hh+22
    y += 34
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 2: Fallbrook in time
    t(L, y+98, f'Fallbrook: the old tax ends in {o2}. The new one runs until {n2}.', 84, 780, width=RR-L)
    y += 146
    px = lambda v: L+(RR-L)*(v-o1)/(n2-o1)
    m, h = px(o2), 172
    d.rectangle((L, y, m-5, y+h), fill=PALE)
    d.rectangle((m+5, y, RR, y+h), fill=RUST)
    t(L+36, y+78, 'The old school tax', 64, 780)
    t(L+36, y+144, 'voters approved it in 2002', 52, 500, SEC)
    t(m+41, y+78, 'The new bonds, at the same tax rate', 64, 780, '#ffffff')
    t(m+41, y+144, f'${fin["Fallbrook"]} million, with interest nearly $167 million', 52, 500, '#ffffff', width=RR-m-80)
    y += h+72
    t(L, y, str(o1), 62, 780)
    t(m, y, str(o2), 62, 780, a='m')
    t(RR, y, str(n2), 62, 780, RUST, a='r')
    y += 40
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 3: Hemet, the words on the ballot
    t(L, y+98, 'Hemet: a court ordered the words off the ballot', 84, 780, width=RR-L)
    y += 146
    t(RR-1650, y+52, 'What the appeals court said of those words', 52, 550, SEC)
    with Image.open(ROOT/'build/crops/court.png') as c:
        c = c.convert('RGB')
        cw, ch = c.width+46, c.height+36
        x0 = RR-cw
        need(cw == 1650, 'court')
        d.rectangle((x0, y+82, RR, y+82+ch), fill='#bdb6a6')
        d.rectangle((x0+3, y+85, RR-3, y+79+ch), fill='#ffffff')
        im.paste(c, (x0+23, y+98))
    lw = x0-gap-L
    t(L, y+52, 'What the school board wrote', 52, 550, SEC)
    t(L, y+158, '“No-Tax-Rate-Increase”', 112, 700, MUTE, serif=True, width=lw)
    t(L, y+268, 'What the ballot had to say', 52, 550, SEC)
    t(L, y+374, '“Rate-Extension”', 112, 700, serif=True, width=lw)
    y += max(ch+82, 380)+64
    t(RR-cw, y, 'California Court of Appeal, August 28, 2026, two judges to one', 48, 500, SEC, width=cw)
    y += 40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+82, 'The bonds don’t raise the tax rate, they keep it going. The dissenting judge: “Measure I does not raise tax rates.”', 60, 700, width=RR-L)
    y += 90
    for s, col in (('The court ruled on the title and the question on the ballot, not on calls or mail. Measure I is Hemet’s bond. “Told the voters” is the message as the firm tells it.', SEC),
                   ('Sources: CliffordMoss, Dec. 10, 2026; California City Finance, Dec. 3, 2026; KPBS, Oct. 2, 2026; the court’s case E089131, Aug. 28, 2026. The marks are ours.', MUTE)):
        y += 64
        t(L, y, s, 48, 450, col, width=RR-L)
    need(y+50 <= 1.2*W, f'too tall: {y+50}')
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
