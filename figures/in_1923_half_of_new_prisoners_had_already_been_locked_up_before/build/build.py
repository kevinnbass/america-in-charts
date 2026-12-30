#!/usr/bin/env python3
"""Locked up before, 1923 to 2016: makes the tables and the card.

  python3 build.py            writes ../tables/*.tsv and ../CARD.png
  python3 build.py --check    makes the tables again in memory, compares them with the files, runs the second counts

Needs: Python 3, Pillow, pdftotext (poppler). Reads only ../sources.
The old tables are scans. Their numbers were read by eye from the page images and stand in COUNTS below with their page;
wherever a report has a text layer, the program finds the number there again."""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC, TAB = (os.path.join(ROOT, d) for d in ('sources', 'tables'))
TITLE = 'In 1923 half of new prisoners had already been locked up before'

# ---------- the counts: year, crowd, percent locked up before, who, source file, place ----------
C29 = ('cahalan_p62_table_3-29.png', 'table 3-29, page 62')
COUNTS = [
    (1923, 'sent', 50.5, 'men and women, first six months', 'best_1930_p279.jpg', 'first table, page 279 (also Cahalan, table 3-29: 51)'),
    (1926, 'sent', 44, 'men and women', *C29), (1927, 'sent', 43, 'men and women', *C29), (1928, 'sent', 56, 'men and women', *C29),
    (1929, 'sent', 60, 'men and women', *C29), (1930, 'sent', 54, 'men and women', *C29), (1932, 'sent', 53, 'men and women', *C29),
    (1933, 'sent', 52, 'men and women', *C29), (1934, 'sent', 57, 'men and women', *C29), (1935, 'sent', 54, 'men and women', *C29),
    (1936, 'sent', 56, 'men and women', *C29), (1937, 'sent', 49, 'men only', *C29), (1938, 'sent', 49, 'men only', *C29),
    (1979, 'sent', 61.3, 'men only, state prisons', 'admitted_1979_ncj96501.pdf', 'figure 2, page 4'),
    (1974, 'inside', 64, 'state prisons', 'survey_1979_ncj80697.pdf', 'text, page 2'),
    (1979, 'inside', 63.9, 'state prisons', 'survey_1979_ncj80697.pdf', 'table, page 2'),
    (1986, 'inside', 61.9, 'state prisons', 'survey_1986_ncj109926.pdf', 'table 4, page 4'),
    (1991, 'inside', 59.6, 'state prisons', 'survey_1991_ncj145864.pdf', 'table 7'),
    (2004, 'inside', 54.2, 'state prisons', 'survey_2004_ncj222984.pdf', 'appendix table 17, page 22'),
    (2016, 'inside', 79.2, 'state prisons, new questionnaire', 'survey_2016_ncj255037.pdf', 'table 6, page 10'),
]
# federal prisons only, 'known prior commitments' of people received from court: Cahalan, table 6-21, page 166. On no card.
FEDERAL = [(1895, 9), (1900, 10), (1905, 13), (1910, 22), (1915, 22), (1920, 18), (1925, 23), (1932, 45), (1935, 46), (1940, 50), (1945, 51),
           (1950, 63), (1955, 65), (1960, 67), (1970, 61), (1975, 46), (1981, 43), (1984, 43)]
FED_NOTE = {1940: 'people discharged, not received', 1950: 'sentences over one year only', 1955: 'sentences over one year only', 1960: 'sentences over one year only',
            1970: 'not known for 28 percent', 1975: 'not known for 23 percent', 1981: 'not known for 48 percent', 1984: 'not known for 37 percent'}
OTHER = [  # one state, another crowd or a narrower question: not on the card
    ('1890', 'United States, everybody in prisons and jails on one day', 26.4, 'earlier terms known to the officials; 21,754 of 82,329', 'census_1890_part.pdf', 'pages 198 and 199'),
    ('1923', 'United States, sent to jails and workhouses', 46.8, 'committed before', 'best_1930_p279.jpg', 'second table, page 279'),
    ('1940', 'United States, people released from state and federal prisons', 60, 'prior commitments; the report says "about 60 percent"', 'cahalan_1986_ncj102529_extract.txt', 'running text, page 53 (68 of the file)'),
    ('1960', 'United States, felons inside state prisons on December 31', 49, 'an adult felony institution before; four states missing', 'prisoners_1960_ncj356.pdf', 'page 39'),
    ('2015', 'New York, inside on January 1', 59.1, 'adult jail or prison term before: 25.0 + 34.1', 'new_york_2015.pdf', 'table 14'),
    ('2021', 'New York, inside on January 1', 60.2, 'adult jail or prison term before: 7,996 + 12,721 of 34,405', 'new_york_2021.pdf', 'table 16, page 24'),
]

