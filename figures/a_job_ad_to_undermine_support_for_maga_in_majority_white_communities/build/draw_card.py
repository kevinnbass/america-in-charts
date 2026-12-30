"""Draws CARD.png and three previews: one sentence cut out of a job ad, what two other documents say of the same work, and four foundations' gifts."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#e1dcd0', '#b23a14', '#f6df8e'
TINT = ('#b23a14', '#c8603f', '#d98a6d')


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


def gifts():
    """foundation -> its counted gifts, the biggest sum first"""
    g = {}
    for r in table('gifts'):
        if r['counted'] == 'yes':
            g.setdefault(r['foundation'], []).append((r['year of the tax return'], int(r['dollars']), r['purpose in the tax return']))
    return dict(sorted(g.items(), key=lambda kv: -sum(x[1] for x in kv[1])))


def quote(start):
    q = [r['exact words'] for r in table('quotations') if r['exact words'].startswith(start)]
    need(len(q) == 1, 'quotation: '+start)
    return q[0].replace("'", '’')


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, mark='', lh=1.24):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, True), [], []
        m = mark.split()
        hits = [i for i in range(len(words)) if m and words[i:i+len(m)] == m]
        need(len(hits) == (1 if m else 0), 'mark: '+mark)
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
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=INK, font=f, anchor='ls')
            y += size*lh
        return y

    words = {r['document']: r for r in table('words_in_the_documents')}
    pay = quote('$100,000').split(' /')[0]
    t(L, 204, 'Job ad: “undermine support for MAGA', 212, 600, serif=True, width=RR-L)
    t(L, 422, 'in majority white communities”', 212, 600, RUST, serif=True, width=RR-L)
    t(L, 536, 'Showing Up for Racial Justice, or SURJ, is hiring a Grassroots Organizing Director. The ad was open on December 30, 2026.', 58, 450, SEC, width=RR-L)
    d.line((L, 584, RR, 584), fill=INK, width=4)

    # 1 the sentence, and the pay beside it
    t(L, 682, '1  The director’s work, cut out of the ad (GRO is short for the director)', 72, 780)
    y0, x1 = 724, 2640
    with Image.open(ROOT/'build/crops/sentence.png') as z:
        z = z.convert('RGB')
        k = (x1-L-90)/z.width
        z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
    y1 = y0+z.height+80
    d.rectangle((L, y0, x1, y1), fill='#bdb6a6')
    d.rectangle((L+3, y0+3, x1-3, y1-3), fill=z.getpixel((2, z.height//2)))
    im.paste(z, (L+45, y0+42))
    xr = x1+70
    t(xr, y0+66, 'The pay', 60, 700, SEC)
    t(xr, y0+262, pay, 210, 650, RUST, serif=True, width=RR-xr)
    t(xr, y0+344, 'a year', 60, 550, SEC)
    d.line((xr, y0+420, RR, y0+420), fill=RULE, width=4)
    t(xr, y0+510, 'The people to work on', 60, 700, SEC, width=RR-xr)
    people = quote('the lower layers')
    yy = para(xr, y0+594, '“'+people+'”', 66, RR-xr, mark='not fully ideologically aligned with us”', lh=1.17)
    y = max(y1, int(yy-40))+56
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2 the same work in two other documents
    y += 98
    t(L, y, '2  “MAGA” is in the job ad. It isn’t on the project’s page or in the tax return.', 72, 780, width=RR-L)
    y += 40
    cw, gap = 1090, 65
    ret = words['tax return for 2024, Form 990']
    spent = '$'+format(int(table('program_cost')[0]['dollars']), ',')
    cols = (('The job ad', 'job ad, Grassroots Organizing Director', '“undermine support for MAGA in majority white communities”', '“undermine support for MAGA'),
            ('Southern Crossroads’ page', 'its page on Action Network', '“'+quote('win meaningful')+'”', ''),
            ('SURJ’s charity to the IRS', ret['document'], '“'+quote('talk to community')+'”', ''))
    need('undermine support for MAGA in majority white communities' in quote('GRO'), 'title')
    low = y
    for i, (head, doc, q, m) in enumerate(cols):
        x, n = L+i*(cw+gap), int(words[doc]['times MAGA'])
        t(x, y+76, head, 62, 750, RUST if n else INK)
        e = para(x, y+166, q, 78, cw-10, mark=m)
        low = max(low, e)
    for i, (head, doc, q, m) in enumerate(cols):
        x, n = L+i*(cw+gap), int(words[doc]['times MAGA'])
        t(x, low+24, f'“MAGA”: {"once" if n == 1 else "not there" if n == 0 else n}', 58, 700, RUST if n else SEC, width=cw)
        t(x, low+98, ('It’s the work of the director.', 'One of the department’s two projects.', f'Both projects. They cost {spent} in 2024.')[i], 50, 480, SEC, width=cw-10)
        if i:
            d.line((x-gap//2, y+24, x-gap//2, low+108), fill=RULE, width=4)
    y = int(low+158)
    d.line((L, y, RR, y), fill=INK, width=4)

    # 3 the gifts
    G = gifts()
    total = sum(x[1] for v in G.values() for x in v)
    need(len(G) == 4 and total == 3570000, 'the gifts')
    y += 98
    t(L, y, f'3  Four big foundations have paid SURJ’s charity ${total/1e6:.2f} million', 72, 780, width=RR-L)
    y += 34
    xb, xe = 1130, 3020
    unit = (xe-xb)/1250000
    notes = {'Lilly Endowment': 'for its “Thriving Congregations Initiative”', 'W.K. Kellogg Foundation': '$400,000 general support, $800,000 for “Promise of an Equitable Future”',
             'Ford Foundation': 'all general support', 'Hewlett Foundation': '$200,000 general support, $20,000 for “legal technical assistance”'}
    for name, v in G.items():
        s = sum(z[1] for z in v)
        t(L, y+82, name, 62, 700, width=xb-L-40)
        years = {}
        for a, b, c in v:
            years[a] = years.get(a, 0)+b
        x = xb
        for i, (yr, b) in enumerate(years.items()):
            x2 = x+b*unit
            d.rectangle((x, y+24, x2-5, y+110), fill=TINT[i])
            lab = yr[-4:]
            if d.textlength(lab, font=font(46, 700)) < x2-x-24:
                t(x+16, y+80, lab, 46, 700, '#ffffff' if i < 2 else INK)
            x = x2
        t(x+26, y+86, f'${s:,}', 74, 700, serif=True)
        t(xb, y+164, notes[name], 48, 480, SEC, width=RR-xb)
        y += 200
    y += 22
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('The ad doesn’t say whose money pays this job. SURJ’s website says openly that it works to “undermine the power of the right”.', 600, INK),
                       ('The two projects are Southern Crossroads, in Tennessee and Georgia, and the Appalachian People’s Union, in Kentucky.', 450, SEC),
                       ('Sources: SURJ’s job ad and Southern Crossroads’ page, read Dec. 30, 2026; tax returns, Forms 990 and 990-PF. Gifts paid; the years are tax years, Kellogg’s end in August.', 450, MUTE)):
        y += 68
        t(L, y, s, 52, wt, col, width=RR-L)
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
