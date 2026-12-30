#!/usr/bin/env python3
"""Arrests before prison: makes the tables and the three cards from the saved source files.

  python3 build.py            writes ../tables/*.tsv and ../cards/*.png
  python3 build.py --check    makes the tables again in memory, compares them with the files, runs the second counts

Needs: Python 3, Pillow, pdftotext (poppler). Reads only ../sources."""
import csv, io, os, re, subprocess, sys, zipfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC, TAB, CARDS = (os.path.join(ROOT, d) for d in ('sources', 'tables', 'cards'))

# ---------- reading the sources ----------
def zcsv(z, name):
    with zipfile.ZipFile(os.path.join(SRC, z)) as f:
        t = f.read(name).decode('cp1252', 'replace')
    rows = [[c.strip() for c in r if c.strip()] for r in csv.reader(io.StringIO(t))]
    return [r for r in rows if r]

def pdf(name):
    r = subprocess.run(['pdftotext', '-layout', os.path.join(SRC, name), '-'], capture_output=True)
    if r.returncode:
        sys.exit('pdftotext failed on ' + name)
    return r.stdout.decode('utf-8', 'replace')

def find(pattern, text, what):
    m = re.search(pattern, text, re.S)
    if not m:
        sys.exit('NOT FOUND in the source: ' + what)
    return m

def distribution():
    """figure 4: percent of people admitted in 2014 by number of arrests, with the 95% interval"""
    out = []
    for r in zcsv('bjs_arrest_history_admitted_2009_2014_tables.zip', 'ahpasp0914f04.csv'):
        m = re.fullmatch(r'(\d+)( or more)?', r[0])
        if m and len(r) >= 4:
            v = [float(x) for x in r[1:] if re.fullmatch(r'[\d.]+', x)]
            out.append((int(m[1]), bool(m[2]), v[0], v[1], v[2]))
    assert [x[0] for x in out] == list(range(1, 32)) and out[-1][1], 'figure 4 did not read as 1 to 31 or more'
    return out

def table6():
    want = {'2 or fewer': None, '3–4': None, '5 or more': None, '5–9': None, '10–11': None, '12 or more': None,
            'Median': None, 'Mean': None, 'Total': None, 'Number of persons admitted': None}
    for r in zcsv('bjs_arrest_history_admitted_2009_2014_tables.zip', 'ahpasp0914t06.csv'):
        k = r[0].replace('â€“', '–')
        if k in want and want[k] is None:
            want[k] = [float(x.replace(',', '')) for x in r[1:] if re.fullmatch(r'[\d.,]+', x)][:4]
    assert all(want.values()), want
    return want                              # columns: 2009 in 29 states, 2014 in 34, 2009 in 26, 2014 in 26