def pdf(name, a=None, b=None):
    if name.endswith('.txt'): return open(os.path.join(SRC, name), encoding='utf-8').read()
    r = subprocess.run(['pdftotext', '-layout'] + (['-f', str(a), '-l', str(b or a)] if a else []) + [os.path.join(SRC, name), '-'], capture_output=True)
    if r.returncode: sys.exit('pdftotext failed on ' + name)
    return r.stdout.decode('utf-8', 'replace')

def tables():
    def tsv(head, rows): return '\n'.join('\t'.join('' if x is None else str(x) for x in r) for r in [head] + rows) + '\n'
    h = ['year', 'crowd', 'percent_locked_up_before', 'percent_first_time', 'who', 'source_file', 'place']
    f = lambda c: [c[0], {'sent': 'sent to prison', 'inside': 'inside on one day'}[c[1]], c[2], round(100 - c[2], 1), *c[3:]]
    return {'locked_up_before_1923_2016.tsv': tsv(h, [f(c) for c in COUNTS]), 'federal_prisons_known_before_1895_1984.tsv': tsv(['year', 'percent_with_known_prior_commitments', 'note'], [[y, p, FED_NOTE.get(y, '')] for y, p in FEDERAL]),
            'other_counts_not_on_the_card.tsv': tsv(['year', 'who', 'percent', 'what', 'source_file', 'place'], [list(o) for o in OTHER])}

