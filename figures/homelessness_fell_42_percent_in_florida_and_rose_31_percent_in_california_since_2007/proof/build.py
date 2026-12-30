#!/usr/bin/env python3
"""build.py          makes the tables and the card anew from the saved official files (the card needs Pillow)
build.py --check  counts every number of the post and of the card again and compares; controls with a wrong number must fail
Reads sources/: HUD's workbook, two Census files, and the reports as saved. Only the standard library is needed for the check; with Pillow it draws the card again, too."""
import csv, hashlib, io, re, shutil, struct, subprocess, sys, zipfile
from pathlib import Path
sys.dont_write_bytecode = True; H = Path(__file__).resolve().parent; S = H / 'sources'; OUT = H.parent / 'out'; sys.path.insert(0, str(H))
NAMES = dict(x.split(':') for x in '''AL:Alabama|AK:Alaska|AZ:Arizona|AR:Arkansas|CA:California|CO:Colorado|CT:Connecticut|DE:Delaware|DC:Washington, D.C.|FL:Florida|GA:Georgia|HI:Hawaii|ID:Idaho|IL:Illinois|IN:Indiana|IA:Iowa|KS:Kansas|KY:Kentucky|LA:Louisiana|ME:Maine|MD:Maryland|MA:Massachusetts|MI:Michigan|MN:Minnesota|MS:Mississippi|MO:Missouri|MT:Montana|NE:Nebraska|NV:Nevada|NH:New Hampshire|NJ:New Jersey|NM:New Mexico|NY:New York|NC:North Carolina|ND:North Dakota|OH:Ohio|OK:Oklahoma|OR:Oregon|PA:Pennsylvania|RI:Rhode Island|SC:South Carolina|SD:South Dakota|TN:Tennessee|TX:Texas|UT:Utah|VT:Vermont|VA:Virginia|WA:Washington|WV:West Virginia|WI:Wisconsin|WY:Wyoming'''.split('|'))
assert len(NAMES) == 51

# HUD's workbook (.xlsb: records of a type, a length and the bytes), one sheet a year
def records(b):
    i = 0
    while i < len(b):
        t = b[i]; i += 1
        if t & 128: t = (t & 127) | (b[i] & 127) << 7; i += 1
        n = s = 0
        while True:
            c = b[i]; i += 1; n |= (c & 127) << s; s += 7
            if not c & 128: break
        yield t, b[i:i + n]; i += n
def wide(d, o): n = struct.unpack_from('<I', d, o)[0]; return d[o + 4:o + 4 + 2 * n].decode('utf-16le'), o + 4 + 2 * n
def packed(v): x = struct.unpack('<i', struct.pack('<I', v))[0] >> 2 if v & 2 else struct.unpack('<d', bytes(4) + struct.pack('<I', v & 0xfffffffc))[0]; return x / 100 if v & 1 else x
def hud():
    z = zipfile.ZipFile(S / 'pit-2007-2025.xlsb'); words = [wide(d, 1)[0] for t, d in records(z.read('xl/sharedStrings.bin')) if t == 19]
    rel = {re.search(r'Id="([^"]+)"', m)[1]: re.search(r'Target="([^"]+)"', m)[1] for m in re.findall(r'<Relationship [^>]+>', z.read('xl/_rels/workbook.bin.rels').decode())}; P = {}
    for t, d in records(z.read('xl/workbook.bin')):
        if t != 156: continue
        r, o = wide(d, 8); year = wide(d, o)[0]
        if not re.fullmatch(r'20\d\d', year): continue
        rows, n = {}, None
        for t2, c in records(z.read('xl/' + rel[r].lstrip('/').removeprefix('xl/'))):
            if t2 == 0: n = struct.unpack_from('<I', c)[0]
            elif t2 in (2, 5, 6, 7, 8, 9): rows.setdefault(n, {})[struct.unpack_from('<I', c)[0]] = packed(struct.unpack_from('<I', c, 8)[0]) if t2 == 2 else struct.unpack_from('<d', c, 8)[0] if t2 in (5, 9) else words[struct.unpack_from('<I', c, 8)[0]] if t2 == 7 else wide(c, 8)[0]
        h = next(k for k, v in rows.items() if 'State' in v.values()); col = {str(v).strip(): c for c, v in reversed(rows[h].items())}
        cols = [col[k] for k in ('Overall Homeless', 'Sheltered Total Homeless', 'Unsheltered Homeless')]
        for k, v in rows.items():
            s = str(v.get(0, '')).strip()
            if k > h and (s in NAMES or s == 'Total' or re.fullmatch('[A-Z]{2}', s)) and isinstance(v.get(cols[0]), (int, float)): P[s, int(year)] = tuple(int(v[c]) for c in cols)
    return P
