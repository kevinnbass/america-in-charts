"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every passage in its saved paper and does the sums again."""
import argparse
import csv
import hashlib
import re
import sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
LO, HI, N = 'shortest, months a term', 'longest, months a term', 'prison terms, one after another'
TLO, THI = 'shortest, months in all', 'longest, months in all'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'\s+', ' ', t.translate(str.maketrans('\u2018\u2019\u201c\u201d\xa0', "''\"\" ")))


def check(args):
    S, Q, B = [draw_card.table(n) for n in ('the_sentences', 'what_the_courts_wrote', 'what_became_of_them')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need([(r['who'], r['age'], r[N], r[LO], r[HI]) for r in S] == [('the other man', '19', '11', '29', '44'), ('the man who brought the rifle', '19', '11', '25', '39'), ('the girl', '16', '11', '25', '39'), ('the girl', '16', '11', '20', '33'), ('the girl', '16', '1', '8', '8')], 'the sentences')
    for r in S:
        need((int(r[N])*int(r[LO]), int(r[N])*int(r[HI])) == (int(r[TLO]), int(r[THI])), 'the sum: '+r['what'])
        years = r['in years, as the ruling has it']
        if ' to ' in years:
            need([round(int(r[c])/12) for c in (TLO, THI)] == [int(x) for x in years.split(' to ')], 'months against years: '+r['what'])
            need(years+' years' in alt, 'missing in the description: '+years)
        need('| '+' | '.join((r['who'], r['age'], r['what'], r[N], r[LO], r[HI], r[TLO], r[THI], years))+' |' in page, 'the page: '+r['what'])
    need(round((int(S[1][TLO])-int(S[3][TLO]))/12) == 5 and round((int(S[1][TLO])-int(S[4][TLO]))/12) == 22, 'five years and 22')
    for r in B:
        need(f"| {r['day']} | {r['who']} | {r['what']} |" in page, 'the page: '+r['day'])
    day = {r['what'][:13]: date.fromisoformat(r['day']) for r in B}
    need((day['out of prison'] - day['entered priso']).days == 714 and '714 days' in page, 'the days in prison')
    need((day['10 of 11 pris'] - day['the federal j']).days == 50, 'seven weeks')
    need(alt.startswith('Title: '+' '.join(draw_card.TITLE)) and page.startswith('# '+' '.join(draw_card.TITLE)) and len(alt) < 1400, 'headline or description')
    said = [r['words'] for r in Q]+['25-36 years', '23 to 39 months']
    for name, words in (('the page', page), ('the description', alt)):
        for quoted in re.findall(r'"([^"\n]+)"', words):
            need(any(quoted.rstrip('.') in w for w in said), name+' quotes what is in no table: '+quoted[:60])
    drawn = (ROOT/'build/draw_card.py').read_text(encoding='utf-8')
    for name, words in (('the limits', limits), ('the description', alt), ('the card', drawn), ('the page', page.split('## The papers')[0].replace('williams-v-currie', '').replace('monroe-clinton-maples', ''))):
        for bad in ('every judge', 'proved', 'the judge admitted', 'Williams', 'Maples', 'webapps', 'served 23'):
            need(bad not in words, name+' says: '+bad)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = lambda n: flat((args.papers/n).read_text(encoding='utf-8'))
        for r in Q:
            need(r['words'] in text(r['saved file']), r['saved file']+': '+r['words'][:60])
        ruling, one, two = [text(n) for n in ('williams_v_currie_2000.txt', 'nc_register_petitioner_NO_NAME.txt', 'nc_register_other_man_NO_NAME.txt')]
        for r in S:
            need(r["the ruling's words"] in ruling, 'the ruling: '+r['what'])
        need('25-36 years' in ruling and '23 to 39 months' in ruling, 'the two slips')
        need((one.count('Minimum Term: | 2 YEARS 1 MONTH |'), one.count('Maximum Term: | 3 YEARS 3 MONTHS |')) == (11, 11), 'the register: eleven terms of 25 to 39 months')
        need((two.count('Minimum Term: | 2 YEARS 5 MONTHS |'), two.count('Maximum Term: | 3 YEARS 8 MONTHS |')) == (11, 11), 'the register: eleven terms of 29 to 44 months')
        need(one.count('| PROBATION/PAROLE | Conviction Date: | 08/24/2000') == one.count('Conviction Date: | VACATED') == two.count('Conviction Date: | VACATED') == 10, 'the register: ten terms')
        us = lambda d: f'{d[5:7]}/{d[8:]}/{d[:4]}'
        for r, label, t in ((B[1], 'Admission Date: | ', one), (B[4], 'Parole Begin Date: | ', one), (B[5], 'Parole End Date: | ', one), (B[6], 'COURT ORDER RELEASE | Last Movement Date: | ', two)):
            need(label+us(r['day']) in t, 'the register: '+r['day'])
        for n in ('walley_v_state_2009.txt', 'hampton_v_state_2013.txt'):
            need(re.search(r'Williams v\. Currie, 103 F\. ?Supp\. ?2d 858', text(n)), n)
        print(len(Q), 'passages found in their papers, every sum done again.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL \u2014 '+str(exc))