# ---------- the second counts ----------
def second():
    rows = []; v = {(c[0], c[1]): c[2] for c in COUNTS}
    def add(what, a, b, tol):
        ok = abs(a - b) <= tol; rows.append(('OK  ' if ok else 'FAIL', what, a, b)); return ok
    def seen(what, name, page, pattern):
        ok = re.search(pattern, pdf(name, page), re.S) is not None; rows.append(('OK  ' if ok else 'FAIL', what, 'read by eye', 'found in the text layer' if ok else 'NOT FOUND')); return ok
    ok = add('1923: card / once + twice + three times or more', v[1923, 'sent'], round(31.2 + 10.5 + 8.8, 1), .05)
    ok &= add('1923: card / Cahalan table 3-29 (rounded)', v[1923, 'sent'], 51, .5)
    ok &= add('1923: twice or more, added / printed in the text of page 279', round(10.5 + 8.8, 1), 19.3, .05)
    ok &= add('1926: Cahalan / the book of 1930, page 283', v[1926, 'sent'], 44.4, .5)
    ok &= add('1926: only jails + prisons or reformatories', round(14.5 + 29.9, 1), 44.4, .05)
    for y, m, w in ((1926, 45, 32), (1927, 44, 25), (1928, 57, 53), (1929, 61, 42), (1930, 56, 33), (1936, 58, 34)):
        inside = min(m, w) <= v[y, 'sent'] <= max(m, w); rows.append(('OK  ' if inside else 'FAIL', f'{y}: total lies between women and men', v[y, 'sent'], f'{w} to {m}')); ok &= inside
    ok &= add('1979, sent: 94,134 of 153,465 men', v[1979, 'sent'], round(9413400 / 153465, 1), .05)
    ok &= add('1974: printed 64 / own report, 122,135 of 187,487', v[1974, 'inside'], round(12213500 / 187487, 1), 1.2)
    ok &= add('1979, inside: 175,473 of 274,564', v[1979, 'inside'], round(17547300 / 274564, 1), .05)
    ok &= add('1986: 100 less none / juvenile only + adult only + both', v[1986, 'inside'], round(6.5 + 36.9 + 18.5, 1), .05)
    ok &= add('1991: 100 less none / juvenile only + adult only + both', v[1991, 'inside'], round(4.1 + 39.6 + 15.9, 1), .05)
    t = pdf('survey_2004_ncj222984.pdf', 22); g = [int(re.search(p + r'\s+([\d,]+)', t).group(1).replace(',', '')) for p in (r'\n\s+0', r'\n\s+1', r'\n\s+2-4', r'\n\s+5-9', r'\n\s+10 or more')]
    ok &= add('2004: groups 1, 2-4, 5-9, 10 or more over all five groups', v[2004, 'inside'], round(100 * sum(g[1:]) / sum(g), 1), .05)
    t = pdf('survey_2016_ncj255037.pdf', 10); t = t[t.index('Number of prior incarcerations'):]
    g = [float(re.findall(r'[\d.]+', re.search(p + r'\s+([^\n]+)', t).group(1).replace('%', ''))[3]) for p in (r'\n\s*0', r'\n\s*1', r'\n\s*2.4', r'\n\s*5.9', r'\n\s*10 or more')]
    ok &= add('2016: groups 1, 2-4, 5-9, 10 or more added', v[2016, 'inside'], round(sum(g[1:]), 1), .05)
    ok &= add('2016: 100 less none', v[2016, 'inside'], round(100 - g[0], 1), .05)
    ok &= seen('1979, inside: 175,473 and 63.9', 'survey_1979_ncj80697.pdf', None, r'175,473.*63\.9')
    ok &= seen('1974: the same in 1979 as in 1974, 64 percent', 'survey_1979_ncj80697.pdf', None, r'1979 as in 1974, specifically 64')
    ok &= seen('1979, sent: 61.3 percent', 'admitted_1979_ncj96501.pdf', None, r'61\.3% of male State prison admittees')
    ok &= seen('1991: none 40.4', 'survey_1991_ncj145864.pdf', None, r'Incarceration\s+(?:[^\n]*\n)?[^\n]*None\s+61\.8%\s+40\.4%')
    ok &= add('New York 2021: 7,996 + 12,721 of 34,405', 60.2, round(100 * (7996 + 12721) / 34405, 1), .05)
    ok &= add('1890: 18,763 men + 2,991 women of 82,329', 26.4, round(100 * (18763 + 2991) / 82329, 1), .05)
    ok &= add('1923: lowest share if every unknown was a first-timer', 37, round(50.5 * 14018 / 19083, 1), .5)
    ok &= add('1923: highest share if no unknown was a first-timer', 64, round((50.5 * 14018 + 100 * (19083 - 14018)) / 19083, 1), .5)
    ok &= add('1923: percent with a known past, 14,018 of 19,083', 73, round(1401800 / 19083, 1), .5)
    ok &= seen('1940: about 60 percent of those released', 'cahalan_1986_ncj102529_extract.txt', None, r'about 60 percent in 1940')
    ok &= seen('1960: 49 percent of felony prisoners', 'prisoners_1960_ncj356.pdf', 56, r'49 percent of the felony pris')
    ok &= seen('2016: the report\'s own warning on older years, page 26', 'survey_2016_ncj255037.pdf', 26, r'Comparisons across surveys')
    ok &= add('counts under half', len([c for c in COUNTS if c[2] < 50]), 4, 0); ok &= add('people sent', len([c for c in COUNTS if c[1] == 'sent']), 14, 0)
    half = [c for c in COUNTS if c[2] > 50]
    ok &= add('counts above half', len(half), 16, 0); ok &= add('all counts', len(COUNTS), 20, 0)
    ok &= add('lowest count', min(c[2] for c in COUNTS), 43, 0); ok &= add('highest count', max(c[2] for c in COUNTS), 79.2, 0)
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
    def save(s):
        s.im.save(os.path.join(ROOT, 'CARD.png'), dpi=(300, 300))

NOTE = {(1937, 'sent'): 'men only', (1938, 'sent'): 'men only', (1979, 'sent'): 'men only, estimate'}
FOOT = ('Sources: Census Bureau (1923 to 1938) and Bureau of Justice Statistics. Locked up: jail, prison or youth institution. '
        '1923: those whose past was known. *2016: new questions, not comparable with older years.')

