"""Draws CARD.png and the previews: a picture from a Kansas TV ad of 2022, an organizer's sentence, and what one ad firm was paid."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 4320, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#6d695f', '#d9d3c5', '#b23a14'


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

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')

    def para(x, y, s, size, width, w=480, c=INK, lh=1.24, serif=True):
        line, f = '', font(size, w, serif)
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                line, y = z, y+size*lh
            else:
                line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y

    def crop(name, x, y, w):
        """a cut of the page, w pixels wide; gives its height"""
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        z = z.resize((round(w), round(z.height*w/z.width)), Image.Resampling.LANCZOS)
        im.paste(z, (round(x), round(y)))
        return z.height

    def frame(x, y, r, b):
        d.rectangle((x, y, r, b), fill='#bdb6a6')
        d.rectangle((x+3, y+3, r-3, b-3), fill='white')

    with Image.open(ROOT/'build/crops/gold.png') as z:
        GOLD = z.height/z.width
    PAY = {}
    for r in table('payments_to_gmmb'):
        if r['what for'] != 'Consultant travel':
            PAY[r['payer']] = PAY.get(r['payer'], 0)+float(r['dollars'])
    Q = table('quotations')
    said = Q[0]['exact words'].replace("'", '’')
    kansas = PAY['Kansans for Constitutional Freedom']
    need(len(PAY) == 3 and 'ALL MASSES CANCELLED' in Q[1]['exact words'], 'tables')
    t(L, 214, 'An abortion-rights ad borrowed', 214, 600, serif=True, width=RR-L)
    t(L, 436, 'the right’s anger at mask mandates', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 552, 'Kansas, 2022. Voters had to decide if abortion stays protected in the state constitution.', 66, 450, SEC, width=RR-L)
    d.line((L, 606, RR, 606), fill=INK, width=4)
    t(L, 712, '1  The campaign’s first TV ad', 76, 780)
    y, wi = 758, 1760
    h = crop('ad.png', L, y, wi)
    x = L+wi+90
    yy = y+50
    for lab, words, c in (('Across a mask sign on a shop door', '“Another government mandate”', RUST), ('On a church', '“All masses cancelled”', INK), ('The narrator', '“'+said+'”', INK)):
        t(x, yy, lab, 60, 550, SEC)
        yy = para(x, yy+104, words, 108, RR-x, 600, c, lh=1.08)+126
    d.line((x, yy-46, RR, yy-46), fill=RULE, width=4)
    para(x, yy+44, 'The ad doesn’t mention abortion.', 76, RR-x, 780, INK, serif=False)
    y += h+74
    d.line((L, y, RR, y), fill=INK, width=4)
    x2 = 2480
    t(L, y+106, '2  Who is that argument for? An organizer of the campaign:', 76, 780, width=x2-L-60)
    t(x2, y+106, 'Paid to one ad firm', 76, 780, width=RR-x2)
    y += 150
    wq = x2-L-90
    k = (wq-70)/1636
    y1 = y+36
    frame(L, y, L+wq, y+round((416+108)*k)+72)
    h1 = crop('organizer_1.png', L+35, y1, 1636*k)
    crop_h = crop('organizer_2.png', L+35, y1+h1, 402*k)
    low = y1+h1+crop_h+36
    t(x2, y+196, f'${int(kansas):,}', 220, 600, RUST, serif=True, width=RR-x2)
    para(x2, y+300, 'for TV and radio ads, to GMMB of Washington, D.C.', 66, RR-x2, 550, INK, serif=False, lh=1.3)
    d.line((x2, y+424, RR, y+424), fill=RULE, width=4)
    para(x2, y+504, 'The next year the country’s political consultants gave it gold for Kansas:', 58, RR-x2, 450, SEC, serif=False, lh=1.3)
    g = y+622
    frame(x2, g, RR, g+round((RR-x2-60)*GOLD)+48)
    end = g+24+crop('gold.png', x2+30, g+24, RR-x2-60)+24
    t(L, low+76, 'The organizer sent people out to knock on doors, and told the Washington Post.', 58, 450, SEC, width=wq)
    y = max(low+134, end+60)
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+106, '3  Obama’s and Biden’s campaigns paid the same firm', 76, 780)
    d.text((RR, y+106), 'What each campaign paid GMMB', fill=SEC, font=font(60, 450), anchor='rs')
    y += 206
    top = max(PAY.values())
    x0, full = 1010, 1900
    for name, lab in (('Obama for America', 'Barack Obama, 2012'), ('Biden for President', 'Joe Biden, 2020'), ('Kansans for Constitutional Freedom', 'Kansas campaign, 2022')):
        hot = lab.startswith('Kansas')
        t(L, y+24, lab, 70, 650, RUST if hot else INK, width=x0-L-40)
        b = x0+full*PAY[name]/top
        d.rectangle((x0, y-46, b, y+46), fill=RUST if hot else '#8d877b')
        t(b+34, y+28, f'${PAY[name]/1e6:.1f} million', 82, 700, RUST if hot else INK)
        y += 128
    y -= 24
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, c in (('The campaign says that its words did best with progressives, too. The organizer spoke of the talks at the door.', 620, INK),
                     ('The gold is for the whole TV campaign. Who made the ad with the mask sign, the reports don’t say. The sums pay for ads and airtime, they aren’t the firm’s profit.', 450, SEC),
                     ('Sources: commhsp.org (picture); Washington Monthly, KFF Health News, Marketing Brew, Aug. 2022; Kansas ethics filing; Federal Election Commission; AAPC, 2023.', 450, MUTE)):
        y += 74
        t(L, y, s, 56, wt, c, width=RR-L)
    y += 56
    need(y <= H, 'too tall: '+str(y))
    return im.crop((0, 0, W, int(y)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
