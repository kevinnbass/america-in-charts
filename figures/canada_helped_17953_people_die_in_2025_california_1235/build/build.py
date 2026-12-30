#!/usr/bin/env python3
"""Assisted deaths in Canada and California: makes the tables and the card from the saved source files.

  python3 -I build.py            writes ../tables/*.tsv and ../CARD.png
  python3 -I build.py --check    makes the tables again in memory, compares them with the files, runs the second counts,
                                 looks for the numbers in README.md, ALT.txt and LIMITS.md

Needs: Python 3, Pillow, pdftotext (poppler). Reads only ../sources."""
import csv, hashlib, html, io, os, re, subprocess, sys, zipfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC, TAB = (os.path.join(ROOT, d) for d in ('sources', 'tables'))
YEARS = range(2016, 2026)

# ---------- reading the sources ----------
def page(name):
    t = open(os.path.join(SRC, name), encoding='utf8').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'</t[dh]>', ' | ', t)))
    return re.sub(r'\s+', ' ', t)

def pdf(name):
    r = subprocess.run(['pdftotext', '-layout', os.path.join(SRC, name), '-'], capture_output=True)
    if r.returncode: sys.exit('pdftotext failed on ' + name)
    return re.sub(r'\s+', ' ', r.stdout.decode('utf8', 'replace'))

def find(pattern, text, what):
    m = re.search(pattern, text, re.S)
    if not m: sys.exit('NOT FOUND in the source: ' + what)
    return m

def n(s): return int(s.replace(',', ''))

def rows(name):
    with zipfile.ZipFile(os.path.join(SRC, name)) as z:
        inner = [x for x in z.namelist() if x.endswith('.csv') and 'Meta' not in x][0]
        yield from csv.DictReader(io.TextIOWrapper(z.open(inner), encoding='utf-8-sig'))

R7, R6, R3 = page('r7_2025.html'), page('r6_2024.html'), page('r3_2021.html')
CA25, CA24 = pdf('ca_2025.pdf'), pdf('ca_2024.pdf')
PROV = {'N.L.': 'Newfoundland and Labrador', 'P.E.I.': 'Prince Edward Island', 'N.S.': 'Nova Scotia', 'N.B.': 'New Brunswick', 'Que.': 'Quebec',
        'Ont.': 'Ontario', 'Man.': 'Manitoba', 'Sask.': 'Saskatchewan', 'Alta.': 'Alberta', 'B.C.': 'British Columbia'}

def canada():
    """assisted deaths: 2016 to 2018 from the third report, 2019 to 2025 from the seventh (figure 2.2a, revised)"""
    m = find(r'number of reported MAID deaths for each year.*?2016 \| ([\d,]+) \| 2017 \| ([\d,]+) \| 2018 \| ([\d,]+)', R3, 'third report, chart 3.1')
    out = dict(zip((2016, 2017, 2018), map(n, m.groups())))
    part = find(r'Figure 2\.2a: Text description(.*?)Explanatory note', R7, 'seventh report, figure 2.2a')[1]
    for y in range(2019, 2026):
        out[y] = n(find(rf'{y} \| [\d,]+ \| (?:NA|[\d,]+) \| ([\d,]+) \|', part, f'figure 2.2a, {y}')[1])
    return out

# California, 2025 report, figure 1. The figure is a picture: typed in by eye, held against the report's own totals in second()
CALIF = {2016: 151, 2017: 409, 2018: 431, 2019: 504, 2020: 497, 2021: 536, 2022: 899, 2023: 983, 2024: 1113, 2025: 1235}

def deaths():
    """all deaths in Canada: Statistics Canada 13-10-0708 to 2024; 2025 is what is left of Health Canada's ten-year total"""
    out, prov = {}, {}
    for r in rows('sc_13100708.zip'):
        if r['Month of death'].startswith('Total') and r['Characteristics'] == 'Number of deaths' and r['VALUE']:
            place = r['GEO'].split(',')[0]
            if place == 'Canada' and int(r['REF_DATE']) >= 2016: out[int(r['REF_DATE'])] = int(r['VALUE'])
            if r['REF_DATE'] == '2024': prov[place] = int(r['VALUE'])
    ten = n(find(r'between 2016 and 2025, an estimated total of ([\d,]+) people died', R7, 'ten-year deaths')[1])
    assert sorted(out) == list(range(2016, 2025)), sorted(out)
    out[2025] = ten - sum(out.values())
    return out, prov

