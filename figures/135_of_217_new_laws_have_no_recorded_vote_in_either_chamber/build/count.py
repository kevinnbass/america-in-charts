"""count.py : counts the laws again and holds every number of this page against the tables.
python3 -IB build/count.py --check              the tables, README.md, LIMITS.md, the card
python3 -IB build/count.py --status FOLDER      everything again from the four zip files BILLSTATUS-119-hr.zip, -s, -hjres, -sjres (or 119-hr.zip ...)
Any changed number ends it with a fault. ALL NUMBERS STAND HERE, IN ONE PLACE:"""
import collections, csv, hashlib, re, subprocess, sys, tempfile, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

N = {'laws': 217, 'neither': 135, 'one': 38, 'both': 44,
     'numbered': 147, 'numbered_neither': 79, 'numbered_one': 28, 'numbered_both': 40,
     'all': 269, 'all_neither': 182, 'naming': 52, 'no_number_yet': 70, 'disapprovals': 26,
     'second_laws': 228, 'second_neither': 145,
     '1993 and 1994': (324, 219, 55, 50), '2005 and 2006': (335, 235, 63, 37),
     'big': 12, 'big_both': 10, 'big_one': 2, 'twins': 3}
# recorded votes on other bills that the page names: bill, words of the official file
VOTES = {'hr11244': '205 - 216 (Roll no. 366)', 'hr530': '376 - 5 (Roll no. 115)', 'hr1442': '378 - 42 (Roll no. 108)', 's2296': '77 - 20', 'hr10167': 'Passed Senate without amendment by Unanimous Consent'}
FIVE = {'s5985': ('voice vote', 'voice vote', '2026-12-16', '2026-12-16'), 'hr10167': ('voice vote', 'unanimous consent', '2026-09-14', '2026-09-28'),
        's222': ('voice vote', 'unanimous consent', '2025-12-15', '2025-11-20'), 'hr8322': ('without objection', 'voice vote', '2026-04-17', '2026-04-17')}
P = Path(__file__).resolve().parent.parent
bad = []


def eq(what, got, want):
    if got != want:
        bad.append(f'{what}: {got}, the page says {want}')


def table(n):
    return list(csv.DictReader(open(P/'tables'/n, encoding='utf-8', newline=''), delimiter='\t'))


def groups(rows):
    c = collections.Counter(r['group'] for r in rows)
    return len(rows), c['neither'], c['one'], c['both']


def tables():
    A = table('laws_2025_2026.tsv')
    eq('laws twice in the table', len({r['bill'] for r in A}), len(A))
    for r in A:                                                   # the group follows from the two chambers
        k = (r['house'] == 'recorded vote')+(r['senate'] == 'recorded vote')
        eq(r['bill'], r['group'], ('neither', 'one', 'both')[k])
    R = [r for r in A if r['naming_law'] == 'no']
    eq('laws', groups(R), (N['laws'], N['neither'], N['one'], N['both']))
    M = [r for r in R if r['law'] != 'no number yet']
    eq('numbered laws', groups(M), (N['numbered'], N['numbered_neither'], N['numbered_one'], N['numbered_both']))
    eq('without a number', len(R)-len(M), N['no_number_yet'])
    eq('with naming laws', groups(A)[:2], (N['all'], N['all_neither']))
    eq('naming laws', len(A)-len(R), N['naming'])
    eq('second reader', groups([r for r in A if r['second_reader_naming_law'] == 'no'])[:2], (N['second_laws'], N['second_neither']))
    eq('disapprovals', sum('isapprov' in r['title'] and r['group'] == 'both' for r in R), N['disapprovals'])
    for b, w in FIVE.items():
        r = next(r for r in R if r['bill'] == b)
        eq(b, (r['house'], r['senate'], r['house_date'], r['senate_date']), w)
    eq('no law signed later than the count', max(r['signed'] for r in A) <= '2026-12-31', True)
    O = table('laws_1993_1994_and_2005_2006.tsv')
    for y in ('1993 and 1994', '2005 and 2006'):
        eq(y, groups([r for r in O if r['years'] == y and r['naming_law'] == 'no']), N[y])
    B = table('the_12_biggest_spending_laws.tsv')
    g = {r['bill']: r['group'] for r in R}
    for r in B:
        eq(r['bill'], r['group'], g[r['bill']])
        eq(r['bill']+' two billion', int(re.sub(r'\D', '', r['largest_sum_in_the_text'])) >= 2_000_000_000, True)
    eq('biggest', groups(B), (N['big'], 0, N['big_one'], N['big_both']))
    return A


