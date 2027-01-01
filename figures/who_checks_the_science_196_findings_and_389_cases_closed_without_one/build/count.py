"""count.py --check [--papers FOLDER] : adds the years up, holds every number of the page and of the card against the tables, draws both cards again and checks the manifest.
With --papers it also looks for every quotation in the saved papers (names and sums in sources.tsv; needs pdftotext). Stops at the first thing that changed."""
import argparse, csv, hashlib, html, json, re, subprocess, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
FOUND, CLOSED = 'federal_findings', 'misconduct_found_closed_without_a_federal_finding'
# year: federal findings, misconduct found and closed without one, no misconduct, closed early (read from the office's own tables)
YEARS = {2006: (14, 6, 14, 39), 2007: (10, 5, 13, 70), 2008: (11, 2, 2, 50), 2009: (11, 26, 6, 44), 2010: (9, 13, 9, 38), 2011: (13, 11, 5, 43), 2012: (14, 9, 12, 46),
         2013: (11, 18, 10, 85), 2014: (13, 17, 10, 47), 2015: (14, 12, 8, 61), 2016: (7, 7, 10, 19), 2017: (7, 7, 8, 24), 2018: (14, 26, 13, 21), 2019: (7, 18, 16, 28),
         2020: (10, 26, 12, 30), 2021: (3, 26, 12, 52), 2022: (9, 22, 10, 36), 2023: (11, 13, 10, 47), 2024: (6, 43, 31, 39), 2025: (2, 82, 43, 50)}
WANT = dict(sugar_money='$6,500', sugar_scientists='2', sugar_printed='1967', senators='30', panel_2020='19 of 20', putnam_2016='33.8', people_2016='352', putnam_2023='2031',
            people_2023='2,778', putnam_done='103', doom_2023='5%', doom_2016='5%', press_releases='6', cases_2024_2025='133', bans_2024='2', bans_2025_a='2', bans_2025_b='3',
            pulled='nearly 11,000', cancer_papers='2,647,471', flagged='261,245', false_alarms='30%', left='about 180,000', journals='3')
SAID = dict(panel_2020='nineteen of the twenty', journals='three journals')          # a number that the paper writes as a word
NOT_PRINTED = {'sugar_scientists', 'putnam_2023', 'press_releases', 'cases_2024_2025', 'bans_2024', 'left'}   # counted, multiplied or read from a table or chart: see "keep_in_mind"


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def flat(s):
    return re.sub(r'[^a-z0-9$%]+', '', s.lower())