def calif_deaths():
    return {2025: n(find(r'based on (282,243)', CA25, 'California deaths 2025')[1]), 2024: n(find(r'based on (283,824)', CA24, 'California deaths 2024')[1])}

def province_counts(text, year):
    part = find(rf'Table C\.1: Outcomes of MAID requests reported in {year}, by province and territory(?! \|? ?Table)(.*?)Table C\.2', text[text.rfind(f'Table C.1: Outcomes of MAID requests reported in {year}'):], f'table C.1, {year}')[1]
    return {name: n(find(re.escape(k) + r' \| ([\d,]+) \|', part, f'{name} {year}')[1]) for k, name in PROV.items()}

def places():
    d = deaths()[1]; c = province_counts(R6, 2024); out = [(p, 'Canada', c[p], d[p]) for p in c]
    out.append(('Netherlands', 'elsewhere', 9958, None)); out.append(('California', 'elsewhere', CALIF[2024], calif_deaths()[2024]))
    out.append(('All of Canada', 'Canada', canada()[2024], deaths()[0][2024]))
    nl = float(find(r'lichte stijging ten opzichte van 2024 \((\d,\d\d)%\)', pdf('nl_2025_letter.pdf'), 'Dutch share 2024')[1].replace(',', '.'))
    out = [(p, w, a, b, round(100 * a / b, 4) if b else nl) for p, w, a, b in out]
    return sorted(out, key=lambda x: -x[4])

def one_in(p):
    return round(p[3] / p[2]) if p[3] else round(100 / p[4])

def tables():
    ca, (dt, _), cd = canada(), deaths(), calif_deaths()
    def tsv(head, body): return '\n'.join('\t'.join('' if x is None else str(x) for x in r) for r in [head] + body) + '\n'
    return {
        'canada_california_2016_2025.tsv': tsv(['year', 'canada_assisted_deaths', 'canada_all_deaths', 'canada_percent', 'california_assisted_deaths', 'california_all_deaths', 'california_percent'],
            [[y, ca[y], dt[y], round(100 * ca[y] / dt[y], 2), CALIF[y], cd.get(y), round(100 * CALIF[y] / cd[y], 2) if y in cd else None] for y in YEARS]),
        'places_2024.tsv': tsv(['place', 'where', 'assisted_deaths_2024', 'all_deaths_2024', 'percent', 'one_in'], [[*p[:4], round(p[4], 2), one_in(p)] for p in places()]),
    }

