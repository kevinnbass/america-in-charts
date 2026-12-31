"""count.py [--papers FOLDER] : counts the table of the 500 papers again and runs the generator for the 350 scores, holds the page and the two cards against them, and stops at the first number that differs.
FOLDER: Blacklight's two pages and CSV and the study's full text, saved under the names in sources.tsv; then the tables are held against them, too."""
import argparse, csv, hashlib, html, re, sys
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
csv.field_size_limit(10**8)


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p, tab='\t'):
    with p.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=tab))


def scores():
    """the 350 scores of the Alzheimer's study against NumPy's generator"""
    S = rows(ROOT/'tables'/'the_350_scores.tsv')
    need([int(r['place']) for r in S] == list(range(6100, 6450)), 'the places of the 350 scores')
    need([(r['model'], r['trait'], int(r['run'])) for r in S] == [(m, f'Feature {g}', n) for m in ('MedNet', 'UNet') for g in range(7) for n in range(1, 26)], 'the 14 groups of 25')
    v, z, a, c = (np.array([float(r[k]) for r in S]) for k in ('score', 'generator_number', 'fitted_average', 'fitted_spread'))
    groups = {(r['model'], r['trait']): (r['fitted_average'], r['fitted_spread']) for r in S}
    need(len({(r['model'], r['trait'], r['fitted_average'], r['fitted_spread']) for r in S}) == len(groups) == 14, 'one average for each group')
    need({(m, s) for (m, _), (_, s) in groups.items()} == {('MedNet', '0.18'), ('UNet', '0.16')}, 'the 2 spreads')
    need(sorted(float(x) for x, _ in groups.values())[:2] == [.0237, .0239], 'the two deep dips')
    run = lambda seed: np.random.RandomState(seed).standard_normal(6450)[6100:]
    need(np.abs(run(42)-z).max() < 1e-12, "the generator's numbers")
    hits = {seed: int((np.abs(a*(1+c*run(seed))-v) < (1e-14 if seed == 42 else 1e-6)).sum()) for seed in (41, 42, 43)}
    need(hits == {41: 0, 42: 350, 43: 0}, 'the match '+str(hits))
    same = [(v[k+1] > v[k]) == (z[k+1] > z[k]) for k in range(349) if (k+1) % 25]
    need(len(same) == sum(same) == 336, 'the rises and falls')
    return S


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true', help='the same as without it')
    a.add_argument('--papers', type=Path)
    papers = a.parse_args().papers
    L, J, N = [rows(ROOT/'tables'/n) for n in ('the_500_papers.tsv', 'papers_by_journal.tsv', 'the_8_notes.tsv')]
    C = Counter(r['journal'] for r in L)
    need(len(L) == len({r['paper'] for r in L}) == 500 and all(r['paper'].startswith('https://doi.org/10.') for r in L), '500 different papers')
    need({r['journal']: int(r['papers']) for r in J} == C, 'papers_by_journal.tsv')
    nature = {j: n for j, n in C.items() if 'Nature' in j.split()}
    apart = {r['journal'] for r in J if r['bar_on_the_picture'] == r['journal']}
    for r in J:
        want = r['journal'] if r['journal'] in apart else 'other journals with Nature in their name' if r['journal'] in nature else 'all other journals'
        need(r['bar_on_the_picture'] == want, 'the bar of '+r['journal'])
    rest = [n for j, n in C.items() if j not in nature and j not in apart]
    noted = [r for r in L if r['note_by_blacklight'] == 'yes']
    need([r['paper'] for r in noted] == [r['paper'] for r in N], 'the notes')
    year = Counter(r['year'] for r in L)
    got = dict(journals=len(C), nature=sum(nature.values()), nature_journals=len(nature), others=500-sum(nature.values()), other_journals=len(C)-len(nature), rest=sum(rest), rest_journals=len(rest), rest_most=max(rest),
               notes=len(N), notes_nature=sum(r['journal'] in nature for r in N), regrets=sum('regrets the error' in r['note, word for word'] for r in N), y2026=year['2026'], y2025=year['2025'], first=min(year),
               same_prefix=sum(r['paper'].startswith('https://doi.org/10.1038/') for r in L if r['journal'] in ('Communications Biology', 'Scientific Reports')), aging=C['Nature Aging'],
               study=sum(r['paper'] == 'https://doi.org/10.1038/s43587-026-01121-2' and r['journal'] == 'Nature Aging' for r in L))
    want = dict(journals=136, nature=207, nature_journals=14, others=293, other_journals=122, rest=172, rest_journals=115, rest_most=7, notes=8, notes_nature=5, regrets=2, y2026=220, y2025=140, first='2014', same_prefix=26, aging=2, study=1)
    need(got == want, str({k: (got[k], want[k]) for k in want if got[k] != want[k]}))
    need(all(r['paper'].startswith('https://doi.org/10.1038/') for r in L if r['journal'] in nature), 'the prefix 10.1038')
    S350 = scores()
    page, limits = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
    for t in ('**207 of the 500', '14 journals', '136 journals', '41%', '220 of the 500', '140 from 2025', '| Nature Communications | 168 |', '| Nature | 20 |', '| 12 other journals with Nature in their name | 19 |', '| 115 other journals, 7 papers or fewer each | 172 |', '| **All** | **500** |', 'all 350', '14 groups of 25', '14 averages and 2 spreads', 'all 336 rises and falls'):
        need(t in page, 'not on the page: '+t)
    need(round(100*207/500) == 41 and 7*2*25 == 350, 'the share or the 350')
    for j, n in nature.items():
        need(f'{j} {n}' in page or f'| {j} | {n} |' in page, 'not on the page: '+j)
    for j in apart:
        need(f'| {j} | {C[j]} |' in page, 'not on the page: '+j)
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw, draw_2
    one, two = draw.picture(), draw_2.picture()
    for im, name, w in ((one, 'CARD.png', one.width), (one, 'CARD_1000.png', 1000), (one, 'CARD_390.png', 390), (two, 'CARD_2.png', two.width), (two, 'CARD_2_1000.png', 1000), (two, 'CARD_2_390.png', 390)):
        z = im if w == im.width else im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)
        with Image.open(ROOT/name) as saved:
            need(saved.size == z.size and ImageChops.difference(saved.convert('RGB'), z).getbbox() is None, 'the picture '+name)
    need((ROOT/'ALT.txt').read_text(encoding='utf-8') == draw.alt(), 'ALT.txt')
    need((ROOT/'ALT_2.txt').read_text(encoding='utf-8') == draw_2.alt(), 'ALT_2.txt')
    for r in rows(ROOT/'sources.tsv'):
        p = ROOT/r['file'] if (ROOT/r['file']).is_file() else papers/r['file'] if papers else None
        need(p is None or hashlib.sha256(p.read_bytes()).hexdigest() == r['sha256'], 'another version of '+r['file'])
    if papers:
        S = rows(papers/'seeded_in_paper.csv', ',')
        need([(r['journal'].strip(), r['year'], r['paper_link']) for r in S] == [(r['journal'], r['year'], r['paper']) for r in L], "Blacklight's CSV")
        need([re.sub(r'\s+', ' ', r['note']).strip() for r in S if r['note'].strip()] == [r['note, word for word'] for r in N], 'the notes in the CSV')
        t = (papers/'papers-report-rng-data.html').read_text(encoding='utf-8')
        inside = re.findall(r'\{"j":"((?:[^"\\]|\\.)*)","y":\d+,"t":', t)
        need(Counter(html.unescape(j.encode().decode('unicode_escape') if '\\u' in j else j).strip() for j in inside) == C, 'the list inside the page')
        plain = lambda x: re.sub(r'\s+([,.])', r'\1', re.sub(r'\s+', ' ', x)).replace('’', "'")
        body = plain(html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', t))))
        study = next(r for r in S if r['paper_link'].endswith('s43587-026-01121-2'))
        study = study['title']+' '+study['summary']
        recipe = (papers/'PMC13190282.html').read_text(encoding='utf-8')
        need({n: v for v, n in re.findall(r'>(0\.\d+)<br><span class="dn">draw (\d+)</span>', recipe)} == {r['place']: r['score'] for r in S350}, "the 350 scores on Blacklight's page")
        for m, k in (('MedNet', 'mednet_means'), ('UNet', 'unet_means')):
            got = re.findall(r'0\.\d+', re.sub('<[^>]+>', '', re.search(k+r'[\s\S]*?\]', recipe)[0]))
            need(got == [r['fitted_average'] for r in S350 if r['model'] == m and r['run'] == '1'], 'the averages of '+m)
        body += ' '+' '.join(plain(html.unescape(re.sub('<[^>]+>', ' ', x))) for x in (recipe, (papers/'PMC13190282.xml').read_text(encoding='utf-8')))
        for q in ['Partly fitted.', *re.findall(r'"([^"\n]{20,})"', page+limits)]:
            need(plain(q) in body or plain(q) in plain(study) or any(plain(q) in plain(r['note, word for word']) for r in N), 'not in the papers: '+q)
        print("held against Blacklight's page and CSV")
    print('350 of 350 scores match NumPy, seed 42; none with seed 41 or 43')
    print('207 of 500 papers in', len(nature), 'journals with Nature in their name; both cards are drawn again, pixel for pixel')
    print('count: PASS')


if __name__ == '__main__':
    main()
