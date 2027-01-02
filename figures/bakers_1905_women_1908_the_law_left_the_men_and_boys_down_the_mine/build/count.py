#!/usr/bin/env python3
"""Writes the tables from sources/passages.tsv. --check makes them again and stops on any change.
texts=FOLDER also looks up every passage in pages that you saved yourself as plain text (Python 3 alone)."""
import csv, glob, io, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = {r['key']: r for r in csv.DictReader(open(f'{ROOT}/sources/passages.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
w = lambda k: P[k]['words']
N = {'five': 5, 'ten': 10, 'twelve': 12, 'thirteen': 13, 'six': 6, 'three': 3, 'eight': 8}
def num(k, pat): return re.search(pat, w(k)).group(1)
def facts():
    asked, got = N[num('thirteen', r'under (\w+) years')], N[num('final', r'age of (\w+) years')]
    assert N[num('ten', r'age of (\w+)')] == got and 'total exclusion of all females' in w('females') and 'employment of females in mines was also prohibited' in w('final')
    total, share = int(num('badge', r'the ([\d,]+)').replace(',', '')), int(num('badge', r'some (\d+) per'))
    return dict(asked=asked, got=got, total=total, share=share, drawn=round(total * share / 100), years=int(P['badge']['day'][:4]) - int(P['draw']['day'][:4]), between=int(P['muller']['day'][:4]) - int(P['lochner']['day'][:4]),
                inside=num('inside', r'([\d,]+) men'), later=num('later', r'as many as (\d+)'), road=N[num('butler', r'for (\w+) days')], roadhours=N[num('butler', r'less than (\w+) hours')], bhours=N[num('bunting', r'more than (\w+) hours')], over=N[num('bunting3', r'exceed (\w+) hours')], pay=num('butler3', r'\$(\d+)'), masks=num('masks', r'About (\d+)'))
def tables():
    f = facts(); first = 'four hundred and seventy-six'; assert w('resolution').startswith(first)
    return {'1_who_came_out_of_the_mine_1842.tsv': [('who', 'work underground after the law of 1842'), ('Women, every age', 'banned'), ('Girls, every age', 'banned'), (f'Boys under {f["got"]}', 'banned'), (f'Boys of {f["got"]} and older', 'allowed'), ('Men', 'allowed'), (f'Boys from {f["got"]} to {f["asked"] - 1}, as Lord Ashley had first asked', 'banned')],
        '2_the_laws_year_by_year.tsv': [('year', 'who decided', 'what', 'for whom'), ('1842', 'Parliament, London', f'out of the mines at every age; boys out only under {f["got"]}', 'women and girls'), ('1905', 'U.S. Supreme Court', 'limit of ten hours a day struck down', 'bakery workers, New York'), ('1908', 'U.S. Supreme Court', 'limit of ten hours a day upheld', 'women in factories and laundries, Oregon'), ('1916', 'U.S. Supreme Court', f'{f["road"]} days of road work a year, at least {f["roadhours"]} hours each, unpaid, or ${f["pay"]}, or a substitute: upheld', 'able-bodied men over 21 and under 45, Florida'), ('1917', 'U.S. Supreme Court', f'limit of {f["bhours"]} hours a day, {f["over"]} more at time and a half: upheld', 'everybody in mills and factories, Oregon'), ('1943', 'British government', 'sent to the mines by a draw of digits instead of the army', 'men born in 1918 or later who were due for call-up')],
        '3_the_numbers.tsv': [('what', 'number', 'who says it'), ('men who worked underground in the Hawks Nest Tunnel', f['inside'], P['inside']['source']), ('tunnel workers dead', '476', P['resolution']['source']), ('tunnel workers dead, highest estimate of a study of 1986', f['later'], P['later']['source']), ('deaths from silicosis that one doctor knew of', '15', 'the doctor, in a letter in the hearings, pages 79 and 80'), ('engineers with masks', f'about {f["masks"]}', 'an engineer, hearings, page 56'), ('men in the British scheme, 1943 to 1948', f'about {f["total"]:,}', P['badge']['source']), ('of them picked by the draw', f'{f["share"]} percent, about {f["drawn"]:,}', 'the same; the product is ours'), ('years from the draw to the badge', str(f['years']), '1943 to 2007')],
        '4_what_the_papers_say.tsv': [('source', 'day', 'place', 'words')] + [(r['source'], r['day'], r['place'], r['words']) for r in P.values()]}
def text(rows): return ''.join('\t'.join(r) + '\n' for r in rows)
if __name__ == '__main__':
    bad = 0; T = tables(); f = facts()
    for n, rows in T.items():
        p = f'{ROOT}/tables/{n}'
        if '--check' in sys.argv: ok = open(p, encoding='utf-8').read() == text(rows); bad |= not ok; print('ok  ' if ok else 'DIFF', n)
        else: open(p, 'w', encoding='utf-8').write(text(rows)); print('wrote', n)
    if '--check' in sys.argv:
        R = open(f'{ROOT}/README.md', encoding='utf-8').read()
        for s in [f'| {r[0]} | {r[1]} |' for r in T['1_who_came_out_of_the_mine_1842.tsv'][1:6]] + [f'| {r[0]} | {r[1]} |' for r in T['3_the_numbers.tsv'][1:]] + [f'| {r[0]} | {r[1]} |' for r in T['2_the_laws_year_by_year.tsv'][1:]] + [w(k) for k in ('lochner', 'muller', 'sacrifice', 'mother')]:
            if s not in R: bad = 1; print('DIFF README:', s)
    for a in sys.argv[1:]:
        if a.startswith('texts='):
            norm = lambda s: re.sub(r'\W+', ' ', s.replace('\u00ad', '')).strip().lower(); B = [norm(open(g, encoding='utf-8', errors='replace').read()) for g in glob.glob(a[6:] + '/*.txt')]
            for k in P: hit = any(norm(w(k)) in b for b in B); bad |= not hit; print('found' if hit else 'MISSING', k)
    if '--check' in sys.argv or len(sys.argv) > 1: print('SOMETHING CHANGED' if bad else 'ALL OK')
    sys.exit(bad)