# ---------- the second counts ----------
def second():
    rows_, ca, (dt, dp), cd = [], canada(), deaths(), calif_deaths(); ok = True
    def add(what, a, b, tol=0):
        nonlocal ok
        good = abs(a - b) <= tol; ok &= good; rows_.append(('OK' if good else 'FAIL', what, a, b))
    def note(what, a, b=''): rows_.append(('NOTE', what, a, b))
    add('Canada, ten years: our years added / total printed in the seventh report', sum(ca.values()), n(find(r'there have been ([\d,]+) MAID provisions', R7, 'ten-year total')[1]))
    add('Canada 2025: provinces of table C.1 plus Yukon 24 and N.W.T. 8 / printed total', sum(province_counts(R7, 2025).values()) + 24 + 8, ca[2025])
    add('Canada 2025: the two tracks added / printed total', 17146 + 807, ca[2025])
    find(r'Track 1: 17,146 \(95\.5%\) Track 2: 807 \(4\.5%\)', R7, 'the two tracks')
    add('Canada 2025, percent of deaths: ours / printed', round(100 * ca[2025] / dt[2025], 1), float(find(r'In 2025, an estimated ([\d.]+)% of people in Canada who died received MAID', R7, '5.5%')[1]))
    w = nweeks = 0
    for r in rows('sc_13100768.zip'):
        a = [v for k, v in r.items() if k.startswith('Age')][0]; s = r.get('Sex') or r.get('Gender')
        if r['GEO'].startswith('Canada') and 'all ages' in a and s.startswith(('Both', 'Total')) and r['REF_DATE'][:4] == '2025' and r['VALUE']: w += float(r['VALUE']); nweeks += 1
    add('all deaths in Canada 2025: ten-year total less nine years / 52 weeks of table 13-10-0768 times 365 by 364', dt[2025], round(w * 365 / (7 * nweeks)), 700)
    add('California, ten years: figure 1 added / total printed', sum(CALIF.values()), n(find(r'([\d,]+) individuals, or 66\.2 percent, have died from ingesting', CA25, 'California total')[1]))
    add('California 2025: figure 1 / text', CALIF[2025], n(find(r'In 2025, ([\d,]+) individuals6? ?died from ingestion', CA25, '1,235')[1]))
    add('California 2025, percent: ours / printed', round(100 * CALIF[2025] / cd[2025], 3), float(find(r'or (0\.438) percent', CA25, '0.438')[1]))
    add('California 2024: figure 1 / age groups of table 1 added', CALIF[2024], 86 + 189 + 326 + 314 + 198)
    pop = {}
    for r in rows('sc_17100005.zip'):
        if r['GEO'] == 'Canada' and r['Age group'] == 'All ages' and r['REF_DATE'] == '2025' and str(r.get('Gender') or r.get('Sex')).startswith(('Total', 'Both')): pop['Canada'] = int(r['VALUE'])
    for r in csv.DictReader(open(os.path.join(SRC, 'census_states_2025.csv'), encoding='latin1')):
        if r['NAME'] == 'California': pop['California'] = int(r['POPESTIMATE2025'])
    note('people, July 1, 2025: Canada, California', pop['Canada'], pop['California'])
    note('times as many, 2025: by number; by share of deaths', round(ca[2025] / CALIF[2025], 2), round(ca[2025] / dt[2025] / (CALIF[2025] / cd[2025]), 2))
    note('times as many, 2025: per head; without the people whose death was not near', round(ca[2025] / pop['Canada'] / (CALIF[2025] / pop['California']), 2), round(17146 / CALIF[2025], 2))
    note('times as many, ten years', round(sum(ca.values()) / sum(CALIF.values()), 2))
    note('one death in, 2025: Canada, California', round(dt[2025] / ca[2025], 1), round(cd[2025] / CALIF[2025], 1))
    note('one death in, 2024: Quebec, California', *(one_in(next(p for p in places() if p[0] == q)) for q in ('Quebec', 'California')))
    note('felt a burden, both tracks weighted, percent', round((51.2 * 17146 + 58.1 * 807) / 17953, 1))
    find(r'Perceived burden on family, friends or caregivers \| 51\.2 \| 58\.1 \| Isolation or loneliness \| 21\.3 \| 44\.9', R7, 'burden and loneliness')
    find(r'MAID was self-administered in fewer than five instances', R7, 'fewer than five')
    find(r'median number of days between the MAID request and MAID provision was 16 days for people who received MAID under Track 1', R7, '16 days')
    find(r'terminally ill adults living in California to obtain and self-administer', CA25, 'California law')
    find(r'self-administration of MAID is permitted in all provinces and territories in Canada \(except for Quebec\)', R7, 'by their own hand, Canada')
    find(r'it means that they are close to death', R7, 'close to death')
    find(r'more than one source of suffering', R7, 'several sources of suffering')
    find(r'The 2025 total of 17,926 MAID provisions is directly comparable to the 16,499', R7, 'appendix B, 17,926')
    find(r'2016 \| - \| - \| 24 \| 9 \| 494 \|', R3, 'Quebec 2016, 494')
    find(r'Data for the rest of Canada begins June 17, 2016', R3, 'June 17')
    find(r'became effective on June 9, 2016', CA25, 'June 9')
    find(r'an estimated 1\.0% of total deaths in Oregon', pdf('or_2025.pdf'), 'Oregon 1.0%')
    find(r'5,97% van het totaal', pdf('nl_2025_letter.pdf'), 'Dutch share 2025')
    find(r'Of the 1,839 individuals who were prescribed', CA25, '1,839 prescribed')
    find(r'ASSENTED TO March 17, 2021', page('bill_c7.html'), 'Bill C-7'); find(r'ASSENTED TO June 17, 2016', page('bill_c14.html'), 'Bill C-14')
    note('times as many if all 380 unknown cases in California were assisted deaths', round(ca[2025] / (CALIF[2025] + 380), 2))
    add('Canada rises in every year: rises counted / steps', sum(ca[y] > ca[y - 1] for y in range(2017, 2026)), 9)
    lo = min(p[4] for p in places() if p[1] == 'Canada'); note('lowest province against California, 2024, percent', round(lo, 2), round(places()[-1][4], 2)); ok &= places()[-1][0] == 'California'
    return ok, rows_