P = hud(); N = lambda s, y: P[s, y][0]; YEARS = [y for y in range(2007, 2026) if y != 2021]; ch = lambda s, a, b: 100 * (N(s, b) / N(s, a) - 1)

# rents: 2007 is one file a state, the 169th cell of the first record (the place is in the Census Bureau's own list); 2025 is one file for all places
def rent07(name): z = zipfile.ZipFile(S / name); return int(z.read(next(n for n in z.namelist() if '/e2007' in n)).decode().split('\n')[0].split(',')[168])
R25 = {l.split('|')[0]: int(l.split('|')[1]) for l in (S / 'acsdt1y2025-b25064.dat').read_text().splitlines() if l.startswith('0400000US')}
RENT = {'CA': (rent07('acs07_ca_133.zip'), R25['0400000US06']), 'FL': (rent07('acs07_fl_133.zip'), R25['0400000US12'])}

# the reports: each number out of the sentence that prints it
flat = lambda t: re.sub(r'\s+', ' ', t.translate({0x2019: "'", 0x2018: "'", 0x201c: '"', 0x201d: '"', 0x2011: '-', 0x2013: '-'}))
rd = lambda n: flat((S / n).read_text(encoding='utf-8'))
AUD, LAO, BILL, FLA, COC = (rd(n) for n in ('auditor_2023-102-1_passages.txt', 'lao_5199_passages.txt', 'fl_hb1365_passages.txt', 'fl_council_2026.txt', 'hud_coc_2024_by_state.txt')); num = lambda s: int(s.replace(',', ''))
def one(p, t): m = re.search(p, t); assert m, f'not in the paper: {p}'; return m
r07, r25 = map(num, one(r'increased from ([\d,]+) in 2007 to an estimated ([\d,]+) in 2025', FLA).groups())
GRANT = {'FL': num(one(r'The Challenge Grant provides \$([\d,]+) in state funding for FY 2026-27', FLA)[1]), 'CA': 10**6 * int(one(r'bringing total funding for the seventh round to \$(\d+) million', LAO)[1])}
FED = {'CA': num(one(r'California \$([\d,]+)', COC)[1]), 'FL': num(one(r'Florida \$([\d,]+)', COC)[1])}
BILLION = int(one(r"the State allocated nearly \$(\d+) billion for homelessness and housing during the last five fiscal years, or from 2018-19 through 2022-23", AUD)[1]); one('Published: April 9, 2024', AUD)
QUOTE = one("has not consistently tracked and evaluated the State's efforts to prevent and end homelessness", AUD)[0]; one('Prohibits counties & municipalities from authorizing or otherwise allowing public camping or sleeping on public property', BILL); one('Effective Date: October 1, 2024', BILL); one('September 18, 2026', LAO)

