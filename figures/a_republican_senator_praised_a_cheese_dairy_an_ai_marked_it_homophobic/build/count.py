"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the list again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from collections import Counter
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


def flat(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u2018', "'").replace('\ufb01', 'fi').replace('\ufb02', 'fl')


def words(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout
        return flat(re.sub(r'-\n', '', s))+' '+flat(s)
    s = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix in ('.htm', '.html'):
        s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)))
    return flat(s)


def check(args):
    A, K, N, M, S, Q = [draw_card.table(n) for n in ('the_337_phrases', 'phrases_on_the_card', 'what_was_counted', 'marks_by_label_and_party', 'the_two_senators', 'quotations')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    n = {r['what']: int(r['number']) for r in N}
    c = Counter(r['counted as'] for r in A)
    need(len(A) == n['phrases in the file'] == 337, '337 phrases')
    need((c['Republican'], c['Democrat'], c['neither'], c['no name']) == (n['examples from a Republican politician or the party'], n['examples from a Democrat'], n['examples from others who are named'], n['examples without a name']) == (99, 15, 121, 102), 'who says it')
    need(sum(r['names RationalWiki'] == 'yes' for r in A) == n['phrases whose source is RationalWiki'] == 179, 'RationalWiki')
    need((sum(r['label by the list'] == 'anti-liberal' for r in A), sum('anti-conservative' in r['label by the list'] for r in A)) == (n['phrases labeled anti-liberal'], n['phrases labeled anti-conservative']) == (7, 0), 'the labels')
    for r in K:
        need(sum(a['phrase'] == r['phrase'] and a['hidden meaning by the list'] == r['hidden meaning by the list'] and a['label by the list'] == r['label by the list'] for a in A) == 1, r['phrase'])
        need('| '+r['phrase']+' | '+r['hidden meaning by the list']+' | '+r['label by the list']+' |' in page, 'page: '+r['phrase'])
    for r in K[:7]:
        need(r['phrase'][0].upper()+r['phrase'][1:]+' = '+r['hidden meaning by the list']+'.' in alt, 'ALT: '+r['phrase'])
    cols = ('Republicans', 'Democrats', 'others or no party given', 'all')
    for r in M:
        need(sum(int(r[k]) for k in cols[:3]) == int(r['all']), 'row '+r['label'])
        need('| '+r['label']+' | '+' | '.join(f'{int(r[k]):,}' for k in cols)+' |' in page, 'page: '+r['label'])
    need([sum(int(r[k]) for r in M[:-1]) for k in cols] == [int(M[-1][k]) for k in cols] == [1761, 1464, 110, 3335], 'the marks')
    need((n['of these, by Republicans'], n['of these, by Democrats'], n['marked passages from Congress'], n['marked passages']) == (1761, 1464, 3335, 16258), 'the collection')
    for r in N:
        need(f"| {r['what']} | {int(r['number']):,} | {int(r['of']):,} |" in page, 'page: '+r['what'])
    for r in S:
        need('"'+r['sentence']+'" | '+r['phrase']+' | '+r['label']+' | '+r['hidden meaning']+' |' in page, 'page: '+r['speaker'])
    need(page.startswith('# A Republican senator praised a cheese dairy. An AI marked it homophobic.\n'), 'headline')
    for x in ('1,464', '1,761'):
        need(all(x in s for s in (page, limits, alt)), x)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {f: words(args.papers/f) for f in {r['file'] for r in Q}}
        for r in Q:
            need(flat(r['words']) in text[r['file']] and flat(r['words'])+'zz' not in text[r['file']], 'quotation: '+r['words'][:60])
        with (args.papers/'glossary.tsv').open(encoding='utf-8', newline='') as f:
            G = list(csv.DictReader(f, delimiter='\t'))
        need(len(G) == 337, 'the list')
        for a, g in zip(A, G):
            need(a['phrase'] == g['Dogwhistle'].strip() and a['hidden meaning by the list'] == g['Covert (in-group) meaning'].strip().replace('\n', ' ') and a['who says the example, by the list'] == g['Speaker Context'].strip(), 'list, row '+a['row'])
        need(sum('rationalwiki' in (g['Source']+g['Link']).lower().replace(' ', '') for g in G) == 179, 'RationalWiki, counted again')
        print(len(Q), 'quotations found, 337 phrases compared.')
        try:
            import pyarrow.parquet as pq
        except ImportError:
            print('pyarrow is missing: the collection was compared by its hash only.')
        else:
            R = pq.read_table(args.papers/'silent_signals.parquet').to_pylist()
            G = Counter((r['ingroup'], r['party']) for r in R if r['chamber'])
            need(len(R) == 16258 and sum(G.values()) == 3335, 'the collection, counted again')
            for r in M[:-1]:
                need((G[r['label'], 'R'], G[r['label'], 'D']) == (int(r['Republicans']), int(r['Democrats'])), 'label '+r['label'])
            for r in S:
                x = R[int(r['record'])]
                need((x['speaker'], x['content'].strip(), x['ingroup'], x['definition']) == (r['speaker'], r['sentence'], r['label'], r['hidden meaning']), r['speaker'])
            print('16,258 marked passages counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)\)', page+limits):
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
