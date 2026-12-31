"""Add up the grants again, compare the page and the card, draw the card again. count.py --check [--papers FOLDER]"""
import argparse, csv, hashlib, html, json, re, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path
R = Path(__file__).resolve().parent.parent
T = R/'tables'
IRS = ('Fidelity Investments Charitable Gift Fund', 'Silicon Valley Community Foundation', 'DonorsTrust')


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL, '+what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def plain(s):
    return ' '.join(html.unescape(re.sub(r'<[^>]*>', ' ', s)).replace('\u2019', "'").replace('**', '').split())


def main():
    a = argparse.ArgumentParser(); a.add_argument('--check', action='store_true'); a.add_argument('--papers', type=Path); a = a.parse_args()
    G, W, F = rows(T/'grants.tsv'), rows(T/'all_newsrooms.tsv'), rows(T/'funds.tsv')
    for r in G:
        r['dollars'] = int(r['dollars'])
    total = sum(r['dollars'] for r in G)
    kind, giver, room, fund_of = Counter(), Counter(), Counter(), Counter()
    for r in G:
        kind[r['kind']] += r['dollars']; giver[r['giver']] += r['dollars']; room[r['newsroom']] += r['dollars']
        if r['kind'] == 'fund':
            fund_of[r['newsroom']] += r['dollars']
    fund, mixed = kind['fund'], kind['fund with money of its own']
    pct = lambda x, y: round(100*x/y, 1)
    need((len(W), len(room), len({r['giver_tax_number'] for r in G})) == (277, 277, 3567), 'newsrooms or givers')
    need((round(total/1e6, 1), round(fund/1e6, 1), round(mixed/1e6, 1)) == (1705.8, 388.9, 130.7), f'sums {total} {fund} {mixed}')
    need((pct(fund, total), pct(fund+mixed, total)) == (22.8, 30.5), 'shares')
    need({r['tax_year'] for r in G} == {'2020', '2021', '2022', '2023', '2024'}, 'years')
    by = {r['newsroom']: r for r in W}
    for n, r in by.items():
        need(int(r['grants']) == room[n] and int(r['through_funds']) == fund_of[n], 'row of '+n)
        need((fund_of[n] >= .25*room[n] and room[n] > 0) == (r['a_quarter_or_more_through_funds'] == 'for'), 'for or against '+n)
    c = Counter(r['a_quarter_or_more_through_funds'] for r in W)
    need(c == {'for': 56, 'against': 221} and sum(fund_of[n] == 0 for n in by) == 62, 'for and against '+str(c))
    need(sorted(float(r['share_of_grants_pct']) for r in W)[len(W)//2] == 9.0, 'middle newsroom')
    without = lambda *n: pct(sum(v for k, v in fund_of.items() if k not in n), sum(v for k, v in room.items() if k not in n))
    need((without('States Newsroom'), without('Rest of World'), without('Rest of World', 'The Intercept and First Look Institute')) == (19.5, 21.2, 22.1), 'without the largest cases')
    need(sum(int(r['dollars']) for r in F if r['kind'] == 'fund') == fund and sum(r['kind'] == 'fund' for r in F) == 24, 'list of funds')
    top = [g for g, _ in giver.most_common() if not g.startswith('(')][:6]
    want = {'Fidelity Investments Charitable Gift Fund': 188.3, 'Silicon Valley Community Foundation': 126.7, "Schwab's Donor-Advised Fund (Dafgiving360)": 78.6, 'Lilly Endowment Inc': 45.5, 'Ford Foundation': 40.3, 'DonorsTrust': 33.3, 'MacArthur Foundation': 29.7, 'Open Society foundations (Soros)': 18.5, 'Knight Foundation': 16.3, 'Hewlett Foundation': 13.4, 'Gates Foundation': 12.6}
    need(top == list(want)[:6], 'the six largest givers '+str(top))
    for g, v in want.items():
        need(round(giver[g]/1e6, 1) == v, f'{g} {giver[g]}')
    sn = by['States Newsroom']
    need((sn['biggest_giver_dollars'], sn['income'], by['RealClear Foundation']['biggest_giver'], by['RealClear Foundation']['biggest_giver_dollars']) == ('72888429', '99553325', 'DonorsTrust', '17337000'), 'the two examples')
    need(all(r['income'] and r['own_irs_files'] for r in W), 'a newsroom without a return of its own')
    need((round(kind['private foundation']/1e6, 1), round(kind['other nonprofit']/1e6, 1)) == (893.0, 292.6), 'foundations and other nonprofits')
    X = rows(T/'left_out.tsv'); xg, xf = sum(int(r['grants']) for r in X), sum(int(r['through_funds']) for r in X)
    need((len(X), round(xg/1e6, 1), round(xf/1e6, 1), pct(fund+xf, total+xg), pct(fund, total+90.6e6)) == (16, 287.6, 130.5, 26.1, 21.7), 'the outlets left out')
    small = sum(r['dollars'] for r in G if r['giver_tax_number'] in ('141782466', '593652538', '311709466', '046649138', '751750059'))
    need(pct(fund+small, total) == 22.9, 'smaller sponsors')
    fid = sum(r['dollars'] for r in G if r['newsroom'] == 'States Newsroom' and r['giver_tax_number'] == '110303001'); first = 9213275; last = sum(r['dollars'] for r in G if r['newsroom'] == 'States Newsroom' and r['giver_tax_number'] == '110303001' and r['tax_year'] == '2024')
    need((round(100*fid/int(sn['income'])), round(100*(fid-last+first)/int(sn['income']))) == (73, 70), 'the two ways to lay the years')
    card = json.loads((R/'build/card.json').read_text(encoding='utf-8'))
    short = [want[g] for g in want if g != 'Hewlett Foundation']
    need([r['value'] for r in card['bars']['rows']] == short, 'bars')
    for r in card['bars']['rows']:
        need(r['label'] == f"${r['value']:.0f} million" or round(giver[{'Lilly Endowment': 'Lilly Endowment Inc'}.get(r['name'], r['name'])]/1e6) == int(r['label'][1:-8]), 'label '+r['label'])
    page = plain((R/'README.md').read_text(encoding='utf-8')); limits = plain((R/'LIMITS.md').read_text(encoding='utf-8'))
    for s in ('$1,705.8 million', '$388.9 million', '22.8 percent', '30.5 percent', '$188.3 million', '$72.9 million', '$99.6 million', '3,567 givers', '277 American nonprofit newsrooms', '$893.0 million', '$292.6 million', 'at 221 less, and at 62 of those nothing'):
        need(s in page, 'the page lacks '+s)
    for s in ('19.5 percent', '21.2 percent', '22.1 percent', '9.0 percent', '30.5 percent', '26.1 percent', '21.7 percent', '22.9 percent', '$287.6 million', '$130.5 million'):
        need(s in limits, 'the limits lack '+s)
    for l in re.findall(r'\]\((?!https:)([^)#]+)\)', (R/'README.md').read_text(encoding='utf-8')):
        need((R/l).is_file(), 'link '+l)
    S = rows(R/'sources.tsv')
    for r in S:
        if r['address'].startswith('tables/'):
            need(hashlib.sha256((T/r['file']).read_bytes()).hexdigest() == r['sha256'], r['file'])
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, '-B', str(R/'build/bigcard.py'), str(R/'build/card.json'), d+'/CARD.png'], check=True, stdout=subprocess.DEVNULL)
        from PIL import Image, ImageChops
        need(ImageChops.difference(Image.open(d+'/CARD.png').convert('RGB'), Image.open(R/'CARD.png').convert('RGB')).getbbox() is None, 'the card is drawn differently')
        need(Path(d+'/ALT.txt').read_text(encoding='utf-8') == (R/'ALT.txt').read_text(encoding='utf-8'), 'the card in words')
    if a.papers:
        text = {}
        for r in S:
            if not r['address'].startswith('tables/'):
                b = (a.papers/r['file']).read_bytes(); need(hashlib.sha256(b).hexdigest() == r['sha256'], r['file']); text[r['file']] = b.decode('utf-8', 'replace')
        said = {'irs_daf.html': 'Once the donor makes the contribution, the organization has legal control over it.', 'irs_i990sb.html': "the names and addresses of contributors aren't required to be made available for public inspection", 'dt.html': 'Your giving remains protected, secure, and, if you wish, anonymous.', 'fc_about.html': 'more than 395,000 donors', 'fc_daf.html': 'provide information about themselves on more than 90% of grants', 'texastribune_about.html': 'Editorial decisions are made by journalists alone and are not influenced by donors.', 'wiki_statesnewsroom.html': 'donors contributing $1,000 or more'}
        for f, s in said.items():
            need(s in plain(text[f]), 'not in '+f+': '+s)
        n = 0
        for f, b in text.items():
            m = re.search(r'(\d{18})\.xml$', f)
            if not m:
                continue
            need('<BusinessNameLine1>RESTRICTED<' in b, 'Schedule B of '+f)
            for g in ('842113822', '522128875'):
                there = sum(int(x) for t in re.findall(r'<RecipientTable>.*?</RecipientTable>', b, re.S) if f'<RecipientEIN>{g}<' in t for x in re.findall(r'<CashGrantAmt>(\d+)', t))
                name = {'842113822': 'States Newsroom', '522128875': 'RealClear Foundation'}[g]
                mine = sum(r['dollars'] for r in G if r['irs_file'] == m[1] and r['newsroom'] == name)
                need(there == mine, f'{name} in {f}: {there}, table {mine}'); n += there > 0
        need(n == 10, f'examples found in the returns {n}'); print('The two examples and every quotation are in their papers.')
    print(f'{len(G)} lines, {len(W)} newsrooms, ${total:,}, through funds ${fund:,}'); print('count: PASS')


main()