def per(m, s): return m / N(s, 2025)
def sentences():
    """every sentence of the post with a number: (the sentence as the numbers make it, the exact numbers, the source)"""
    c, up = '{:,}'.format, max(YEARS, key=lambda y: N('CA', y)); gained = r25 - r07; k = lambda x, r: c(int(round(x / r) * r)); tw = lambda s: RENT[s][1] / RENT[s][0]
    assert abs(gained - 5e6) < .1e6 and all(abs(tw(s) - 2) < .03 for s in RENT) and up == 2024
    H_, A_ = 'HUD workbook', 'State Auditor'
    return [(f"Since 2007, homelessness fell {-ch('FL', 2007, 2025):.0f} percent in Florida.", f"{ch('FL', 2007, 2025):.2f}%", H_),
     (f"In California, it rose {ch('CA', 2007, 2025):.0f} percent [1].", f"{ch('CA', 2007, 2025):.2f}%", H_),
     (f"In 2007, it counted {c(N('FL', 2007))} in Florida. In 2025, it counted {c(N('FL', 2025))}.", f"{N('FL', 2007)}; {N('FL', 2025)}", H_),
     ('Florida gained about five million residents in that time [2].', f'{r07} to {r25}: {gained}', 'Florida Council on Homelessness, section 3.1'),
     (f"In 2007, it counted {c(N('CA', 2007))} homeless people in California. In 2025, it counted {c(N('CA', 2025))}, just {-ch('CA', up, 2025):.0f} percent below the peak of {up} [1].", f"{N('CA', 2007)}; {N('CA', 2025)}; {N('CA', up)} in {up}: {ch('CA', up, 2025):.2f}%", H_),
     (f'From July 2018 to June 2023, the state set aside nearly ${BILLION} billion for homelessness and housing [3].', f'nearly ${BILLION} billion, budget years 2018-19 to 2022-23', A_),
     (f"From January 2018 to January 2023, the number of homeless people in California rose {ch('CA', 2018, 2023):.0f} percent.", f"{N('CA', 2018)} to {N('CA', 2023)}: {ch('CA', 2018, 2023):.2f}%", H_),
     (f"In Florida, it fell {-ch('FL', 2018, 2023):.0f} percent [1].", f"{N('FL', 2018)} to {N('FL', 2023)}: {ch('FL', 2018, 2023):.2f}%", H_),
     (f'In April 2024, California\'s own State Auditor reported that the state council in charge "{QUOTE}" [3].', 'published April 9, 2024', A_),
     ('From 2007 to 2025, the typical rent doubled in California.', f"{RENT['CA'][0]} to {RENT['CA'][1]} dollars: x{tw('CA'):.3f}", 'Census Bureau, table B25064'),
     ('It doubled in Florida, too [4].', f"{RENT['FL'][0]} to {RENT['FL'][1]} dollars: x{tw('FL'):.3f}", 'Census Bureau, table B25064'),
     ('That state law took effect in October 2024 [5].', 'October 1, 2024', 'Florida Senate, House Bill 1365'),
     (f"By January 2019, Florida's count was already down {-ch('FL', 2007, 2019):.0f} percent [1].", f"{N('FL', 2007)} to {N('FL', 2019)}: {ch('FL', 2007, 2019):.2f}%", H_),
     (f"Its main grants for 2024 came to between ${k(min(per(FED[s], s) for s in FED) - 50, 100)} and ${k(max(per(FED[s], s) for s in FED) + 50, 100)} in each [1,6].", f"California {FED['CA']} dollars, {per(FED['CA'], 'CA'):.2f} a person; Florida {FED['FL']} dollars, {per(FED['FL'], 'FL'):.2f} a person", 'HUD, awards by state; HUD workbook'),
     (f"Florida's main state grant for local homeless services is ${GRANT['FL'] / 1e6:.0f} million in the 2026-27 budget year, about ${k(per(GRANT['FL'], 'FL'), 100)} per homeless person [1,2].", f"{GRANT['FL']} dollars, {per(GRANT['FL'], 'FL'):.2f} a person", 'Florida Council on Homelessness, section 3.3; HUD workbook'),
     (f"California's is ${GRANT['CA'] / 1e6:.0f} million, about ${k(per(GRANT['CA'], 'CA'), 100)} per homeless person [1,7].", f"{GRANT['CA']} dollars, {per(GRANT['CA'], 'CA'):.2f} a person", "California Legislative Analyst's Office; HUD workbook"),
     (f"In January 2025, Florida had {k(N('FL', 2007) - N('FL', 2025), 1000)} fewer homeless people than in 2007.", str(N('FL', 2007) - N('FL', 2025)), H_),
     (f"California had {k(N('CA', 2025) - N('CA', 2007), 1000)} more, after setting aside nearly ${BILLION} billion.", str(N('CA', 2025) - N('CA', 2007)), 'HUD workbook; State Auditor'),
     (f"or ${per(GRANT['FL'], 'FL'):.0f} for each person counted in January 2025", 'reference [2]', 'as above'), (f"the Challenge Grant of ${c(GRANT['FL'])}", 'reference [2]', 'as above'),
     (f"${c(RENT['CA'][0])} to ${c(RENT['CA'][1])} a month in California, ${c(RENT['FL'][0])} to ${c(RENT['FL'][1])} in Florida", 'reference [4]', 'as above'),
     (f"${c(FED['CA'])} for California, ${c(FED['FL'])} for Florida, or ${per(FED['CA'], 'CA'):,.0f} and ${per(FED['FL'], 'FL'):,.0f} for each person counted in January 2025", 'reference [6]', 'as above'),
     (f"or ${per(GRANT['CA'], 'CA'):,.0f} for each person counted in January 2025", 'reference [7]', 'as above')]

def tables():
    T = {}
    def put(name, rows): f = io.StringIO(); csv.writer(f, delimiter='\t', lineterminator='\n').writerows(rows); T[name] = f.getvalue()
    A = ('CA', 'FL', 'Total')
    put('california_and_florida_2007_2025.tsv', [['year', 'CA_people', 'FL_people', 'US_people', 'CA_change_pct', 'FL_change_pct', 'US_change_pct']] + [[y] + ([N(s, y) for s in A] + [f'{ch(s, 2007, y):.2f}' for s in A] if y != 2021 else ['no full count'] + [''] * 5) for y in range(2007, 2026)])
    put('every_state_2007_and_2025.tsv', [['state', 'name', 'people_2007', 'people_2025', 'change_pct']] + [[s, NAMES[s], N(s, 2007), N(s, 2025), f'{ch(s, 2007, 2025):.1f}'] for s in sorted(NAMES, key=lambda s: ch(s, 2007, 2025))])
    put('change_to_2025_from_every_year.tsv', [['from_january', 'CA_change_pct', 'FL_change_pct']] + [[y] + [f'{ch(s, y, 2025):.1f}' for s in A[:2]] for y in YEARS[:-1]])
    put('money_and_rent.tsv', [['what', 'California', 'Florida']] + [['median rent with utilities 2007, dollars a month', RENT['CA'][0], RENT['FL'][0]], ['the same in 2025', RENT['CA'][1], RENT['FL'][1]], ['federal homeless grants (Continuum of Care) for 2024, dollars', FED['CA'], FED['FL']], ['the same per person counted in January 2025', f"{per(FED['CA'], 'CA'):.0f}", f"{per(FED['FL'], 'FL'):.0f}"], ['the same per person counted in January 2024', f"{FED['CA'] / N('CA', 2024):.0f}", f"{FED['FL'] / N('FL', 2024):.0f}"], ['main state homeless grant for 2026-27, dollars', GRANT['CA'], GRANT['FL']], ['the same per person counted in January 2025', f"{per(GRANT['CA'], 'CA'):.0f}", f"{per(GRANT['FL'], 'FL'):.0f}"]])
    put('numbers_of_the_post.tsv', [['words_of_the_post', 'exact', 'source']] + [list(x) for x in sentences()])
    return T

