"""count.py --check : adds the page's numbers up again and looks for every quotation in the saved passages. Needs only Python."""
import csv, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise SystemExit('FAIL: '+what)


def rows(name):
    with (ROOT/'tables'/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def plain(s):
    return re.sub(r'[^a-z0-9%.]+', '', re.sub(r'(?<=\d)[\s,](?=\d{3})', '', s).lower())


def main():
    paper = (ROOT/'sources/bmj_2026_passages.txt').read_text(encoding='utf-8')
    page, limits = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md'))
    P = plain(paper)
    c = {r['country_of_first_author']: r for r in rows('by_country.tsv')}
    need(len(c) == 8, 'eight rows by country')
    for k, r in c.items():
        need(plain(r['flagged']) in P, k+': flagged number is not in the study')
        if r['cancer_papers'].isdigit():
            a, b = int(r['flagged']), int(r['cancer_papers'])
            need(str(b) in P, k+': total is not in the study')
            need(f'{100*a/b:.2f}' == r['percent_recounted'], k+': percent')
            need(round(100*a/b) == round(float(r['percent_as_printed'])), k+': not the printed percent')
            need(f'{a:,}' in page and f'{b:,}' in page, k+': not on the page')
    for b in json.loads((ROOT/'build/card.json').read_text(encoding='utf-8'))['bars']['rows']:
        r = c[b['name'].replace('All countries', 'All papers')]
        want = round(float(r['percent_as_printed']))
        need(b['label'] == f'{want}%' and abs(b['value']-float(r['percent_recounted'] if r['cancer_papers'].isdigit() else want)) < 0.006, b['name']+': bar on the card')
    for r in rows('over_time.tsv'):
        if r['flagged'].isdigit():
            a, b = int(r['flagged']), int(r['cancer_papers'])
            need(str(a) in P and str(b) in P, r['when']+': not in the study')
            need(f'{100*a/b:.2f}' == r['percent'], r['when']+': percent')
    allf, alln = 261245, 2647471
    cf, cn = int(c['China']['flagged']), int(c['China']['cancer_papers'])
    need(round(100*cf/allf) == 68 and '68% of the flagged' in page, 'share of China among the flagged')
    need((allf-cf, alln-cn) == (83338, 2149799) and f'{100*(allf-cf)/(alln-cn):.1f}' == '3.9', 'without China')
    sens, spec, prev = 0.87, 0.96, 0.10
    ppv = sens*prev/(sens*prev+(1-spec)*(1-prev))
    need(round(ppv, 1) == 0.7, "the authors' 0.7")
    need(round(allf*0.7, -4) == 180000, 'about 180,000')
    right = []
    for r in rows('how_good_is_the_ai.tsv'):
        a, b, d, e = (int(r[k]) for k in ('mill_papers_found', 'mill_papers', 'good_papers_cleared', 'good_papers'))
        need(all(str(x) in P for x in (a, b, d, e)), r['test'])
        se, fp, q = a/b, 1-d/e, allf/alln
        true = (q-fp)/(se-fp)
        right.append(round(se*true*alln, -3))
    need(right == [153000, 241000] and all(f'{int(x):,}' in page and f'{int(x):,}' in limits for x in right), f'right flags from the two tests: {right}')
    n = 0
    for name, text in (('README.md', page), ('LIMITS.md', limits)):
        for q in re.findall(r'"([^"]+)"', text):
            if q in ('paper mills', 'one in ten cancer papers is fake', 'low'):
                continue
            n += 1
            need(plain(q).strip('.') in P, f'{name}, a quotation that is not in the passages: {q}')
    need(n >= 9, f'only {n} quotations found')
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, f = line.split('  ', 1)
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'changed: '+f)
    print(f'261,245 of 2,647,471 = 9.87%. China {100*cf/cn:.1f}%, without China {100*(allf-cf)/(alln-cn):.1f}%. Right flags: about 180,000 by the authors\' 0.7, {int(right[0]):,} and {int(right[1]):,} by the two tests. {n} quotations found.')
    print('count: PASS')


if __name__ == '__main__':
    main()