def studies():
    """year, who, states, people, 2 or fewer, 3 or 4, 5 or more arrests; the arrest that led to prison is counted"""
    out = []
    t = pdf('bjs_released_1983.pdf')         # a scan: table 11, 'prior adult arrests', checked by eye on the page image
    m = find(r'1 prior arrest\s+(9\.1)\s+38\.1.*?\s2\s+(10\.8)\s+48\.2.*?\s3\s+(10\.8)\s+54\.7.*?\s4\s+(9\.7)\s+58\.1.*?\s5\s+(8\.0)\s+59\.3'
             r'.*?\s6\s+(7\.0)\s+64\.8.*?7-10\s+(18\.8).*?11-15\s+(11\.9).*?16 or more\s+(14\.0)', t, '1983, table 11')
    v = [float(x) for x in m.groups()]
    out.append((1983, 'released', 11, 108580, v[0] + v[1], v[2] + v[3], sum(v[4:]), v[0]))
    t = pdf('bjs_released_1994.pdf')
    m = find(r'1 prior arrest\s+(6\.9)\s+40\.6.*?\s2\s+(7\.4)\s+47\.5.*?\s3\s+(7\.8)\s+55\.2.*?\s4\s+(7\.7)\s+59\.6.*?\s5\s+(7\.7)\s+64\.2'
             r'.*?\s6\s+(7\.4)\s+67\.4.*?7-10\s+(20\.9).*?11-15\s+(16\.2).*?16 or more\s+(18\.0)', t, '1994, table 12')
    v = [float(x) for x in m.groups()]
    out.append((1994, 'released', 15, 272111, v[0] + v[1], v[2] + v[3], sum(v[4:]), v[0]))
    t = pdf('bjs_released_2005.pdf')
    m = find(r'Number of prior arrests per released prisonerd.*?2 or fewer\s+([\d.]+).*?3–4\s+([\d.]+).*?5–9\s+([\d.]+).*?10 or more\s+([\d.]+)', t, '2005, table 5')
    v = [float(x) for x in m.groups()]
    out.append((2005, 'released', 30, 404638, v[0], v[1], v[2] + v[3], None))
    t = pdf('bjs_released_2008.pdf')
    m = find(r'Number of prior arrestsa.*?2 or fewer\s+([\d.]+).*?3–4\s+([\d.]+).*?5–9\s+([\d.]+).*?10 or more\s+([\d.]+)', t, '2008, table 3')
    v = [float(x) for x in m.groups()]
    out.append((2008, 'released', 24, 409300, v[0], v[1], v[2] + v[3], None))
    six, dist = table6(), distribution()
    f1 = {r[0]: [float(x) for x in r[1:] if re.fullmatch(r'[\d.]+', x)] for r in zcsv('bjs_arrest_history_admitted_2009_2014_tables.zip', 'ahpasp0914f01.csv') if r[0] == '1'}
    out.append((2009, 'admitted', 29, 445300, six['2 or fewer'][0], six['3–4'][0], six['5 or more'][0], f1['1'][0]))
    r12 = {}
    for r in zcsv('bjs_released_2012_tables.zip', 'rpr34s125yfup1217t03.csv'):
        k = r[0].replace('â€“', '–')
        if k in ('2 or fewer', '3–4', '5–9', '10 or more'):
            r12[k] = float(r[1])
    out.append((2012, 'released', 34, 408300, r12['2 or fewer'], r12['3–4'], r12['5–9'] + r12['10 or more'], None))
    out.append((2014, 'admitted', 34, 369200, six['2 or fewer'][1], six['3–4'][1], six['5 or more'][1], dist[0][2]))
    return [(y, w, s, n, round(a, 1), round(b, 1), round(c, 1), f) for y, w, s, n, a, b, c, f in out]

def hundred(dist):
    """100 people lined up by number of arrests: person i stands at the percentile i - 0.5 of figure 4"""
    tot, out = sum(d[2] for d in dist), []
    for i in range(1, 101):
        cum = 0
        for d in dist:
            cum += d[2] * 100 / tot
            if i - 0.5 <= cum:
                break
        out.append(d[0])
    return out

def tables():
    d, s = distribution(), studies()
    def tsv(head, rows):
        return '\n'.join('\t'.join('' if x is None else str(x) for x in r) for r in [head] + rows) + '\n'
    return {
        'arrests_before_prison_2014.tsv': tsv(['arrests_including_the_one_that_led_to_prison', 'percent_of_people_admitted', 'low_95', 'high_95'],
            [[f'{k} or more' if more else k, p, lo, hi] for k, more, p, lo, hi in d]),
        'seven_studies_1983_2014.tsv': tsv(['year', 'people', 'states', 'number_of_people', 'percent_2_arrests_or_fewer', 'percent_3_or_4', 'percent_5_or_more', 'percent_first_arrest'],
            [list(x) for x in s]),
        'one_hundred_people.tsv': tsv(['person', 'arrests_31_means_31_or_more'], [[i + 1, k] for i, k in enumerate(hundred(d))]),
    }