def words():
    t = (P/'README.md').read_text(encoding='utf-8')
    l = (P/'LIMITS.md').read_text(encoding='utf-8')
    pc = lambda a, b: f'{round(100*a/b)}'
    row = lambda x: f'{x[0]} | {x[1]} ({pc(x[1], x[0])}%) | {x[2]} | {x[3]} |'
    need = [f"# {N['neither']} of {N['laws']} new laws have no recorded vote in either chamber", f"**{N['laws']}** | **{N['neither']} ({pc(N['neither'], N['laws'])}%)** | **{N['one']}** | **{N['both']}** |",
            row((N['numbered'], N['numbered_neither'], N['numbered_one'], N['numbered_both'])), row(N['1993 and 1994']), row(N['2005 and 2006']),
            f"{N['all_neither']} of {N['all']} ({pc(N['all_neither'], N['all'])}%)", f"With the {N['naming']} naming laws", f"{N['second_neither']} of {N['second_laws']} ({pc(N['second_neither'], N['second_laws'])}%)", f"The {N['big']} laws that print the biggest sums", f"{N['no_number_yet']} of the {N['laws']} had no law number yet"]
    for x in need:
        if x not in t:
            bad.append('not in README.md: '+x)
    for x in (f"include {N['disapprovals']} resolutions", f"{N['neither']} of {N['laws']-N['disapprovals']}", f"{N['no_number_yet']} of the {N['laws']} laws had been signed", f"gets {N['neither']-N['twins']} of {N['laws']}, {pc(N['neither']-N['twins'], N['laws'])} in 100", '205 to 216', '376 to 5', '378 to 42', '77 to 20'):
        if x not in l:
            bad.append('not in LIMITS.md: '+x)


W = re.compile(r'Yea-Nay Vote|Yeas and Nays|recorded vote|Roll no|Record Vote Number', re.I)
H = re.compile(r'Passed/agreed to in House|Passed House|On passage|suspend the rules and (pass|agree|concur)|House agreed to Senate|On motion .*(agree|concur)|On agreeing to the (conference report|Senate amendment)|agreed to in House', re.I)
S = re.compile(r'Passed/agreed to in Senate|Passed Senate|Senate agreed|Senate concurred|agreed to in Senate|passed with(out)? (an )?amendment', re.I)
NO = re.compile(r'Failed|not agreed|rejected|motion to proceed|cloture|motion to table|recommit|to H\. ?Res', re.I)


def status(folder):
    """from the official files: every measure signed by the President or with a public law number; group by the words of each passage and by the vote elements"""
    G = {}
    for t in ('hr', 's', 'hjres', 'sjres'):
        f = next((q for q in (Path(folder)/f'BILLSTATUS-119-{t}.zip', Path(folder)/f'119-{t}.zip') if q.exists()), None)
        if not f:
            raise SystemExit(f'no zip file for {t} in {folder}')
        z = zipfile.ZipFile(f)
        for n in z.namelist():
            b = z.read(n)
            k = re.search(r'119([a-z]+\d+)\.xml', n)[1]
            if k in VOTES and VOTES[k].encode() not in b:
                bad.append(f'{k}: the official file does not say {VOTES[k]}')
            if b'Signed by President' not in b and b'Became Public Law' not in b:
                continue
            x = ET.fromstring(b).find('bill')
            a = [(i.findtext('actionDate') or '', i.findtext('text') or '', i.findall('recordedVotes/recordedVote')) for i in x.findall('actions/item')]
            if any('Became Private' in i[1] for i in a) or not any(re.match('Signed by President|Became Public Law', i[1]) and i[0] <= '2026-12-31' for i in a):
                continue
            h = s = False
            for d, w, v in a:
                if NO.search(w) or not (W.search(w) or v):
                    continue
                if H.search(w):
                    h = True
                elif S.search(w):
                    s = True
            G[re.search(r'119([a-z]+\d+)\.xml', n)[1]] = ('neither', 'one', 'both')[h+s]
    T = {r['bill']: r['group'] for r in table('laws_2025_2026.tsv')}
    eq('laws in the files and not in the table', sorted(set(G)-set(T)), [])
    eq('laws in the table and not in the files', sorted(set(T)-set(G)), [])
    for b in sorted(set(G) & set(T)):
        eq(b+' in the official file', G[b], T[b])
    print('from the official files:', len(G), 'laws', dict(collections.Counter(G.values())))


def card():
    try:
        import PIL  # noqa: F401
    except ImportError:
        print('card: not drawn again, Pillow is missing')
        return
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, '-B', str(P/'build/draw_card.py'), d+'/CARD.png'], check=True, capture_output=True)
        from PIL import Image, ImageChops
        a, b = Image.open(d+'/CARD.png').convert('RGB'), Image.open(P/'CARD.png').convert('RGB')
        if a.size != b.size or ImageChops.difference(a, b).getbbox():
            bad.append('the card drawn again differs from CARD.png')


if __name__ == '__main__':
    tables()
    words()
    if '--status' in sys.argv:
        status(sys.argv[sys.argv.index('--status')+1])
    else:
        card()
    if bad:
        print('\n'.join('FAULT '+x for x in bad))
        raise SystemExit(1)
    print('count: PASS')
