"""Draws CARD.png and three previews out of tables/ and build/crops."""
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
    Q = {r['key']: r['exact words'] for r in table('quotations')}
    N = {r['what']: r['number'] for r in table('the_tour_in_numbers')}
    F = table('the_29_case_studies')

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 46, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True):
        line, f = '', font(size, w, serif)
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y, line = y+size*lh, z
            else:
                line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y+size*lh

    def quote(key, words):
        need(words in Q[key], 'not in the table: '+words)
        return '“'+words+'”'

    def crop(name, x, y, width, pad=26):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (width-2*pad)/z.width
            z = z.resize((width-2*pad, round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+2*pad
        d.rectangle((x, y, x+width, y+h), fill=z.getpixel((2, 2)), outline='#a79f93', width=3)
        im.paste(z, (x+pad, y+pad))
        return y+h

    t(L, 206, 'Filmmakers: “we decided to micro-target', 200, 600, serif=True, width=RR-L)
    t(L, 412, 'one district and one congressman”', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 536, 'In 2014 the company behind “The Social Dilemma” took its film “Chasing Ice” to one Republican’s district in Ohio.', 62, 450, SEC, width=RR-L)
    d.line((L, 582, RR, 582), fill=INK, width=4)
    t(L, 676, '1  The plan, in the words of the company’s head of campaigns', 66, 780)
    y = crop('planner.png', L, 718, RR-L, 40)
    y += 170
    for x, key, lab in ((L, 'events', 'events'), (960, 'people', 'people'), (1980, 'DVDs handed out', 'DVDs handed out'), (2830, 'months', 'months, one district')):
        t(x, y, N[key], 176, 650, RUST, serif=True)
        t(x, y+74, lab, 58, 560, SEC)
    y += 122
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  How it was meant to work, cut out of the campaign’s case study', 66, 780)
    y += 134
    w = 1100
    XS = (L, L+w+50, L+2*(w+50))
    low = 0
    for x, name, head, foot in ((XS[0], 'fear.png', 'His seat', ''),
                                (XS[1], 'church.png', 'The churches', 'One pastor led a prayer for the congressman to accept climate science.'),
                                (XS[2], 'poster.png', 'The poster', 'After every screening, people were asked to write to him on it.')):
        t(x, y+58, head, 66, 800, RUST)
        b = crop(name, x, y+90, w)
        if foot:
            b = para(x, b+76, foot, 62, w-10)-40
        low = max(low, b)
    y = low+44
    d.line((L, y, RR, y), fill=INK, width=4)
    x2 = 1840
    t(L, y+92, '3  Who helped to pick him', 66, 780)
    t(x2, y+92, '4  The company kept the method', 66, 780)
    y0 = y+184
    for i, (g, k) in enumerate((('League of Conservation Voters', 'League of Conservation Voters'), ('Natural Resources Defense Council', 'Natural Resource Defense Council'),
                                ('Environmental Defense Fund', 'Environmental Defense Fund'), ('Organizing for Action, Barack Obama’s nonprofit', 'Organizing for Action'))):
        need(k in Q['pickers'], k)
        t(L, y0+i*88, g, 68, 560, serif=True, width=1640)
    t(L, y0+4*88, 'and private consultants', 58, 480, SEC)
    t(x2, y0-6, 'South Carolina, 2018, its film on coral reefs', 52, 600, SEC)
    b = para(x2, y0+70, quote('coral', 'hold Republican representatives accountable'), 68, 1660, 560)
    t(x2, b+20, 'Its website now, to other groups', 52, 600, SEC)
    b = para(x2, b+96, quote('now', 'Drive legislator accountability and challenge climate skeptics'), 68, 1250, 560)
    y = max(b-20, y0+4*88+44)
    need(len(F) == 29 and [r['film'] for r in F if r['one sitting member of Congress as the target'] == 'yes'] == ['Chasing Ice'], 'the 29')
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('It was open and polite, and local groups were partners. Only the filmmakers’ side says that it changed his mind. Any voter may write to a congressman.', SEC),
                 ('Netflix showed “The Social Dilemma” in 2020. No document shows Netflix in the Ohio campaign. The South Carolina representatives were state lawmakers.', SEC),
                 ('Sources: Skoll Center at UCLA, 2019; Doc Impact Award 2016, case study, pages 19 to 21 and 38; Exposure Labs, “Film in the Field”, read Dec. 30, 2026.', MUTE)):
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