# ---------- the second counts ----------
def second():
    d, six, rows = distribution(), table6(), []
    def add(what, a, b, tol):
        ok = abs(a - b) <= tol
        rows.append((('OK  ' if ok else 'FAIL'), what, a, b)); return ok
    p = {k: v for k, _, v, _, _ in d}
    cum, med = 0, None
    for k in p:
        cum += p[k]
        if med is None and cum >= 50: med = k
    ok = add('median: walked up figure 4 / printed in table 6', med, six['Median'][1], 0)
    ok &= add('9 arrests or more: figure 4 added / table 6 (10-11 plus 12 or more) plus 9 alone', round(sum(v for k, v in p.items() if k >= 9), 1),
              round(p[9] + six['10–11'][1] + six['12 or more'][1], 1), 0.3)
    ok &= add('1 or 2 arrests: figure 4 / table 6', round(p[1] + p[2], 1), six['2 or fewer'][1], 0.15)
    ok &= add('all arrests: mean times people / printed total', round(six['Mean'][1] * six['Number of persons admitted'][1]), six['Total'][1], 0.006 * six['Total'][1])
    ok &= add('all shares add up to 100', round(sum(p.values()), 1), 100.0, 0.5)
    # men and women (figure 5) put together with their share of admissions (table 1) must give the total
    sex = {}
    for r in zcsv('bjs_arrest_history_admitted_2009_2014_tables.zip', 'ahpasp0914f05.csv'):
        if re.match(r'(1|31 or more\*?)$', r[0]):
            v = [float(x) for x in r[1:] if re.fullmatch(r'[\d.]+', x)]
            if len(v) == 2: sex[r[0]] = v
    for key, k in (('1', 1), ('31 or more*', 31)):
        ok &= add(f'{key} arrests: men and women put together / figure 4', round(.879 * sex[key][0] + .121 * sex[key][1], 2), p[k], 0.1)
    # new sentences only, without people sent back from parole or probation (figure 7)
    new = []
    for r in zcsv('bjs_arrest_history_admitted_2009_2014_tables.zip', 'ahpasp0914f07.csv'):
        if re.match(r'\d+( or more\*?)?$', r[0]):
            v = [float(x) for x in r[1:] if re.fullmatch(r'[\d.]+', x)]
            if len(v) == 2: new.append(v[0])
    cum = 0
    for i, v in enumerate(new, 1):
        cum += v
        if cum >= 50: break
    rows.append(('NOTE', 'new sentences only: first arrest, median, 31 or more', new[0], f'{i}; {new[-1]}'))
    t = pdf('bjs_arrest_history_admitted_2009_2014.pdf')
    find(r'median of nine prior arrests', t, 'median of nine in the report itself')
    find(r'369,200 persons admitted to state prison in\s.*?4\.2 million', t, '4.2 million arrests in the report itself')
    for _, _, _, _, a, b, c, _ in studies():
        ok &= abs(a + b + c - 100) <= 0.35
    h = hundred(d)
    ok &= add('100 tiles: 9 arrests or more / share in figure 4', sum(x >= 9 for x in h), round(sum(v for k, v in p.items() if k >= 9)), 0)
    rows.append(('NOTE', '100 people: first arrest, 9 or more, 31 or more', h.count(1), f'{sum(x >= 9 for x in h)}; {h.count(31)}'))
    return ok, rows

# ---------- the look: one table for colours and type ----------
PAPER, INK, INK2, MUTED, LINE, PANEL, ACC, ACC_D = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#eeebe2', '#c96442', '#9a3e20'
W, M = 3000, 135
def serif(size, wt=650):
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'newsreader.woff2'), size); f.set_variation_by_axes([wt, 72]); return f
def sans(size, wt=400):
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'inter.woff2'), size); f.set_variation_by_axes([32 if size > 90 else 20, wt]); return f

def pct(v):
    return f'{int(v + 0.5)}%'                # 78.5 is 79, never 78