def card():
    c = Card(3740, 'Before prison, 1923 to 2016')
    size = 240                                # the largest headline that fits on two lines
    while len(c.wrap(TITLE, serif(size), W - 2 * M)) > 2: size -= 2
    c.y += 22
    c.para(TITLE, serif(size), INK, int(size * 1.08))
    c.y += 26
    c.para('Percent of prisoners, official U.S. counts', sans(90), INK2, 112)
    y = c.y + 16; f = sans(80, 600); x = M
    for fill, t in ((INK, 'locked up before'), (ACC, 'first time')):
        c.d.rectangle((x, y + 10, x + 72, y + 82), fill=fill); c.text((x + 96, y), t, f, INK); x += 96 + c.d.textlength(t, font=f) + 100
    y += 142; x0, x1 = M + 270, W - M; bw = x1 - x0; bar, pitch = 82, 95; last = None
    for yr, crowd, p, *_ in COUNTS:
        if crowd != last:
            y += 0 if last is None else 26
            c.text((M, y), {'sent': 'Being sent to prison', 'inside': 'Inside state prison on one day'}[crowd], sans(86, 600), INK)
            xh = x0 + bw / 2; c.text((xh, y + 88), 'half', sans(74, 600), INK2, 'ms'); c.d.rectangle((xh - 3, y + 98, xh + 3, y + 118), fill=INK2)
            y += 122; last = crowd
        if (yr, crowd) == (1979, 'sent'):
            c.text((x0, y + bar / 2), '1939 to 1973: no count that asks the same', sans(72), MUTED, 'lm'); y += pitch
        big = yr == 1923; h = 150 if big else bar; xa = x0 + bw * p / 100; mid = y + h / 2
        c.text((M, mid), str(yr), sans(98 if big else 76, 700 if big else 600), INK if big else INK2, 'lm')
        c.d.rectangle((x0, y, xa - 4, y + h), fill=INK); c.d.rectangle((xa + 2, y, x1, y + h), fill=ACC)
        c.text((x0 + 36, mid), '50.5%' if big else pct(p) + ('*' if yr == 2016 else ''), sans(118 if big else 74, 700), PAPER, 'lm')
        if big: c.text((x1 - 36, mid), '49.5%', sans(98, 600), '#ffffff', 'rm')
        if (yr, crowd) in NOTE: c.text((x1 - 36, mid - 5), NOTE[yr, crowd], sans(70, 600), '#ffffff', 'rm')
        y += h + pitch - bar
    c.foot(FOOT)
    top = c.h - 85 - 92 * len(c.wrap(FOOT, sans(70), W - 2 * M)) - 38
    print('headline size', size, '; last bar ends', y, '; foot line', top)
    assert y + 20 <= top, 'the bars run into the foot'
    c.save()

def main():
    ok, rows = second(); t = tables()
    if '--check' in sys.argv:
        for name, body in t.items():
            same = os.path.exists(os.path.join(TAB, name)) and open(os.path.join(TAB, name), encoding='utf8').read() == body
            print('OK  ' if same else 'FAIL', 'table made again from the source:', name); ok &= same
        page, alt = (open(os.path.join(ROOT, n), encoding='utf8').read() for n in ('README.md', 'ALT.txt'))
        for crowd, start, name in (('sent', 'People being sent', 'README.md'), ('inside', 'People inside', 'README.md'), ('sent', 'Being sent', 'ALT.txt'), ('inside', 'Inside state', 'ALT.txt')):
            text = page if name == 'README.md' else alt
            body = text[text.index('## ' + start if text is page else start):]
            body = body[3:].split('\n## ')[0] if text is page else body.split('\n')[0]
            want = [(str(c[0]), '50.5%' if c[2] == 50.5 else pct(c[2])) for c in COUNTS if c[1] == crowd]
            got = re.findall(r'\| (\d{4}) \| ([\d.]+%)' if text is page else r'(\d{4}), ([\d.]+%)', body)
            print('OK  ' if got == want else 'FAIL', f'{len(want)} numbers in {name} are those of the card:', start); ok &= got == want
        for r in rows: print(*r, sep=' | ')
        print('ALL CHECKS PASSED' if ok else 'A CHECK FAILED'); return 0 if ok else 1
    if not ok:
        for r in rows: print(*r, sep=' | ')
        return 1
    os.makedirs(TAB, exist_ok=True)
    for name, body in t.items():
        open(os.path.join(TAB, name), 'w', encoding='utf8').write(body)
    open(os.path.join(TAB, 'second_count.tsv'), 'w', encoding='utf8').write('result\twhat\tfirst_way\tsecond_way\n' + ''.join('\t'.join(str(x).strip() for x in r) + '\n' for r in rows))
    card(); print('tables and card written'); return 0

if __name__ == '__main__':
    sys.exit(main())