# ---------- the look: one table for colours and type ----------
PAPER, INK, INK2, MUTED, LINE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
CANADA, CALIFORNIA = '#275a82', '#4a4843'
W, H, M = 3000, 3740, 135
def serif(size, wt=650):
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'newsreader.woff2'), size); f.set_variation_by_axes([wt, 72]); return f
def sans(size, wt=400):
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'inter.woff2'), size); f.set_variation_by_axes([32 if size > 90 else 20, wt]); return f

class Card:
    def __init__(s, h, kicker):
        s.im = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.im); s.h = h; s.boxes = []; x = M
        for c in kicker.upper():
            f = sans(70, 600); s.d.text((x, 105), c, font=f, fill=MUTED); x += s.d.textlength(c, font=f) + 9
        s.d.rectangle((M, 212, W - M, 215), fill=LINE); s.y = 284
    def wrap(s, text, f, width):
        out, cur = [], ''
        for w in text.split():
            t = (cur + ' ' + w).strip()
            if s.d.textlength(t, font=f) > width and cur: out.append(cur); cur = w
            else: cur = t
        return out + [cur]
    def para(s, lines, f, fill, lh):
        for l in (lines if isinstance(lines, list) else s.wrap(lines, f, W - 2 * M)): s.text((M, s.y), l, f, fill); s.y += lh
    def text(s, xy, t, f, fill, anchor='la'):
        b = s.d.textbbox(xy, t, font=f, anchor=anchor)
        assert b[0] >= M - 6 and b[2] <= W - M + 6 and b[3] <= s.h - 30, ('text runs off the card', t, b)
        for o, u in s.boxes: assert b[2] + 8 <= o[0] or o[2] + 8 <= b[0] or b[3] <= o[1] or o[3] <= b[1], ('texts touch', t, u)
        s.boxes.append((b, t)); s.d.text(xy, t, font=f, fill=fill, anchor=anchor)
    def foot(s, text):
        f = sans(70); lines = s.wrap(text, f, W - 2 * M); y = s.h - 85 - 92 * len(lines); s.d.rectangle((M, y - 38, W - M, y - 35), fill=LINE)
        s.foot_y = y - 38
        for l in lines: s.text((M, y), l, f, MUTED); y += 92
    def save(s, name):
        s.im.save(os.path.join(ROOT, name), dpi=(300, 300))

def card():
    ca = canada(); c = Card(H, 'Assisted deaths, 2016 to 2025')
    c.para([f'Canada helped {ca[2025]:,}', 'people die in 2025.', f'California helped {CALIF[2025]:,}.'], serif(228), INK, 240); c.y += 34
    c.para(['Legal across Canada and in California since June 2016.', 'About 40 million people live in each.'], sans(92), INK2, 122)
    c.foot('Sources: Health Canada, annual reports on medical assistance in dying, December 2026 and July 2022. California Department of Public Health, End of Life Option Act report, July 2026. '
           '2016 is a part year: Quebec from Dec. 10, 2015, the rest of Canada from June 17, California from June 9.')
    base, top = c.foot_y - 170, c.y + 290; scale = (base - top) / ca[2025]; step = (W - 2 * M - 230) / 10; bw = 116
    for i, y in enumerate(YEARS):
        x = M + i * step
        c.d.rectangle((x, base - ca[y] * scale, x + bw, base), fill=CANADA); c.d.rectangle((x + bw + 6, base - CALIF[y] * scale, x + 2 * bw + 6, base), fill=CALIFORNIA)
        c.text((x + bw + 3, base + 26), str(y), sans(84, 600), INK, 'ma')
    c.d.rectangle((M, base, W - M, base + 4), fill=INK)
    x = M + 9 * step
    c.text((W - M, base - ca[2025] * scale - 72), f'{ca[2025]:,}', serif(200), CANADA, 'rs')
    c.text((x + 2 * bw + 6 + 26, base - 32), f'{CALIF[2025]:,}', sans(84, 700), CALIFORNIA, 'ls')
    c.text((M, base - ca[2016] * scale - 22), f'{ca[2016]:,}', sans(76, 600), CANADA, 'ls')
    for k, (name, tot, col) in enumerate((('Canada', sum(ca.values()), CANADA), ('California', sum(CALIF.values()), CALIFORNIA))):
        yy = top + 90 + k * 366
        c.text((M, yy), name, serif(190), col, 'ls'); c.text((M, yy + 112), f'{tot:,} in ten years', sans(92, 600), col, 'ls')
    c.save('CARD.png')

