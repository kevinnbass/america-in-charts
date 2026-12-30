"""Draws CARD.png and its previews: page 3 of a brochure with the sentence on voters marked, six EU projects with their sums and words, and 72 projects as squares."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#6b675e', '#e1dcd0', '#b23a14', '#cfc8b8', '#f6df8e'
PINK, LINE = '#cc6891', '#ffe34d'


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
                d.rectangle((x1-6, y-size*.86, x2+6, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    S = {r['project']: r for r in table('eu_money')}
    A = table('72_democracy_projects')
    said = [r['exact words'].replace('""', '"') for r in table('quotations')]

    def euro(k):
        return f"€{int(float(S[k]['EU contribution in euros'])+.5):,}"

    def cut(name, x, y, k):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB').resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        im.paste(z, (round(x), round(y)))
        return z.size

    five = [r for r in S.values() if r['EU call'] == '2021']
    total = sum(float(r['EU contribution in euros']) for r in five)
    right = [r for r in A if r['right named with']]
    need(len(five) == 5 and len(A) == 72 and not [r for r in A if r['left named with']] and {r['project'] for r in right} == {'FIERCE', 'UNTWIST', 'DEMOCRAT'}, 'tables')

    t(L, 196, 'European Union: €2.7 million', 212, 600, serif=True, width=RR-L)
    t(L, 412, 'to win back voters from the right', 212, 600, RUST, serif=True, width=RR-L)
    t(L, 540, 'The project’s name: “Policy recommendations to regain ‘losers of feminism’ as mainstream voters”', 68, 500, SEC, width=RR-L)
    d.line((L, 590, RR, 590), fill=INK, width=4)

    # panel 1: the sentence, large, and the sum
    t(L, 688, '1  “More successfully targeted”: the project’s brochure, page 3', 80, 780, width=RR-L)
    k, y, x = 2.24, 732, L
    bw = 2460
    d.rectangle((x, y, x+bw, y+330), fill=PINK)
    cut('targeted_line1.png', x+24, y+28, k)  # its left edge is set two pixels before the first letter, as in the line below
    w, h = cut('targeted_line2.png', x+24, y+170, k)
    d.rectangle((x+30, y+296, x+22+w, y+308), fill=LINE)
    d.rectangle((x+30, y+152, x+24+552*k, y+164), fill=LINE)
    sx = x+bw+50
    t(sx, y+150, euro('UNTWIST'), 190, 700, serif=True, width=RR-sx)
    t(sx, y+246, 'from the European Union', 62, 600, SEC, width=RR-sx)
    t(sx, y+318, 'Feb. 2023 to March 2026', 62, 600, SEC, width=RR-sx)
    y += 330+66
    t(L, y+14, 'The four goals on that page, whole. The sentence on top is cut out of the second. The lines under the words are ours.', 52, 600, SEC)
    y += 44
    k = (RR-L)/(2215-126)
    w, h = cut('four_goals.png', L, y, k)

    def under(x1, x2, base, c):
        d.rectangle((L+(x1-126)*k, y+(base-461)*k, L+(x2-126)*k, y+(base-461)*k+8), fill=c)
    under(884, 2198, 641, LINE)
    under(148, 574, 699, LINE)
    under(1660, 2197, 816, LINE)
    under(148, 1206, 875, LINE)
    under(322, 2178, 1223, INK)
    y += h+30
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 2: six projects
    t(L, y+92, f'2  Five projects from one EU call: €{total/1e6:.1f} million. Then one on the young.', 80, 780, width=RR-L)
    y += 128
    x2, w1 = 1840, 1660
    ROWS = ((('UNTWIST', 'in ways that diminish the appeal of extreme populist messages', 'diminish the appeal of extreme populist messages”'),
             ('CCINDLE', 'strategies, which counter opposition to equality and democracy', 'counter opposition')),
            (('FIERCE', 'revitalize alliances between the feminist movement, civil society and political decision makers', '“revitalize alliances'),
             ('RESIST', 'Queer Feminist Intersectional Resistances against Transnational Anti-Gender Politics', 'against Transnational Anti-Gender Politics”')),
            (('Push*Back*Lash', 'strategies that can effectively counteract anti-gender and anti-feminist discursive strategies', 'effectively counteract'),
             ('YOU-DARE', 'minimise the appeal of far-right ideas on gender among the youth', 'far-right ideas on gender among the youth”')))
    for row in ROWS:
        low = y
        for x, (key, s, m) in zip((L, x2), row):
            need(any(s in q for q in said), s)
            z = t(x, y+72, euro(key), 78, 800, RUST)
            t(x+z+26, y+72, key+', '+S[key]['runs'], 48, 500, MUTE, width=w1-z-26)
            low = max(low, para(x, y+150, '“'+s+'”', 68, w1, 480, lh=1.2, mark=m))
        y = low-32
        if row is not ROWS[-1]:
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 6
    y += 12
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 3: 72 squares
    t(L, y+92, f'3  {len(A)} EU democracy projects: the right is named in 3 summaries, the left in none', 80, 780, width=RR-L)
    y += 128
    cols = len(A)//2
    step = (RR-L)/cols
    order = right+[r for r in A if r not in right]
    for i, r in enumerate(order):
        u, v = L+(i % cols)*step, y+(i//cols)*step
        d.rectangle((u, v, u+step-12, v+step-12), fill=RUST if r in right else PALE)
    y += 2*step+56
    labels = []
    for r in right:
        q = {'FIERCE': 'populist radical right', 'UNTWIST': 'right-wing populism', 'DEMOCRAT': 'right wing extremism'}[r['project']]
        need(r['right named with'] in q, q)
        labels.append(f'“{q}”')
    t(L, y, 'The three: '+', '.join(labels)+'. The other 69 in gray. Calls of 2021, 2022 and 2023.', 58, 600, SEC, width=RR-L)
    y += 42
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('It is research. The brochure calls people’s worries about gender “legitimate”. The words are the project’s. The EU chose it and paid.', 520, SEC),
                       (f'Three of 72 is a small number. The EU also pays for a study of left-wing populists ({euro("EuLeSov")}, not in the 72).', 520, SEC),
                       ('Sources: project pages and booklets of the European Commission; UNTWIST brochure, June 2023. Saved on Dec. 30, 2026. All addresses on the page.', 450, MUTE)):
        y += 70
        t(L, y, s, 58, wt, col, width=RR-L)
    y = int(y+40)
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
