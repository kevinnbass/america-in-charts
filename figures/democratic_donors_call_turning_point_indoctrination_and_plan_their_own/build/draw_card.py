"""Draws CARD.png and three previews: two passages cut out of a plan and a memo, the money, and what the plan says of each side."""
import csv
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

    Q = {r['what']: r['exact words'] for r in table('quotations')}
    G = {r['what']: float(r['dollars'].strip('$').replace(',', '')) for r in table('money')}

    def said(k, words):
        """the words, if the document has them"""
        need(words in Q[k], k+': '+words)
        return words.replace('“', '‘').replace('”', '’')

    def crop(name, x, y, w, pad=28):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((w-2*pad, round(z.height*(w-2*pad)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+2*pad
        d.rectangle((x, y, x+w, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+w-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+pad, y+pad))
        return y+h

    t(L, 196, 'Democratic donors call Turning Point', 206, 600, serif=True, width=RR-L)
    t(L, 402, 'indoctrination and plan their own', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 516, 'Movement Voter raises money to elect Democrats. This is from its “Plan to win the media war”.', 66, 450, SEC, width=RR-L)
    d.line((L, 566, RR, 566), fill=INK, width=4)

    t(L, 668, '1  The charge and the answer, in one paragraph of the plan', 74, 780)
    y0, cw = 712, 2330
    y1 = crop('youth.png', L, y0, cw)
    x, w = L+cw+90, RR-L-cw-90
    lo, hi = said('the money', '$5-10 million').strip('$').split(' ')[0].split('-')
    t(x, y0+56, 'What it planned to spend', 60, 600, SEC, width=w)
    t(x, y0+236, f'${lo}–{hi} million', 190, 700, RUST, serif=True, width=w)
    t(x, y0+322, 'at least, for this and four', 60, 600, width=w)
    t(x, y0+396, 'other jobs online, by the', 60, 600, width=w)
    t(x, y0+470, 'end of 2026', 60, 600, width=w)
    d.line((x, y0+530, RR, y0+530), fill=RULE, width=4)
    t(x, y0+620, 'What its PAC took in', 60, 600, SEC, width=w)
    t(x, y0+790, f"${G['PAC, 2024 election']/1e6:.1f} million", 170, 700, serif=True, width=w)
    t(x, y0+868, 'for the 2024 election', 60, 600, width=w)
    t(x, y0+1040, f"${G['PAC, since then']/1e6:.0f} million", 170, 700, serif=True, width=w)
    t(x, y0+1118, 'from January 2025 to', 60, 600, width=w)
    t(x, y0+1192, 'late November 2026', 60, 600, width=w)
    t(x, y0+1290, 'For all its work, not for this plan alone', 52, 450, SEC, width=w)
    y = max(y1, y0+1310)+56
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, '2  The right does it, and it is a threat. Movement Voter does it, and it is a plan.', 74, 780, width=RR-L)
    x2, wl = 1960, 1310
    y += 208
    t(560, y, 'What the plan says of the right', 58, 700, SEC)
    t(x2, y, 'What the plan wants for its own side', 58, 700, RUST)
    y += 32
    d.line((L, y, RR, y), fill=RULE, width=3)
    for lab, a, b, m in (('The young', '“'+said('the charge', 'indoctrinate grade-school children into right-wing authoritarianism')+'”', '“'+said('its own aim for the young', 'inspire younger generations toward an inclusive, equitable future')+'”', '“inspire younger generations'),
                         ('The tactics', '“'+said('not a copy', 'cynical, propagandistic, right-wing approaches')+'”', '“'+said('the tactics', 'mirroring and co-opting right-wing “flood the zone” tactics')+'”', '“mirroring and co-opting'),
                         ('The internet', 'It “'+said('what the right did', 'has weaponized platforms, algorithms, and anti-establishment energy')+'”', '“'+said('meme warfare', 'funding meme warfare')+'”, “'+said('meme factories', 'rapid response meme factories')+'” and “'+said('the experiments', 'infiltrating gaming communities')+'”', '“infiltrating gaming communities”')):
        t(L, y+90, lab, 66, 800)
        q = max(para(560, y+90, a, 78, wl, 480, lh=1.18), para(x2, y+90, b, 78, RR-x2, 560, lh=1.18, mark=m))
        y = q-30
        d.line((L, y, RR, y), fill=RULE if lab != 'The internet' else INK, width=3 if lab != 'The internet' else 4)

    t(L, y+100, '3  A memo to its donors names the model', 74, 780, width=RR-L)
    y = crop('school.png', L, y+144, RR-L)
    t(L, y+80, 'The memo is from April 25, 2025, and lists this under “'+said('still ideas', 'Potential projects we are exploring')+'”.', 58, 550, SEC, width=RR-L)
    y += 128
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The money is a plan for five kinds of work, and youth groups are one. The plan doesn’t say how much goes to each.', SEC),
                   ('The plan also says: “'+said('not a copy', 'Our goal isn’t to replicate cynical, propagandistic, right-wing approaches, but instead to leverage our strengths as a')+'', SEC),
                   (said('not a copy', 'broad-based movement for dignity and opportunity for all.')+'”', SEC),
                   ('It charges Turning Point with what is taught, “right-wing authoritarianism”, and not with reaching the young.', SEC),
                   ('Sources: movement.vote, the plan (updated Nov. 19, 2025) and the memo, read Dec. 30, 2026; Federal Election Commission. Yellow is ours.', MUTE)):
        y += 74
        t(L, y, s, 56, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
