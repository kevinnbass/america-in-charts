#!/usr/bin/env python3
"""The eight senators with Sam Bankman-Fried's money at the hearing of Dec. 1, 2022: makes tables/ from sources/ and tests every number of the post.
  python3 build/count.py                    writes tables/*.tsv, then tests
  python3 build/count.py --check            writes nothing; exit 1 when a number or a table has changed
  python3 build/count.py --hearing FILE     counts the speakers and the quotations again in the hearing's text (first address in sources.tsv, saved as FILE)
Python 3, standard library only."""
import csv, datetime, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
GIFTS, SHARES, SPOKE = tsv('gifts_as_first_received'), tsv('joint_fund_shares'), tsv('who_spoke')
FIRST = dict(Stabenow='Debbie', Gillibrand='Kirsten', Boozman='John', Thune='John', Durbin='Dick', Smith='Tina', Hoeven='John', Booker='Cory')
TOLD = {'Durbin'}
PARTY = {r['senator']: r['party_state'] for r in SPOKE}
def add(rows, **k): return sum(int(r['dollars']) for r in rows if all(r[a] in b for a, b in k.items()))
def eight():
    """senator: (direct, through a joint fund, together): what reached the senator's campaign and leadership PAC"""
    own = ('campaign', 'leadership PAC'); o = {}
    for s in FIRST: d = add(GIFTS, senator=[s], kind=own); j = add(SHARES, joint_fund_of=[s], kind=own); o[s] = (d, j, d + j)
    return dict(sorted(o.items(), key=lambda x: (-x[1][2], x[0])))
def tables():
    E = eight(); o = {}; order = {r['senator']: int(r['order_of_first_words']) for r in SPOKE}
    o['1_the_eight_senators.tsv'] = [['senator', 'party_state', 'given_directly', 'share_of_a_joint_fund', 'reached_own_campaign_and_pac', 'told_the_hearing']] + [[f'{FIRST[s]} {s}', PARTY[s], *v, 'yes, page 34' if s in TOLD else 'no'] for s, v in E.items()] + [['together', '', *(sum(v[i] for v in E.values()) for i in range(3)), '']]
    o['2_every_gift.tsv'] = [['senator', 'committee', 'committee_id', 'kind', 'date', 'dollars', 'fec_report', 'fec_image']] + [list(r.values()) for r in GIFTS]
    o['3_where_the_joint_fund_money_went.tsv'] = [['joint_fund_of', 'received_by', 'committee_id', 'kind', 'dollars', 'fec_report', 'fec_image']] + [list(r.values()) for r in SHARES]
    o['4_the_17_who_spoke.tsv'] = [['order', 'senator', 'party_state', 'bankman_fried_money_in_fec_records']] + [[order[r['senator']], r['senator'], r['party_state'], E[r['senator']][2] if r['senator'] in E else 'none seen'] for r in SPOKE]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in o.items()}
bad = []
def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
def check():
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    E = eight()
    ok('each senator', {s: v[2] for s, v in E.items()}, dict(Boozman=10800, Gillibrand=10800, Stabenow=10800, Thune=10800, Durbin=7900, Hoeven=5800, Smith=5800, Booker=5700))
    ok('together', sum(v[2] for v in E.values()), 68400)
    ok('with the state party\'s share', add(GIFTS), 78400); ok('the difference is the state party', add(GIFTS) - 68400, add(SHARES, kind=['state party']))
    ok('without joint funds: senators, dollars', (sum(v[0] > 0 for v in E.values()), sum(v[0] for v in E.values())), (6, 46800))
    for s, n in (('Stabenow', 20800), ('Gillibrand', 10800)): ok(f'the shares of the {s} fund add up to the gift', (add(SHARES, joint_fund_of=[s]), add(GIFTS, senator=[s])), (n, n))
    ok('Durbin\'s campaign gift', add(GIFTS, senator=['Durbin'], kind=['campaign']), 2900)
    ok('each of the eight had campaign money', all(add(GIFTS, senator=[s], kind=['campaign']) + add(SHARES, joint_fund_of=[s], kind=['campaign']) > 0 for s in E))
    ok('parties', tuple(sum(PARTY[s][0] == p for s in E) for p in 'DR'), (5, 3))
    ok('senators who spoke, the eight among them', (len(SPOKE), set(E) <= set(PARTY)), (17, True))
    d = datetime.date.fromisoformat([r for r in GIFTS if r['senator'] == 'Stabenow'][0]['date']); ok('days from the gift to his testimony', (datetime.date(2022, 2, 9) - d).days, 27)
    o = [r['senator'] for r in SPOKE]; i = o.index('Durbin'); ok('of the eight: first spoke before Durbin, after Durbin', ([s for s in o[:i] if s in E], [s for s in o[i + 1:] if s in E]), (['Stabenow', 'Boozman', 'Smith', 'Gillibrand', 'Thune'], ['Hoeven', 'Booker']))
def hearing(f):
    t = html.unescape(re.sub(r'<[^>]+>', '', open(f, encoding='utf-8', errors='replace').read())); names = []
    for n in re.findall(r'(?m)^    (?:Chairwoman|Senator) ([A-Z][a-z]+)\.', t): n in names or names.append(n)
    ok('speakers in the hearing\'s text', names, [r['senator'] for r in SPOKE]); flat = re.sub(r'\s+', ' ', t)
    for q in ('Did he ever contribute to your campaign?', 'Oh, no. I never heard of the man.', 'You are wrong, Senator. He contributed to you.', 'Mr. Bankman-Fried, my contributor', 'At worst, Sam Bankman-Fried and his inner circle lied to and stole from over one million customers', 'Sam Bankman-Fried did give a lot of feedback, as did many others', 'so far out of compliance'): ok('in the text: ' + q, q in flat)
    ok('a made-up sentence is not in the text', 'He also contributed to me' in flat, False)
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    check()
    if a[:1] == ['--hearing']: hearing(a[1])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
