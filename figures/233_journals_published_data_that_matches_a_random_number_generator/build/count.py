"""count.py [--papers FOLDER] : counts the list of papers again, holds the two other tables, the page and the card against it, and stops at the first number that differs.
FOLDER: the three saved pages, under the names in sources.tsv; then the list itself is made again from them, and every quotation is looked up."""
import argparse, csv, hashlib, html, json, re, sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
SERVERS = {'bioRxiv', 'Research Square'}
DATA_FILE = 'data file, not used for the reported statistics'


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(name):
    with (ROOT/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def key(name):
    """one journal, one key: capitals, "&", a "The" in front and two subtitles make no second journal"""
    s = re.sub(r'\(.*?\)|^the ', '', html.unescape(name).lower().replace('&', 'and'))
    return re.sub('[^a-z0-9]', '', re.split(r'\s*:\s*(?=ccs|cardio)', s)[0])


def plain(s):
    s = re.sub(r'(?s)<(script|style).*?</\1>|<!--.*?-->', ' ', s)
    s = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s)))
    for a, b in ('’\'', '“"', '”"'):
        s = s.replace(a, b)
    return re.sub(r'\s+([,.])', r'\1', s)


def from_pages(folder):
    """the same list, out of the data inside the two groups' own pages"""
    b = (folder/'blacklight.html').read_text(encoding='utf-8')
    b = json.JSONDecoder().raw_decode(b[b.index('const DATA = ')+13:])[0]['papers']
    o = (folder/'mso_list.html').read_text(encoding='utf-8')
    o = ''.join(json.loads('"'+c+'"') for c in re.findall(r'self\.__next_f\.push\(\[1,"((?:[^"\\]|\\.)*)"\]\)', o))
    parts = [json.JSONDecoder().raw_decode(o[m.start()+9:])[0] for m in re.finditer(r'"papers":\[\{', o)]
    need([len(p) for p in parts] == [513, 51, 4], "the parts of the Observatory's list")
    got = {}
    for p in b:
        got[p['u'].lower()] = [key(p['j']), 'yes', 'no', '', '', 'yes' if p.get('r') else 'no']
    for part, name in zip(parts, ('finding', DATA_FILE)):
        for p in part:
            r = got.setdefault(p['doi'].lower(), [key(p['journal']), 'no', 'no', '', '', 'no'])
            need(r[0] == key(p['journal']), 'two journals for '+p['doi'])
            r[2:5] = 'yes', name, 'yes' if p['review'] == 'human' else 'no'
    return got, b


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    folder = a.parse_args().papers
    L, J = rows('tables/the_844_papers.tsv'), rows('tables/journals.tsv')
    yes = lambda r, c: r['on_'+c+'_list'] == 'yes'
    need(len(L) == len({r['paper'].lower() for r in L}) == 844 and all(r['paper'].startswith('https://doi.org/10.') for r in L), '844 different papers')
    need(all((r['kind'] == 'preprint server') == (r['journal'] in SERVERS) for r in L), 'the preprint servers')
    need(all(yes(r, 'blacklight') or yes(r, 'observatory') for r in L), 'a paper on neither list')
    I = [r for r in L if r['kind'] == 'journal']
    n, nb, no = Counter(r['journal'] for r in I), Counter(r['journal'] for r in I if yes(r, 'blacklight')), Counter(r['journal'] for r in I if yes(r, 'observatory'))
    need(len({key(j) for j in n}) == len(n), 'one journal under two names')
    need([(r['journal'], int(r['flagged_papers']), int(r['on_blacklight_list']), int(r['on_observatory_list']), r['ten_or_more']) for r in J] == [(j, c, nb[j], no[j], 'yes' if c >= 10 else 'no') for j, c in sorted(n.items(), key=lambda x: (-x[1], x[0].lower()))] or
         {r['journal']: (int(r['flagged_papers']), int(r['on_blacklight_list']), int(r['on_observatory_list']), r['ten_or_more']) for r in J} == {j: (c, nb[j], no[j], 'yes' if c >= 10 else 'no') for j, c in n.items()}, 'journals.tsv')
    few = [c for c in n.values() if c < 10]
    both = sum(yes(r, 'blacklight') and yes(r, 'observatory') for r in L)
    on_b, on_o = sum(yes(r, 'blacklight') for r in L), sum(yes(r, 'observatory') for r in L)
    need({r['what']: int(r['count']) for r in rows('tables/summary.tsv')} == {'journals': len(n), 'papers in journals': len(I), 'papers on preprint servers, left out': len(L)-len(I), 'papers on both lists': both, 'blacklight papers': on_b, 'observatory papers': on_o, 'largest count among journals under ten': max(few), 'journals with one paper': few.count(1)}, 'summary.tsv')
    only_file = [r for r in I if r['observatory_section'] == DATA_FILE and not yes(r, 'blacklight')]
    got = dict(journals=len(n), papers=len(I), preprints=len(L)-len(I), both=both, blacklight=on_b, observatory=on_o, named=len(n)-len(few), named_papers=len(I)-sum(few), few=len(few), few_papers=sum(few), most=max(few), one=few.count(1),
               journals_b=len({r['journal'] for r in L if yes(r, 'blacklight')}), journals_o=len({r['journal'] for r in I if yes(r, 'observatory')}), data_files=sum(r['observatory_section'] == DATA_FILE for r in L),
               without=len({r['journal'] for r in I if r not in only_file}), person=sum(r['observatory_reviewed_by_a_person'] == 'yes' for r in L), notes=sum(r['note_by_blacklight'] == 'yes' for r in L), sensors_b=nb['Sensors'], sensors_o=no['Sensors'])
    want = dict(journals=233, papers=839, preprints=5, both=220, blacklight=500, observatory=564, named=10, named_papers=459, few=223, few_papers=380, most=8, one=154, journals_b=136, journals_o=186, data_files=51, without=227, person=47, notes=8, sensors_b=2, sensors_o=37)
    need(got == want, str({k: (got[k], want[k]) for k in want if got[k] != want[k]}))
    page, limits = [(ROOT/p).read_text(encoding='utf-8') for p in ('README.md', 'LIMITS.md')]
    for t in ('# 233 journals', '**839 papers in 233 journals', '500 + 564 − 220 = 844', '| **All 233** | **839** |', '| 223 other journals, 1 to 8 papers each | 380 |', '154 of the 233 journals', '136 journals', '186 journals'):
        need(t in page, 'not on the page: '+t)
    for j, c in n.items():
        need(c < 10 or f'| {j} | {c} | {nb[j]} | {no[j]} |' in page, 'not on the page: '+j)
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw
    with Image.open(ROOT/'CARD.png') as saved:
        im = draw.picture()
        need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'CARD.png')
    need((ROOT/'ALT.txt').read_text(encoding='utf-8') == draw.alt(), 'ALT.txt')
    for r in rows('sources.tsv'):
        p = ROOT/r['file'] if (ROOT/r['file']).is_file() else folder/r['file'] if folder else None
        need(p is None or hashlib.sha256(p.read_bytes()).hexdigest() == r['sha256'], 'another version of '+r['file'])
    if folder:
        there, b = from_pages(folder)
        here = {r['paper'][16:].lower(): [key(r['journal']), r['on_blacklight_list'], r['on_observatory_list'], r['observatory_section'], r['observatory_reviewed_by_a_person'], r['note_by_blacklight']] for r in L}
        need(here == there, "the two groups' own lists")
        text = [plain((folder/p).read_text(encoding='utf-8')) for p in ('blacklight.html', 'mso_list.html', 'mso_findings.html')]
        need('220 of the papers with our findings overlap' in text[2] and 'while 344 do not' in text[2] and on_o-both == 344, 'the overlap that the Observatory prints')
        notes = ' '.join(plain(p['r']) for p in b if p.get('r'))
        quotes = re.findall(r'"([^"\n]{20,})"', page+limits)
        for q in quotes:
            need(any(plain(q) in t for t in [*text, notes]), 'not in the papers: '+q)
        need(len(quotes) > 5 and not any('this sentence stands nowhere' in t for t in text), 'the quotations')
        print("held against the two groups' own pages, with", len(quotes), 'quotations')
    print('839 papers in 233 journals; the card is drawn again, pixel for pixel')
    print('count: PASS')


if __name__ == '__main__':
    main()
