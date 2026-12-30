"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and adds up every line of spending again."""
import argparse
import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def cents(s):
    return round(float(str(s).strip('$').replace(',', ''))*100)


def whole(s):
    return f'${(cents(s)+50)//100:,}'


def flat(s):
    return re.sub(r'\s+', ' ', s).replace('’', "'").replace('“', '"').replace('”', '"')


def check(args):
    names = ('races_2026', 'races_2024', 'donors', 'chain_of_documents', 'quotations', 'what_was_counted', 'lines_left_out', 'lines_put_in_their_race')
    R, R4, G, S, Q, C, X, Y = [draw_card.table(n) for n in names]
    K = {r['what']: r['count'] for r in C}
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# A PAC called "Our Heritage Matters" attacked 35 Republicans and no Democrat\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    a, f = [sum(cents(r[k]) for r in R) for k in ('dollars against', 'dollars for')]
    odd = sum(cents(r['dollars']) for r in X if r['mark'] == 'supported')
    need(a+f+odd == 851702687 and len(R) == 35 == len({r['race'] for r in R}), 'the sum of 2026')
    need([cents(K[k]) for k in ('spent on the 35 races', 'against the 35 Republicans', 'for the 26 third candidates', 'on five lines that mark a Republican as supported')] == [round(v, -2) for v in (851702687, a, f, odd)], 'the counts of 2026')
    need(len([r for r in R if r['party'] == 'Libertarian']) == int(K['of them Libertarians']) and len([r for r in R if cents(r['dollars for'])]) == int(K['races with a third candidate backed']), 'third candidates')
    a4, f4 = [sum(cents(r[k]) for r in R4) for k in ('dollars against', 'dollars for')]
    need(a4+f4 == 139819449 and len(R4) == 20 and all(cents(r['dollars against']) for r in R+R4), 'the sum of 2024')
    need(sum(cents(g['dollars']) for g in G if g['PAC'] == 'Our Heritage Matters') == cents(K['taken in by Our Heritage Matters']) == 950000000, 'the donors')
    votes = [int(K[k].replace(',', '')) for k in ('votes for the Democrat in South Carolina 1st', 'votes for the Republican there', 'lead of the Democrat there')]
    need(votes[0]-votes[1] == votes[2], 'the lead')
    for r in R:
        need(f"| {r['Republican']} | {r['where']} | {whole(r['dollars against'])} | {r['third candidate backed']} | {r['party']} | {whole(r['dollars for'])} |" in page, r['race'])
    for r in C:
        need(f"| {r['what']} | {r['count']} | {r['rule']} |" in page, r['what'])
    for r in Q:
        need(f"| {r['exact words']} |" in page, r['about'])
    for r in S:
        need(f"| {r['whom']} | {r['dollars']} | {r['document']} |" in page, r['document'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as h:
        for r in csv.DictReader(h, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        P = args.papers
        for r in Q:
            s = flat((P/r['saved file']).read_text(encoding='utf-8'))
            need(flat(r['exact words']) in s and flat(r['exact words'])+'zz' not in s, 'quotation: '+r['exact words'][:60])
        # the report itself: line type SE, fields 19 (dollars), 20 (marks) and 28 (names)
        raw = [z.split('\x1c') for z in (P/'raw_2059149.fec').read_text(encoding='latin-1').split('\n')]
        E = [z for z in raw if z[0] == 'SE']
        with (P/'ohm_report_2059149_spending_lines.tsv').open(encoding='utf-8', newline='') as h:
            L = list(csv.DictReader(h, delimiter='\t', quoting=csv.QUOTE_NONE))
        need(len(E) == len(L) == 778 and [z[2] for z in E] == [r['line'] for r in L], '778 lines')
        for z, r in zip(E, L):
            need(any(v and re.fullmatch(r'-?\d+\.\d\d', v) and cents(v) == cents(r['dollars']) for v in z) and r['candidate'].split(',')[0] in z, 'the report, line '+r['line'])
        memo = [r['line'] for r in L if r['memo']]
        need(sum(cents(r['dollars']) for r in L if not r['memo']) == a+f+odd and memo == ['SE.5152'], 'all lines, added again')
        skip, slip = {r['line of the report'] for r in X}, {r['line of the report']: r['race'] for r in Y}
        tail = lambda s: re.sub('^mittchell$', 'mitchell', s.lower().replace('-', ' '))
        for r in R:
            for who, k, m in (('Republican', 'dollars against', 'O'), ('third candidate backed', 'dollars for', 'S')):
                st, dd = r['race'][:2], '00' if 'Senate' in r['race'] else r['race'][3:]
                got = 0
                for z in L:
                    if z['line'] in skip or z['support or oppose'] != m:
                        continue
                    if (slip[z['line']] == r['where']) if z['line'] in slip else (z['state'], z['district'], z['office']) == (st, dd, 'S' if dd == '00' else 'H'):
                        got += cents(z['dollars'])
                        need(z['line'] in slip or r[who].lower().replace('-', ' ').endswith(tail(z['candidate'].split(',')[0])), 'the name in line '+z['line'])
                need(got == cents(r[k]), 'added again: '+r['race']+', '+k)
        dem = [r['Democrat in the race, in no line'].lower() for r in R]
        seen = {(tail(z['candidate'].split(',')[0]), z['candidate'].split(',')[1].split()[0].lower()) for z in L}
        need(('marshall', 'roger') in seen and not [n for n in dem if any(n.endswith(' '+b) and n.startswith(c) for b, c in seen)], 'a Democrat in the lines')
        J = json.loads((P/'swc_e.json').read_text(encoding='utf-8'))['results']
        need(len(J) == 83 and sum(cents(z['expenditure_amount']) for z in J) == a4+f4 and sum(cents(z['expenditure_amount']) for z in J if z['support_oppose_indicator'] == 'O') == a4, '2024, added again')
        need(len({z['candidate_name'].split(',')[0] for z in J if z['support_oppose_indicator'] == 'O'}) == 20, '20 Republicans in 2024')
        gifts = sorted((z[6], cents(z[20])) if len(z) > 20 and re.fullmatch(r'\d+\.\d\d', z[20]) else (z[6], max(cents(v) for v in z if re.fullmatch(r'\d+\.\d\d', v))) for z in raw if z[0].startswith('SA11'))
        need({n for n, v in gifts} == {g['donor'] for g in G if g['PAC'] == 'Our Heritage Matters'} and len(gifts) == 3, 'the two donors')

        def val(no, tag):
            return [e.text for e in ET.parse(P/f'irs_{no}.xml').iter() if e.tag.endswith('}'+tag)]

        def group(no, tag):
            return [c.text for e in ET.parse(P/f'irs_{no}.xml').iter() if e.tag.endswith('}'+tag) for c in e]
        need('1773765' in group('202633189349303358', 'PaymentsToAffiliatesGrp') and '1773765' in val('202623209349327817', 'RelatedOrganizationsAmt') and '1850000' in group('202543159349305959', 'PaymentsToAffiliatesGrp') and '250000' in val('202523159349306367', 'AllOtherContributionsAmt'), 'the tax returns')
        need('475000' in val('202533159349301588', 'CashGrantAmt') and val('202503219349306370', 'CYGrantsAndSimilarPaidAmt') == ['0'], 'the grants')

        def officers(no):
            z = [(e.find('{*}PersonNm'), e.find('{*}TitleTxt')) for e in ET.parse(P/f'irs_{no}.xml').iter() if e.tag.endswith('}Form990PartVIISectionAGrp')]
            return {n.text: t.text for n, t in z if n is not None and t is not None}
        fam = officers('202503219349306370')
        for no, title in (('202543159349305959', 'SECRETARY'), ('202523159349306367', 'PRESIDENT')):
            need([fam.get(n) for n, t in officers(no).items() if t.startswith('PRESIDENT')] == [title], 'the officers')
        def suite(s):
            return re.sub(r'\W+', ' ', s.upper()).replace(' SUITE ', ' ').replace(' STE ', ' ').strip()
        books = set()
        for no in ('202543159349305959', '202633189349303358', '202523159349306367', '202623209349327817', '202503219349306370'):
            books |= {suite(e.text) for g in ET.parse(P/f'irs_{no}.xml').iter() if g.tag.endswith('}BooksInCareOfDetail') for e in g.iter() if e.tag.endswith('}AddressLine1Txt')}
        F1 = [z for z in (P/'raw_F1_ohm_2025551.fec').read_text(encoding='latin-1').split('\n') if z.startswith('F1')][0].split('\x1c')
        need(len(books) == 1 and suite(' '.join(F1[5:7])) in books, "the accountant's office")
        a = json.loads((P/'swc_a.json').read_text(encoding='utf-8'))['results'][0]
        need(suite(a['contributor_street_1']) == suite(a['committee']['street_1']), 'the mailbox of 2024')
        print('778 and 83 lines added again,', len(Q), 'quotations found, five tax returns read.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, k = line.split('  ', 1)
        need(digest(ROOT/k) == h, k)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL — '+str(exc))
