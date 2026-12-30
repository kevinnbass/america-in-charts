"""Draws CARD.png and three previews: the purpose of Packard's grant, the money for abortion groups, three subjects of one group."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#bdb6a6'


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
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, right, pad):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (right-x-2*pad-6)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+2*pad+6
        d.rectangle((x, y, right, y+h), fill=PALE)
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='white')
        im.paste(z, (x+3+pad, y+3+pad))
        return y+h

    M = table('money_for_the_group')
    amount = {}
    for r in M:
        amount[r['giver'].split()[0]] = amount.get(r['giver'].split()[0], 0)+int(r['dollars'])
    N = {r['what']: int(r['count']) for r in table('what_was_counted')}
    G = table('hewlett_planned_parenthood')
    said = ' '.join(r['exact words'] for r in table('quotations')).lower()
    course = amount['Packard']+amount['Hewlett']
    need(course == N['dollars for the course'], 'the sum for the course')

    t(L, 196, 'Two foundations that fund abortion groups', 206, 600, serif=True, width=RR-L)
    t(L, 400, 'paid for evangelicals’ politics course', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 510, f'${course/1e6:.1f} million for The After Party, a video course for churches and small groups. What the grants say, and what else the two pay for.', 66, 450, SEC, width=RR-L)
    d.line((L, 560, RR, 560), fill=INK, width=4)
    t(L, 658, '1  What the Packard Foundation’s grant is for, in its own words', 74, 780)
    y = crop('purpose.png', L, 700, RR, 12)
    third = (RR-L)//3
    for i, (n, c, a, b) in enumerate(((amount['Packard'], RUST, 'Packard Foundation', 'approved in 2024'),
                                      (amount['Hewlett'], RUST, 'Hewlett Foundation', 'paid in 2023 and 2024'),
                                      (course, INK, 'for one course', 'from both, approved or paid'))):
        x = L+i*third
        t(x, y+210, f'${n:,}', 200, 700, c, serif=True, width=third-60)
        t(x, y+290, a, 58, 700, INK)
        t(x, y+360, b, 58, 450, SEC)
    y += 410
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '2  What the same two foundations give to abortion groups', 74, 780)
    t(L, y+180, 'Packard, on its grant list of the last three years', 58, 600, SEC)
    y = crop('missouri.png', L, y+210, RR, 24)
    t(L, y+92, 'Hewlett, gifts paid to Planned Parenthood groups in 2023 and 2024, beside its money for the course', 58, 600, SEC, width=RR-L)
    y += 122
    rows = [('2023, 2024', 'The After Party, the politics course', amount['Hewlett'], INK)]
    rows += [(r['year'], r['in plain words'], int(r['dollars']), BLUE if r['group'] == 'abroad' else RUST) for r in G if r['group'] != 'staff']
    rows.append(('2023, 2024', 'Matching gifts of staff and board members', N['of these, matching gifts of staff and board members'], RUST))
    need(sum(r[2] for r in rows[1:]) == N['dollars to Planned Parenthood groups'], 'the bars add up')
    x0, x1 = 2190, RR-380
    for i, (year, what, n, c) in enumerate(rows):
        t(L, y+66, year, 54, 450, MUTE)
        t(L+320, y+66, what, 58, 700 if not i else 550, INK, width=x0-L-340)
        d.rectangle((x0, y+16, x0+max(6, round((x1-x0)*n/1250000)), y+80), fill=c)
        t(RR, y+68, f'${n:,}', 60, 700, INK, a='r')
        y += 92
        d.line((L, y, RR, y), fill=INK if not i else RULE, width=3)
    t(L+320, y+92, 'All Planned Parenthood groups together', 60, 750, INK)
    t(RR, y+100, f"${N['dollars to Planned Parenthood groups']:,}", 100, 700, INK, a='r', serif=True)
    k = 1800
    for s, c in (('abroad or international', BLUE), ('other', RUST)):
        d.rectangle((k, y+50, k+44, y+94), fill=c)
        k += 60+t(k+60, y+91, s, 54, 550, SEC)+50
    y += 140
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '3  One group, Redeeming Babel. The subject changes, the audience stays.', 74, 780, width=RR-L)
    y += 130
    steps = (('2021', 'The COVID shot', amount['Fetzer'], 'Fetzer Institute', ('“conservative, vaccine', 'hesitant Christians”')),
             ('2023 and 2024', 'Politics', course, 'Packard and Hewlett Foundations', ('“democratic values amongst American', 'Christians and evangelicals”')),
             ('2025', 'The climate', amount['Arthur'], 'Arthur Vining Davis Foundations', ('“a shift in both attitudes and', 'behaviors among evangelicals”')))
    for i, (year, sub, n, who, words) in enumerate(steps):
        need(' '.join(words).strip('“”').lower() in said, 'not among the quotations: '+words[0])
        x = L+i*third
        if i:
            d.line((x-40, y+20, x-40, y+530), fill=RULE, width=3)
        t(x, y+66, year, 56, 550, MUTE)
        t(x, y+172, sub, 104, 700, RUST, serif=True)
        t(x, y+276, f'${n:,}', 96, 700, INK, serif=True)
        t(x, y+350, who, 54, 500, SEC, width=third-80)
        for j, s in enumerate(words):
            t(x, y+438+j*72, s, 62, 600, INK, serif=True, width=third-70)
    y += 560
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The group says that the course is for Christians on the left and the right, and that it “retains complete control over” the content.', INK),
                 (f"Most of the Planned Parenthood money, ${N['of these, for work abroad or to the international federation']:,}, is for work abroad or went to the international federation (blue).", INK),
                 ('Packard and Davis: amounts approved, from their websites. Hewlett and Fetzer: amounts paid, from their tax returns (Fetzer: July 2021 to June 2022).', SEC),
                 ('Sources: Packard, Hewlett, Fetzer, Arthur Vining Davis; The Christian Post, Feb. 8, 2024. Every address is on the page.', MUTE)):
        y += 70
        t(L, y, s, 52, 450, c, width=RR-L)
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