def prose():
    """the numbers a reader meets, worked out here and looked for in the words of the page"""
    ca, (dt, _), cd = canada(), deaths(), calif_deaths(); out = []
    readme, alt, limits = (open(os.path.join(ROOT, f), encoding='utf8').read() for f in ('README.md', 'ALT.txt', 'LIMITS.md'))
    for y in YEARS:
        prov = ' (provisional)' if y == 2025 else ''
        out.append((f'README row {y}', f'| {y} | {ca[y]:,} | {100 * ca[y] / dt[y]:.2f}%{prov} | {CALIF[y]:,} | ' + (f'{100 * CALIF[y] / cd[y]:.2f}% |' if y in cd else '|') in readme))
        out.append((f'ALT row {y}', f'{y}: Canada {ca[y]:,}, California {CALIF[y]:,}.' in alt))
    for p in places(): out.append(('README row ' + p[0], f'| {p[0]} | {p[2]:,} | ' + (f'{p[3]:,} | ' if p[3] else '| ') + f'{p[4]:.2f}% |' in readme))
    ten = [f'{sum(d.values()):,}' for d in (ca, CALIF)]
    out.append(('README and ALT, ten years', all(t in readme and t in alt for t in ten)))
    out.append(('README, one death in', f'1 death in {round(dt[2025] / ca[2025])}' in readme and f'1 in {round(cd[2025] / CALIF[2025])}' in readme))
    out.append(('README, times as many', f'{17146 / CALIF[2025]:.1f} times' in readme and f'{ca[2025] / (CALIF[2025] + 380):.1f} times' in readme))
    out.append(('LIMITS, all deaths 2025', f'{dt[2025]:,}' in limits and '17,926' in limits and '1.0%' in limits))
    return out

def files():
    out = []
    for r in csv.DictReader(open(os.path.join(ROOT, 'sources.tsv'), encoding='utf8'), delimiter='\t'):
        out.append(('checksum ' + r['file'], hashlib.sha256(open(os.path.join(SRC, r['file']), 'rb').read()).hexdigest() == r['sha256']))
    return out

def count_file(rs):
    return 'result\twhat\tfirst_way\tsecond_way\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rs)

def main():
    ok, rs = second(); t = tables()
    if '--check' in sys.argv:
        for name, body in t.items():
            f = os.path.join(TAB, name); same = os.path.exists(f) and open(f, encoding='utf8').read() == body
            print('OK  ' if same else 'FAIL', 'table made again from the source:', name); ok &= same
        for r in rs: print(*r, sep=' | ')
        for what, good in prose() + files(): print('OK  ' if good else 'FAIL', what); ok &= good
        f = os.path.join(TAB, 'second_count.tsv'); same = open(f, encoding='utf8').read() == count_file(rs)
        print('OK  ' if same else 'FAIL', 'table made again: second_count.tsv'); ok &= same
        print('ALL CHECKS PASSED' if ok else 'A CHECK FAILED'); return 0 if ok else 1
    if not ok:
        for r in rs: print(*r, sep=' | ')
        return 1
    os.makedirs(TAB, exist_ok=True)
    for name, body in t.items(): open(os.path.join(TAB, name), 'w', encoding='utf8').write(body)
    open(os.path.join(TAB, 'second_count.tsv'), 'w', encoding='utf8').write(count_file(rs))
    card(); print('tables and card written'); return 0

if __name__ == '__main__': sys.exit(main())
