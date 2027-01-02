#!/usr/bin/env python3
"""The Communications Decency Act of 1996: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
N = {r['what']: float(r['number']) for r in read('counts.tsv')}
VOTES, WORDS = read('roll_call_263.tsv'), read('passages.tsv')
def n(k): return int(N[k])
def listings(): return sum(n('listings_downloads_' + k) for k in ('known', 'partly_known', 'unknown'))
def posts(): return n('posts_groups_without_pornography') + n('posts_groups_with_pornography')
def share(): return 100 * n('posts_groups_with_pornography') / posts()
def vote(v, party=None): return sum(r['vote'] == v and party in (None, r['party']) for r in VOTES)
def words(start):
    r = [r['words'] for r in WORDS if r['words'].startswith(start)]; assert len(r) == 1, start; return r[0]
def tables():
    T = {'1_the_two_counts.tsv': [['count', 'number', 'what_it_is'],
            ['named in the Senate', n('pictures_named_by_grassley'), 'pictures "all on the Internet", Senator Grassley, June 26, 1995'],
            ['listings in the study', listings(), 'file listings of adult bulletin boards'],
            ['picture posts in the study', posts(), f"{n('newsgroups')} alt.binaries newsgroups, seven days"],
            ['of these, in groups with pornography', n('posts_groups_with_pornography'), f"{n('newsgroups_with_pornography')} newsgroups"],
            ['of these, in groups without', n('posts_groups_without_pornography'), f"{n('newsgroups') - n('newsgroups_with_pornography')} newsgroups"]],
         '2_the_vote_by_party.tsv': [['party', 'yea', 'nay']] + [[p, vote('Yea', c), vote('Nay', c)] for p, c in (('Republicans', 'R'), ('Democrats', 'D'))] + [['all', vote('Yea'), vote('Nay')]],
         '3_the_days.tsv': [['day', 'what']] + [['1995-06-14', f"The Senate adopts the Exon-Coats amendment, {vote('Yea')} to {vote('Nay')}"], ['1995-06-26', 'Senator Grassley reads the 83.5 percent to the Senate; Time has the study on its cover, dated July 3'], ['1995-07-24', "Time prints the professors' criticism; the Senate Judiciary Committee holds a one-day hearing"], ['1996-02-08', 'The Communications Decency Act becomes law'], ['1996-06-11', 'Three federal judges block the two bans'], ['1997-06-26', 'The Supreme Court strikes them down'], ['2026-05-11', 'Senator Grassley reports S. 3062, the GUARD Act on AI chatbots, to the full Senate']]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return [f"| Pictures \"all on the Internet\", as Senator Grassley said | {n('pictures_named_by_grassley'):,} |", f'| File listings of adult bulletin boards in the study | {listings():,} |', f'| Picture posts in the study: 32 newsgroups, seven days | {posts():,} |',
            f"| Of these, in the 17 groups with pornography | {n('posts_groups_with_pornography'):,} ({N['percent_printed']}%) |", f"| Of these, in the 15 groups without | {n('posts_groups_without_pornography'):,} |",
            f"| Senate vote of June 14, 1995 | {vote('Yea')} to {vote('Nay')} |", f"| Republicans | {vote('Yea', 'R')} to {vote('Nay', 'R')} |", f"| Democrats | {vote('Yea', 'D')} to {vote('Nay', 'D')} |",
            f"| Internet users at the trial in 1996, about | {n('users_at_trial_1996') // 10**6} million |", f"| Internet users in 2025, estimated | {n('users_2025') // 10**9} billion |"]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the table on the page', [l for l in page if l.startswith('| ') and not l.startswith('| What')] == page_rows())
    ok('listings, as the study prints them', listings(), 917410)
    ok('picture posts', posts(), 5033)
    ok('share, cut and not rounded', int(share() * 10) / 10, N['percent_printed'])
    ok('senators', len(VOTES), 100)
    ok('yea and nay', [vote('Yea'), vote('Nay')], [84, 16])
    ok('the number in the Senate speech', '83.5 percent of the 900,000 images' in words('83.5 percent of all'))
    ok('the numbers in the study', all(x in words('Seventeen of') for x in ('thirty-two', '827', '4206', '83.5%')))
    ok('passages', len(WORDS), 23)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
