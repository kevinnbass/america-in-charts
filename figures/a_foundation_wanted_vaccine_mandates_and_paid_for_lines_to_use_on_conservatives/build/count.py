"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document, reads the chart and the tax returns and counts again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
GUIDE, UN = 'uf_messageguide.pdf', 'ufl_vaccine_principles.pdf'
RETURNS = ('202233149349102638.xml', '202343139349100304.xml')
MESSAGES = ('Personal choice', 'Collective action', 'Clear instructions', 'Regret, child gets sick', 'Gather with loved ones', 'Vaccines save lives', 'Back to normal')
GROUPS = ('Conservatives', 'Wellness and alternative medicine', 'People who tend to believe conspiracies', 'Rural residents', 'Facing systemic barriers to access', 'Do not trust institutions', 'Low risk perception')


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', re.sub('[\x00-\x08]', '', s).replace('•', ' ')).strip()


def run(*a):
    return subprocess.run(a, capture_output=True, text=True, check=True).stdout


def text(p, page=0):
    """the words of a saved document, or of one page of it; the guide for the UN has two printed pages on each sheet"""
    if p.suffix == '.pdf':
        n = int(page or 0)
        n = n//2+1 if p.name == UN and n else n
        return clean(run('pdftotext', *(['-raw'] if p.name == UN else []), *(['-f', str(n), '-l', str(n)] if n else []), str(p), '-'))
    s = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix == '.html':
        s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', s)
    return clean(html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def found(p, page, words):
    s = text(p, page)
    return words in s and words+'zz' not in s


def chart(guide):
    """the ratings on pages 22 and 23, by where they stand on the page"""
    out = []
    for page, names, low, high in ((22, GROUPS[:1], 640, 700), (23, GROUPS[1:], 295, 570)):
        s = run('pdftotext', '-f', str(page), '-l', str(page), '-bbox', str(guide), '-')
        w = [(m[3], float(m[1]), float(m[2])) for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>([^<]+)</word>', s)]
        hits = sorted((y, x, z) for z, x, y in w if z in ('Most', 'Somewhat', 'Not', 'Effective') and low < y < high and x > 110)
        rows = []
        for y, x, z in hits:
            if not rows or y-rows[-1][0][0] > 20:
                rows.append([])
            rows[-1].append((y, x, z))
        need(len(rows) == len(names) and all(len(r) == 7 for r in rows), f'the chart on page {page}')
        for name, r in zip(names, rows):
            for m, (_, _, z) in zip(MESSAGES, sorted(r, key=lambda v: v[1])):
                out.append((name, m, {'Most': 'Most effective', 'Somewhat': 'Somewhat effective', 'Not': 'Not very effective'}.get(z, z), page))
    return out


def grant(p):
    s = p.read_text(encoding='utf-8', errors='replace')
    g = [x for x in re.findall(r'(?s)<GrantOrContributionPdDurYrGrp>.*?</GrantOrContributionPdDurYrGrp>', s) if '78420' in x]
    need(len(g) == 1 and 'florida u of col of journalism' in g[0].lower(), 'the grant in '+p.name)
    return int(re.search(r'<Amt>(\d+)</Amt>', g[0])[1]), int(re.search(r'<FMVAssetsEOYAmt>(\d+)<', s)[1])


def counted(papers):
    a, b = [grant(papers/f) for f in RETURNS]
    c = chart(papers/GUIDE)
    con = [r[2] for r in c if r[0] == 'Conservatives']
    first = [r for r in c if r[1] == 'Personal choice' and r[2] == 'Most effective']
    box = clean(text(papers/GUIDE, 15)).split('WHAT NOT TO SAY OR DO')[1].split('one’s life')[0].count('✖')
    whole, un = text(papers/GUIDE).lower(), text(papers/UN).lower()
    n = lambda s, *w: sum(len(re.findall(r'\b'+x+r'\b', s)) for x in w)
    ret = 'the tax returns, grants paid during the year, grant number 78420'
    rule = 'whole words in the full text, capitals or not'
    right, left = ('conservative', 'conservatives', 'republican', 'republicans'), ('liberal', 'liberals', 'democrat', 'democrats')
    return [('Paid to the University of Florida in 2021', f'${a[0]:,}', ret), ('Paid to the University of Florida in 2022', f'${b[0]:,}', ret),
            ('Both years together', f'${a[0]+b[0]:,}', 'the two sums above'),
            ('Assets of the foundation, end of 2021', f'${a[1]:,}', 'the return for 2021, fair market value'),
            ('Assets of the foundation, end of 2022', f'${b[1]:,}', 'the return for 2022, fair market value'),
            ('Groups of hesitant people that the chart rates', str(len({r[0] for r in c})), 'the chart on pages 22 and 23; the guide names eight groups and had too few answers for one'),
            ('Messages that the chart rates', str(len({r[1] for r in c})), 'the columns of the chart'),
            ('Groups where personal choice came first', str(len(first)), 'rated "Most effective" in the chart'),
            ('Messages rated above "Not very effective" for conservatives', str(sum(x != 'Not very effective' for x in con)), 'the row "Conservatives" on page 22'),
            ('Points under "What not to say or do"', str(box), 'the crosses in the box on page 15'),
            ('Guide of 2022: "conservative(s)" and "Republican(s)"', str(n(whole, *right)), rule), ('Guide of 2022: "liberal(s)" and "Democrat(s)"', str(n(whole, *left)), rule),
            ('Guide of 2020: "conservative(s)" and "Republican(s)"', str(n(un, *right)), rule), ('Guide of 2020: "liberal(s)" and "Democrat(s)"', str(n(un, *left)), rule)]


def check(args):
    Q, M, V, C = [draw_card.table(n) for n in ('quotations', 'messages_by_group', 'two_value_tables', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Foundation wanted vaccine mandates and paid for lines to use on conservatives\n\n![') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1200, 'headline or ALT')
    for r in Q:
        need('| '+r['exact words']+' |' in page, 'quotation on the page: '+r['key'])
    for g in GROUPS:
        need('| '+g+' | '+' | '.join(r['rating'] for r in M if r['group'] == g)+' |' in page, 'the chart on the page: '+g)
    for r in C:
        need(f"| {r['what']} | {r['number']} | {r['rule']} |" in page, 'number on the page: '+r['what'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            need(found(args.papers/r['saved file'], r['page'], r['exact words']), 'not in its document: '+r['key'])
        for r in V:
            need(found(args.papers/UN, 12, r['value']) and found(args.papers/UN, 12, r['table of the guide']), 'not in the guide: '+r['value'])
        need([(r['group'], r['message'], r['rating'], int(r['page'])) for r in M] == chart(args.papers/GUIDE), 'the chart, read again')
        need([(r['what'], r['number'], r['rule']) for r in C] == counted(args.papers), 'counted again')
        print(len(Q), 'quotations found, chart and returns read again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, k)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, AttributeError, OSError, IndexError, TypeError, subprocess.CalledProcessError) as exc:
        sys.exit('count: FAIL: '+str(exc))