class Card:
    def __init__(s, h, kicker):
        s.im = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.im); s.h = h; s.boxes = []
        x = M
        for c in kicker.upper():
            f = sans(70, 600); s.d.text((x, 105), c, font=f, fill=MUTED); x += s.d.textlength(c, font=f) + 9
        s.d.rectangle((M, 212, W - M, 215), fill=LINE); s.y = 262
    def wrap(s, text, f, width):
        out, cur = [], ''
        for w in text.split():
            t = (cur + ' ' + w).strip()
            if s.d.textlength(t, font=f) > width and cur: out.append(cur); cur = w
            else: cur = t
        return out + [cur]
    def para(s, text, f, fill, lh, width=W - 2 * M):
        for l in s.wrap(text, f, width):
            s.text((M, s.y), l, f, fill); s.y += lh
    def text(s, xy, t, f, fill, anchor='la'):
        b = s.d.textbbox(xy, t, font=f, anchor=anchor)
        assert b[0] >= 60 and b[2] <= W - 60 and b[3] <= s.h - 30, ('text runs off the card', t, b)
        for o, u in s.boxes:                 # no text may touch another
            assert b[2] + 12 <= o[0] or o[2] + 12 <= b[0] or b[3] <= o[1] or o[3] <= b[1], ('texts touch', t, u)
        s.boxes.append((b, t))
        s.d.text(xy, t, font=f, fill=fill, anchor=anchor)
    def foot(s, text):
        f = sans(70); lines = s.wrap(text, f, W - 2 * M); y = s.h - 85 - 92 * len(lines); s.d.rectangle((M, y - 38, W - M, y - 35), fill=LINE)
        for l in lines: s.text((M, y), l, f, MUTED); y += 92
    def save(s, name):
        os.makedirs(CARDS, exist_ok=True); s.im.save(os.path.join(CARDS, name), dpi=(300, 300))

def card_columns():
    d = distribution(); c = Card(3560, 'Before state prison')
    c.para('Half of new state prisoners had been arrested 9 times or more', serif(226), INK, 236)
    c.y += 34
    c.para('Everyone sent to state prison in 34 states in 2014, by arrests so far', sans(92), INK2, 116)
    top, step = c.y + 350, (W - 2 * M) / 31
    base, scale, lab = top + 1330, 1330 / 6.7, c.y + 50
    for i, (k, more, p, _, _) in enumerate(d):
        x = M + i * step; col = ACC if k == 1 else (INK if k >= 9 else '#b5afa2')
        c.d.rectangle((x, base - p * scale, x + step - 14, base), fill=col)
    c.d.rectangle((M, base, W - M, base + 4), fill=INK)
    for k in (1, 5, 9, 15, 20, 25):
        c.text((M + (k - 1) * step + (step - 14) / 2, base + 26), str(k), sans(84, 600), ACC_D if k == 1 else INK, 'ma')
    c.text((W - M, base + 26), '31+', sans(84, 600), INK, 'ra')
    c.text((W / 2, base + 136), 'arrests, counting the one that led to prison', sans(84), INK2, 'ma')
    c.text((M, lab), '4.6%', serif(190), ACC_D)
    c.text((M + 480, lab + 72), 'first arrest', sans(92, 600), ACC_D)
    c.d.rectangle((M + 34, lab + 225, M + 40, base - 4.6 * scale - 20), fill=ACC)
    c.text((1250, lab), '51%', serif(330), INK)
    c.text((2010, lab + 72), 'arrested 9 times', sans(104, 600), INK)
    c.text((2010, lab + 194), 'or more', sans(104, 600), INK)
    t31 = base - 4.6 * scale
    c.text((W - M, t31 - 330), '4.6%', serif(190), INK, 'ra')
    c.text((W - M, t31 - 125), '31 arrests or more', sans(92, 600), INK, 'ra')
    c.foot('Source: Bureau of Justice Statistics, Arrest History of Persons Admitted to State Prison, April 2023, NCJ 305022, figure 4. 369,200 people, estimated from the records of 90,900.')
    c.save('1_COLUMNS.png')

