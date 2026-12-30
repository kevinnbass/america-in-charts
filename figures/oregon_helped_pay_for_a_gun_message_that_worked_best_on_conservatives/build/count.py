"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words again."""
import argparse
import csv
import hashlib
import html
import json
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
B, R, P = 'oregon_brochure_2023.pdf', 'osu_cascades_release_2017.txt', 'plos_one_2026.txt'
RULES = [(f, n, r) for f in (R, P) for n, r in (('conservative', r'\bconservatives?\b'), ('liberal', r'\bliberals?\b'), ('Republican', r'\brepublicans?\b'), ('Democrat', r'\bdemocrats?\b'))]
RULES += [(B, n, r) for n, r in (('we', r'\bwe\b'), ('Oregon', r'\boregon\b'), ('OHA, the agency’s initials', r'(?<![a-z])OHA\b'), ('Health Authority', r'\bhealth authority\b'), ('university', r'\buniversity\b'), ('research, study or survey', r'\b(?:research\w*|study|studies|surveys?)\b'))]


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(s)
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def read(p):
    if p.suffix == '.pdf':
        return clean(subprocess.run(['pdftotext', '-raw', str(p), '-'], capture_output=True, text=True, check=True).stdout)
    return clean(p.read_text(encoding='utf-8'))


def counted(text, rule):
    return len(re.findall(rule, text, re.I))


def check(args):
    import draw_card
    from PIL import Image, ImageChops
    Q, N, V, A = [draw_card.table(n) for n in ('quotations', 'words_counted', 'vaccine_slogans', 'cdc_awards_to_the_center')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Oregon helped pay for a gun message that worked best on conservatives\n'), 'headline')
    need(len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'ALT')
    for r in Q:
        need(r['exact words'] in page, 'not on the page: '+r['key'])
    for r in N:
        need(f"| {r['document']} | {r['words']} | {r['times']} |" in page, 'count on the page: '+r['words'])
    for r in V:
        need(f"| {r['survey']} | {r['slogan']} | {r['people']} | {r['percent who would get the shot as soon as possible']}% |" in page, 'slogans on the page: '+r['slogan'])
    need([r['dollars'] for r in A if r['fiscal year'] == '2015'] == ['794662'] and '$794,662' in page, 'the award of 2015')
    G = {r['name in the study']: r['percent who would get the shot as soon as possible'] for r in V if r['survey'] == 'second'}
    need(f"{G['liberty']}% said that they would get the shot as soon as possible, against {G['control']}% without a slogan" in page, 'the effect of the slogan')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['address']: read(args.papers/r['file']) for r in S if not r['address'].startswith('tables/') and r['file'].endswith(('.txt', '.pdf'))}
        F = {r['file']: T[r['address']] for r in S if r['address'] in T}
        for r in Q:
            need(clean(r['exact words']) in T[r['address']] and clean(r['exact words'])+'zz' not in T[r['address']], 'quotation: '+r['key'])
        need([(r['file'], r['words'], r['rule']) for r in N] == RULES, 'the rules')
        for r in N:
            need(counted(F[r['file']], r['rule']) == int(r['times']), 'counted again: '+r['words'])
        for r in V:
            need(re.search(rf"{r['name in the study'].title()} \( n ?= ?{r['people']}\) [\d. ]+ {re.escape(r['percent who would get the shot as soon as possible'])}%", F[P]), 'slogans, read again: '+r['slogan'])
        J = {str(j['fiscal_year'])+j['project_num']: str(j['award_amount']) for j in json.loads((args.papers/'cdc_awards_rochester.json').read_text(encoding='utf-8'))['results']}
        need({r['fiscal year']+r['award']: r['dollars'] for r in A} == J, 'the awards')
        print(len(Q), 'quotations found,', len(N), 'counts made again.')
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
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
