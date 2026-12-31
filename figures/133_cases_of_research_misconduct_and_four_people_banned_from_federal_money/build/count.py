"""count.py [--check] [--papers FOLDER] : adds up the tables, holds the page and the card against them, and stops at the first number that changed."""
import argparse, csv, hashlib, html, re, sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
BAN = re.compile(r'(?i)debar|permanently debarred|exclude (?:himself|herself)[^.]{0,60}(?:contract|subcontract|eligib)|exclu\w+[^.]{0,120}(?:contracting or subcontracting|nonprocurement|for or receiving any federal|eligibility for all federal|support under federal)|prohibited from any contracting|not (?:to )?apply[^.]{0,75}(?:grant or contract funds|nonprocurement transactions)|not eligible to apply for or receive|participating in any federal contracts')


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(p):
    t = re.sub(r'\s+', ' ', html.unescape(re.sub('</?[A-Za-z][^<>]*>', ' ', p.read_text(encoding='utf-8', errors='replace'))))
    return re.sub(r'- (?=[a-z])', '', t)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    papers = a.parse_args().papers
    y = {r['period']: r for r in rows(ROOT/'tables'/'the_years.tsv')}
    two = [y['2024'], y['2025']]
    s = lambda k: sum(int(r[k]) for r in two)
    f = rows(ROOT/'tables'/'the_348_findings.tsv')
    new = [r for r in f if r['day'] >= '2011']
    ban = lambda x: sum(r['banned'] == 'yes' for r in x)
    how = Counter(r['length'] for r in f if r['banned'] == 'yes')
    three = how['3 years']+how['until a printed end date, counted as 3 years']
    short = how['1 year']+how['1.5 years']+how['2 years']
    got = dict(declined=s('decline_to_pursue'), findings=s('federal_findings'), cases=s('decline_to_pursue')+s('federal_findings'), bans=s('bans'),
               printed=len(f), notices=len({r['no'] for r in f}), banned=ban(f), not_banned=len(f)-ban(f), since_2011=len(new), banned_since_2011=ban(new),
               three_years=three, shorter=short, for_life=how['for life'], longer=ban(f)-three-short-how['for life'], supervised=sum(r['sanction'].startswith('supervised') for r in f))
    want = dict(declined=125, findings=8, cases=133, bans=4, printed=348, notices=348, banned=177, not_banned=171, since_2011=146, banned_since_2011=55,
                three_years=95, shorter=22, for_life=4, longer=56, supervised=167)
    need(got == want, str({k: (got[k], want[k]) for k in want if got[k] != want[k]}))
    for k, r in y.items():                                     # the parts of each year make its total; the report for 2022 is one short in its own print
        parts = sum(int(r[c]) for c in ('closed_early', 'no_misconduct', 'decline_to_pursue', 'federal_findings'))
        need(int(r['cases_closed'])-parts == (1 if k == 'Oct. 2021 to Sept. 2022' else 0), 'the parts of '+k)
    for k in ('2024', '2025'):                                 # the notices of the two years fit the reports
        x = [r for r in f if r['day'].startswith(k)]
        need(len(x) == int(y[k]['federal_findings']) and ban(x) == int(y[k]['bans']), 'the notices of '+k)
    page, limits = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
    for t in ('closed 133 cases', 'In 125 of them', 'In 8 it made', '177 of 348', '| 2024 and 2025 | **125** | **8** | **4** |', '| Findings | 348 | 146 | 202 |', '| Banned from federal money | 177 | 55 | 122 |',
              '| Not banned | 171 | 91 | 80 |', '51% | 38% | 60%', '95 ran three years, 22 were shorter, 56 were longer, and 4 were for life', '167 were supervised'):
        need(t in page, 'not on the page: '+t)
    need((round(17700/348), round(5500/146), round(12200/202)) == (51, 38, 60) and 3*678398 == 2035194 and '$2,035,194' in page, 'shares or the grant')
    need(611857800-27829630 == 584028170 and '$584,028,170' in page and '$27,829,630' in page, 'the awards to Duke')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    im = draw_card.picture()
    for name, w in (('CARD.png', im.width), ('preview1000.png', 1000), ('preview390.png', 390)):
        z = im if w == im.width else im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)
        with Image.open(ROOT/name) as saved:
            need(saved.size == z.size and ImageChops.difference(saved.convert('RGB'), z).getbbox() is None, 'the picture '+name)
    need((ROOT/'ALT.txt').read_text(encoding='utf-8') == draw_card.alt(), 'ALT.txt')
    for r in rows(ROOT/'sources.tsv'):
        p = ROOT/r['file'] if (ROOT/r['file']).is_file() else papers/r['file'] if papers else None
        if p:
            need(digest(p) == r['sha256'], 'changed: '+r['file'])
    if papers:                                                 # every notice again: do its words shut the person out of federal money?
        have = {re.match(r'\d{4}-\d\d-\d\d_(.+)$', p.stem)[1]: p for p in (papers/'fr').glob('*.html')}
        for r in f:
            hit = bool(BAN.search(plain(have[r['notice']])))
            if r['notice'] == '2013-09134':                    # a court had vacated the ban, the settlement brought supervision
                hit = False
            need(hit == (r['banned'] == 'yes'), 'the mark of notice '+r['notice'])
        print('All 348 notices read again: the bans agree.')
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, n = x.split('  ', 1)
        need(digest(ROOT/n) == h, 'changed: '+n)
    print('count: PASS', got)


main()
