"""Draws CARD.png and three previews: the three titles cut out of the spending records, the plan of the police study, the grants that name a side, and two Justice Department awards."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'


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
        long = d.textlength(s, font=font(size, w, serif))
        need((x+long if a == 'l' else x) <= RR+4 and (x if a == 'l' else x-long) >= L, 'over the edge: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return long

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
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
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, x, y, width):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-46, round(z.height*(width-46)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+40
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+20))
        return y+h

    Q = {r['key']: r['exact words'] for r in table('quotations')}
    G, S, C = table('the_three_grants'), table('grants_that_name_a_side'), {r['what']: r['number'] for r in table('what_was_counted')}
    usd = [int(r['dollars awarded']) for r in G]
    need(sum(usd[:3]) == usd[3] == int(C['Dollars awarded for the three studies'].replace(',', '')), 'the sum')

    def said(k, s):
        need(s in Q[k], 'quotation: '+s)
        return '“'+s+'”'

    size = 206
    while d.textlength('of the far right among troops and cops', font=font(size, 600, True)) > RR-L:
        size -= 1
    t(L, 206, 'Washington funded three studies', size, 600, serif=True)
    t(L, 418, 'of the far right among troops and cops', size, 600, RUST, serif=True)
    t(L, 528, f'The Pentagon and Homeland Security awarded ${usd[3]:,} for them. Veterans are in it, too.', 66, 450, SEC, width=RR-L)
    d.line((L, 574, RR, 574), fill=INK, width=4)
    t(L, 666, '1  The three titles, cut out of the spending records', 66, 780)
    cw, y = 2300, 676
    x, w = L+cw+70, RR-L-cw-70
    for i, (k, a) in enumerate((('veterans', 'The veterans'), ('troops', 'The troops'), ('cops', 'The cops'))):
        r = G[i]
        need(r['about'] == k and r['title'] == Q[k], 'the grant '+k)
        z = t(L, y+90, a, 74, 800, RUST)
        t(L+z+28, y+90, r['awarded to'], 54, 480, SEC)
        top = y+118
        y = crop(k+'.png', L, top, cw)
        mid = (top+y)//2
        t(x, mid+30, f'${usd[i]:,}', 236, 700, serif=True, width=w)
        t(x, mid+142, f"{r['awarded by']}, signed in {r['signed'][:4]}", 60, 600, SEC, width=w)
        y += 14
    y += 34
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  What the police study planned', 66, 780)
    x2, w1 = 1840, 1660
    y += 104
    for row in ((('The agencies', 'the university’s own story, 2022', said('survey', 'the team will survey 2,000 law enforcement agencies'), '2,000 law enforcement agencies”'),
                 ('One of the questions', '', said('social_media', 'Do they have policies about what can be posted on social media?'), 'posted on social media?”')),
                (('The officers', 'in six agencies', said('officers', 'in-depth surveys of individual officers'), 'individual officers”'),
                 ('What for', 'the hope', said('training', 'integrate their findings into training materials'), 'training materials”'))):
        low = y
        for xx, (a, b, s, m) in zip((L, x2), row):
            z = t(xx, y+76, a, 70, 800, RUST)
            if b:
                t(xx+z+26, y+76, b, 50, 480, MUTE)
            low = max(low, para(xx, y+160, s, 70, w1, mark=m))
        y = low-26
    y += 8
    d.line((L, y, RR, y), fill=INK, width=4)
    two = [r for r in S if r['department'] != 'Justice Department' and int(r['dollars awarded'])]
    R = [r for r in two if r['side'] == 'far right']
    need(len(R) == int(C['Grants of the two departments that name the far right']) == 4 and len(two)-len(R) == int(C['Grants of the two departments that name the far left']) == 0, 'both sides')
    t(L, y+92, '3  Pentagon and Homeland Security since 2008: four grants name the far right, none the far left', 66, 780, width=RR-L)
    y += 112
    t(L, y+72, 'The far right', 70, 800, RUST)
    t(x2+500, y+72, 'The far left', 70, 800)
    t(L, y+334, str(len(R)), 310, 700, RUST, serif=True)
    t(x2+500, y+334, str(len(two)-len(R)), 310, 700, serif=True)
    for i, z in enumerate(('Words looked for: far left,', 'left-wing, leftist, radical left,', 'extreme left, antifa, anarchist')):
        t(x2+760, y+180+i*72, z, 52, 480, SEC, width=RR-x2-760)
    say = {'veterans': 'Veterans, the propaganda', 'troops': 'Troops, next to jihadis', 'cops': 'Cops, the “insider threats”', 'online ads': 'Ads against extremists, once used on the far right'}
    for i, r in enumerate(R):
        yy = y+146+i*70
        t(L+330, yy, say[r['about']], 54, 520)
        t(x2+320, yy, f"${int(r['dollars awarded']):,}", 54, 700, a='r')
        if i < 3:
            d.line((L+330, yy+20, x2+320, yy+20), fill=RULE, width=3)
    y += 398
    d.line((L, y, RR, y), fill=INK, width=4)
    J = {r['award']: r for r in S if r['department'] == 'Justice Department'}
    five, left = J['2020ZACX0003'], J['15PNIJ22GG01120DOMR']
    a, b = int(five['dollars awarded']), int(left['dollars awarded'])
    need((five['side'], left['side']) == ('far right', 'far left') and a > 2*b and 'FIVE FAR-RIGHT TERRORIST GROUPS' in Q['five'], 'the two Justice awards')
    t(L, y+92, '4  Two Justice Department awards: the one on the far right is more than twice the one on the left', 66, 780, width=RR-L)
    for xx, v, c, one, other in ((L, a, RUST, f"first signed Aug. {five['signed'][8:]}, {five['signed'][:4]}: a study of", '“five far-right terrorist groups”'),
                                 (x2, b, INK, f"signed in {left['signed'][:4]}: a study of", 'left-wing and environmental attacks')):
        z = t(xx, y+240, f'${v:,}', 150, 700, c, serif=True)
        w2 = (x2-50 if xx == L else RR)-xx-z-36
        t(xx+z+36, y+178, one, 48, 480, SEC, width=w2)
        t(xx+z+36, y+240, other, 48, 700, width=w2)
    y += 288
    d.line((L, y, RR, y), fill=INK, width=4)
    need('More than two dozen members of law enforcement and at least as many military veterans' in Q['there'], 'the foot')
    for s, c in (('All three came after January 6. More than two dozen members of law enforcement and at least as many veterans were involved, the university says.', SEC),
                 ('The 4 and the 0 count the Pentagon and Homeland Security only. All sums are awards, not payments.', SEC),
                 ('Sources: USAspending, awards FA95502210256, N000142212777, 21STFRG00018 and three more; University of Massachusetts Lowell, March 10, 2022. The marks are ours.', MUTE)):
        y += 66
        t(L, y, s, 50, 450, c, width=RR-L)
    y = int(y+48)
    need(y <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, y))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