def text(p):
    if p.suffix == '.pdf':
        r = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
        q = subprocess.run(['pdftotext', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
        return r+'\n'+q
    t = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix == '.txt':
        return t
    return html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', t)))


def notices(papers, src, eight):
    """the eight notices and the reports behind the second card, in the saved papers"""
    for r in eight:
        t = re.sub(r'\s+', ' ', text(papers/src[r['paper']]['file']))
        need(r['words_in_the_paper'] in t, r['id']+': not in the notice')
        need(('debar' in t.lower()) == (r['years_of_ban'] != '0'), r['id']+': a ban')
        need(re.search(r'day, \w+ \d+, '+r['year']+r'\)', t), r['id']+': its year')
    need(re.search(r'(?<!\d)2\s+6\s+5\s+5\s+10(?!\d)', text(papers/src['ORI24']['file'])), 'the report for 2024: 2 bans, 5 supervision plans')


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    papers = a.parse_args().papers
    T = ROOT/'tables'
    page, limits = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md'))

    # the years
    y = {int(r['year']): r for r in rows(T/'1_findings_and_cases_closed_2006_2025.tsv')}
    need(list(y) == list(range(2006, 2026)), 'the twenty years')
    for k, r in y.items():
        got = tuple(int(r[c]) for c in (FOUND, CLOSED, 'no_misconduct', 'closed_early'))
        need(got == YEARS[k], f'{k}: {got}, wanted {YEARS[k]}')
        need(sum(got) == int(r['all_closed']), f'{k}: the parts do not make the total')
        need((r['kind_of_year'] == 'fiscal') == (k in (2022, 2023)), f'{k}: kind of year')
        need(f"| {k}{' (fiscal)' if k in (2022, 2023) else ''} | {got[0]} | {got[1]} |" in page, f'{k}: not so on the page')
    s = lambda c, ys=range(2006, 2026): sum(int(y[k][c]) for k in ys)
    f, c = s(FOUND), s(CLOSED)
    need((f, c) == (196, 389), f'the sums are {f} and {c}')
    last = (2024, 2025)
    need((s(FOUND, last), s(CLOSED, last)) == (8, 125), 'the last two years')
    for t in (f'made {f} findings', f'closed {c} more cases', f'| **All 20 years** | **{f}** | **{c}** |', '(43 + 82 + 6 + 2) | 133 |'):
        need(t in page, 'not on the page: '+t)
    for t in (f"Of {s('all_closed'):,} in the table, {s('closed_early')} were closed early", f"in {s('no_misconduct')} no misconduct", f'{f-8} findings and {c-125} cases', 'add up to 77', '177 against 119'):
        need(t in limits, 'not in LIMITS.md: '+t)
    need((y[2022]['all_closed'], y[2024]['all_closed'], y[2025]['all_closed']) == ('77', '119', '177'), 'the totals of 2022, 2024 and 2025')

    # the 133 cases of 2024 and 2025: the second card
    ends = ('closed without a federal finding', 'federal finding, supervised, no ban', 'federal finding, banned')
    five = {(int(r['year']), r['ending']): int(r['cases']) for r in rows(T/'5_how_the_133_cases_ended.tsv')}
    eight = rows(T/'6_the_eight_notices.tsv')
    need(set(five) == {(k, e) for k in last for e in ends} and len(eight) == 8 == len({r['id'] for r in eight}), 'the rows of tables 5 and 6')
    for k in last:
        need(five[k, ends[0]] == int(y[k][CLOSED]) and five[k, ends[1]]+five[k, ends[2]] == int(y[k][FOUND]), f'{k}: table 5 and table 1 differ')
        for e in ends[1:]:
            need(five[k, e] == sum(r['year'] == str(k) and r['ending'] == e for r in eight), f'{k}: table 5 and the notices differ: {e}')
    for r in eight:
        ban, sup = int(r['years_of_ban']), int(r['years_of_supervision'])
        need((r['ending'] == ends[2]) == (ban > 0) and ban+sup > 0, r['id']+': ban or supervision')
        need([int(n) for n in re.findall(r'\((\d+)\)', r['words_in_the_paper'])] == [n for n in (ban, sup) if n], r['id']+': the years in its words')
    need(sorted(int(r['years_of_ban']) for r in eight if r['years_of_ban'] != '0') == [2, 3, 3, 8] and 'They run two, three, three and eight years' in limits, 'how long the bans run')
    need(sum(r['year'] == '2024' and r['years_of_supervision'] != '0' for r in eight) == 5 and 'prints 5 supervision plans, the card has 4' in limits, 'the supervision plans')
    for e, label in zip(ends, ('An institution found misconduct, closed without a federal finding', "Federal finding, the person's research supervised, no ban", 'Federal finding, the person banned from federal money')):
        need(f'| {label} | {five[2024, e]} | {five[2025, e]} | {five[2024, e]+five[2025, e]} |' in page, 'not on the page: '+e)
    a, b = (sum(five[k, e] for e in ends) for k in last)
    need(a+b == 133 and f'| **{a}** | **{b}** | **{a+b}** |' in page, 'the 133')

    # the other numbers
    o = {r['id']: r for r in rows(T/'2_the_other_numbers.tsv')}
    need({k: r['number'] for k, r in o.items()} == WANT, str([k for k in set(WANT) | set(o) if k not in o or o[k]['number'] != WANT.get(k)]))
    for k, r in o.items():
        if k not in NOT_PRINTED:
            need(flat(SAID.get(k, WANT[k])) in flat(r['words_in_the_paper']), k+': the number does not stand in the words of the paper')
    press = rows(T/'3_six_press_releases_2024.tsv')
    need(len(press) == 6 == len({r['day'] for r in press}) and all(r['day'][:4] == '2024' and r['links_to_the_survey'] == 'yes' and r['has_the_5_percent'] == 'no' for r in press), 'the six press releases')
    need(6+2+43+82 == int(WANT['cases_2024_2025']) and int(WANT['bans_2024'])+1+1 == 4, '133 cases and four bans')
    al, n = 261245, 2647471
    need(f'{100*al/n:.2f}' == '9.87' and round(al*0.7) == 182872 and round(al*0.7, -4) == 180000, 'one in ten, and about 180,000')
    need(round(2016+33.8) == 2050, 'about 2050')
    words = rows(T/'4_words_without_a_number.tsv')
    for t in ('| 4 |', '| nearly 11,000 |', '| 2,647,471 |', '(9.87%) | 261,245 |', '| 30% |', '(261,245 × 0.7) | about 180,000 |', 'people decide | 3 |', '| $6,500 |', '| 30 |', '| 19 of 20 |',
              '(33.8 years ahead) | about 2050 |', '| about 2031 |', '| 103 |', '| 5% |', '| at least 6 |'):
        need(t in page, 'not on the page: '+t)
    for t in ('70% of 261,245', '68% of the flagged', '3.9% are flagged', "it's 2%", '177 of 348', '9 of 20', 'The letter of the 30 senators', '352 answered in 2016, and 45 of them'):
        need(t in limits, 'not in LIMITS.md: '+t)
    quoted = [(r.get('id', r.get('day')), r['paper'], r['words_in_the_paper']) for r in [*o.values(), *words, *press, *eight]]
    for k, _, q in quoted:
        need(len(q.replace('[...]', ' ').split()) <= 25, k+': a quotation of more than 25 words')
    src = {r['id']: r for r in rows(ROOT/'sources.tsv')}
    for k, p, _ in quoted:
        need(p in src or (ROOT/p).is_file(), k+': its paper is not in sources.tsv')
    for t in re.findall(r'\]\((https?://[^)]+)\)', page):
        need(t in {r['address'] for r in src.values()} | {r['page_of_ours'] for r in [*o.values(), *words]} or 'figures/federal_office_declined_82' in t or t == 'https://doi.org/10.1136/bmj-2025-087581', 'an address that no table has: '+t)

    # the card
    d = json.loads((ROOT/'build/card.json').read_text(encoding='utf-8'))
    need([(b['value'], b['label']) for b in d['bars']['rows']] == [(c, str(c)), (f, str(f))], 'the bars of the card')
    need('one in ten cancer papers' in d['under'] and 'fake' not in json.dumps(d), 'the words of the card')
    need(flat(d['passage'][0]['text'].replace('==', '')) == flat(next(r['words_in_the_paper'] for r in words if r['id'] == 'mills')), 'the sentence on the card')
    from PIL import Image, ImageChops
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, '-I', '-B', str(ROOT/'build/bigcard.py'), str(ROOT/'build/card.json'), tmp+'/CARD.png'], check=True, capture_output=True)
        with Image.open(tmp+'/CARD.png') as p, Image.open(ROOT/'CARD.png') as q:
            need(p.size == q.size and ImageChops.difference(p.convert('RGB'), q.convert('RGB')).getbbox() is None, 'the card is not the one that card.json draws')
        need(flat(Path(tmp+'/ALT.txt').read_text(encoding='utf-8')) == flat((ROOT/'ALT.txt').read_text(encoding='utf-8')), 'ALT.txt')
        subprocess.run([sys.executable, '-I', '-B', str(ROOT/'build/card_v2/draw.py'), tmp+'/CARD__v2.png'], check=True, capture_output=True)
        with Image.open(tmp+'/CARD__v2.png') as p, Image.open(ROOT/'CARD__v2.png') as q:
            need(p.size == q.size and ImageChops.difference(p.convert('RGB'), q.convert('RGB')).getbbox() is None, 'the second card is not the one that build/card_v2 draws')
    v2 = json.loads((ROOT/'build/card_v2/card.json').read_text(encoding='utf-8'))
    need([(b['ending'], b['shown']) for b in v2['rows']] == [(e, str(five[2024, e]+five[2025, e])) for e in ends] and '133 cases' in v2['top'], 'the bars of the second card')
    alt = flat((ROOT/'ALT__v2.txt').read_text(encoding='utf-8'))
    need(all(flat(w) in alt for w in [v2['top'], v2['below'], v2['foot'], *(b['label']+b['shown'] for b in v2['rows'])]), 'ALT__v2.txt')

    # the papers
    if papers:
        t = {}
        for k, r in src.items():
            b = (papers/r['file']).read_bytes()
            need(hashlib.sha256(b).hexdigest() == r['sha256'], r['file']+' is another file than the one that was read')
            if not r['file'].endswith('.jpg'):
                t[k] = flat(text(papers/r['file']))
        for k, p, q in quoted:
            for part in q.split('[...]'):
                need(p not in t or flat(part) in t[p], f'{k}: not in the paper: {part}')
        for k, v in {2022: '36 10 22 9', 2023: '47 10 13 11', 2024: '39 31 6 43', 2025: '50 43 82 2'}.items():
            raw = text(papers/src[f'ORI{k-2000}']['file'])
            need(re.search(r'(?<!\d)'+r'\s+'.join(v.split())+r'(?!\d)', raw), f'{k}: the row of the report')
        notices(papers, src, eight)
        for k in ('WR1', 'WR2', 'WR3', 'WR4', 'WR5', 'WR6'):
            raw = (papers/src[k]['file']).read_text(encoding='utf-8', errors='replace')
            need('Thousands_of_AI_authors_on_the_future_of_AI.pdf' in raw and not re.search(r'(?<!\d)5\s?(%|percent)|human extinction', text(papers/src[k]['file'])), k+': link or odds')
        every = ''.join(t.values())
        for name, body in (('README.md', page), ('LIMITS.md', limits)):
            for q in [q for line in re.sub(r'!\[[^\]]*\]', '', body).splitlines() for q in re.findall(r'"([^"]*)"', line) if len(q) > 11]:
                need(flat(q) in every or q == 'Barely checked', f'{name}, a quotation that no paper has: {q}')
        print(f'papers: {len(src)} files, {len(quoted)} quotations found')

    # the manifest
    m = dict(reversed(l.split('  ', 1)) for l in (ROOT/'MANIFEST.sha256').read_text().splitlines())
    here = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file() and p.name != 'MANIFEST.sha256' and '__pycache__' not in p.parts}
    need(set(m) == here, f'the manifest and the folder differ: {sorted(set(m) ^ here)}')
    for p, h in m.items():
        need(hashlib.sha256((ROOT/p).read_bytes()).hexdigest() == h, 'changed: '+p)
    print(f'{f} federal findings and {c} cases closed without one in 20 years; {len(o)} other numbers, {a+b} cases in 2024 and 2025 with {five[2024, ends[2]]+five[2025, ends[2]]} bans, {len(words)} quotations without a number, {len(press)} press releases')
    print('count: PASS')


if __name__ == '__main__':
    main()
