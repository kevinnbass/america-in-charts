"""count.py [--check] [--papers FOLDER] : adds up the tables, holds the page and the card against them, and stops at the first number that changed."""
import argparse, csv, hashlib, html, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    if p.suffix == '.pdf':
        t = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, text=True, check=True).stdout
    else:
        t = html.unescape(re.sub(r'<[^<>]*>', ' ', p.read_text(encoding='utf-8', errors='replace')))
    return ' '.join(t.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\u2014', '-').split())


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    papers = a.parse_args().papers
    S, Y = draw_card.rows('the_51_places.tsv'), {r['year']: r for r in draw_card.rows('the_nation_by_year.tsv')}
    n = lambda r, k: int(r[k])
    for r in S:
        x, y = n(r, 'without_shelter_2016'), n(r, 'without_shelter_2025')
        need(n(r, 'change_people') == y-x and float(r['change_percent']) == round(100*(y-x)/x, 1), 'the change of '+r['place'])
        need(float(r['awards_change_percent']) == round(100*(n(r, 'federal_awards_2024_dollars')/n(r, 'federal_awards_2016_dollars')-1), 1), 'the awards of '+r['place'])
    m, w, o = 'homeless_assistance_grants_million_dollars', 'without_shelter', 'all_homeless'
    rise = lambda k, b, c: round(100*(float(Y[c][k])/float(Y[b][k])-1))
    cpi = float(Y['2025']['consumer_price_index'])/float(Y['2016']['consumer_price_index'])
    C = draw_card.rows('the_48_big_city_areas.tsv')
    got = dict(places=len(S), up=sum(n(r, 'change_people') > 0 for r in S), down=sum(n(r, 'change_people') < 0 for r in S), more_money=sum(n(r, 'federal_awards_2024_dollars') > n(r, 'federal_awards_2016_dollars') for r in S),
               money=(n(Y['2016'], m), n(Y['2025'], m)), money_rise=rise(m, '2016', '2025'), people=(n(Y['2016'], w), n(Y['2025'], w)), people_rise=rise(w, '2016', '2025'), all_rise=rise(o, '2016', '2025'),
               before=(rise(m, '2007', '2016'), rise(o, '2007', '2016')), last_year=(rise(o, '2024', '2025'), rise(w, '2024', '2025')), prices=round(100*(cpi-1)), after_prices=round(100*(n(Y['2025'], m)/n(Y['2016'], m)/cpi-1)),
               all_up=sum(n(r, 'all_homeless_2025') > n(r, 'all_homeless_2016') for r in S), cities=(len(C), sum(n(c, 'homeless_2025') > n(c, 'homeless_2017') for c in C), sum(n(c, 'award_2024') > n(c, 'award_2016') for c in C)),
               less_after_prices=sorted(r['place'] for r in S if n(r, 'federal_awards_2024_dollars')/n(r, 'federal_awards_2016_dollars') < float(Y['2024']['consumer_price_index'])/float(Y['2016']['consumer_price_index'])), audits=len(draw_card.rows('the_audits.tsv')))
    want = dict(places=51, up=44, down=7, more_money=51, money=(2250, 4051), money_rise=80, people=(176357, 266320), people_rise=51, all_rise=36, before=(57, -15), last_year=(-3, -3), prices=34, after_prices=34,
                all_up=36, cities=(48, 32, 48), less_after_prices=['Alabama', 'Arkansas'], audits=10)
    need(got == want, str({k: (got[k], want[k]) for k in want if got[k] != want[k]}))
    for r in draw_card.rows('the_start_years.tsv'):
        y = r['start_year']
        need([int(r[k]) for k in ('grants_change_percent_to_2025', 'without_shelter_change_percent', 'all_homeless_change_percent')] == [rise(k, y, '2025') for k in (m, w, o)], 'the start year '+y)
        need(y != '2016' or (int(r['places_without_shelter_up']), int(r['places_without_shelter_down']), int(r['places_all_homeless_up'])) == (got['up'], got['down'], got['all_up']), 'the start year 2016')
    vets = {r['what']: float(r['number']) for r in draw_card.rows('the_veterans.tsv')}
    v16, v25 = vets['homeless veterans, January 2016'], vets['homeless veterans, January 2025']
    v10 = v25/(1+vets['change since 2010 in percent']/100)
    a10, a16, a25 = [n(Y[k], o) for k in ('2010', '2016', '2025')]
    need([round(100*(p/q-1)) for p, q in ((v25, v16), (a25-v25, a16-v16), (a25-v25, a10-v10), (vets['of the veterans of January 2025 without shelter'], vets['of them without shelter, January 2016']))] == [-18, 40, 27, 3], 'the veterans')
    need([rise(m, '2016', '2024')]+[round(100*(n(Y[q], m)/n(Y[p], m)-1)) for p, q in (('2015', '2024'), ('2014', '2023'))] == [80, 90, 73], 'the money of the years before')
    page, limits = [(ROOT/f).read_text(encoding='utf-8') for f in ('README.md', 'LIMITS.md')]
    for t in ['80 percent more', '51 percent more', '176,357 people', '266,320', '44 had more', '7 had fewer', 'rose 57 percent from 2007 and homelessness fell 15 percent', 'Prices rose 34 percent']+[f"| {r['place']} | {n(r, 'without_shelter_2016'):,} | {n(r, 'without_shelter_2025'):,} |" for r in S]:
        need(t in page, 'not on the page: '+t)
    for k in ('2007', '2010', '2013', '2016', '2019', '2022', '2024', '2025'):
        need(f'| {n(Y[k], m):,} | {n(Y[k], o):,} | {n(Y[k], w):,} |' in page.replace('*', ''), 'the year '+k)
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    im = draw_card.picture()
    for name, k in (('CARD.png', im.width), ('preview1000.png', 1000), ('preview390.png', 390)):
        z = im if k == im.width else im.resize((k, round(im.height*k/im.width)), Image.Resampling.LANCZOS)
        with Image.open(ROOT/name) as saved:
            need(saved.size == z.size and ImageChops.difference(saved.convert('RGB'), z).getbbox() is None, 'the picture '+name)
    need((ROOT/'ALT.txt').read_text(encoding='utf-8') == draw_card.alt(), 'ALT.txt')
    if papers:
        for r in draw_card.rows('../sources.tsv'):
            need(digest(papers/r['file']) == r['sha256'], 'changed: '+r['file'])
        for f, q in (('hud_count_2016.pdf', '176,357 549,928'), ('hud_count_2025.pdf', '266,320 745,652'), ('crs_rl33764.html', '2,250,000'), ('hud_budget_2027.pdf', '2025 Appropriation 4,051,000'), ('council_budget_2018.pdf', 'Homeless Assistance Grants 2,135 2,250'),
                     ('new_york_audit.pdf', 'seven of the 10 providers failed to meet all their stated goals'), ('new_york_audit.pdf', 'both misleading and inaccurate'), ('new_york_audit.pdf', '$300,000 in rental arrears'), ('new_york_release.html', "generally disagreed with the audit's findings"),
                     ('california_audit.pdf', 'it has no plans to perform a similar assessment in the future'), ('california_audit.pdf', 'nearly'), ('california_answers.html', 'Signed into law on September 19, 2024, AB 799'), ('laist.html', 'inability to verify the number of beds the City reported'),
                     ('new_york_audit.pdf', '$10,000,000'), ('hud_count_2016.pdf', 'Veterans 26,404 13,067 39,471'), ('hud_count_2025.pdf', 'Veterans 10,852 8,125 13,518 32,495'), ('crs_rl33764.html', 'outcomes for homeless clients and reducing homelessness'), ('california_2026.html', '12.8% below 2024'), ('va_count.html', '32,495 Veterans'), ('va_count.html', '56.1% reduction since 2010'), ('va_list.html', 'roster of every Veteran experiencing homelessness in a community'), ('consumer_prices.html', '2016 240.0 1.3%'), ('consumer_prices.html', '2025 321.9 2.6%')):
            need(q in text(papers/f), f'{f} has not: {q}')
        V = {r['what']: r['number'] for r in draw_card.rows('the_veterans.tsv')}
        for f, k, col in (('council_budget_2018.pdf', 'homeless programs of the Department of Veterans Affairs, 2015, million dollars', 0), ('council_budget_2025.pdf', 'the same for 2024, million dollars', 1)):
            raw = subprocess.run(['pdftotext', '-layout', str(papers/f), '-'], capture_output=True, text=True, check=True).stdout
            va = [re.findall(r'\s{2,}([\d,]+)(?=\s|$)', x) for x in raw.splitlines() if re.match(r'\s*VA\s', x)]
            need(len(va) == 8 and sum(int(x[col].replace(',', '')) for x in va) == int(V[k]), 'the veterans\' money in '+f)
        W = {}
        for r in csv.DictReader((papers/'hud_workbook_places.csv').open(encoding='utf-8')):
            if r['geography_type'] in ('state', 'district') and r['reported_unsheltered_homeless']:
                W[r['geography_code'], r['year']] = [int(float(r[k])) for k in ('reported_unsheltered_homeless', 'reported_overall_homeless')]
        for r in draw_card.rows('the_start_years.tsv'):       # the 51 places from every start year
            z = [(W[c, '2025'], W[c, r['start_year']]) for c in sorted({c for c, _ in W})]
            need(len(z) == 51 and [int(r[k]) for k in ('places_without_shelter_up', 'places_without_shelter_down', 'places_all_homeless_up', 'places_all_homeless_down')] == [sum(f(p[i], q[i]) for p, q in z) for i in (0, 1) for f in (int.__gt__, int.__lt__)], 'the places from '+r['start_year'])
        code = {r['geography_name']: r['geography_code'] for r in csv.DictReader((papers/'hud_workbook_places.csv').open(encoding='utf-8'))}
        other = set()
        for r in S:                                            # HUD's own sheet of each place, both years
            for y in ('2016', '2025'):
                c = code[r['place']]
                raw = subprocess.run(['pdftotext', '-layout', str(papers/'state_sheets'/f'{c}_{y}.pdf'), '-'], capture_output=True, text=True, check=True).stdout
                v = [int(x.replace(',', '')) for x in re.search(r'Total Homeless Persons(.*)', raw)[1].split()][-2:]
                if v != [n(r, 'without_shelter_'+y), n(r, 'all_homeless_'+y)]:
                    other.add((c, y))
        need(other == {('KS', '2025'), ('MO', '2016'), ('MO', '2025')}, 'HUD\'s sheets: '+str(other))
        print('The papers agree, 99 of HUD\'s 102 sheets to the person.')
    f = ROOT/'MANIFEST.sha256'
    for x in f.read_text().splitlines() if f.is_file() else ():
        h, k = x.split('  ', 1)
        need(digest(ROOT/k) == h, 'changed: '+k)
    print('count: PASS', got)


main()
