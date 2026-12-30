"""Draws CARD.png and three previews: what the ads said, when the money came, and what else is on file about the two donors."""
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


def num(s):
    return int(s.strip('$').replace(',', ''))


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

    G, E, T = table('gifts_to_the_pac'), table('spending_of_the_pac'), table('what_ties_the_donors_to_the_left')
    N = {r['what']: r['count'] for r in table('what_was_counted')}
    P = {r['what']: r['dollars'] for r in table('the_other_pac_in_the_primary')}
    WF, AO = 'Western Futures Fund', 'American Opportunity Action'
    amt = lambda s: float(s.strip('$').replace(',', ''))

    def days(rows):
        out = {}
        for r in rows:
            out[r['day']] = out.get(r['day'], 0)+amt(r['dollars'])
        return out
    west, aoa, ads = days(r for r in G if r['donor'] == WF), days(r for r in G if r['donor'] == AO), days(E)
    total = N['dollars for ads, mail and texts']
    need(sum(west.values()) == num(N['dollars from Western Futures Fund']) and sum(aoa.values()) == num(N['dollars from American Opportunity Action']), 'the gifts')
    need(sum(west.values())+sum(aoa.values()) == num(N['dollars the PAC took in']) and sum(ads.values()) == num(total), 'gifts and spending')
    need(2*amt(N['dollars against Dan Sullivan']) == 2*amt(N['dollars for Gerald Heikes']) == num(total), 'half and half')
    s16, smp = [r for r in T if r['to'] == WF], [r for r in T if r['from'] == AO]
    need(sum(amt(r['dollars']) for r in s16) == num(N['dollars from the Sixteen Thirty Fund to Western Futures Fund']) and sum(amt(r['dollars']) for r in smp) == num(N['dollars from American Opportunity Action to the Democrats’ Senate super PAC']), 'the ties')

    def crop(name, x, y, width):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-60, round(z.height*(width-60)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+44
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+30, y+24))
        return y+h

    def short(v):
        return f'${v/1e6:.2f}'.rstrip('0').rstrip('.')+' million' if v >= 1e6 else f'${v:,.0f}'

    t(L, 196, 'An “electgop” PAC spent $3.75 million', 200, 600, serif=True, width=RR-L)
    t(L, 408, 'to beat a Republican senator', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 522, 'Alaska Values PAC in the U.S. Senate election of November 2026, by its own report', 66, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 674, '1  What its ads told Alaskans', 74, 780)
    y = crop('ads.png', L, 706, RR-L)
    t(L, y+64, 'Campaign Legal Center, December 2, 2026, page 8. Alaskans can rank several candidates.', 52, 450, MUTE, width=RR-L)
    t(L, y+134, 'Dan Sullivan was Alaska’s Republican senator. Gerald Heikes, a drywall contractor, was another Republican on the ballot.', 56, 550, INK, width=RR-L)
    y += 212
    wl, xr = 1500, 1800
    t(L, y+40, 'How the email address on its filings begins', 60, 600, SEC, width=wl)
    y1 = crop('mail.png', L, y+74, wl)
    t(xr, y+40, 'What it spent on ads, mail and texts', 60, 600, SEC)
    z = t(xr, y+250, total, 196, 700, RUST, serif=True)
    t(xr+z+50, y+160, 'half against Sullivan,', 56, 500, width=RR-xr-z-50)
    t(xr+z+50, y+232, 'half for Heikes', 56, 500, width=RR-xr-z-50)
    d.line((1700, y-10, 1700, y+270), fill=RULE, width=3)
    y = max(y1, y+250)+60
    d.line((L, y, RR, y), fill=INK, width=4)

    # the time line: one day is 83 pixels wide, up to Election Day; then a gap to the day of the filing
    t(L, y+100, '2  The money came in after the last report before the election', 74, 780, width=RR-L)
    x0, day = 900, 83
    X = lambda s: x0+day*(int(s[8:])-14) if s[5:7] == '10' else x0+day*(17+int(s[8:]))
    vote, filed, sumx = X('2026-11-03'), 2960, RR
    top, r1 = y+190, y+440
    rows = (('Western Futures Fund', 'a nonprofit in Wyoming', west, RUST), ('American Opportunity', 'Action, in Washington', aoa, RUST), ('The PAC’s spending', 'one dot a day', ads, '#a39d8f'))
    end = r1+2*250+110
    for x, a1, a2, al in ((X('2026-10-14'), 'Oct. 14: that report', 'ends, with $0 in donations', 'l'), (vote, 'Nov. 3', 'Election Day', 'm'), (filed, 'Dec. 3', 'Donors named', 'm')):
        d.line((x, top+80, x, end), fill=INK, width=4)
        t(x if al == 'm' else x-10, top, a1, 50, 700, a=al)
        t(x if al == 'm' else x-10, top+58, a2, 50, 450, SEC, a=al)
    for i, (n1, n2, D_, col) in enumerate(rows):
        yy = r1+i*250
        d.line((x0, yy, vote, yy), fill=RULE, width=3)
        for x in range(int(vote)+20, filed-20, 40):
            d.line((x, yy, x+16, yy), fill=RULE, width=3)
        t(L, yy-8, n1, 62, 700, serif=True, width=x0-L-60)
        t(L, yy+54, n2, 50 if i != 1 else 62, 450 if i != 1 else 700, SEC if i != 1 else INK, serif=i == 1, width=x0-L-60)
        for j, (k, v) in enumerate(sorted(D_.items())):
            x, r = X(k), 82*(v/2e6)**.5
            d.ellipse((x-r, yy-r, x+r, yy+r), fill=col)
            lab = short(v)
            if i < 2:
                t(x+r+16, yy-22, lab, 48, 700, col)
                t(x+r+16, yy+48, 'Oct. '+str(int(k[8:])), 44, 450, SEC)
            else:
                if j == 0:
                    t(x0+16, yy-r-18, lab, 44, 600, SEC)
                else:
                    t(x, yy-r-18 if k[8:] in ('19', '21', '26', '29') else yy+100, lab, 44, 600, SEC, a='m')
        t(sumx, yy+20, f'${sum(D_.values()):,.0f}', 76, 700, col if col == RUST else SEC, a='r', serif=True)
    y = end+40
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, '3  What ties the two donors to the left', 74, 780, width=RR-L)
    y += 200
    mid, bar = 1850, 640/3e6
    t(L, y, WF, 68, 700, serif=True)
    t(L, y+68, 'got this from the Sixteen Thirty Fund,', 54, 450, SEC)
    t(L, y+132, '“a major liberal funding vehicle”:', 54, 450, SEC)
    t(mid, y, AO, 68, 700, serif=True)
    t(mid, y+68, 'gave this in 2026 to the super PAC that works', 54, 450, SEC)
    t(mid, y+132, 'to elect Democrats to the Senate:', 54, 450, SEC)
    mon = {'04': 'April', '05': 'May', '08': 'Aug.', '09': 'Sept.', '10': 'Oct.'}
    base = y+150
    for x, R, tx in ((L, s16, 'dollars from the Sixteen Thirty Fund to Western Futures Fund'), (mid, smp, 'dollars from American Opportunity Action to the Democrats’ Senate super PAC')):
        for i, r in enumerate(R):
            yy = base+(i+1)*76
            w = r['when']
            t(x, yy, w if len(w) == 4 else mon[w[5:7]]+' '+str(int(w[8:])), 54, 500)
            v = amt(r['dollars'])
            d.rectangle((x+240, yy-44, x+240+v*bar, yy+6), fill=RUST)
            t(x+240+v*bar+20, yy, r['dollars'], 54, 600, SEC)
        yy = base+(len(R)+1)*76+60 if R is smp else base+4*76+70
        t(x, yy, N[tx], 120, 700, RUST, serif=True)
        if R is s16:
            t(x, yy+76, 'in three years, 2021, 2022 and 2024', 54, 450, SEC)
            t(x, yy+160, f"In the primary the Sixteen Thirty Fund gave {P['from the Sixteen Thirty Fund']}", 52, 600, INK, width=mid-75-L-50)
            t(x, yy+222, 'to another PAC that was for Heikes and against Sullivan.', 52, 600, INK, width=mid-75-L-50)
        else:
            t(x+690, yy, 'in six gifts', 54, 450, SEC)
    d.line((mid-75, y-50, mid-75, base+7*76+70), fill=RULE, width=3)
    y = base+7*76+106
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 10
    for s, wt, col in (('The Republicans’ Senate fund did it, too: $650,000 for a PAC that backed a Green Party man against Democrat Mary Peltola.', 650, INK),
                       ('Western Futures Fund is registered as a nonprofit, not as a Democratic group. No filing here ties its 2026 money to the Sixteen Thirty Fund.', 450, SEC),
                       (f"Peltola won in the first count with {N['percent for Mary Peltola in the first count']} percent, {N['Peltola’s lead over Sullivan']} votes ahead of Sullivan. Heikes got {N['votes for Gerald Heikes']}.", 450, SEC),
                       ('Nothing here says that Heikes knew who paid. Yellow is ours.', 450, SEC),
                       ('Sources: Federal Election Commission, C00960633, C00484642 and C00944611; Campaign Legal Center; Internal Revenue Service; Wikipedia.', 450, MUTE)):
        y += 68
        t(L, y, s, 56, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+48)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