def say(t): return re.sub(r'\s+', ' ', t)
def faults(text):
    """what the text says otherwise than the files; and numbers in it that no sentence above makes"""
    t = say(text); L = [s for s, _, _ in sentences()]; bad = [s for s in L if s not in t]; body = t.split(' References ')[0]
    for s in L: body = body.replace(s, ' ')
    return bad + [f'no source for the number {x}' for x in re.findall(r'\d[\d,.]*', body)]
def check():
    n = 0
    for (s, y), (a, b, c) in P.items(): assert a == b + c, (s, y, a, b, c); n += 1
    for y in range(2007, 2026): assert sum(v[0] for (s, q), v in P.items() if q == y and s != 'Total') == N('Total', y), y
    print(f'{n} rows of the workbook: sheltered and unsheltered add up to the total, and the states to the country, in all 19 years')
    for k, v in tables().items(): assert (H / k).read_text(encoding='utf-8') == v, f'{k} differs from the saved files'
    text = (OUT / '1_TEXT__post_this.txt').read_text(encoding='utf-8'); f = faults(text); assert not f, f
    for a, b in (('138,986', '139,986'), ('fell 42 percent', 'fell 43 percent'), ('$4,892', '$4,982'), ('Read that again.', 'Read that 7 times.')): assert a in text and faults(text.replace(a, b, 1)), f'the control {b} was not caught'
    print(f'{len(sentences())} lines of the post come out of the files word for word; four planted faults are caught')
    # what the page's limits quote
    for w, q in ((AUD, 'Grantees have until June 2026 to spend the funds from HHAP Rounds 2 and 3, and until June 2027 for Round 4'), (AUD, 'biennial counts of those experiencing unsheltered homelessness'), (rd('hcd_erf_1226_passages.txt'), '12.8% reduction in unsheltered homelessness from 2024 to 2026'),
                 (FLA, '25,519 individuals were identified as experiencing homelessness, down from 28,498 in 2025'), (FLA, 'the PIT counts for 2025 and 2026 are preliminary'), (FLA, 'year-round non-DV shelter beds in Florida has declined 19.76 percent over the last decade (2014 to 2024)'), (FLA, 'The Staffing Grant provides $5,205,055.80 in FY 2026-27')): assert q in w, q
    if shutil.which('pdftotext'):
        for k in ('fl_council_2026', 'hud_coc_2024_by_state'): assert flat(subprocess.run(['pdftotext', '-layout', str(S / f'{k}.pdf'), '-'], capture_output=True).stdout.decode()).replace('\f', ' ').split() == rd(f'{k}.txt').replace('\f', ' ').split(), k
    card = OUT / 'CARD.png'; top = H.parent / 'CARD.png'
    if top.is_file(): assert top.read_bytes() == card.read_bytes(), 'two different cards'
    try: from PIL import Image, ImageChops; import cards
    except ImportError: print('the card is not drawn again: Pillow is not installed'); return
    small = lambda im: im.convert('RGB').resize((750, 875), Image.BOX); far = lambda T: max(b for a, b in ImageChops.difference(small(cards.card(T)), small(Image.open(card))).getextrema())      # the largest difference of a point, at a quarter of the size
    T = cards.table(); d = far(T); T[-1]['CA_people'] = '191934'; e = far(T); assert d < 50 < e, ('the card differs from its table', d, e)
    print('the card drawn again from the table is the same picture; with one wrong number it is not')
if __name__ == '__main__':
    if '--check' in sys.argv[1:]: check(); print('CHECK PASSED')
    else:
        for k, v in tables().items(): (H / k).write_text(v, encoding='utf-8')
        import cards; cards.card(cards.table()).save(OUT / 'CARD.png', optimize=True); print('tables and card made')