def card_hundred():
    h = hundred(distribution()); c = Card(3700, 'Before state prison')
    c.para('Only 1 in 20 goes to state prison on a first arrest', serif(226), INK, 236)
    c.y += 30
    c.para('100 people sent there in 2014, and how often each had been arrested', sans(92), INK2, 116)
    y0 = c.y + 40; gap = 18; tw = (W - 2 * M - 9 * gap) / 10; th = 196; f = sans(108, 600)
    for i, k in enumerate(h):
        x, y = M + (i % 10) * (tw + gap), y0 + (i // 10) * (th + gap)
        fill, col = (ACC, '#ffffff') if k == 1 else ((INK, PAPER) if k >= 9 else ('#dcd6c8', INK))
        c.d.rectangle((x, y, x + tw, y + th), fill=fill)
        c.text((x + tw / 2, y + th / 2), '31+' if k == 31 else str(k), f, col, 'mm')
    y = y0 + 10 * (th + gap) + 34; x = M
    for fill, t in ((ACC, 'first arrest'), ('#dcd6c8', '2 to 8 arrests'), (INK, '9 arrests or more')):
        c.d.rectangle((x, y + 8, x + 78, y + 86), fill=fill); c.text((x + 106, y), t, sans(86, 600), INK); x += 106 + c.d.textlength(t, font=sans(86, 600)) + 120
    c.foot('Source: Bureau of Justice Statistics, April 2023, NCJ 305022, figure 4. The 369,200 people sent to state prison in 34 states in 2014, shown as 100. Estimated from 90,900 records. Counts the arrest that led to prison.')
    c.save('2_ONE_HUNDRED_PEOPLE.png')

def card_studies():
    s = studies(); c = Card(3300, 'State prison, 1983 to 2014')
    c.para('Since 1983 most state prisoners had five arrests or more', serif(226), INK, 236)
    c.y += 30
    c.para('Seven federal studies of their arrest records', sans(92), INK2, 116)
    y = c.y + 50; f = sans(84, 600)
    x0, x1 = M + 430, W - M; bw = x1 - x0; x = x0
    for fill, t in ((ACC, '1 or 2 arrests'), ('#dcd6c8', '3 or 4'), (INK, '5 arrests or more')):
        c.d.rectangle((x, y + 8, x + 78, y + 86), fill=fill); c.text((x + 104, y), t, f, INK); x += 104 + c.d.textlength(t, font=f) + 90
    y += 150; rh = 212
    for yr, who, st, n, a, b, five, first in s:
        tot = a + b + five; xa, xb = x0 + bw * a / tot, x0 + bw * (a + b) / tot
        c.text((M, y + 74), str(yr), serif(150), INK, 'lm')
        c.d.rectangle((x0, y, xa - 6, y + 152), fill=ACC); c.d.rectangle((xa, y, xb - 6, y + 152), fill='#dcd6c8'); c.d.rectangle((xb, y, x1, y + 152), fill=INK)
        c.text(((x0 + xa - 6) / 2, y + 76), pct(a), sans(92, 600), '#ffffff', 'mm')
        c.text(((xa + xb - 6) / 2, y + 76), pct(b), sans(92, 600), INK, 'mm')
        c.text((x1 - 50, y + 76), pct(five), sans(112, 700), PAPER, 'rm')
        y += rh
    c.foot('Source: Bureau of Justice Statistics. People released from (1983, 1994, 2005, 2008, 2012) or sent to (2009, 2014) state prison, 11 to 34 states a study. Counts the arrest that led to prison. 1983: adult arrests only. Rounded.')
    c.save('3_SEVEN_STUDIES.png')

def main():
    ok, rows = second(); t = tables()
    if '--check' in sys.argv:
        for name, body in t.items():
            same = os.path.exists(os.path.join(TAB, name)) and open(os.path.join(TAB, name), encoding='utf8').read() == body
            print('OK  ' if same else 'FAIL', 'table made again from the source:', name); ok &= same
        for r in rows: print(*r, sep=' | ')
        print('ALL CHECKS PASSED' if ok else 'A CHECK FAILED'); return 0 if ok else 1
    if not ok:
        for r in rows: print(*r, sep=' | ')
        return 1
    os.makedirs(TAB, exist_ok=True)
    for name, body in t.items():
        open(os.path.join(TAB, name), 'w', encoding='utf8').write(body)
    open(os.path.join(TAB, 'second_count.tsv'), 'w', encoding='utf8').write('result\twhat\tfirst_way\tsecond_way\n' + ''.join('\t'.join(str(x).strip() for x in r) + '\n' for r in rows))
    card_columns(); card_hundred(); card_studies(); print('tables and cards written'); return 0

if __name__ == '__main__':
    sys.exit(main())
